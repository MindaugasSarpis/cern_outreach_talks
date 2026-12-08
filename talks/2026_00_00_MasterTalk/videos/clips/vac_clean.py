#!/usr/bin/env python3
"""The vacuum scene's time and its words (MasterTalk, 7 Dec 2026; videos/clips/way_in_vac.sh).

CERN-VIDEO-2019-050-008's vacuum scene ("Vacuum Anim [inside a beam pipe]", from its 25 s) runs over a blue ground that
stands still on the screen: source 25.0 s is that ground alone, with only the "CERN Control Centre" gauge panel (top
right) on it. Its words are drawn over that ground: the captions (top left, later bottom left, English over French),
the labels round the pipe ("Beam Screen / Écran de faisceau", "Magnet Cold Bore / Masse froide") with their
temperature readouts and their thin leader lines. So the ground is one plate, and the words are put back to it:

  plate SRC.png OUT.png       the plate: source 25.0 s with the gauge panel's box refilled by a smooth fit of the
                              ground round it (a 2D polynomial per channel)
  remap W H FPS SPEC          frames in, frames out on a new time: SPEC is "v0:u1:r:v1:u2:r:v2..." (speeds and the
                              output seconds where a ramp of r seconds begins); each output frame is the mean of the
                              source frames its span covers (fractional ends), so a 1x stretch passes frames as they
                              are and a 2x stretch blends two
  clean W H PLATE             the words out: the panel's box is the plate always; elsewhere a pixel that differs from
                              the plate, is whitish (its blend toward white the same in R, G and B: the text's colour,
                              not the green molecules' or the red beam's) and lies outside the pipe's silhouette
                              (where the frame differs from the plate in a solid area: opened, closed, holes filled,
                              widened 12 px) is the plate, if it lies in a group of at least 200 such pixels (words
                              come in lines of letters; a whitish molecule floats alone); a leader line's run over
                              the pipe (lines(): thin, white, straight, at least 50 px) is filled from the
                              pixels round it; the "Magnet Cold Bore" leader line, which lines() missed on many
                              frames, is found on its own (leader()); the masks are the union over +-5 frames (fades),
                              widened 2 px and feathered.
  grade W H FPS PLATE RAMP    the ground down (7 Dec): the plate's share of each pixel scaled to 0.27, eased in over
                              RAMP seconds (grade()).

  ffmpeg ... -f rawvideo -pix_fmt rgb24 - | vac_clean.py remap ... | vac_clean.py clean ... | ffmpeg -f rawvideo ...
  ffmpeg -i CLEAN ... -f rawvideo -pix_fmt rgb24 - | vac_clean.py grade ... | ffmpeg -f rawvideo ...   (the push)
"""
import sys
from collections import deque
import numpy as np
from PIL import Image
from scipy import ndimage as nd

PANEL = (1430, 1840, 38, 454)        # x0 x1 y0 y1: the gauge panel (measured on source 25.0 s: x 1440-1830, y 48-444)
# where the words stand (x0 x1 y0 y1, read off source 26, 35, 50, 66, 72 and 80 s, widened after the first cut left
# short French words and dashes): the captions top left and bottom left, the "Beam Screen" label left, the "Magnet Cold Bore" label right. Outside them nothing is taken for a word, so
# the whitish molecules round the pipe stay
ZONES = [(100, 900, 40, 260), (100, 1120, 870, 1060), (20, 420, 170, 580), (1370, 1760, 450, 1000)]


def frames(W, H):
    n = W * H * 3
    inp = sys.stdin.buffer
    while True:
        buf = inp.read(n)
        if len(buf) < n:
            return
        yield np.frombuffer(buf, np.uint8).reshape(H, W, 3)


