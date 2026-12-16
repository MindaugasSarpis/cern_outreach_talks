"""Slide 15's collision sound and the suspense before it (the owner, 16 Dec 2026: "a collision sound (clean, low-tone
boom, but substantial)"; on the first version: "boom is too short and not substantial, no suspence"), synthesised
here, so there is no licence to clear. scripts/starfire_lhcb.py mixes both into the music; neither is served.

audio/lhcb_boom.wav, 48 kHz mono, 16-bit, 12 s (6.5 s until 17 Dec: "a slightly longer boom sound", "boom can continue a bit
  with the music": it is level with the rising music about 3 s after the crossing and fades under it over the next few seconds):
  - the impact: a sine gliding from 85 Hz down to 31 Hz, 3 ms raised-cosine attack, a body that holds (decays over
    about 0.8 s and 3.4 s): a low, long tone, not a click;
  - what laptops and Zoom carry (little below ~150 Hz there): the body through a tanh saturation (its odd partials,
    90-300 Hz), an octave partial and a knock gliding 210 → 90 Hz, both dying sooner;
  - the hit's weight: low-passed noise (1 kHz), 25 ms: a thud, not a crack;
  - the roll: noise below 140 Hz swelling in 0.12 s and rolling away over ~5.5 s, its loudness wandering slowly, like
    far thunder;
  - a dark room: the whole through a 7 s decaying noise tail low-passed at 500 Hz (30 % wet);
  - high-passed at 25 Hz, low-passed at 2.5 kHz (nothing harsh); the last 2.5 s faded; true peak PEAK_DB.
audio/lhcb_riser.wav, 48 kHz mono, 16-bit, RISE s: the suspense into it, ending at its last sample (the hit's
  silence comes after it): noise through a band-pass sweeping 70 → 700 Hz and a sine rising 30 → 62 Hz, both
  swelling (slow at first, steep at the end), low-passed at 3 kHz.

python3 -I scripts/lhcb_boom.py audio
"""
import subprocess, sys, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly

SR = 48000
DUR = 12.0
RISE = 3.2
PEAK_DB = -1.0
SEED = 21


def write(x, out, peak_db):
    tp = np.abs(resample_poly(x, 4, 1)).max()          # true peak, 4x oversampled
    x = x * 10 ** (peak_db / 20) / tp
    pcm = np.clip(np.round(x * 32767), -32768, 32767).astype('<i2')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-i', '-', '-c:a', 'pcm_s16le', out],
                   input=pcm.tobytes(), check=True)


def boom(rng):
    n = int(DUR * SR); t = np.arange(n) / SR
    f = 31 + (85 - 31) * np.exp(-t / 0.11)
    ph = 2 * np.pi * np.cumsum(f) / SR
    att = np.clip(t / 0.003, 0, 1); att = 0.5 - 0.5 * np.cos(np.pi * att)
    env = att * (0.4 * np.exp(-t / 0.8) + 0.6 * np.exp(-t / 3.4))   # 17 Dec (the owner: "a slightly longer boom sound", "boom can continue a bit with the music"): was 0.55/0.6 s and 0.45/2.0 s
    body = np.sin(ph) * env
    sat = np.tanh(5.0 * body) / np.tanh(5.0)
    octave = np.sin(2 * ph + 0.4) * att * np.exp(-t / 0.35) * 0.42
    fk = 90 + (210 - 90) * np.exp(-t / 0.07)
    knock = np.sin(2 * np.pi * np.cumsum(fk) / SR) * att * np.exp(-t / 0.2) * 0.62
    thud = sosfilt(butter(2, 1000, 'lowpass', fs=SR, output='sos'), rng.standard_normal(n)) * np.exp(-t / 0.025) * 0.75
    roll = sosfilt(butter(4, 140, 'lowpass', fs=SR, output='sos'), rng.standard_normal(n))
    wander = 0.7 + 0.3 * np.sin(2 * np.pi * 0.9 * t + 1.0) * np.sin(2 * np.pi * 0.37 * t)
    roll = roll / np.abs(roll).max() * (1 - np.exp(-t / 0.12)) * np.exp(-t / 2.5) * wander * 0.55   # was 1.3 s
    dry = 0.5 * body + 0.5 * sat + octave + knock + thud + roll
    ir_t = np.arange(int(7.0 * SR)) / SR
    ir = sosfilt(butter(2, 500, 'lowpass', fs=SR, output='sos'), rng.standard_normal(len(ir_t))) * np.exp(-ir_t / 1.3)   # was 0.75 s
    wet = fftconvolve(dry, ir)[:n]
    x = 0.7 * dry + 0.3 * wet / np.abs(wet).max() * np.abs(dry).max()
    x = sosfilt(butter(4, 25, 'highpass', fs=SR, output='sos'), x)
    x = sosfilt(butter(2, 2500, 'lowpass', fs=SR, output='sos'), x)
    fo = int(2.5 * SR); x[-fo:] *= np.cos(np.linspace(0, np.pi / 2, fo)) ** 2
    return x


def riser(rng):
    n = int(RISE * SR); t = np.arange(n) / SR; u = t / RISE
    amp = (np.exp(3.2 * u) - 1) / (np.exp(3.2) - 1)        # slow, then steep
    noise = rng.standard_normal(n); out = np.zeros(n); hop = 2400
    for a in range(0, n, hop):                               # the band-pass sweeps in 50 ms blocks, each filtered with its lead-in
        fc = 70 * (10 ** u[a])
        sos = butter(2, [fc * 0.7, fc * 1.4], 'bandpass', fs=SR, output='sos')
        b0, b1 = max(0, a - hop), min(n, a + hop)
        y = sosfilt(sos, noise[b0:b1])[a - b0:]
        out[a:a + len(y)] = y
    fs = 30 + 32 * u ** 1.5
    sub = np.sin(2 * np.pi * np.cumsum(fs) / SR) * 0.6
    x = (out / (np.abs(out).max() + 1e-9) + sub) * amp
    x = sosfilt(butter(2, 3000, 'lowpass', fs=SR, output='sos'), x)
    x[:int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR))
    x[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))   # cut, not faded: the silence before the hit
    return x


def main(outdir):
    rng = np.random.default_rng(SEED)
    write(boom(rng), f'{outdir}/lhcb_boom.wav', PEAK_DB)
    write(riser(rng), f'{outdir}/lhcb_riser.wav', -3.0)
    print(f'{outdir}/lhcb_boom.wav {DUR} s, {outdir}/lhcb_riser.wav {RISE} s')


if __name__ == '__main__':
    main(sys.argv[1])
