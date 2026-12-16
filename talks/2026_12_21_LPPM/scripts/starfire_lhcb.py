"""Slide 14's music: Starfire's own crescendo, the collision's boom on the bunch crossing, and its 1:37.38 arrival as the
debris reaches the detector, in the outlook clip (the owner, 16 Dec 2026: "time the LHCb detector slide with a culmination in the audio (something
like uzsikrauk karjerai)"; then "for audio has to be slide 14, boom is too short and not substantial, no
suspence": slide 14 of the deck as it was, 15 with the Veritasium slide).

Scott Buckley, "Starfire" (CC BY 4.0), the same track as the bed. The bed (starfire_bed.m4a,
Karjera's: scripts/starfire_bed.py there) leaves out the crescendo, the arrival and the first
climax (track 1:21.8-2:27.8), so they are heard only here.

public/audio/starfire_lhcb.m4a:
  - from HIT s before the arrival to the bar line at 2:36.84, Karjera's starfire_finale.m4a (the
    master from 1:21.38 at -0.5 dB; the arrival measured 16.00 s into it, the full orchestra's
    chord change with its low hit): the crescendo kept as the track has it (about +8.6 dB) with a
    slow +0.7 dB more, so it starts BUILD_DB under the bed's median loudness (after the drop's
    `quiet`) and lands ARRIVAL_DB over it. HOLD s at that level, then over RELEASE s a slow gain
    takes the climax down to the bed's own loudness (the bed's ride: 70 % of the way to one level),
    so the speaker can talk over the rest of the slide;
  - from that bar line on, the bed itself, sample for sample (bed position = track - 66.011 s,
    measured by cross-correlation: r = 0.997), joined by a one-bar linear cross-fade (the same
    material on both sides, so no comb, no bump), to LENGTH s, with the bed's 6 s fade at the end;
  - the suspense (the owner on 9e081e1, via Home, 16 Dec: "Boom is nice but it was not on bunch crossing but on first
    interaction with detector. I want slowmo effect and the sound on bunch crossing"): over the RISE s before the
    crossing the music pulls back to DIP_DB while the riser (audio/lhcb_riser.wav, scripts/lhcb_boom.py) swells, then
    a breath of GAP s (the music at GAP_DB), and the boom on the crossing (CROSS, DEBRIS s before the arrival: the slow
    motion's crossing to the debris' bloom on the detector, measured in the clip); the music then rises from BACK_DB
    through the slowed debris (a raised cosine over DEBRIS s) into the arrival's chord (HIT), as the debris reaches the
    detector (17 Dec, the owner: "don't quiet the soundtrack that much, it's a bit of a junp": the dips were -10 dB,
    silence and from silence);
  - the boom (audio/lhcb_boom.wav, scripts/lhcb_boom.py) mixed in at CROSS s, BOOM_DB under its own level: in the file, so it lands on the music to the sample
    on any machine (played as a separate Web Audio voice it came 33-39 ms before the music's arrival in a
    headless walk: the music's clock and its element's sound are not the same on every machine);
  - all of the music K_DB under the bed's level, so the deck plays the file at LEVEL, where its bed part
    sounds exactly as the bed at 0.15, and the boom has the room it needs under full scale.

python3 -I scripts/starfire_lhcb.py <Karjera's starfire_finale.m4a> public/audio/starfire_bed.m4a audio public/audio
(in pnpm talk render; ffmpeg on PATH)
"""
import subprocess, sys, numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.signal import lfilter

SR = 48000
FIN_T0 = 81.38            # starfire_finale.m4a starts at the track's 1:21.38
ARRIVAL = 16.00           # s into the finale file: the track's 1:37.38
HIT = 16.0                # s of crescendo before the arrival (the chord change at finale 16.00): the whole of it, from the
                          # finale's top (the track's 1:21.38, where the bed's first part ends): the clip's 19 s before LHCb's collision hold it
