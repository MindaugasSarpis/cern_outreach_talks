#!/usr/bin/env bash
# act2_atoms_voyage.mp4, Act 2's voyage into atoms (MasterTalk, 7 Dec 2026; replaces act2_dive_atoms_clean2.mp4 on slide 8).
# The owner: "transition to slide 8 I didn't understand, should start from the beginning of that clip"; he chose to drop
# the dive take and play CERN's animation from its own first frame at 1x. One clip, 116.48 s at 25 fps (the source's
# rate, no blending), silent:
#   0-116.48 s  CERN's "Voyage into the world of atoms - without labels -" (2018, Daniel Dominguez; OPEN-VIDEO-2018-007-003,
#               the master from videos.cern.ch in the main checkout's raw bank, 1080p25 H.264, 121.16 s, no audio track),
#               source 0 to 116.5 s (2912 frames), before its fade to black: a woman standing on a grey ground (a still
#               picture 0-3.4 s: the scale bar drawn in from the left over 1.1-1.8 s, a dashed framing box by her hair from
#               ~2 s), then the zoom into her hair, its fibres, molecules, atoms, the carbon atom, its nucleus, a proton
#               and its quarks.
#   Its scale bar ("1m ... 1fm", a hatched band growing with the scale) is filled from the ground round it on every frame
#   it stands on (voyage_bar.py: dive_bar.py's mask from frames 40-116 s, cut on every frame to the bar as it stands then,
#   since before 70 s it is shorter and stands over hair and fibres). Over textured ground that fill read as a smeared
#   band (the review of 7 Dec), so to 75 s the bar's rows are pushed out of the frame instead (voyage_bar.py push: a
#   top-anchored push-in 1 -> 1.14x over 0.3-3.9 s, held, back to 1x over 77-83 s, past the carbon atom's lobes and the
#   flash, where the ground is plain grey; on
#   the still picture, 0-3.4 s, the bar's band and CERN's dashed framing box are put back from the first frame). Over source 101.5-107.5 s, here the clip's own
#   times (dive_atoms.sh's 21.0-25.0 s of its 1.5x stream at 50 fps), its grey ground fades to black round the proton and
#   its quarks (dive_key.py at 25 fps, the proton's disc at (958, 537), r 402, as before), so the last frame is the
#   proton and its quarks on black: slide 9's takeover still (public/figures/act2_quarks_last.jpg, the old clip's last
#   frame; SSIM 0.993 on 7 Dec, checked by the still step).
# No sound: the source has none, and slide 8 plays Act 2's bed (starfire_act2.m4a) under it; the dive's riser and
# landing went with the dive. Encode: x264 CRF 17 slow, aq-mode 3, at most 8 Mbit/s, as dive_atoms.sh; the
# intermediates CRF 8 yuv444p.
#   usage: atoms_voyage.sh STEP...   (in the talk directory, each step in the render slot; steps: mask, atoms, push,
#          join, still; or all)
#   SCRATCH (default /tmp/mt-voyage), ATOMS (the source master), OUT (the raw bank's file)
set -euo pipefail
T=$(pwd)
S=${SCRATCH:-/tmp/mt-voyage}; mkdir -p "$S"
# the source master sits in the main checkout's raw bank only (not symlinked: it is no manifest entry, videos:check would call it an orphan)
ATOMS=${ATOMS:-$HOME/claude_sessions/outreach_talks/videos/raw/cern_open_video_2018_007_003_atoms_nolabels.mp4}
OUT=${OUT:-$T/../../videos/raw/act2_atoms_voyage.mp4}
FF=${FF:-ffmpeg}
NF=2912           # source frames 0-2911 (116.48 s)
SPLIT=2500        # the second piece (100 s on) carries the key
x264i="-c:v libx264 -preset medium -crf 8 -pix_fmt yuv444p"
for step in "${@:-all}"; do
case $step in
mask|all)
  # the bar's mask: its pixels in frames over plain grey ground (and where the hatch has grown to), from across the source
  for t in 40 52 56 70 72 75 85 90 95 101 105 107 112 116; do "$FF" -v error -y -ss $t -i "$ATOMS" -frames:v 1 "$S/bar_$t.png"; done
  python3 videos/clips/dive_bar.py mask "$S/bar_mask.png" "$S"/bar_[0-9]*.png
  # the bar's two ends on every frame (pass 1: only its rows)
  "$FF" -v error -y -i "$ATOMS" -frames:v $NF -an -vf "crop=1920:30:0:985,format=rgb24" -f rawvideo - \
    | python3 videos/clips/voyage_bar.py ends "$S/bar_ends.txt"
  ;;&
atoms|all)
  # two pieces side by side: frames 0-2499 (the bar), 2500-2911 (the bar, then the key from its 101.5 - 100 = 1.5 s)
  ( "$FF" -v error -y -i "$ATOMS" -frames:v $SPLIT -an -vf format=rgb24 -f rawvideo - \
      | python3 videos/clips/voyage_bar.py fill 1920 1080 "$S/bar_mask.png" "$S/bar_ends.txt" 0 \
      | "$FF" -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 25 -i - $x264i "$S/atoms_0.mp4" ) &
  p0=$!
  ( "$FF" -v error -y -i "$ATOMS" -an -vf "trim=start_frame=$SPLIT:end_frame=$NF,format=rgb24" -f rawvideo - \
      | python3 videos/clips/voyage_bar.py fill 1920 1080 "$S/bar_mask.png" "$S/bar_ends.txt" $SPLIT \
      | python3 videos/clips/dive_key.py 1920 1080 25 1.5 7.5 958 537 402 \
      | "$FF" -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 25 -i - $x264i "$S/atoms_1.mp4" ) &
  p1=$!
  wait $p0; wait $p1
  ;;&
push|all)
  # the first piece (0-100 s) through the push-in, the still's band and box put back
  "$FF" -v error -y -i "$S/atoms_0.mp4" -an -vf format=rgb24 -f rawvideo - \
    | python3 videos/clips/voyage_bar.py push 1920 1080 25 \
    | "$FF" -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 25 -i - $x264i "$S/atoms_0p.mp4"
  ;;&
join|all)
  "$FF" -v error -y -i "$S/atoms_0p.mp4" -i "$S/atoms_1.mp4" -filter_complex "[0:v][1:v]concat=n=2:v=1,fps=25,format=yuv420p[v]" \
    -map "[v]" -an -c:v libx264 -preset slow -crf 17 -maxrate 8000k -bufsize 16M -x264-params aq-mode=3:aq-strength=1.1 \
    -profile:v high -pix_fmt yuv420p -r 25 -map_metadata -1 -movflags +faststart "$OUT"
  ffprobe -v error -show_entries format=duration,bit_rate -of compact "$OUT"
  ;;&
still|all)
  # slide 8's under-still: the clip's first frame; slide 9's takeover still is the old clip's last frame, kept: the new
  # last frame is compared with it (SSIM) and written beside it in the scratch dir, not over it
  "$FF" -v error -y -i "$OUT" -frames:v 1 -q:v 2 public/figures/act2_voyage_first.jpg
  "$FF" -v error -y -sseof -0.05 -i "$OUT" -frames:v 1 -q:v 2 -update 1 "$S/act2_quarks_last_new.jpg"
  "$FF" -hide_banner -i "$S/act2_quarks_last_new.jpg" -i public/figures/act2_quarks_last.jpg -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*'
  ;;
esac
done
