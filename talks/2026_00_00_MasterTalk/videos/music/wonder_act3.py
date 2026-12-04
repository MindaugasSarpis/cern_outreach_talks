"""Scott Buckley's „Age of Wonder“ (CC BY 4.0) as Act 3's bed: public/audio/wonder_act3.m4a, the piece's middle walked
forward for the act's ≈20 min, and public/audio/wonder_act3.bars.json, its downbeats for `music.accent` (the crossing,
deck slide 13, lands on one).

Provenance: adapted 4 Dec 2026 from talks/2026_11_18_Tokyo/videos/music/wonder_bed.py (c7b2056, 13 Nov 2026), unchanged
in its decode, its bar grid (82 bpm, an eighth 0.36562 s, a bar 2.925 s, a four-bar phrase U 11.700 s, measured there),
its joins (a one-bar equal-power cross-fade, the bar before the new section's start over the old one's last bar), its
ride (70 % toward the median loudness over 12 s, at most ±8 dB) and its loudness step (-16 LUFS, a true peak under
-1.5 dBFS). Changed: the walk starts in the middle, not at the piece's opening (Act 1 plays the whole piece from 3.0 s):
  52.8 -> 163.8 s   the opening's second half, on into the first swell (Tokyo's second section)
  105.3 -> 210.6 s  back 5 U: the swell again, the fall and the rise after it
  105.3 -> 210.6 s  back 9 U, as often as MIN_S asks (the fuller middle)
Each join steps back a whole number of bars (163.8 - 105.3 = 20 bars, 210.6 - 105.3 = 36 bars), so the meter runs
through. A 2 s fade-in and a 6 s fade-out, as Tokyo's.

The downbeats: the piece's bar phase PHI is read from the master (positive spectral flux in 10 ms hops, folded at the
beat, BAR/4, for the beat's phase, then the strongest of the four beats folded at the bar), then carried through the
walk: a file second t is piece second p(t), a downbeat where (p - PHI) is a whole number of bars. `heard` is the file
after its first 8 s (the bed is ridden to one loudness; its downbeats are the music's own all through).

The master: https://www.scottbuckley.com.au/library/wp-content/uploads/2022/03/AgeOfWonder.mp3 (sha256 fc22227a...),
in the raw bank as videos/raw/music/AgeOfWonder.mp3.

python3 -I videos/music/wonder_act3.py AgeOfWonder.mp3 public/audio/wonder_act3.m4a public/audio/wonder_act3.bars.json
(from talks/2026_00_00_MasterTalk, in `pnpm talk render`; ffmpeg on PATH)
"""
import json, re, subprocess, sys
import numpy as np

SR = 48000
BAR = 8 * 0.36562
U = 4 * BAR
MIN_S = 21.5 * 60
WALK = [(8 * U + 6.0 - 4 * U, 14 * U), (14 * U - 5 * U, 18 * U)]
LOOP = (18 * U - 9 * U, 18 * U)


def decode(path, sr=SR, ch=2):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', str(ch), '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).astype(np.float64)


def phase(x):
    """The piece's bar phase (seconds of the first downbeat), from the master's onsets."""
    sr, hop, nfft = 22050, 220, 2048
    m = x.mean(1)
    m = np.interp(np.arange(0, len(m), SR / sr), np.arange(len(m)), m)
    w = np.hanning(nfft)
    frames = np.lib.stride_tricks.sliding_window_view(m, nfft)[::hop] * w
    S = np.abs(np.fft.rfft(frames, axis=1))
    f = np.fft.rfftfreq(nfft, 1 / sr)
    S = np.log1p(S[:, (f > 30) & (f < 8000)])
    flux = np.maximum(0, np.diff(S, axis=0)).sum(1)
    t = (np.arange(len(flux)) + 1) * hop / sr + nfft / 2 / sr
    def fold(period, n=200):
        ph = np.linspace(0, period, n, endpoint=False)
        score = [flux[np.abs(((t - p + period / 2) % period) - period / 2) < 0.02].mean() for p in ph]
        return ph, np.array(score)
    ph, sc = fold(BAR / 4)
    beat = ph[sc.argmax()]
    cand = [beat + k * BAR / 4 for k in range(4)]
    near = lambda p: flux[np.abs(((t - p + BAR / 2) % BAR) - BAR / 2) < 0.02].mean()
    strengths = [near(p) for p in cand]
    return cand[int(np.argmax(strengths))] % BAR, strengths