DEBRIS = 4.14             # s from the crossing to the debris' first bloom on the detector, in the clip (lhcb_to_fcc6: 18.08 -> 22.22)
CROSS = HIT - DEBRIS      # s into the file: the boom's onset, on the bunch crossing (the drop's `hit`)
BOOM_DB = -1.0            # the boom's gain in the file (its own true peak is -1 dBFS)
RISE = 3.2                # s of riser before the silence (lhcb_riser.wav's length)
GAP = 0.14                # s of silence before the hit
DIP_DB = -4.0             # the music at the end of its pull-back under the riser (-10 until 17 Dec: the owner, "don't quiet the soundtrack that much, it's a bit of a junp")
GAP_DB = -9.0             # the music in the breath before the hit (silence until 17 Dec)
BACK_DB = -6.0            # the music just after the hit, rising from there to full at the arrival (from silence until 17 Dec)
RISER_DB = -13.0          # the riser's gain in the file (its own true peak is -3 dBFS)
BED_OFF = 66.011          # bed position = track - BED_OFF (the bed's second part, 2:27.84-5:00.87)
JOIN = 156.84             # track s: a bar line (2:54.85 - 6 bars of 3.0005 s), after the climax
BAR = 3.0005
QUIET = 1.0               # the drop's `quiet`: the rise is in the file, so the level does not step on the peak
BUILD_DB = -2.0           # the build's first seconds against the bed's median loudness (as heard)
ARRIVAL_DB = 9.0          # the arrival's short-term loudness over the bed's median (as heard)
HOLD = 2.5                # s at the arrival's level
RELEASE = 8.5             # s down to the bed's loudness
LEVEL = 0.85              # the deck's level for this file (slides 15-16)
K_DB = 20 * np.log10(0.15 / LEVEL)   # the music under the bed's level: at LEVEL it sounds as the bed at 0.15
LENGTH = 12.5 * 60        # s


def decode(path, ac=2):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', str(ac), '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ac).astype(np.float64)


def encode(x, out, kbps=160):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-',
                          '-c:a', 'aac', '-b:a', f'{kbps}k', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    p.communicate(np.ascontiguousarray(x, np.float32).tobytes())
    if p.returncode:
        sys.exit(f'ffmpeg failed on {out}')


def kweight(x):
    """BS.1770 K-weighting at 48 kHz."""
    x = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585], x, axis=0)
    return lfilter([1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621], x, axis=0)


def short_term(x, hop=0.1, win=3.0):
    """BS.1770 short-term loudness (3 s), every hop s, at each window's centre → (t, LUFS)."""
    e = np.sum(kweight(x) ** 2, axis=1)
    c = np.concatenate([[0.0], np.cumsum(e)])
    w, h = int(win * SR), int(hop * SR)
    starts = np.arange(0, len(e) - w, h)
    L = -0.691 + 10 * np.log10((c[starts + w] - c[starts]) / w + 1e-12)
    return (starts + w / 2) / SR, L