def make_plate(src, out):
    im = np.asarray(Image.open(src).convert('RGB')).astype(np.float64) / 255
    H, W, _ = im.shape
    x0, x1, y0, y1 = PANEL
    wx0, wx1, wy0, wy1 = 1000, W, 0, 900                     # the window the fit is made on
    yy, xx = np.mgrid[wy0:wy1, wx0:wx1]
    box = (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
    u, v = (xx - 1460.0) / 500, (yy - 450.0) / 500

    def basis(u, v):
        return np.stack([u ** i * v ** j for i in range(5) for j in range(5 - i)], -1)
    B = basis(u, v)
    out_im = im.copy()
    for c in range(3):
        z = im[wy0:wy1, wx0:wx1, c]
        coef, *_ = np.linalg.lstsq(B[~box], z[~box], rcond=None)
        fit = B @ coef
        res = np.abs(fit[~box] - z[~box]).mean()
        print(f'plate: channel {c} fit residual {res * 255:.2f}/255', file=sys.stderr)
        sub = out_im[wy0:wy1, wx0:wx1, c]
        sub[box] = fit[box]
    Image.fromarray((np.clip(out_im, 0, 1) * 255 + 0.5).astype(np.uint8)).save(out)


def speed_fn(spec):
    p = [float(x) for x in spec.split(':')]
    v0, rest = p[0], p[1:]
    ramps = [(rest[i], rest[i + 1], rest[i + 2]) for i in range(0, len(rest), 3)]   # (u1, r, v1)

    def speed(u):
        v = np.full_like(u, v0)
        for u1, r, v1 in ramps:
            k = np.clip((u - u1) / r, 0, 1)
            v = v + (v1 - v) * k * k * (3 - 2 * k)
        return v
    return speed


def source_pos(spec, fps, umax=400.0):
    """S(u): the source position in frames at output second u (the speed's integral), on a 1 ms grid"""
    g = np.arange(-1.0, umax, 0.001)
    v = speed_fn(spec)(np.maximum(g, 0))
    S = np.cumsum(v) * 0.001 * fps
    S -= np.interp(0.0, g, S)
    return lambda u: np.interp(u, g, S)


def remap(W, H, fps, spec):
    W, H, fps = int(W), int(H), float(fps)
    S = source_pos(spec, fps)
    out = sys.stdout.buffer
    buf, src, nxt, i = {}, frames(W, H), 0, 0
    while True:
        u = i / fps
        a, b = max(S(u - 0.5 / fps), -0.5), S(u + 0.5 / fps)
        lo, hi = int(np.floor(a + 0.5)), int(np.ceil(b - 0.5)) + 1     # source frames j with [j-.5, j+.5] meeting [a, b]
        try:
            while nxt < hi:
                buf[nxt] = next(src).astype(np.float32); nxt += 1
        except StopIteration:
            break
        acc, wsum = np.zeros((H, W, 3), np.float32), 0.0
        for j in range(lo, hi):
            w = min(b, j + 0.5) - max(a, j - 0.5)
            if w > 1e-6:
                acc += w * buf[j]; wsum += w
        out.write((acc / wsum + 0.5).astype(np.uint8).tobytes())
        for j in [j for j in buf if j < lo]:
            del buf[j]
        i += 1
    print(f'remap: {i} frames out from {nxt} source frames', file=sys.stderr)


ANGLES = np.arange(0, 180, 7.5)


def _line_ses(L=21):
    ses = []
    for ang in ANGLES:
        a = np.deg2rad(ang)
        se = np.zeros((L, L), bool)
        for r in np.linspace(-(L // 2), L // 2, 4 * L):
            se[int(round(L // 2 + r * np.sin(a))), int(round(L // 2 + r * np.cos(a)))] = True
        ses.append(se)
    return ses


SES = _line_ses()


def lines(f, lum):
    """the leader lines: thin and white (a 5 px top-hat above 0.1, lightness above 0.8, saturation under 0.2: the green
    molecules and the red beam are not), straight (on a 2x2 max-pooled copy, the pieces that hold a 21 px line, 42 px
    at full size, at one of 24 angles: a directional opening per angle), each piece at least 25 px long along its angle
    (50 px at full size) and at most 3.5 px wide on average. Measured on source 26, 35, 50, 66, 72, 76 and 80 s: the
    leader lines and their elbows only."""
    sat = f.max(2) - f.min(2)
    th = lum - nd.grey_opening(lum, size=(5, 5))
    t = (th > 0.1) & (lum > 0.8) & (sat < 0.2)
    H, W = t.shape
    x0, x1, y0, y1 = PANEL
    t[y0:y1, x0:x1] = False
    q = t[:H // 2 * 2, :W // 2 * 2].reshape(H // 2, 2, W // 2, 2).any(axis=(1, 3))
    acc = np.zeros_like(q)
    for ang, se in zip(ANGLES, SES):
        o = nd.binary_opening(q, structure=se)
        if not o.any():
            continue
        la, k = nd.label(o, structure=np.ones((3, 3)))
        a = np.deg2rad(ang)
        for i, s in enumerate(nd.find_objects(la)):
            m = la[s] == i + 1
            ys, xs = np.nonzero(m)
            proj = xs * np.cos(a) + ys * np.sin(a)
            length = proj.max() - proj.min() + 1
            if length >= 25 and len(ys) <= 3.5 * length:
                acc[s] |= m
    m = np.repeat(np.repeat(acc, 2, 0), 2, 1)
    keep = np.zeros_like(t)
    keep[:m.shape[0], :m.shape[1]] = m
    return keep & nd.binary_dilation(lum - nd.grey_opening(lum, size=(5, 5)) > 0.04, iterations=1)


# the "Magnet Cold Bore" label's leader line over the pipe (source ~49-55 s, V 7.4-12.2 s): long, straight, turning from
# a slope of -0.27 to -0.15 as the camera moves; lines() missed it on many frames (its angle falls between two of
# ANGLES' and the pooled copy thins it), so on 7 Dec it showed as a sharp white line at x 1110-1360, y 535-600. It is
# looked for on its own: in this window, the straight line (slopes -0.40 to -0.08) with the most columns of x
# 1120-1350 whose top-hat on it is above 0.12; where that is at least 60 % of them (the line is on V 7.4-13.5 s, faint
# at its ends), its run of such columns along that line (gaps up to 8 px), 3 px either side, joins the lines' mask
LEADER = (1040, 1420, 430, 790)      # x0 x1 y0 y1
LEADER_CORE = (1120, 1350)
LEADER_SLOPES = np.arange(-0.40, -0.079, 0.004)


def leader(lum):
    lx0, lx1, ly0, ly1 = LEADER
    sub = lum[ly0:ly1, lx0:lx1]
    th = sub - nd.grey_opening(sub, size=(5, 5))
    h = ly1 - ly0
    ca, cb = LEADER_CORE
    xs = np.arange(ca, cb + 1)
    best = (0.0, 0.0, 0)
    rows = np.arange(h)
    for s in LEADER_SLOPES:
        sh = np.round(s * (xs - ca)).astype(int)                 # the line through (ca, ly0 + r) at slope s
        yy = rows[:, None] + sh[None, :]
        ok = ((yy >= 0) & (yy < h)).all(1)
        v = th[np.clip(yy, 0, h - 1), (xs - lx0)[None, :]]
        med = np.where(ok, (v > 0.12).mean(1), 0)
        r = int(med.argmax())
        if med[r] > best[0]:
            best = (float(med[r]), float(s), r)
    m = np.zeros(lum.shape, bool)
    if best[0] < 0.6:
        return m
    _, s, r = best
    xa = np.arange(lx0, lx1)
    ya = r + s * (xa - ca)                                       # in the window's rows
    yi = np.round(ya).astype(int)
    ok = (yi >= 1) & (yi < h - 1)
    on = np.zeros(xa.size, bool)
    on[ok] = np.maximum.reduce([th[yi[ok] + d, xa[ok] - lx0] for d in (-1, 0, 1)]) > 0.12
    core = (xa >= ca) & (xa <= cb)
    # the run that holds the core, gaps up to 8 px
    lab, _ = nd.label(nd.binary_closing(on, structure=np.ones(9)) | core)
    run = np.isin(lab, np.unique(lab[core]))
    yy, xx = np.mgrid[ly0:ly1, lx0:lx1]
    dist = np.abs(yy - (ly0 + r + s * (xx - ca))) / np.hypot(1, s)
    m[ly0:ly1, lx0:lx1] = (dist <= 3) & run[None, :]
    return m


def clean(W, H, plate):
    W, H = int(W), int(H)
    p = np.asarray(Image.open(plate).convert('RGB')).astype(np.float32) / 255
    x0, x1, y0, y1 = PANEL
    pb = np.zeros((H, W), np.float32); pb[y0 + 6:y1 - 6, x0 + 6:x1 - 6] = 1
    pb = nd.gaussian_filter(pb, 4)[..., None]
    inv = 1 / np.maximum(1 - p, 0.05)
    zones = np.zeros((H, W), bool)
    for zx0, zx1, zy0, zy1 in ZONES:
        zones[zy0:zy1, zx0:zx1] = True
    out = sys.stdout.buffer
    K = 5
    buf = []                                                    # (frame, solid, words mask, lines mask)

    def emit(t):
        f, solid = buf[t][0], buf[t][1]
        lo, hi = max(0, t - K), min(len(buf), t + K + 1)
        mw = np.logical_or.reduce([b[2] for b in buf[lo:hi]])
        ml = np.logical_or.reduce([b[3] for b in buf[lo:hi]])
        # the words and lines off the pipe: the plate
        a = nd.binary_dilation((mw | ml) & ~solid, iterations=2).astype(np.float32)
        a = np.clip(nd.gaussian_filter(a, 1.2) * 1.6, 0, 1)[..., None]
        a = np.maximum(a, pb)
        res = f * (1 - a) + p * a
        # the lines over the pipe: filled from the pixels round them
        li = nd.binary_dilation(ml & solid, iterations=2)
        if li.any():
            keep = (~li).astype(np.float32)
            ws = nd.gaussian_filter(keep, 3)
            fill = np.stack([nd.gaussian_filter(res[..., c] * keep, 3) for c in range(3)], -1) / np.maximum(ws, 1e-4)[..., None]
            al = np.clip(nd.gaussian_filter(li.astype(np.float32), 1.0) * 1.6, 0, 1)[..., None]
            res = res * (1 - al) + fill * al
        out.write((np.clip(res, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())

    n = done = nlead = 0
    for fr in frames(W, H):
        f = fr.astype(np.float32) / 255
        d = f - p
        dm = np.abs(d).max(2) > 0.05
        dm[y0:y1, x0:x1] = False
        # the pipe's silhouette, at half size
        h = dm[::2, ::2]
        h = nd.binary_opening(h, iterations=2)
        h = nd.binary_closing(h, iterations=6)
        h = nd.binary_fill_holes(h)
        lab, k = nd.label(h)
        if k:
            sizes = nd.sum(h, lab, range(1, k + 1))
            h = np.isin(lab, 1 + np.nonzero(sizes > 5000)[0])
        h = nd.binary_dilation(h, iterations=6)
        solid = np.repeat(np.repeat(h, 2, 0), 2, 1)[:H, :W]
        a = d * inv
        amin, amax = a.min(2), a.max(2)
        white = (amin > 0.03) & (amax - amin < 0.25)
        mw = dm & white & ~solid & zones
        # words come in lines of letters; a whitish molecule floats alone: groups (pieces within 14 px, so a short word
        # or a label's dash joins its line) under 200 px go
        g, k = nd.label(nd.binary_dilation(mw, iterations=14))
        if k:
            sizes = nd.sum(mw, g, range(1, k + 1))
            mw &= np.isin(g, 1 + np.nonzero(sizes >= 200)[0])
        lum = f @ np.array([0.2126, 0.7152, 0.0722], np.float32)
        ml = lines(f, lum)
        lm = leader(lum)
        if lm.any():
            nlead += 1
        ml |= lm
        ml[y0:y1, x0:x1] = False
        buf.append((f, solid, mw, ml))
        n += 1
        t = n - 1 - K                                           # emit once K later frames are in
        if t >= 0:
            emit(t - done)
            if len(buf) > 2 * K + 1:
                buf.pop(0); done += 1
    for t in range(max(0, n - K), n):
        emit(t - done)
    print(f'clean: {n} frames, the leader line on {nlead}', file=sys.stderr)


def grade(W, H, fps, plate, ramp, gain=0.27, lo=0.04, hi=0.22):
    """the ground down: CERN's ground is a flat teal at luma 49-94 (mean 70) with no blacks, so the dipole's black bore
    opened onto a lit space. A curve on all pixels cannot lower it alone: the molecules' dots have the ground's
    brightness (V median 110-140, against the ground's 115) and differ from it in hue, so they would go dark with it.
    The ground is the plate, still on the screen, so it is keyed: each pixel's share of ground is 1 - smoothstep(lo, hi,
    its largest channel difference from the plate), and that share of the plate is scaled by GAIN (0.27: the ground to
    luma 13-25, mean 19). Molecules, the pipe's rings and glass and the red beam differ from the plate and keep their
    values, so they stand out more; a molecule's soft edge goes partly. Eased in over RAMP seconds (smoothstep: the
    dissolve from the dipole's bore)."""
    W, H, fps, ramp, gain = int(W), int(H), float(fps), float(ramp), float(gain)
    p = np.asarray(Image.open(plate).convert('RGB')).astype(np.float32) / 255
    out = sys.stdout.buffer
    n = 0
    for fr in frames(W, H):
        f = fr.astype(np.float32) / 255
        k = 1.0 if ramp <= 0 else float(np.clip(n / fps / ramp, 0, 1))
        k = k * k * (3 - 2 * k)
        d = np.abs(f - p).max(2)
        t = np.clip((d - lo) / (hi - lo), 0, 1)
        share = 1 - t * t * (3 - 2 * t)
        res = f - (k * (1 - gain)) * p * share[..., None]
        out.write((np.clip(res, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
        n += 1
    print(f'grade: {n} frames', file=sys.stderr)


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'plate':
        make_plate(*sys.argv[2:])
    elif mode == 'remap':
        remap(*sys.argv[2:])
    elif mode == 'grade':
        grade(*sys.argv[2:])
    else:
        clean(*sys.argv[2:])
