#!/usr/bin/env bash
# act3_way_in_vac.mp4, Act 3's way in with the vacuum (MasterTalk, 7 Dec 2026; replaces act3_way_in.mp4 on slide 11). The
# owner: "on slide 11 can show how the molecules are evacuated from the beam pipe (one of CERN videos, then zoom in for
# collision)". way_in.sh's clip up to the dipole, unchanged (CERN from above, the tunnel, the dipole cut open, its
# zoom-dissolves), then CERN's own vacuum scene from the same film, its words taken out, and a push into the empty pipe.
# One clip, 75.36 s at 25 fps, silent (the act's bed plays under it, as under act3_way_in.mp4).
#   A  0-11.24 s   as way_in.sh (the library's cern_overview_short.mp4 master; out 1 -> 3x about LHCb's point)
#   B  9.84-21.84  as way_in.sh (CERN-FOOTAGE-2022-013-001 from 2:35, the tunnel)
#   C  20.44-33.24 as way_in.sh (CERN-VIDEO-2019-050-008, its first 10.8 s, the dipole cut open, square on one beam
#                  pipe; held; from its 9.4 s the zoom 1 -> 10x into the bore), without its fade to black: from C's
#                  11.4 s (clip 31.84) a 1.4 s dissolve inside the clip (xfade, as the other joins) into
#   V  31.84-75.36 the same film's vacuum scene ("Vacuum Anim [inside a beam pipe]"), from its master (videos.cern.ch,
#                  H.264 36 Mbit/s, 1080p25, silent; copied 7 Dec into the main checkout's raw bank as
#                  cern_video_2019_050_008_master.mp4, sha256 6bedec63...; the bank's HEVC copy is the same film), source
#                  24.8-82.44 s: the blue ground alone (25.0 s), the pipe full of molecules ("air inside", 25.2-30 s) at
#                  1x; the preliminary pumping (30-46 s) and the cool-down (47-55 s) at 2x, frames blended; the gas
#                  leaving the inside and freezing onto the walls (55.3-66.5 s) at 1x again (the review of 7 Dec: at 2x it
#                  read only as "fewer molecules"), then 2x for 1.9 s of source to 72.0 s; the speed eased at each change
#                  (vac_clean.py remap, "1:5.2:1.6:2:17.35:1.2:1:29.75:1.2:2:31.9:1.2:1": source 30.0 s at V 5.2 s, 32.4
#                  at 6.8, 53.5 at 17.35, 55.3 at 18.55, 66.5 at 29.75, 72.0 at 33.1); the red beam passing the emptied
#                  pipe (72.2-82.4 s) at 1x. CERN's own cut at 11 s goes to a labelled cross-
#                  section (11-24 s, words over most of it), so the dissolve lands on the plain ground at 24.8 s instead.
#                  Its words are taken out (vac_clean.py clean): the captions (English over French), the labels round
#                  the pipe with their temperature readouts and leader lines, and the "CERN Control Centre" gauge panel
#                  are put back to the ground, which stands still on the screen (source 25.0 s, the panel's box refilled
#                  by a smooth fit); the "Magnet Cold Bore" leader line over the pipe (V 7.4-13.5 s) is found on its own
#                  (vac_clean.py leader). The ground is then taken down (vac_clean.py grade: CERN's flat teal ground, luma
#                  49-94, keyed against the plate to 0.27 of itself, luma 13-25; the molecules, the pipe and the beam
#                  keep their values), eased in over the dissolve's 1.4 s, so the dipole's black bore opens onto a dark
#                  space. The push: from V 39.48 s (source 78.4, the camera still) to the end, 1 -> 8x
#                  (exponential, smoothstep) on a 2x upscale, its centre moving from the frame's middle to the front
#                  opening on the beam's line (0.29, 0.36), so the bunches pass through the middle of the frame; it fades
#                  to black over V 40.74-43.04 s (clip 72.58-74.88), from the push's middle, and the last 0.48 s are black
#                  (slide 12 opens dark inside the pipe).
# Encode: x264 CRF 17 slow, aq-mode 3, at most 8 Mbit/s, as way_in.sh; the intermediates x264 CRF 8 yuv444p.
#   usage: way_in_vac.sh STEP...   (in the talk directory, each step in the render slot; steps: plate, remap, clean,
#          push, join, still; or all)
#   SCRATCH (default /tmp/mt-vac), RAW (the library's raws), VAC (the vacuum master), OUT (the raw bank's file)
set -euo pipefail
T=$(pwd)
S=${SCRATCH:-/tmp/mt-vac}; mkdir -p "$S"
R=${RAW:-$HOME/claude_sessions/presentation_tools/videos/raw}
# the master sits in the main checkout's raw bank only (not symlinked: it is no manifest entry, videos:check would call it an orphan)
VAC=${VAC:-$HOME/claude_sessions/outreach_talks/videos/raw/cern_video_2019_050_008_master.mp4}
OUT=${OUT:-$T/../../videos/raw/act3_way_in_vac.mp4}
FF=${FF:-ffmpeg}
H=videos/clips/vac_clean.py
SPEC=1:5.2:1.6:2:17.35:1.2:1:29.75:1.2:2:31.9:1.2:1
NV=1088           # V's frames (43.52 s)
PUSH=987          # V's frame where the push begins (source 78.4 s, V 39.48 s); it runs 100 frames, to the last
FADE=40.74; FD=2.3  # the fade to black: V 40.74-43.04 s (clip 72.58-74.88), the last 0.48 s black
X=1.4; N=35       # dissolve seconds and frames
x264i="-c:v libx264 -preset medium -crf 8 -pix_fmt yuv444p"
for step in "${@:-all}"; do
case $step in
plate|all)
  "$FF" -v error -y -ss 25.0 -i "$VAC" -frames:v 1 "$S/ground.png"
  python3 $H plate "$S/ground.png" "$S/plate.png"
  ;;&
