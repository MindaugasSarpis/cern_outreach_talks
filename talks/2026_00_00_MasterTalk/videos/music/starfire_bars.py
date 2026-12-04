"""The downbeats of public/audio/starfire_bed.m4a (Scott Buckley's „Starfire“, CC BY 4.0, Karjera's walk, byte for
byte the file of talks/2026_10_26_UzsikraukKarjerai), as public/audio/starfire_bed.bars.json, for Act 2's accents
(the morph's start and settle, the proton's chord: `music.accent` on a downbeat).

Provenance: adapted 4 Dec 2026 from the anchor in talks/2026_10_26_UzsikraukKarjerai/scripts/starfire_bed.py
(a12ccba, 24 Oct 2026): 80 bpm, a bar BAR = 3.0005 s, anchored on the master's 2:54.85 downbeat (DOWNBEAT,
measured for Innoday's close). That script builds the bed from whole bars of the master, each join placed so the
next part's in point lands where the last part's out point was (both on the grid, a bar of equal-power overlap),
and its first part starts at the master's 0, so the bed's downbeats are the master's grid carried on:
DOWNBEAT + k·BAR (mod the bed's length), i.e. 174.85 − 58·BAR = 0.821 s + k·BAR. Nothing here changes the audio.

Validation, against the file itself: an onset-strength curve (positive spectral flux, 10 ms hops, 30–8000 Hz), and
for each window of 16 bars the phase of the eighth grid (BAR/8, searched over ±180 ms) and of the beat grid (BAR/4,
over ±360 ms) that collects the most onset strength, in 5 ms steps; the grid holds where that phase sits within
±40 ms of 0. (Where the offbeat eighths carry more than the beats, the beat grid's best phase is half a beat off
while the eighth grid holds: the opening's material.) Also the mean onset strength on the downbeats against beats
2–4. The result goes into the JSON's `validation`.

python3 -I videos/music/starfire_bars.py public/audio/starfire_bed.m4a public/audio/starfire_bed.bars.json
(from talks/2026_00_00_MasterTalk, in `pnpm talk render`; ffmpeg on PATH)
"""
import json, subprocess, sys
import numpy as np

