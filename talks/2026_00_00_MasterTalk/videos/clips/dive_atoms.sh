#!/usr/bin/env bash
# act2_dive_atoms_clean2.mp4 (act2_dive_atoms_clean.mp4 until 4 Dec's visual fixes, act2_dive_atoms.mp4 until the B3 fix), Act 2's dive into atoms (MasterTalk B3, 4 Dec 2026; notes/storyboard-v2.md beat 2.4, "The clips").
# From talks/2026_11_18_Tokyo/videos/finale/segments.sh (the take, the xfade inside the clip, x264 crf 17 with aq-mode 3
# against blocking in the dark, the mux) and Tokyo's atoms_fast.mp4 recipe (its manifest: the library's atoms.mp4 sped
# up with frames blended). One clip, 37.8 s at 50 fps:
#   0-8.4 s    the take: deck slide 7's last pose before the CMB disk, held 1 s, then the dive to dist 0.6 over 6 s
#              until the map fills the frame (videos/clips/dive_take.py's deck, slidev-stage-record --slides 4, d3d12);
#   6.8-8.4 s  a 1.6 s dissolve inside the clip (xfade) into
#   6.8-37.8 s CERN's "Voyage into the world of atoms - without labels -" (2018, Daniel Dominguez; OPEN-VIDEO-2018-007-003,
#              the master from videos.cern.ch, 1080p25 H.264, 121.16 s; frame for frame the timing of the labelled
#              OPEN-VIDEO-2018-007-001 that the library's atoms.mp4 re-exports: 0 frames apart, matched 4 Dec) from 70.0 s,
#              the first frame where one atom (the carbon) fills the frame, to 116.5 s, before its fade to black, at
#              1.5x with frames blended (framerate=50); over its source 101.5-107.5 s (clip 27.8-31.8 s) its grey ground
#              and scale bar fade to black round the proton and its quarks (dive_key.py), so the last frame is slide 9's
#              still on the world's black. CERN's scale bar ("1m … 1fm") along the bottom is filled from the ground round
#              it on every frame of the section (dive_bar.py, a mask made once from the source; 4 Dec's visual fixes:
#              it read as a UI ruler under our 0.1 nm; act2_dive_atoms_clean.mp4 kept it until the key). (B3's first cut, act2_dive_atoms.mp4, used the labelled atoms.mp4: its
#              "Proton 1fm" stood just before our 0.84 fm.)
# The sound, mixed offline: riser.py (38 -> 66 Hz; low-passed at 500 Hz in the mix, so its noise band stays low) over the dive, 1.0-6.8 s, stopping
# at the dissolve; lowbang.py without --boom, 8 dB down, its landing on the dissolve's middle frame (7.6 s); then
# -16 LUFS (one measured gain), its peak printed (-3.6 dBFS on 4 Dec; the encode -16.1 LUFS). Played at :volume="0.5".
#   usage: dive_atoms.sh STEP...   (in the talk directory; steps: take, atoms (with the bar's mask), sound, join, still; or all)
#   SCRATCH (default /tmp/mt-dive), ATOMS (the library raw), TAKE (the take's 04.mp4), OUT (the raw bank's file)
set -euo pipefail
T=$(pwd)
S=${SCRATCH:-/tmp/mt-dive}; mkdir -p "$S"
# the source master sits in the main checkout's raw bank only (not symlinked: it is no manifest entry, videos:check would call it an orphan)
ATOMS=${ATOMS:-$HOME/claude_sessions/outreach_talks/videos/raw/cern_open_video_2018_007_003_atoms_nolabels.mp4}
TAKE=${TAKE:-$S/take/04.mp4}
OUT=${OUT:-$T/../../videos/raw/act2_dive_atoms_clean2.mp4}
FF=${FF:-ffmpeg}
OFF=6.8; XF=1.6; DUR=37.8
for step in "${@:-all}"; do
case $step in
take|all)
  # the take's deck (dive_take.md beside deck.md, removed after the build), built for the recorder, then recorded
  python3 videos/clips/dive_take.py
  VITE_VIDEOS_LOCAL_FIRST=1 pnpm -s exec slidev build dive_take.md --base / --out "$S/take-site"
  rm -f dive_take.md
  node_modules/.bin/slidev-stage-record "$S/take-site" "$S/take" --slides 4 --hold 2 --fps 50
  ;;&
