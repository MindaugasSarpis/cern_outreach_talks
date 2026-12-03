#!/usr/bin/env python3
"""Slide 2's zoom out, from Vilnius Lyceum to the cosmic web (the owner, 1 Dec 2026: "this is for licejus zoomout -
can you replace the nftmc one with this? and make like a full length version? With these warp effects, they look really
cool. Match the soundtrack"; "can also improve on uzsikrauk karjerai one").

Two sources:
  LIC  the owner's Google Earth flight out from the Lyceum (Zoomout_Licejus.mp4, 30 s, 1080p60): the building, the
       city, the region, a high view of Lithuania's land.
  VZ   Užsikrauk karjerai's vilnius_zoom.mp4 (49 s, 1080p50, the raw in videos/raw): from 10.2 s its Google Earth
       climb over the land into the clouds, the Earth from space, the galaxy (its warp past the stars) and the web.

The Lyceum flight is retimed on one smooth ramp, its speed rising linearly from V0 to about 1.56x so its 30 s take
JOIN s; each output frame blends the two source frames round its time (no steps in speed, as the first cut of
1 Dec had). From WARP_IN s a warp builds (Užsikrauk karjerai's warp_fx: a zoom blur, a bulge, dark edges), peaks on
the join, where the flight dissolves (XF s) into VZ's climb at 11.0 s, and lets go by WARP_OUT.

Timed to „Age of Wonder“ (the bed starts with the clip, its phrases 5.85 s, two bars at 82 bpm): the join on the
phrase turn at 24.9 s, where the piece settles; VZ's warp through the galaxy (its 22-27 s) on the swell at 36-41 s;
the web arriving (VZ 35.5 s) at about 49.4 s, on the next accent; held to the end (62.9 s).

  python videos/clips/licejus_zoom.py ../../videos/raw/licejus/zoomout_licejus_src.mp4 ../../videos/raw/vilnius_zoom.mp4 OUT.mp4
(OpenCV and numpy; ffmpeg for decoding and the x264 encode, crf 18, at most 8 Mbit/s, no audio.)
"""
import subprocess, sys
import numpy as np
import cv2

W, H, FPS = 1920, 1080, 50
LIC_FPS, LIC_LEN = 60, 30.0
JOIN, XF = 24.9, 0.8                 # the join (output s) and the dissolve before it
VZ_AT = 11.0                         # VZ's second that lands on the join
VZ_END = 49.0                       # VZ's last frame: the next slide (web_grains.mp4) starts on this very picture
WARP_IN, WARP_OUT = 22.6, 26.2       # the warp builds from here, peaks on the join, gone by here (20.5-27 at 0.75 smeared 4 s)
WARP_PEAK = 0.4
V0 = 0.85                            # the speed on the building
B = 2 * (LIC_LEN - V0 * JOIN) / JOIN ** 2   # its linear rise: covers the 30 s in JOIN s
WARP_BLUR, WARP_BULGE, WARP_VIGNETTE = 0.32, 0.22, 0.7   # Užsikrauk karjerai's, at full warp
# the pull-out to the web, slow (the owner, 1 Dec: "panning out to cosmic web should be slow and dramatic"): from VZ's
# SLOW_FROM s (the galaxy whole) its speed eases down to SLOW over SLOW_EASE output seconds and stays there to the end,
# so the galaxy shrinks away and the web opens at about half speed, frames blended; the web's arrival (VZ 35.5 s) lands
# on the music's phrase at about 54.2 s
SLOW_FROM, SLOW, SLOW_EASE = 31.0, 0.42, 2.0   # 0.42: the web lands at 54.2 s


def vz_times():
    """VZ's second for each output frame from the dissolve's start to VZ's end."""
    out, v, t = [], VZ_AT - XF, JOIN - XF
    slow_t = None
    while v < VZ_END:
        out.append(v)
        if v >= SLOW_FROM and slow_t is None:
            slow_t = t
        if slow_t is None:
            sp = 1.0
        else:
            u = min((t - slow_t) / SLOW_EASE, 1.0)
            sp = 1.0 + (SLOW - 1.0) * u * u * (3 - 2 * u)
        v += sp / FPS
        t += 1 / FPS
    return out


def src_time(t):
    return min(V0 * t + B * t * t / 2, LIC_LEN - 1 / LIC_FPS)