SR = 22050
BAR = 3.0005
DOWNBEAT = 174.85
FIRST = DOWNBEAT - int(DOWNBEAT // BAR) * BAR      # 0.821 s: the bed's first downbeat
HOP = 220                                          # ≈10 ms
g = lambda k: DOWNBEAT + k * BAR                   # starfire_bed.py's grid, master seconds
WALK = [(0.0, g(-31)), (g(-9), g(42)), (g(-54), g(-31))]   # its FIRST, SECOND, AGAIN
BED_MIN = 16.5 * 60


def decode(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def flux(x):
    n, win = 1024, np.hanning(1024)
    frames = np.lib.stride_tricks.sliding_window_view(x, n)[::HOP] * win
    S = np.log1p(100 * np.abs(np.fft.rfft(frames, axis=1)))
    f = np.fft.rfftfreq(n, 1 / SR)
    S = S[:, (f > 30) & (f < 8000)]
    d = np.maximum(np.diff(S, axis=0), 0).sum(1)
    d = np.concatenate([[0], d])
    t = (np.arange(len(d)) * HOP + n / 2) / SR
    d -= np.convolve(d, np.ones(51) / 51, 'same')                  # take away the slow level
    return t, np.maximum(d, 0)


def main(src, out):
    x = decode(src)
    dur = len(x) / SR
    downs = FIRST + BAR * np.arange(int((dur - FIRST) // BAR) + 1)
    downs = downs[downs < dur]
    t, o = flux(x)
    at = lambda ts: np.interp(ts, t, o)
    def phase(step, span, n):
        """The grid phase (s) of `step` that collects the most onset strength, and its contrast."""
        shifts = np.arange(-span, span + 1e-9, 0.005)
        score = [at(n + s).mean() for s in shifts]
        k = int(np.argmax(score))
        return float(shifts[k]), float(score[k] / (np.mean(score) + 1e-9))
    wins = []
    for w0 in range(0, len(downs) - 16, 16):
        beats = downs[w0] + BAR / 4 * np.arange(64)
        eighths = downs[w0] + BAR / 8 * np.arange(128)
        sb, cb = phase(BAR / 4, 0.36, beats)
        se, ce = phase(BAR / 8, 0.18, eighths)
        wins.append({'from_s': round(float(downs[w0]), 2), 'beat_shift_ms': round(sb * 1000),
                     'beat_contrast': round(cb, 2), 'eighth_shift_ms': round(se * 1000), 'eighth_contrast': round(ce, 2)})
    held = [abs(w['eighth_shift_ms']) <= 40 for w in wins]
    beat_held = [abs(w['beat_shift_ms']) <= 40 for w in wins]
    half = [abs(abs(w['beat_shift_ms']) - BAR / 8 * 1000) <= 40 for w in wins]
    db = np.mean(at(downs)), np.mean([at(downs + BAR / 4 * i) for i in (1, 2, 3)])
    # the walk's parts, rebuilt as starfire_bed.py lays them (FIRST, SECOND, then AGAIN and SECOND in turn)
    parts, bed0 = [WALK[0], WALK[1]], 0.0
    while sum(b - a for a, b in parts) - BAR * (len(parts) - 1) < BED_MIN:
        parts.append(WALK[2] if parts[-1] == WALK[1] else WALK[1])
    walk = []
    for a, b in parts:
        bed1 = min(bed0 + (b - a), dur)
        dd = downs[(downs >= bed0) & (downs < bed1 - BAR)]
        sh = np.arange(0, BAR, 0.01)
        sc = [at(dd + x).mean() for x in sh]
        ratio = at(dd).mean() / np.mean([at(dd + BAR / 4 * i).mean() for i in (1, 2, 3)])
        walk.append({'bed_s': [round(bed0, 2), round(bed1, 2)], 'master_s': [round(a, 2), round(b, 2)],
                     'downbeat_vs_other_beats': round(float(ratio), 2),
                     'strongest_onset_in_bar_s': round(float(sh[int(np.argmax(sc))]), 2),
                     'bar_contrast': round(float(max(sc) / np.mean(sc)), 2)})
        bed0 = bed1 - 0.0
    val = {
        'method': 'positive spectral flux (30-8000 Hz, 10 ms hops); per 16-bar window, the phase of the eighth grid '
                  '(BAR/8, over ±180 ms) and of the beat grid (BAR/4, over ±360 ms) that collects the most onset '
                  'strength; a window holds if that phase is within ±40 ms of the computed grid',
        'windows': len(wins), 'eighth_grid_held': int(sum(held)), 'beat_grid_held': int(sum(beat_held)),
        'beat_grid_on_the_offbeat': int(sum(half)),
        'median_eighth_shift_ms': round(float(np.median([w['eighth_shift_ms'] for w in wins]))),
        'downbeat_vs_other_beats': round(float(db[0] / (db[1] + 1e-9)), 2),
        'per_window': wins,
        'walk': walk,
        'reading': 'Every SECOND part (master 2:27.8-5:00.9) sits on the grid: its strongest onset in the bar on the '
                   'downbeat (within 10 ms), the downbeats 2.8 to 3.4 times the other beats, the eighth grid within '
                   '+10 to +20 ms (the onset curve\'s own lag); only its first 12 s, the breakdown, accent beat 3. '
                   'The opening\'s material (master 0:00-1:21.8: bed 0-81.8 s and every AGAIN part) has no steady '
                   'pulse in its onsets (the eighth phase wanders from -160 to +155 ms, contrast under 2.5; the '
                   'downbeats 0.84 to 1.13 times the other beats): there the downbeats are the anchor\'s grid carried '
                   'by the walk\'s whole-bar joins and the master\'s steady 80 bpm, not confirmed by the file. An '
                   'accent meant to land on a heard downbeat is safest from bed 93.8 s to 234.8 s and in the later '
                   'SECOND parts.',
    }
    doc = {'src': 'audio/starfire_bed.m4a', 'piece': 'Scott Buckley, Starfire (CC BY 4.0)', 'bpm': 80,
           'bar': BAR, 'anchor_master_s': DOWNBEAT, 'first': round(FIRST, 4), 'duration': round(dur, 3),
           'downbeats': [round(float(d), 3) for d in downs], 'validation': val}
    with open(out, 'w') as f:
        json.dump(doc, f, indent=1)
        f.write('\n')
    print(f'{out}: {len(downs)} downbeats, first {FIRST:.3f} s, last {downs[-1]:.3f} s of {dur:.2f} s')
    print({k: v for k, v in val.items() if k != 'per_window'})
    for w in wins:
        print(w)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
