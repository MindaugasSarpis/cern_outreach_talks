#!/usr/bin/env python3
"""CERN's scale bar out of the whole "Voyage into the world of atoms" (MasterTalk, 7 Dec 2026; videos/clips/atoms_voyage.sh).

dive_bar.py fills the bar from the ground round it with one mask, which is right from the carbon atom on (70 s), where the
ground behind the bar is plain grey and the hatch has grown to 1 nm. From the animation's first frame the bar is drawn in
(1.0-1.6 s, from the left) and its hatch grows with the scale (1 dm at 4 s, 1 um at 30 s, 1 nm at 60 s, 1 fm at 116 s),
over a woman's jeans, hair and fibres. One mask there would blur a band of hair where no bar is yet. So the mask is
dive_bar.py's (the union of the bar's pixels in frames over plain ground, from 40 s to 116 s), cut on every frame to the
bar as it stands then: to the right end of its drawn line, and its hatch's rows to the right end of its thick line (the
hatch ends where the line's thick part ends; past it only the thin line, its ticks and its scale names). The two ends are
read off each frame (the bright, colourless run from the bar's left end along the line's rows), smoothed (a running
median over 5 frames for the line, 75 for the hatch, whose first block is masked as the line comes in), never let shrink and never past the bar's end. The fill itself is dive_bar.py's (a normalised Gaussian over the unmasked
pixels, 3 px and 10 px).

  ffmpeg ... -vf crop=1920:30:0:985 -f rawvideo -pix_fmt rgb24 - | voyage_bar.py ends ENDS.txt         (pass 1)
  ffmpeg ... -f rawvideo -pix_fmt rgb24 - | voyage_bar.py fill W H MASK.png ENDS.txt [FIRST] | ...       (pass 2)
FIRST: the source frame of the stream's first frame (a piece cut from later in the source).
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd

Y0, Y1 = 955, 1045               # dive_bar.py's band
BY = 985                         # the rows pass 1 reads: 985-1014
LINE = [999, 1000, 1001]         # the thin line's rows (x from 45)
THICK = [995, 996, 997, 1002, 1003, 1004]   # rows only the thick part covers
HATCH_BOTTOM = 993               # above this row, past the thick end, only the ticks
X0 = 46
M = 20                           # px past each end still masked (the hatch's tapering dots; 40 past the line's)


def run_end(rows):
    """the right end of the bright run from X0 along these rows (columns where most rows are bright), gaps of 3 px allowed"""
    col = rows.mean(0) > 0.6
    if not col[X0:X0 + 6].any():
        return 0
    x, gap = X0, 0
    end = X0
    while x < col.size and gap <= 3:
        if col[x]:
            end, gap = x, 0
        else:
            gap += 1
        x += 1
    return end


def ends(out):
    W, H = 1920, 30
    n = W * H * 3
    res = []
    inp = sys.stdin.buffer
    while True:
        buf = inp.read(n)
        if len(buf) < n:
            break
        im = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32) / 255
        lum = im @ np.array([0.2126, 0.7152, 0.0722], np.float32)
        b = (lum > 0.75) & (im.max(2) - im.min(2) < 0.15)
        res.append((run_end(b[[y - BY for y in LINE]]), run_end(b[[y - BY for y in THICK]])))
    np.savetxt(out, np.array(res, int), fmt='%d')
    print(f'ends: {len(res)} frames', file=sys.stderr)


def smooth(e, size):
    """a running median, never shrinking, never past the bar's right end (x 1871): bright things crossing the band (the
    orbitals' lobes at 76.5-78 s, the flash at 80-81 s) read as a longer run for up to 1.2 s"""
    m = nd.median_filter(e.astype(float), size=size, mode='nearest')
    return np.minimum(np.maximum.accumulate(m), 1871)


def fill(W, H, mask, ends_txt, first=0):
    W, H, first = int(W), int(H), int(first)
    e = np.loadtxt(ends_txt, dtype=int).reshape(-1, 2)
    le, te = smooth(e[:, 0], 5), smooth(e[:, 1], 75)    # the line is drawn in over 0.5 s; the hatch grows slowly
    te = np.where(le > 0, np.maximum(te, 100), te)       # the hatch's first block (to x 96) comes in with the line
    m0 = np.asarray(Image.open(mask).convert('L')) > 127
    sl = (slice(Y0 - 60, Y1 + 35), slice(0, W))
    yy, xx = np.mgrid[0:H, 0:W]
    yy, xx = yy[sl], xx[sl]
    mb0 = m0[sl]
    tick = np.zeros(W, bool)
    tick[np.nonzero(m0[991:993].all(0))[0]] = True
    tick = nd.binary_dilation(tick, iterations=2)[None, :]
    n = W * H * 3
    inp, out = sys.stdin.buffer, sys.stdout.buffer
    i = 0
    cache = {}
    while True:
        buf = inp.read(n)
        if len(buf) < n:
            break
        k = min(first + i, len(le) - 1)
        i += 1
        L, Tk = int(le[k]), int(te[k])
        if L <= 0:
            out.write(buf)
            continue
        key = (L, Tk)
        if key not in cache:
            mb = mb0 & (xx <= L + 2 * M) & ((yy >= HATCH_BOTTOM) | (xx <= Tk + M) | tick)
            kb = (~mb).astype(np.float32)
            cache = {key: (mb[..., None], kb, nd.gaussian_filter(kb, 3), nd.gaussian_filter(kb, 10))}
        mb, kb, w1, w2 = cache[key]
        im = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32)
        b = im[sl]
        f1 = np.stack([nd.gaussian_filter(b[..., c] * kb, 3) for c in range(3)], -1)
        f2 = np.stack([nd.gaussian_filter(b[..., c] * kb, 10) for c in range(3)], -1)
        a = np.clip(w1 / 0.35, 0, 1)[..., None]
        fl = a * f1 / np.maximum(w1, 1e-4)[..., None] + (1 - a) * f2 / np.maximum(w2, 1e-4)[..., None]
        im[sl] = np.where(mb, fl, b)
        out.write((np.clip(im, 0, 255) + 0.5).astype(np.uint8).tobytes())


if __name__ == '__main__':
    if sys.argv[1] == 'ends':
        ends(sys.argv[2])
    else:
        fill(*sys.argv[2:])