def warp_w(t):
    if t <= WARP_IN or t >= WARP_OUT:
        return 0.0
    u = (t - WARP_IN) / (JOIN - WARP_IN) if t <= JOIN else (WARP_OUT - t) / (WARP_OUT - JOIN)
    u = min(max(u, 0.0), 1.0)
    return WARP_PEAK * u * u * (3 - 2 * u)


_RN = None


def warp_fx(img, w):
    """Užsikrauk karjerai's scripts/remap_zoom.py warp_fx: a zoom blur, a bulge, dark edges (img float32)."""
    global _RN
    if w < 0.02:
        return img
    c = np.array([W / 2, H / 2], np.float32)
    if _RN is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dx, dy = xx - c[0], yy - c[1]
        _RN = (dx, dy, (dx * dx + dy * dy) / float(c[0] ** 2 + c[1] ** 2), np.minimum((dx / c[0]) ** 2 + (dy / c[1]) ** 2, 1))
    dx, dy, rn2, rn2e = _RN
    span = WARP_BLUR * w
    n = max(8, int(64 * span))
    acc = np.zeros_like(img)
    for q in range(n):
        sc = 1 + span * q / (n - 1)
        M = np.float32([[sc, 0, c[0] * (1 - sc)], [0, sc, c[1] * (1 - sc)]])
        acc += cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    img = acc / n
    f = 1 + WARP_BULGE * w * (rn2 - 1)
    img = cv2.remap(img, c[0] + dx * f, c[1] + dy * f, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    vig = np.clip(1 - WARP_VIGNETTE * w * rn2e ** 1.5, 0, 1).astype(np.float32)[..., None]
    return img * vig


def reader(path, ss=0.0, fps=None):
    vf = ['-vf', f'fps={fps}'] if fps else []
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', path, *vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         stdout=subprocess.PIPE, bufsize=W * H * 3 * 4)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            return
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)


def main(lic, vz, out):
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                            '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-maxrate', '8M', '-bufsize', '8M',
                            '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    lr = reader(lic)
    buf = {}                           # source frame index -> frame, kept as the ramp walks forward
    nxt = 0

    def lic_frame(k):
        nonlocal nxt
        while nxt <= k:
            try:
                buf[nxt] = next(lr)
            except StopIteration:            # the take ends a frame or two short of 30 s: hold its last
                buf[nxt] = buf[nxt - 1]
            nxt += 1
        for j in [j for j in buf if j < k - 1]:
            del buf[j]
        return buf[k]

    vz_start = VZ_AT - XF                     # VZ from here, under the dissolve
    vr = reader(vz, ss=vz_start, fps=FPS)
    vbuf, vnxt = {}, 0

    def vz_frame(k):
        nonlocal vnxt
        while vnxt <= k:
            try:
                vbuf[vnxt] = next(vr)
            except StopIteration:
                vbuf[vnxt] = vbuf[vnxt - 1]
            vnxt += 1
        for j in [j for j in vbuf if j < k - 1]:
            del vbuf[j]
        return vbuf[k]

    vt = vz_times()
    i0 = int(round((JOIN - XF) * FPS))
    n_out = i0 + len(vt)
    print(f'{n_out / FPS:.1f} s in all; the web (VZ 35.5 s) at {(i0 + next(j for j, v in enumerate(vt) if v >= 35.5)) / FPS:.1f} s', file=sys.stderr)
    for i in range(n_out):
        t = i / FPS
        frame = None
        if t < JOIN:
            s = src_time(t) * LIC_FPS
            k = int(s); a = s - k
            f0 = lic_frame(k).astype(np.float32)
            f1 = lic_frame(min(k + 1, int(LIC_LEN * LIC_FPS) - 1)).astype(np.float32)
            frame = f0 * (1 - a) + f1 * a
        if t >= JOIN - XF:
            q = (vt[i - i0] - vz_start) * FPS
            k = int(q); a = q - k
            v = vz_frame(k).astype(np.float32) * (1 - a) + vz_frame(k + 1).astype(np.float32) * a
            if frame is None:
                frame = v
            else:
                u = (t - (JOIN - XF)) / XF
                u = u * u * (3 - 2 * u)
                frame = frame * (1 - u) + v * u
        frame = warp_fx(frame, warp_w(t))
        enc.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
        if i % 250 == 0:
            print(f'{t:5.1f} s', file=sys.stderr, flush=True)
    enc.stdin.close()
    enc.wait()


if __name__ == '__main__':
    main(*sys.argv[1:4])