def main():
    src, out, bars = sys.argv[1:4]
    x = decode(src)
    phi, strengths = phase(x)
    n1 = int(BAR * SR)
    k = np.linspace(0, np.pi / 2, n1)[:, None]
    fin, fout = np.sin(k), np.cos(k)
    segs = list(WALK)
    while sum(b - a for a, b in segs) - BAR * (len(segs) - 1) < MIN_S:
        segs.append(LOOP)
    bed, starts = None, []   # starts: (file s, piece s) where each section begins
    for a, b in segs:
        s = x[int(a * SR):int(b * SR)].copy()
        if bed is None:
            bed = s; starts.append((0.0, a))
        else:
            pre = x[int(a * SR) - n1:int(a * SR)]
            bed[-n1:] = bed[-n1:] * fout + pre * fin
            starts.append((len(bed) / SR, a))
            bed = np.concatenate([bed, s])
    win = int(12 * SR)
    c = np.concatenate([[0.0], np.cumsum((bed ** 2).mean(1))])   # a running mean (np.convolve's 'same' is O(N·win) here)
    i0 = np.clip(np.arange(len(bed)) - win // 2, 0, len(bed)); i1 = np.clip(np.arange(len(bed)) + win - win // 2, 0, len(bed))
    p = (c[i1] - c[i0]) / win
    db = 10 * np.log10(np.maximum(p, 1e-9))
    g = np.clip(0.7 * (np.median(db) - db), -8, 8)
    bed *= (10 ** (g / 20))[:, None]
    bed[:int(2 * SR)] *= np.linspace(0, 1, int(2 * SR))[:, None]
    bed[-int(6 * SR):] *= np.linspace(1, 0, int(6 * SR))[:, None]
    tmp = out + '.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', tmp], input=np.ascontiguousarray(bed, np.float32).tobytes(), check=True)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', tmp, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=20:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    i = float(re.search(r'"input_i" *: *"([-\d.]+)', r)[1]); tp = float(re.search(r'"input_tp" *: *"([-\d.]+)', r)[1])
    gain = min(-16 - i, -1.5 - tp)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', f'volume={gain:.2f}dB', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)
    subprocess.run(['rm', '-f', tmp])
    dur = len(bed) / SR
    # downbeats: within each section, the piece's grid carried to file seconds
    db_ = []
    for j, (f0, a) in enumerate(starts):
        f1 = starts[j + 1][0] if j + 1 < len(starts) else dur
        kk = np.ceil((a - phi) / BAR)
        while True:
            pt = phi + kk * BAR
            ft = f0 + (pt - a)
            if ft >= f1 - 1e-6: break
            if ft >= 0 and (not db_ or ft - db_[-1] > BAR / 2): db_.append(round(ft, 3))
            kk += 1
    json.dump({'src': 'audio/' + out.split('/')[-1], 'piece': 'Scott Buckley, Age of Wonder (CC BY 4.0)', 'bpm': 82,
               'bar': round(BAR, 5), 'phi_piece_s': round(phi, 3), 'beat_strengths': [round(s, 3) for s in strengths],
               'sections': [[round(f, 3), round(a, 3)] for f, a in starts], 'duration': round(dur, 3),
               'downbeats': db_, 'heard': [[8.0, round(dur - 6, 3)]],
               'reading': 'file s = section start + (piece s - section piece start); downbeats where (piece s - phi) is a whole number of bars'},
              open(bars, 'w'), indent=None)
    print(f'{out}: {dur:.1f} s, {len(segs)} sections, {i:.1f} LUFS before, {gain:+.2f} dB; phi {phi:.3f} s, beats {np.round(strengths, 3)}; {len(db_)} downbeats')


main()
