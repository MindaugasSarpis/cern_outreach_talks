#!/usr/bin/env python3
"""The atoms section's end on black (MasterTalk B3, 4 Dec 2026; videos/clips/dive_atoms.sh).

CERN's "Voyage into the world of atoms" ends on a proton and its three quarks over a grey ground, with its labels
("Up Quarks", "Down Quark", "Proton 1fm") and its scale bar. Slide 9 turns that last frame into grains standing in the
world, whose ground is black: a grey sheet of grains would be the "flat image" the owner rejected, and the labels
would become grains. So over the section's last seconds the grey ground, the labels and the scale bar fade to black,
and the proton's red skin and its quarks stay: a pixel is kept by its saturation, and inside the proton's disc also by
its lightness (the quarks' pale cores); the labels' thin white strokes are first filled from their neighbours
(a normalised Gaussian over the pixels round them), so their lines leave no dark streaks across the proton.

  ffmpeg ... -f rawvideo -pix_fmt rgb24 - | dive_key.py W H FPS T0 T1 CX CY R | ffmpeg -f rawvideo -pix_fmt rgb24 ...

T0 -> T1: seconds of the piped stream over which the key comes in (smoothstep), held after T1; CX CY R: the proton's
disc in pixels (the camera stands still over this part of the animation).
"""
import sys
import numpy as np
from scipy import ndimage as nd


def ss(a, b, x):
    k = np.clip((x - a) / (b - a), 0, 1)
    return k * k * (3 - 2 * k)


def main(W, H, fps, t0, t1, cx, cy, r):
    W, H, fps, t0, t1, cx, cy, r = int(W), int(H), float(fps), float(t0), float(t1), float(cx), float(cy), float(r)
    yy, xx = np.mgrid[0:H, 0:W]
    inside = ss(r + 16, r - 6, np.hypot(xx - cx, yy - cy))
    n = W * H * 3
    i = 0
    inp, out = sys.stdin.buffer, sys.stdout.buffer
    while True:
        buf = inp.read(n)
        if len(buf) < n:
            break
        f = ss(t0, t1, i / fps)
        i += 1
        if f <= 0:
            out.write(buf)
            continue
        im = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32) / 255
        sat = im.max(2) - im.min(2)
        lum = im @ np.array([0.2126, 0.7152, 0.0722], np.float32)
        lab = (lum > 0.6) & (sat < 0.15)
        core = nd.binary_opening(lab, iterations=3)            # the quarks' pale cores are wide: not labels
        lab = nd.binary_dilation(lab & ~core, iterations=2)
        keep = (~lab).astype(np.float32)
        wsum = nd.gaussian_filter(keep, 4)
        fill = np.stack([nd.gaussian_filter(im[..., c] * keep, 4) for c in range(3)], -1) / np.maximum(wsum, 1e-4)[..., None]
        fix = np.where(lab[..., None], fill, im)
        sat2 = fix.max(2) - fix.min(2)
        lum2 = fix @ np.array([0.2126, 0.7152, 0.0722], np.float32)
        m = np.maximum(ss(0.08, 0.25, sat2), inside * ss(0.5, 0.7, lum2))[..., None]
        res = im * (1 - f) + fix * m * f
        out.write((np.clip(res, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())


if __name__ == '__main__':
    main(*sys.argv[1:])