remap|all)
  # source frame 620 (24.8 s) on, through the speed ramps; 1441 source frames (to 82.44 s) give V's 1088
  "$FF" -v error -y -ss 24.8 -t 57.64 -i "$VAC" -an -vf format=rgb24 -f rawvideo - \
    | python3 $H remap 1920 1080 25 "$SPEC" \
    | "$FF" -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 25 -i - $x264i "$S/v_remap.mp4"
  ;;&
clean|all)
  # four pieces side by side (the mask needs 5 frames either side: each piece reads 5 more at its ends, then drops them;
  # select, not trim, so the encoder reads the pipe to its end)
  P=4; L=$(( (NV + P - 1) / P )); pids=()
  for i in $(seq 0 $((P - 1))); do
    a=$(( i * L )); b=$(( (i + 1) * L < NV ? (i + 1) * L : NV ))
    ra=$(( a > 5 ? a - 5 : 0 )); rb=$(( b + 5 < NV ? b + 5 : NV ))
    ( "$FF" -v error -y -i "$S/v_remap.mp4" -vf "trim=start_frame=$ra:end_frame=$rb,format=rgb24" -f rawvideo - \
        | python3 $H clean 1920 1080 "$S/plate.png" \
        | "$FF" -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 25 -i - \
            -vf "select='between(n,$((a - ra)),$((b - ra - 1)))',setpts=N/25/TB" $x264i "$S/v_clean_$i.mp4" ) &
    pids+=($!)
  done
  for p in "${pids[@]}"; do wait "$p"; done
  printf "file '%s'\n" "$S"/v_clean_[0-9].mp4 > "$S/v_clean.txt"
  "$FF" -v error -y -f concat -safe 0 -i "$S/v_clean.txt" -c copy "$S/v_clean.mp4"
  ;;&
