"""Slide 12's collision sound (the owner, 16 Dec 2026: "a collision sound (clean, low-tone boom, but
substantial)"), synthesised here, so there is no licence to clear.

audio/lhcb_boom.wav (not served: scripts/starfire_lhcb.py mixes it into starfire_lhcb.m4a), 48 kHz mono, 16-bit:
  - the body: a sine falling from 92 Hz to 41 Hz (a fast exponential glide), 4 ms raised-cosine
    attack, decaying over about 1.5 s;
  - its harmonics for small speakers and Zoom (laptops give little below ~150 Hz): the body through
    a tanh saturation (odd partials, 120-280 Hz), an octave partial and a knock (190 Hz falling to
    105 Hz) that die sooner;
  - the hit's weight: low-passed noise (1.1 kHz), 16 ms: a thud, not a crack;
  - the room: a low rumble (noise below 90 Hz) swelling in 60 ms and dying over ~1.6 s;
  - high-passed at 28 Hz (no subsonic), low-passed at 2.5 kHz (nothing harsh); the last 0.3 s faded;
  - set to a true peak of PEAK_DB (ffmpeg's ebur128 checks it), so with the music's arrival under it the
    sum stays well under full scale.

python3 -I scripts/lhcb_boom.py audio/lhcb_boom.wav
"""
import subprocess, sys, numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
DUR = 2.2
PEAK_DB = -3.0
SEED = 21


def main(out):
    rng = np.random.default_rng(SEED)
    n = int(DUR * SR)
    t = np.arange(n) / SR
    f = 41 + (92 - 41) * np.exp(-t / 0.075)                  # Hz
    ph = 2 * np.pi * np.cumsum(f) / SR
    att = np.clip(t / 0.004, 0, 1); att = 0.5 - 0.5 * np.cos(np.pi * att)
    env = att * (0.62 * np.exp(-t / 0.32) + 0.38 * np.exp(-t / 0.9))
    body = np.sin(ph) * env
    sat = np.tanh(4.0 * body) / np.tanh(4.0)                  # odd partials for small speakers
    octave = np.sin(2 * ph + 0.4) * att * np.exp(-t / 0.16) * 0.30
    fk = 105 + (190 - 105) * np.exp(-t / 0.05)                # the knock: what a laptop and Zoom carry
    knock = np.sin(2 * np.pi * np.cumsum(fk) / SR) * att * np.exp(-t / 0.11) * 0.42
    thud = sosfilt(butter(2, 1100, 'lowpass', fs=SR, output='sos'), rng.standard_normal(n)) * np.exp(-t / 0.016) * 0.8
    rum = sosfilt(butter(4, 90, 'lowpass', fs=SR, output='sos'), rng.standard_normal(n))
    rum = rum / np.abs(rum).max() * (1 - np.exp(-t / 0.06)) * np.exp(-t / 0.55) * 0.35
    x = 0.5 * body + 0.5 * sat + octave + knock + thud + rum
    x = sosfilt(butter(4, 28, 'highpass', fs=SR, output='sos'), x)
    x = sosfilt(butter(2, 2500, 'lowpass', fs=SR, output='sos'), x)
    fo = int(0.3 * SR); x[-fo:] *= np.cos(np.linspace(0, np.pi / 2, fo))
    # true peak (4x oversampled) to PEAK_DB
    from scipy.signal import resample_poly
    tp = np.abs(resample_poly(x, 4, 1)).max()
    x *= 10 ** (PEAK_DB / 20) / tp
    pcm = np.clip(np.round(x * 32767), -32768, 32767).astype('<i2')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-i', '-', '-c:a', 'pcm_s16le', out],
                   input=pcm.tobytes(), check=True)
    print(f'{out}: {DUR} s, true peak {PEAK_DB} dBFS (sample peak {20 * np.log10(np.abs(x).max()):.2f})')


if __name__ == '__main__':
    main(sys.argv[1])