def main(finale, bed_path, sfx, outdir):
    fin, bed = decode(finale), decode(bed_path)
    boom = decode(f'{sfx}/lhcb_boom.wav', 1)   # mono, into both channels at unity (ffmpeg's upmix would set it 3 dB down)
    riser = decode(f'{sfx}/lhcb_riser.wav', 1)
    _, Lb = short_term(bed)
    bmed = float(np.median(Lb[Lb > Lb.max() - 30]))                   # the bed's median short-term loudness

    # the finale from HIT before the arrival to the join (+ a bar for the cross-fade)
    f0, fj = ARRIVAL - HIT, JOIN - FIN_T0
    a = fin[int(round(f0 * SR)):int(round((fj + BAR) * SR))]
    t = f0 + np.arange(len(a)) / SR                                     # finale-file seconds
    tS, S = short_term(fin)
    Ss = gaussian_filter1d(S, 20)                                       # sigma 2 s, as the bed's ride
    at = lambda tt: float(np.interp(tt, tS, Ss))
    # as heard: the build at QUIET of the level, the arrival at the full level
    g0 = (bmed + BUILD_DB - 20 * np.log10(QUIET)) - at(f0 + 1.5)
    g1 = (bmed + ARRIVAL_DB) - at(ARRIVAL + 1.5)
    build = g0 + (g1 - g0) * np.clip((t - f0) / HIT, 0, 1)
    # the ride after the climax, ending on the bed's own gain at the join (measured: bed/finale there)
    j = int(round((fj - f0) * SR)); m = int(2 * SR)
    gj = 20 * np.log10(np.dot(a[j:j + m].ravel(), bed[int(round((JOIN - BED_OFF) * SR)):][:m].ravel()) / np.dot(a[j:j + m].ravel(), a[j:j + m].ravel()))
    T = at(fj) + gj / 0.7
    ride = np.clip(0.7 * (T - np.interp(t, tS, Ss)), -12, 6)
    u = np.clip((t - (ARRIVAL + HOLD)) / RELEASE, 0, 1)
    w = np.cos(u * np.pi / 2) ** 2                                      # 1 through the hold, then down to 0
    gain = np.where(t <= ARRIVAL, build, w * g1 + (1 - w) * ride)
    a = a * (10 ** (gain / 20))[:, None]
    fi = int(0.1 * SR); a[:fi] *= np.linspace(0, 1, fi)[:, None]       # no click at its top, whatever the drop's xfade

    # the join: one bar, linear (the same samples on both sides)
    xf = int(round(BAR * SR))
    b0 = int(round((JOIN - BED_OFF) * SR))
    need = int(LENGTH * SR) - j
    b = bed[b0:b0 + need]
    if len(b) < need:
        sys.exit('the bed is shorter than LENGTH asks')
    lin = np.linspace(0, 1, xf)[:, None]
    out = np.concatenate([a[:j], a[j:j + xf] * (1 - lin) + b[:xf] * lin, b[xf:]])
    fade = int(6 * SR)
    out[-fade:] *= np.cos(np.linspace(0, np.pi / 2, fade))[:, None]
    out *= 10 ** (K_DB / 20)
    music = out.copy()
    # the suspense: the music pulls back under the riser, a breath of silence, the boom on the crossing; then the music
    # rises from silence through the slowed debris into the arrival (HIT)
    tt = np.arange(len(out)) / SR
    g0s, gs = CROSS - GAP - RISE, CROSS - GAP
    pull = np.clip((tt - g0s) / RISE, 0, 1)
    amp = 10 ** (DIP_DB * (0.5 - 0.5 * np.cos(np.pi * pull)) / 20)
    amp = np.where((tt >= gs) & (tt < CROSS), 10 ** (GAP_DB / 20), amp)
    u = np.clip((tt - CROSS) / DEBRIS, 0, 1)
    a0 = 10 ** (BACK_DB / 20)
    amp = np.where(tt >= CROSS, a0 + (1 - a0) * np.sin(np.pi / 2 * u) ** 2, amp)
    out *= amp[:, None]
    r0 = int(round(gs * SR)) - len(riser)
    out[r0:r0 + len(riser)] += riser * 10 ** (RISER_DB / 20)
    b0 = int(round(CROSS * SR))
    out[b0:b0 + len(boom)] += boom * 10 ** (BOOM_DB / 20)
    from scipy.signal import resample_poly
    w0, w1 = r0, b0 + len(boom)
    tp = 20 * np.log10(max(np.abs(resample_poly(out[w0:w1, c], 4, 1)).max() for c in (0, 1)))
    if tp > -1.0:
        sys.exit(f'true peak at the boom {tp:.2f} dBFS: over -1 dBFS')
    if np.abs(out).max() > 0.89:
        sys.exit(f'peak {20 * np.log10(np.abs(out).max()):.2f} dBFS: over -1 dBFS')
    encode(out, f'{outdir}/starfire_lhcb.m4a')

    # report, as heard (the build at QUIET x 0.30, the rest at 0.30; the bed at 0.15)
    tO, LO = short_term(music)
    heard = LO - K_DB + np.where(tO < HIT, 20 * np.log10(QUIET), 0) - bmed   # the music against the bed, both at their levels
    print(f'starfire_lhcb.m4a {len(out) / SR / 60:.2f} min, from finale {f0:.2f} s (track {FIN_T0 + f0:.2f}), '
          f'the arrival {HIT:.3f} s in; gain {g0:+.2f} -> {g1:+.2f} dB, join gain {gj:+.2f} dB; '
          f'peak {20 * np.log10(np.abs(out).max()):.2f} dBFS, true peak at the boom {tp:.2f} dBFS; bed median {bmed:.1f} LUFS '
          f'(short-term); the boom on the crossing at {CROSS:.3f} s, the arrival at {HIT:.3f} s; play at {LEVEL}')
    for s in (1.5, 4, 8, HIT - 0.5, HIT + 1.5, HIT + 4, HIT + 8, HIT + 12, HIT + 16, HIT + 25, HIT + 40, HIT + 60, HIT + 66, HIT + 72, HIT + 90):
        print(f'  {s:6.1f} s: {float(np.interp(s, tO, heard)):+5.1f} dB against the bed, as heard')


if __name__ == '__main__':
    main(*sys.argv[1:5])  # finale, bed, the folder with lhcb_boom.wav and lhcb_riser.wav, out
