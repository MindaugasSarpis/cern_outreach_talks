"""Act 4's music: public/audio/starfire_bed_b.m4a, a later section of the Starfire bed (public/audio/starfire_bed.m4a,
Karjera's walk) cut as its own file, and public/audio/starfire_bed_b.bars.json, its downbeats and the stretches
where they are heard.

Why (4 Dec 2026, Act 4; notes/storyboard-v2.md table (a) "Act 4"): Act 2 opens on the bed's SECOND part's breakdown
(starfire_act2.m4a from bed 81.834 s). Act 4 opens instead on the bed's downbeat 78 (bed 234.860 s), where the walk's
first AGAIN part begins (the piece's quiet opening material, master 0:12.8): Act 2's opening does not repeat, and the
readout starts soft. The file runs the walk from there to bed 900.970 s (downbeat 300, the next AGAIN start, the same
music as bed 234.860 s) three times over, so each join is the walk's own (an AGAIN start follows a SECOND end), 33.3
min in all. The piece's crescendo, its 1:37 arrival and its first climax are not in the bed (the walk left them out),
so they stay held for the close; the bed's SECOND parts hold master 2:27.8-5:00.9, the music round the 2:54.85
downbeat, which the close plays from the master itself.

Joins: a 40 ms equal-power cross-fade on the downbeat. No loudness step: the bed's own gain, so the levels written
on the slides mean what they meant in Act 2.

python3 -I videos/music/starfire_act4.py public/audio/starfire_bed.m4a public/audio/starfire_bed.bars.json \
    public/audio/starfire_bed_b.m4a        (from talks/2026_00_00_MasterTalk; ffmpeg on PATH)
"""
import json, subprocess, sys
import numpy as np

SR = 48000
K0, K1 = 78, 300   # the bed's downbeats: the section's start (bed 234.860 s) and the next AGAIN start (bed 900.970 s)
LOOPS = 3
XF = 0.04
BREAKDOWN = 12.0   # s at the start of each SECOND part before its downbeats are heard (starfire_act2.py)


def decode(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def main(src, bars_path, out):
    bars = json.load(open(bars_path))
    a = bars['first'] + K0 * bars['bar']
    b = bars['first'] + K1 * bars['bar']
    x = decode(src)
    i0, i1 = int(round(a * SR)), int(round(b * SR))
    seg = x[i0:i1].copy()
    n = int(XF * SR)
    up = np.sin(np.linspace(0, np.pi / 2, n))[:, None]
    down = np.cos(np.linspace(0, np.pi / 2, n))[:, None]
    y = seg.copy()
    y[:n] *= up ** 2                                     # the file's own start: a short fade-in, no click
    for _ in range(LOOPS - 1):
        tail = x[i1:i1 + n] * down                       # the walk going on past the join ...
        head = seg[:n] * up                              # ... under the same music from the section's start
        y = np.concatenate([y, seg.copy()])
        y[-len(seg):-len(seg) + n] = tail + head
    tmp = out + '.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', tmp],
                   input=np.ascontiguousarray(y, np.float32).tobytes(), check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-map_metadata', '-1', '-c:a', 'aac', '-b:a', '160k',
                    '-movflags', '+faststart', out], check=True)
    subprocess.run(['rm', '-f', tmp])
    L = len(seg) / SR
    dur = len(y) / SR
    sec = [round(d - a, 3) for d in bars['downbeats'] if a - 1e-3 <= d < b - 1e-3]
    downbeats = [round(k * L + d, 3) for k in range(LOOPS) for d in sec] + [round(dur, 3)]
    heard = []
    for k in range(LOOPS):
        for part in bars['validation']['walk']:
            pa, pb = part['bed_s']
            if part['downbeat_vs_other_beats'] >= 2 and pb > a and pa < b:
                heard.append([round(k * L + max(pa, a) - a + BREAKDOWN, 1), round(k * L + min(pb, b) - a, 1)])
    meta = {
        'src': 'audio/starfire_bed_b.m4a', 'piece': bars['piece'],
        'from': f'audio/starfire_bed.m4a {a:.3f}-{b:.3f} s (its downbeats {K0}-{K1}), {LOOPS} times',
        'bpm': bars['bpm'], 'bar': bars['bar'], 'section': round(L, 3), 'first': downbeats[0],
        'duration': round(dur, 3), 'downbeats': downbeats, 'heard': heard,
        'reading': 'file s = k * section + (bed s - %.3f). Downbeats are heard in `heard` (each SECOND part of the bed, '
                   'after its 12 s breakdown); elsewhere (the AGAIN parts, the piece\'s opening material) they are the '
                   'grid, not marked by the music (starfire_bed.bars.json).' % a,
    }
    with open(out.rsplit('.', 1)[0] + '.bars.json', 'w') as f:
        json.dump(meta, f, indent=1)
    print(f'{out}: {dur:.1f} s; {len(downbeats)} downbeats; heard {heard[:3]} ...')


if __name__ == '__main__':
    main(*sys.argv[1:4])
