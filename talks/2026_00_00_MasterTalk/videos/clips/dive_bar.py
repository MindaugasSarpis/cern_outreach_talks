#!/usr/bin/env python3
"""CERN's scale bar out of the atoms section (MasterTalk, 4 Dec 2026, visual fixes; videos/clips/dive_atoms.sh).

"Voyage into the world of atoms" in its version without labels still carries its scale bar ("1m 1dm 1cm ... 1fm",
a hatched band growing to the scale shown) along the bottom of every frame; on slide 8 it read as a UI ruler under our
own 0.1 nm (the visual review of 4 Dec, M3). The bar stands still on the screen, so it is one mask: the bright,
colourless pixels of the bottom band in a few frames where the ground behind it is plain grey (the union, so the
hatch is covered wherever it has grown to), widened by 2 px. Each frame's masked pixels are filled from the pixels
round them (a normalised Gaussian over the unmasked ones, two widths: the strokes from close by, the hatch's wider
block from further), so the grey ground and whatever passes behind the bar run on through it.

  dive_bar.py mask OUT.png FRAME.png...      the mask from frames of the source (1920x1080)
  ffmpeg ... -f rawvideo -pix_fmt rgb24 - | dive_bar.py fill W H MASK.png | ...   the bar filled, frame by frame
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd

Y0, Y1, X0, X1 = 955, 1045, 30, 1895   # the bar's band, with a margin (the bar: y 965-1035, x 45-1875)


def make_mask(out, frames):
    m = None
    for f in frames:
        im = np.asarray(Image.open(f).convert('RGB')).astype(np.float32) / 255
        lum = im @ np.array([0.2126, 0.7152, 0.0722], np.float32)
        sat = im.max(2) - im.min(2)
        bg = nd.median_filter(lum, size=(81, 1))                 # the ground down each column (the bar runs along the rows)
        k = (lum > bg + 0.12) & (sat < 0.12)
        band = np.zeros_like(k); band[Y0:Y1, X0:X1] = True
        k &= band
        m = k if m is None else (m | k)
    m = nd.binary_dilation(m, iterations=2)
    Image.fromarray((m * 255).astype(np.uint8)).save(out)
    print(f'mask: {int(m.sum())} px', file=sys.stderr)


def fill(W, H, mask):
    W, H = int(W), int(H)
    m = np.asarray(Image.open(mask).convert('L')) > 127
    keep = (~m).astype(np.float32)
    n = W * H * 3
    inp, out = sys.stdin.buffer, sys.stdout.buffer
    sl = (slice(Y0 - 60, Y1 + 35), slice(0, W))                 # only the band and its neighbours are worked
    kb = keep[sl]
    w1, w2 = nd.gaussian_filter(kb, 3), nd.gaussian_filter(kb, 10)
    mb = m[sl][..., None]
    while True:
        buf = inp.read(n)
        if len(buf) < n:
            break
        im = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32)
        b = im[sl]
        f1 = np.stack([nd.gaussian_filter(b[..., c] * kb, 3) for c in range(3)], -1)
        f2 = np.stack([nd.gaussian_filter(b[..., c] * kb, 10) for c in range(3)], -1)
        # the close fill where enough unmasked pixels are near, the wide one inside the hatch's block
        a = np.clip(w1 / 0.35, 0, 1)[..., None]
        fl = a * f1 / np.maximum(w1, 1e-4)[..., None] + (1 - a) * f2 / np.maximum(w2, 1e-4)[..., None]
        im[sl] = np.where(mb, fl, b)
        out.write((np.clip(im, 0, 255) + 0.5).astype(np.uint8).tobytes())


if __name__ == '__main__':
    if sys.argv[1] == 'mask':
        make_mask(sys.argv[2], sys.argv[3:])
    else:
        fill(*sys.argv[2:])
