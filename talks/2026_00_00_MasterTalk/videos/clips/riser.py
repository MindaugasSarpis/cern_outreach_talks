#!/usr/bin/env python3
# Provenance: copied unchanged 4 Dec 2026 (MasterTalk B3) from talks/2026_12_02_Licejus/videos/clips/riser.py
# (commit aa66e35), for act2_dive_atoms.mp4's sound (videos/clips/dive_atoms.sh: the low riser over the dive into the
# CMB disk, stopping at the dissolve). Nothing changed but this header.
"""The beams ramping up before a collision (the owner, 1 Dec: "maybe some ramping up sound for the beam"): a riser that
swells into a crossing at TC, for a clip whose hit lowbang.py makes.

Over [TC - LEN, TC]: a low tone climbing from 38 Hz to 66 Hz with its exact octave and fifth (nothing beats), and a band
of filtered noise opening from 120 Hz to 900 Hz like air through a narrowing gap; the level rises on a curve that is
slow at first and steep at the end; a soft dip (raised cosine to a third over 0.25 s) just before the crossing, so the
hit lands in a breath, as the Tokyo finale's. Stops at the crossing (the hit carries on).

  python videos/clips/riser.py OUT.wav DURATION TC [LEN]     # 48 kHz stereo, peak -6 dBFS
"""
import sys, wave
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000


def main(out, dur, tc, ln=6.5):
    dur, tc, ln = float(dur), float(tc), float(ln)
    n = int(dur * SR)
    t = np.arange(n) / SR
    t0 = tc - ln
    u = np.clip((t - t0) / ln, 0, 1)                         # 0 → 1 over the ramp
    on = (t >= t0) & (t < tc)
    f = 38 * (66 / 38) ** (u ** 1.6)                          # the tone's glide, slow then quicker
    ph = 2 * np.pi * np.cumsum(np.where(on, f, 0)) / SR
    tone = np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.18 * np.sin(3 * ph)
    rng = np.random.default_rng(7)
    noise = rng.uniform(-1, 1, n)
    out_n = np.zeros(n)
    step = 480                                               # the band moves in 10 ms blocks, cross-faded
    win = np.hanning(2 * step)
    for i in range(0, n - 2 * step, step):
        if not on[i + step]:
            continue
        fc = 120 * (900 / 120) ** (u[i + step] ** 1.3)
        sos = butter(2, [fc / 1.6, min(fc * 1.6, SR / 2 - 100)], btype='band', fs=SR, output='sos')
        out_n[i:i + 2 * step] += sosfilt(sos, noise[i:i + 2 * step]) * win
    g = np.where(on, (np.exp(3.2 * u) - 1) / (np.exp(3.2) - 1), 0)  # slow, then steep
    dip = 1 - (2 / 3) * 0.5 * (1 - np.cos(np.pi * np.clip((t - (tc - 0.25)) / 0.25, 0, 1)))
    g = g * np.where(t >= tc - 0.25, dip, 1.0)
    g = g * np.where(t >= tc - 0.02, np.clip((tc - t) / 0.02, 0, 1), 1.0)   # gone by the crossing, no click
    mix = g * (0.8 * tone + 1.6 * out_n)
    mix *= 10 ** (-6 / 20) / max(np.abs(mix).max(), 1e-9)
    pcm = (np.clip(mix, -1, 1) * 32767).astype('<i2')
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(np.repeat(pcm[:, None], 2, axis=1).tobytes())


if __name__ == '__main__':
    main(*sys.argv[1:])