atoms|all)
  # the bar's mask: its pixels in frames over plain grey ground (and where the hatch has grown to), from the source
  for t in 70 72 75 85 90 95 101 105 107; do "$FF" -v error -y -ss $t -i "$ATOMS" -frames:v 1 "$S/bar_$t.png"; done
  python3 videos/clips/dive_bar.py mask "$S/bar_mask.png" "$S"/bar_[0-9]*.png
  "$FF" -v error -y -ss 70 -t 46.5 -i "$ATOMS" -an -vf "setpts=(PTS-STARTPTS)/1.5,framerate=fps=50,format=rgb24" -f rawvideo - \
    | python3 videos/clips/dive_bar.py fill 1920 1080 "$S/bar_mask.png" \
    | python3 videos/clips/dive_key.py 1920 1080 50 21.0 25.0 958 537 402 \
    | "$FF" -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 50 -i - -c:v libx264 -preset medium -crf 8 -pix_fmt yuv444p "$S/atoms_key.mp4"
  ;;&
sound|all)
  python3 -I videos/clips/riser.py "$S/riser.wav" "$DUR" "$OFF" 5.8
  python3 -I videos/clips/lowbang.py "$S/bang.wav" "$DUR" 7.6:9.1:1
  "$FF" -v error -y -i "$S/riser.wav" -i "$S/bang.wav" -filter_complex "[0:a]lowpass=f=500[r];[1:a]volume=-8dB[b];[r][b]amix=inputs=2:normalize=0[a]" -map "[a]" -c:a pcm_s16le "$S/mix.wav"
  # one gain to -16 LUFS integrated (EBU R128, measured: a short sound with long silence after it, where loudnorm's
  # linear mode fell back to its dynamic one and landed at -14.8); the peak is checked after
  I=$("$FF" -hide_banner -nostats -i "$S/mix.wav" -af ebur128 -f null - 2>&1 | sed -n '/Summary/,$p' | awk '/ I:/{print $2; exit}')
  "$FF" -v error -y -i "$S/mix.wav" -af "volume=$(python3 -c "print(-16 - ($I))")dB,aresample=48000" -c:a pcm_s16le "$S/sound.wav"
  "$FF" -hide_banner -nostats -i "$S/sound.wav" -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary/,$p' | grep -E ' I:|Peak:'
  ;;&
join|all)
  "$FF" -v error -y -t 8.4 -i "$TAKE" -i "$S/atoms_key.mp4" -i "$S/sound.wav" \
    -filter_complex "[0:v]fps=50,format=yuv420p,setpts=PTS-STARTPTS[a];[1:v]fps=50,format=yuv420p,setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration=$XF:offset=$OFF,format=yuv420p[v]" \
    -map "[v]" -map 2:a -c:v libx264 -preset slow -crf 17 -maxrate 8000k -bufsize 16M -x264-params aq-mode=3:aq-strength=1.1 \
    -profile:v high -pix_fmt yuv420p -r 50 -c:a aac -b:a 192k -t "$DUR" -map_metadata -1 -movflags +faststart "$OUT"
  ;;&
still|all)
  # slide 9's still and slide 8's under-still: the clip's own last and first frames
  "$FF" -v error -y -sseof -0.05 -i "$OUT" -frames:v 1 -q:v 2 -update 1 public/figures/act2_quarks_last.jpg
  "$FF" -v error -y -i "$OUT" -frames:v 1 -q:v 2 public/figures/act2_dive_first.jpg
  ;;
esac
done
