"""Scott Buckley's „Age of Wonder“ (CC BY 4.0) for Act 1: public/audio/wonder_out.m4a, the piece from OFFSET to
its end, at one gain, under the zoom (slide 2) and the web (slide 3). The clip is slaved to it from the file's 0
(`space.recorded: { kind: 'clip', music: 'wonder_out', at: 0 }`), so clip time = file time = piece time - OFFSET.

Provenance: adapted 4 Dec 2026 from talks/2026_11_18_Tokyo/videos/music/wonder_bed.py (c7b2056, 13 Nov 2026).
Kept: its decode, its bar grid (82 bpm, a bar 2.925 s, measured there) and its loudness step (one gain from
ffmpeg's loudnorm reading: min(-16 - I, -1.5 - TP)). Changed: no walk (one stretch, the piece from OFFSET to its
end), no ride, no fade-out (the piece ends by itself); a 0.3 s fade-in so the cut into the piece does not click;
a `measure` mode that reads the made file's loudness every 0.5 s and finds the arrival and the climax.

The master: https://www.scottbuckley.com.au/library/wp-content/uploads/2022/03/AgeOfWonder.mp3 (5:50.93, 320 kbps,
sha256 fc22227a67a0d016271107e425204cacc1e59a4c4ae33a9326bc83107f6c760f), the file Tokyo used.

python3 -I videos/music/wonder_out.py make AgeOfWonder.mp3 public/audio/wonder_out.m4a [OFFSET]
python3 -I videos/music/wonder_out.py measure public/audio/wonder_out.m4a [OFFSET]
(from talks/2026_00_00_MasterTalk, in `pnpm talk render`; ffmpeg on PATH)
"""
import re, subprocess, sys
import numpy as np

SR = 48000
BAR = 8 * 0.36562          # 82 bpm, 4/4 (Tokyo's measurement)
OFFSET = 3.0               # piece s at the file's 0: the arrival (piece ≈230 s) on the web's first frame (clip ≈227 s)
FADE_IN = 0.3


def decode(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def make(src, out, offset):
    x = decode(src)[int(round(offset * SR)):].copy()
    n = int(FADE_IN * SR)
    x[:n] *= np.sin(np.linspace(0, np.pi / 2, n))[:, None] ** 2
    tmp = out + '.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', tmp],
                   input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', tmp, '-af',
                        'loudnorm=I=-16:TP=-1.5:LRA=20:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    i = float(re.search(r'"input_i" *: *"([-\d.]+)', r)[1])
    tp = float(re.search(r'"input_tp" *: *"([-\d.]+)', r)[1])
    gain = min(-16 - i, -1.5 - tp)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', f'volume={gain:.2f}dB', '-map_metadata', '-1',
                    '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)
    subprocess.run(['rm', '-f', tmp])
    print(f'{out}: piece {offset:.2f} s to its end, {len(x) / SR:.2f} s; before: {i:.2f} LUFS, TP {tp:.2f} dBFS; '
          f'one gain {gain:+.2f} dB')


def blocks(x, hop):
    n = len(x) // hop
    return 10 * np.log10(np.mean(x[:n * hop].reshape(n, hop, 2) ** 2, axis=(1, 2)) + 1e-12)


def measure(path, offset):
    """Loudness every 0.5 s: the momentary loudness (EBU R128, 400 ms) sampled at each half second, and the energy
    below 100 Hz (the low end) in the same blocks. Prints the curve and the two moments, in file and piece seconds."""
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null',
                        '-'], capture_output=True, text=True).stderr
    mom = [(float(a), float(b)) for a, b in re.findall(r't:\s*([\d.]+)\s+TARGET.*?M:\s*([-\d.]+)', r)]
    summ = r[r.rfind('Summary:'):]
    integ = float(re.search(r'I:\s*([-\d.]+) LUFS', summ)[1])
    peak = float(re.search(r'Peak:\s*([-\d.]+) dBFS', summ)[1])
    tm, mv = np.array(mom).T
    x = decode(path)
    hop = SR // 2
    from scipy.signal import butter, sosfiltfilt
    low = sosfiltfilt(butter(4, 100, 'low', fs=SR, output='sos'), x, axis=0)
    lo = blocks(low, hop)
    t = (np.arange(len(lo)) + 1) * 0.5                     # end of each 0.5 s block
    m = np.interp(t, tm, mv)                                # momentary loudness at each half second
    print(f'{path}: integrated {integ:.2f} LUFS, true peak {peak:.2f} dBFS, {len(x) / SR:.2f} s')
    print('file_s piece_s  M_LUFS  low<100Hz_dB')
    for k in range(len(t)):
        if t[k] >= 150 and k % 1 == 0:
            print(f'{t[k]:7.1f} {t[k] + offset:7.1f} {m[k]:7.1f} {lo[k]:8.1f}')
    # the arrival: after the quiet middle (piece 180-250 s), the half second with the largest rise of the 3 s mean
    # loudness after it over the 3 s mean before it
    def rise(v, a, b, w=6):
        best, bk = -99, 0
        for k in range(len(t)):
            if a <= t[k] + offset <= b and k >= w and k + w < len(t):
                d = v[k:k + w].mean() - v[k - w:k].mean()
                if d > best:
                    best, bk = d, k
        return t[bk] - 0.5, best                            # the block's start
    ta, da = rise(m, 200, 250)
    tc, dc = rise(lo, 260, 300)
    print(f'arrival: file {ta:.1f} s = piece {ta + offset:.1f} s (3 s mean +{da:.1f} LU)')
    print(f'climax (low end): file {tc:.1f} s = piece {tc + offset:.1f} s (below 100 Hz +{dc:.1f} dB)')


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'make':
        make(sys.argv[2], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else OFFSET)
    else:
        measure(sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else OFFSET)