push|all)
  # the ground down first (vac_clean.py grade, eased in over the dissolve's 1.4 s), then: in from 1.5x over its first N
  # frames about the middle (as way_in.sh's segments); the push from frame PUSH; the fade to black
  sm="(st(0,clip(%s,0,1))*ld(0)*(3-2*ld(0)))"
  in15="1.5-0.5*$(printf "$sm" "on/$N")"
  s="$(printf "$sm" "(on-$PUSH)/100")"
  ZV="if(lt(on,$N),$in15,if(gte(on,$PUSH),exp(2.0794415*$s),1))"
  XV="if(gte(on,$PUSH),(0.5-0.21*$s),0.5)*iw-iw/zoom/2"
  YV="if(gte(on,$PUSH),(0.5-0.14*$s),0.5)*ih-ih/zoom/2"
  "$FF" -v error -y -i "$S/v_clean.mp4" -vf format=rgb24 -f rawvideo - \
    | python3 $H grade 1920 1080 25 "$S/plate.png" $X \
    | "$FF" -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 25 -i - \
        -vf "fps=25,scale=3840:2160:flags=lanczos,zoompan=z='$ZV':x='$XV':y='$YV':d=1:s=1920x1080:fps=25,setsar=1,fade=t=out:st=$FADE:d=$FD" \
        -frames:v $NV $x264i "$S/v_push.mp4"
  ;;&
join|all)
  # A, B and C exactly as way_in.sh (C without its fade), then V
  zp() { echo "scale=3840:2160:flags=lanczos,zoompan=z='$1':x='$2*iw-iw/zoom/2':y='$3*ih-ih/zoom/2':d=1:s=1920x1080:fps=25,setsar=1"; }
  sm="(st(0,clip(%s,0,1))*ld(0)*(3-2*ld(0)))"
  in15() { printf "1.5-0.5*$sm" "on/$N"; }
  out3() { printf "1+2*pow(clip((on-($1-$N))/$N,0,1),2)"; }
  ZA="$(out3 281)"
  ZB="if(lt(on,$N),$(in15),$(out3 300))"
  ZC="if(lt(on,$N),$(in15),if(gte(on,235),exp(2.302585*$(printf "$sm" "(on-235)/85")),1))"
  "$FF" -v error -y \
    -i "$R/cern_overview_short.mp4" \
    -ss 155 -t 12 -i "$R/cern_footage_2022_013_001.mp4" \
    -t 10.8 -i "$R/cern_video_2019_050_008.mp4" \
    -i "$S/v_push.mp4" \
    -filter_complex "
      [0:v]fps=25,trim=end_frame=281,setpts=PTS-STARTPTS,$(zp "$ZA" 0.65 0.80),format=yuv420p[a];
      [1:v]fps=25,trim=end_frame=300,setpts=PTS-STARTPTS,$(zp "$ZB" 0.44 0.53),format=yuv420p[b];
      [2:v]fps=25,trim=end_frame=270,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2,$(zp "$ZC" 0.5 0.5),trim=end_frame=320,format=yuv420p[c];
      [3:v]fps=25,setpts=PTS-STARTPTS,format=yuv420p[d];
      [a][b]xfade=transition=fade:duration=$X:offset=9.84[ab];
      [ab][c]xfade=transition=fade:duration=$X:offset=20.44[abc];
      [abc][d]xfade=transition=fade:duration=$X:offset=31.84,format=yuv420p[v]" \
    -map '[v]' -an -c:v libx264 -preset slow -crf 17 -x264-params aq-mode=3 -maxrate 8M -bufsize 16M \
    -profile:v high -pix_fmt yuv420p -r 25 -movflags +faststart -map_metadata -1 "$OUT"
  ffprobe -v error -show_entries format=duration,bit_rate -of compact "$OUT"
  ;;&
still|all)
  # slide 12's join: the clip's last frame
  "$FF" -v error -y -sseof -0.05 -i "$OUT" -frames:v 1 -q:v 2 -update 1 public/figures/act3_vac_last.jpg
  ;;
esac
done
