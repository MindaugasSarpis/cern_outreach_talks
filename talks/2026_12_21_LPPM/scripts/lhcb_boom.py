"""Slide 15's collision sound, synthesised (no licence to clear); scripts/starfire_lhcb.py mixes it into the music.

The owner (16 Dec 2026): "a collision sound (clean, low-tone boom, but substantial)"; "boom is too short and not
substantial, no suspence"; then "uzsikrauk karjerai (one of the penultimate versions) was nice, there was a slomo
effect both in sound and collision then clean low tone bang impressive". That is the Tokyo talk's finale as the owner
took it on 14 Nov 2026 ("Taken as the sound": talks/2026_11_18_Tokyo/videos/finale/lowbang.py, its `--boom` voice, and
its CLAUDE.md, 13-14 Nov, entries 7-21), ported here unchanged in what it does:

  - the run-in, RUNIN s before the crossing: a low swell, a sine rising 36 → 42 Hz with its octave and brown noise
    low-passed at 140 Hz, swelling exponentially, gone 0.3 s after the crossing;
  - on the crossing, one smooth voice "as slow as the picture": a sine gliding 92 → 36 Hz over 3 s and staying there,
    up in 60 ms (raised cosine), ringing down over 20 s; it carries its own harmonics (2, 3 and 4 times, exact multiples
    so nothing beats, fading over about 2 s: its first second lies mostly between 80 and 200 Hz, where small speakers
    and Zoom play), and a soft low rush of air (noise between 90 and 520 Hz) up in 90 ms and gone in about 2 s;
  - no thump, no crack, no clipper (the owner, 14 Nov: "the low sound could be without vibration, a bit smoother":
    three low voices close in pitch had beaten against each other).

audio/lhcb_boom.wav, 48 kHz mono, 16-bit, RUNIN + TAIL s, the crossing at RUNIN s, true peak PEAK_DB.

python3 -I scripts/lhcb_boom.py audio
"""
import subprocess, sys, numpy as np
from scipy.signal import resample_poly

SR = 48000
RUNIN = 2.6
TAIL = 16.0
PEAK_DB = -1.0
SEED = 1


def ramp_exp(t, t0, t1, a, b):
    """exponential ramp a -> b over [t0, t1], held outside"""
    x = np.clip((t - t0) / max(t1 - t0, 1e-9), 0, 1)
    return a * (b / a) ** x


def ramp_lin(t, t0, t1, a, b):
    x = np.clip((t - t0) / max(t1 - t0, 1e-9), 0, 1)
    return a + (b - a) * x


def onepole_lp(x, fc):
    """two one-pole low-passes in series at fc Hz"""
    from scipy.signal import lfilter
    a = 1 - np.exp(-2 * np.pi * fc / SR)
    y = lfilter([a], [1, -(1 - a)], x)
    return lfilter([a], [1, -(1 - a)], y)


def hit(rng):
    n = int((RUNIN + TAIL) * SR)
    t = np.arange(n) / SR
    tc = RUNIN
    t0 = tc - 2.6
    # the run-in swell (lowbang.py voice(): its sub, octave and brown noise)
    sub = np.where(t < tc, ramp_lin(t, t0, tc, 36, 42), ramp_lin(t, tc, tc + 0.8, 42, 31))
    ph_s = 2 * np.pi * np.cumsum(sub) / SR
    w = rng.uniform(-1, 1, n)
    from scipy.signal import lfilter
    b = lfilter([0.02 / 1.02], [1, -1 / 1.02], w) * 3.5      # last = (last + 0.02 w) / 1.02
    noise = onepole_lp(b, 140.0)
    g = np.where(t < tc, ramp_exp(t, max(t0, 0), tc, 1e-4, 0.7), 0.7)
    swell = g * (np.sin(ph_s) + 0.3 * np.sin(2 * ph_s) + 0.5 * noise)
    swell = swell * np.where(t < tc, 1.0, np.exp(-np.maximum(t - tc, 0) / 0.08))
    # the smooth voice (lowbang.py --boom, 14 Nov)
    sf = np.where(t < tc, 92, ramp_exp(t, tc, tc + 3.0, 92, 36))
    sph = 2 * np.pi * np.cumsum(np.where(t < tc, 0, sf)) / SR
    sg = np.where(t < tc, 0, np.where(t < tc + 0.06, 0.5 * (1 - np.cos(np.pi * (t - tc) / 0.06)), ramp_exp(t, tc + 0.06, tc + 20.0, 1.0, 2e-3)))
    hg = np.where(t < tc, 0, np.exp(-np.maximum(t - tc, 0) / 2.2))
    air_g = np.where(t < tc, 0, np.where(t < tc + 0.09, 0.5 * (1 - np.cos(np.pi * (t - tc) / 0.09)), np.exp(-np.maximum(t - tc - 0.09, 0) / 0.9)))
    air = air_g * (onepole_lp(b, 520.0) - onepole_lp(b, 90.0))
    smooth = sg * (np.sin(sph) + (0.22 + 0.4 * hg) * np.sin(2 * sph) + 0.26 * hg * np.sin(3 * sph) + 0.12 * hg * np.sin(4 * sph)) + 1.4 * air
    x = 0.3 * swell + 1.0 * smooth
    k = int(1.0 * SR); x[-k:] *= np.cos(np.linspace(0, np.pi / 2, k)) ** 2
    return x


def write(x, out, peak_db):
    tp = np.abs(resample_poly(x, 4, 1)).max()          # true peak, 4x oversampled
    x = x * 10 ** (peak_db / 20) / tp
    pcm = np.clip(np.round(x * 32767), -32768, 32767).astype('<i2')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-i', '-', '-c:a', 'pcm_s16le', out],
                   input=pcm.tobytes(), check=True)


def main(outdir):
    write(hit(np.random.default_rng(SEED)), f'{outdir}/lhcb_boom.wav', PEAK_DB)
    print(f'{outdir}/lhcb_boom.wav {RUNIN + TAIL} s, the crossing at {RUNIN} s')


if __name__ == '__main__':
    main(sys.argv[1])
