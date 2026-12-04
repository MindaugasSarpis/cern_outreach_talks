"""The low hum baked into act1_zoom_out.mp4 (slide 2): the owner's SpaceEngine zoom, source 0-253.45 s, as one cut.
A drone on about 41 Hz (E1) with its first harmonics, so a small speaker still carries it, and a low rumble, nothing
above about 400 Hz. It swells at the zoom's changes of scale, its pitch gliding up to a fourth at a swell's top,
thins to near silence over the dark flight between the galaxies, and swells low as the cosmic web appears. „Age of
Wonder“ plays over it (public/audio/wonder_out.m4a); the clip is played at `:volume="0.25"`. Writes a 48 kHz stereo
WAV of the clip's length; loudness is set at the mux (-16 LUFS).

Provenance: adapted 4 Dec 2026 from talks/2026_10_26_UzsikraukKarjerai/scripts/zoom_hum.py (cdceda8, 24 Oct 2026).
Kept: the voice (41.2 Hz and harmonics 2-5, the right channel 0.35 Hz sharp for a slow beat, low-passed brown
rumble, peak -6 dBFS before the mux). Changed: that hum followed remap_zoom.py's 49 s remap (its speed and warps);
this one runs on the source's own time, 253.45 s: its swells are the table SWELLS, read off frames of the source
(notes/storyboard-v2.md, "Measured (B1)"), and the zoom's own speed (the per-frame scale of
nftmc_zoom.motion.npy, zoom_motion.py's, when given) adds a little under them. The dark flight's thinning and the
fade over the last 2.5 s are new.

python3 -I videos/clips/zoom_hum_out.py OUT.wav [nftmc_zoom.motion.npy]
(from talks/2026_00_00_MasterTalk, in `pnpm talk render`)
"""
import sys, wave
import numpy as np
from scipy.signal import fftconvolve, lfilter

SR = 48000
TOTAL = 253.45
FPS = 60
# (start of the rise, the top, end of the top, end of the fall, height): seconds of the clip = of the source.
# Read off low-res frames of the source on 4 Dec (storyboard-v2 "Measured (B1)").
SWELLS = [
    (24.0, 30.0, 34.0, 40.0, 0.35),       # into the clouds (frames 28-36 s, the brightest of the zoom)
    (48.0, 56.0, 60.0, 64.0, 0.30),       # the whole Earth shrinking to a crescent (56-62 s)
    (63.0, 68.0, 72.0, 78.0, 0.40),       # the Sun's glare sweeping past (64-74 s)
    (86.0, 92.0, 96.0, 102.0, 0.30),      # the Sun again, one star with its spikes (88-97 s)
    (130.0, 140.0, 154.0, 160.0, 0.55),   # the stars streaking (136-158 s)
    (162.0, 170.0, 176.0, 182.0, 0.35),   # into the Milky Way's dust (160-180 s)
    (182.0, 189.0, 193.0, 200.0, 0.45),   # the whole galaxy (189-193 s), turning edge-on
    (224.5, 228.0, 236.0, 253.45, 0.45),  # the cosmic web, from 225.7 s; a low swell that settles slowly
]
DARK = (203.0, 207.0, 223.0, 226.0)     # the dark flight (204-225.6 s): down to near silence and back
FLOOR, DARK_FLOOR = 0.40, 0.05


def smooth(x, sec):
    k = max(3, int(sec * SR) | 1)
    h = np.hanning(k)
    return fftconvolve(x, h / h.sum(), mode='same')


def lowpass(x, fc):
    """Two one-pole low-passes in series (a gentle 12 dB/octave)."""
    a = np.exp(-2 * np.pi * fc / SR)
    for _ in range(2):
        x = lfilter([1 - a], [1, -a], x)
    return x


def ramp(t, a, b):
    """0 before a, 1 after b, a raised cosine between."""
    u = np.clip((t - a) / max(b - a, 1e-6), 0, 1)
    return 0.5 - 0.5 * np.cos(np.pi * u)


def speed(motion, t):
    """The zoom's own rate, |ln scale| per second, smoothed, 0..1."""
    m = np.load(motion)[:, 3]
    v = np.abs(np.log(np.where(np.isfinite(m) & (m > 0), m, 1.0))) * FPS
    v = np.convolve(v, np.hanning(91) / np.hanning(91).sum(), 'same')
    v = np.minimum(v / (np.percentile(v, 98) + 1e-9), 1)
    return np.interp(t, np.arange(len(v)) / FPS, v, right=0)


def main(out, motion=None):
    n = int(round(TOTAL * SR))
    t = np.arange(n) / SR
    sw = np.zeros(n)
    for a, b, c, d, h in SWELLS:
        sw = np.maximum(sw, h * ramp(t, a, b) * (1 - ramp(t, c, d)))
    if SWELLS[-1][3] >= TOTAL:                                   # the web's swell settles to a third, not to 0
        a, b, c, d, h = SWELLS[-1]
        sw = np.maximum(sw, h * ramp(t, a, b) * (1 - 0.66 * ramp(t, c, d)))
    lv = speed(motion, t) if motion else np.zeros(n)
    dark = ramp(t, DARK[0], DARK[1]) * (1 - ramp(t, DARK[2], DARK[3]))
    base = FLOOR + (DARK_FLOOR - FLOOR) * dark
    env = base + sw + 0.12 * lv * (1 - dark)
    env *= ramp(t, 0, 1.5) * (1 - ramp(t, TOTAL - 2.5, TOTAL))
    w = smooth(np.clip(sw / 0.55, 0, 1), 0.6)
    f0 = 41.2 * 2 ** (5 / 12 * w)                                 # E1, up to A1 at a swell's top
    chans = []
    rng = np.random.default_rng(41)
    for det in (0.0, 0.35):                                       # the right a third of a hertz sharp: a slow beat
        ph = 2 * np.pi * np.cumsum(f0 + det) / SR
        tone = (np.sin(ph) + 0.55 * np.sin(2 * ph + 0.3) + 0.30 * np.sin(3 * ph + 0.9)
                + 0.14 * np.sin(4 * ph + 1.7) + 0.06 * np.sin(5 * ph + 2.1))
        rumble = lowpass(rng.standard_normal(n), 110) * 9.0 * (0.3 + 0.7 * np.maximum(lv, w))
        chans.append((tone + rumble) * env)
    st = np.stack(chans, 1)
    st *= 0.5 / np.abs(st).max()                                  # peak -6 dBFS; loudness is set at the mux
    with wave.open(out, 'wb') as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((st * 32767).astype('<i2').tobytes())
    print(out, f'{n / SR:.2f} s')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
