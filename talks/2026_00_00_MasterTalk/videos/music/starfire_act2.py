"""Act 2's music: public/audio/starfire_act2.m4a, the Starfire bed (public/audio/starfire_bed.m4a, Karjera's walk)
from its downbeat 27 (bed 81.834 s, the walk's first join, where the piece's SECOND part begins) to its end, at the
bed's own gain; and public/audio/starfire_act2.bars.json, its downbeats and the stretches where they are heard.

Why (4 Dec 2026, B2; notes/storyboard-v2.md "Measured (B1)" and the B2 entry): the bed's downbeats are heard only in
its SECOND parts, after each part's first 12 s (the breakdown, which accents beat 3): bed 93.8-234.9 s first. From the
bed's top, Act 2's morph (slide 6, about a minute after slide 5 opens) would start on the grid where the music does
not mark it. From bed 81.834 s, slide 5 opens on the SECOND part's breakdown, the downbeats are heard from 12.0 s, and
the morph lands in the first heard stretch (12.0-153.0 s of this file) for any stay on slide 5 between 12 s and
about 2 min 20 s. The bed's crescendo, its 1:37 arrival and its first climax stay out (the walk left them out).

The cut is sample-exact on the downbeat with a 30 ms fade-in (no click); no loudness step (the bed's level kept,
so the levels written on the slides mean what they meant for the bed).

python3 -I videos/music/starfire_act2.py public/audio/starfire_bed.m4a public/audio/starfire_bed.bars.json \
    public/audio/starfire_act2.m4a        (from talks/2026_00_00_MasterTalk, in `pnpm talk render`; ffmpeg on PATH)
"""
import json, subprocess, sys
import numpy as np

SR = 48000
K0 = 27            # the bed's downbeat the file starts on (bed 0.821 + 27 · 3.0005 s = 81.834 s)
FADE_IN = 0.03
BREAKDOWN = 12.0   # s at the start of each SECOND part before its downbeats are heard


def decode(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def main(src, bars_path, out):
    bars = json.load(open(bars_path))
    start = bars['first'] + K0 * bars['bar']
    x = decode(src)[int(round(start * SR)):].copy()
    n = int(FADE_IN * SR)
    x[:n] *= np.sin(np.linspace(0, np.pi / 2, n))[:, None] ** 2
    tmp = out + '.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', tmp],
                   input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-map_metadata', '-1', '-c:a', 'aac', '-b:a', '160k',
                    '-movflags', '+faststart', out], check=True)
    subprocess.run(['rm', '-f', tmp])
    dur = len(x) / SR
    downbeats = [round(d - start, 3) for d in bars['downbeats'] if d >= start - 1e-3]
    heard = []
    for part in bars['validation']['walk']:
        a, b = part['bed_s']
        if part['downbeat_vs_other_beats'] >= 2 and b > start:
            heard.append([round(max(a, start) - start + BREAKDOWN, 1), round(min(b, start + dur) - start, 1)])
    meta = {
        'src': 'audio/starfire_act2.m4a', 'piece': bars['piece'], 'from': f'audio/starfire_bed.m4a at {start:.3f} s (its downbeat {K0})',
        'bed_offset_s': round(start, 3), 'bpm': bars['bpm'], 'bar': bars['bar'], 'first': downbeats[0],
        'duration': round(dur, 3), 'downbeats': downbeats, 'heard': heard,
        'reading': 'file s = bed s - bed_offset_s. Downbeats are heard in `heard` (each SECOND part of the bed, after '
                   'its 12 s breakdown); elsewhere they are the grid, not marked by the music (starfire_bed.bars.json).',
    }
    with open(out.rsplit('.', 1)[0] + '.bars.json', 'w') as f:
        json.dump(meta, f, indent=1)
    print(f'{out}: bed {start:.3f} s to its end, {dur:.2f} s; {len(downbeats)} downbeats; heard {heard}')


if __name__ == '__main__':
    main(*sys.argv[1:4])
