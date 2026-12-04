#!/usr/bin/env bash
# act3_way_in.mp4, Act 3's way in (MasterTalk, 4 Dec 2026; notes/storyboard-v2.md beat 3.1): CERN from above, a
# zoom-dissolve at LHCb's point of the ring into the real LHC tunnel, a zoom-dissolve at the tunnel's vanishing point
# into CERN's dipole cutaway, which ends square on one beam pipe; the camera then goes on into that pipe's bore until
# its dark fills the frame and the clip fades to black, where the next slide's world opens inside the beam pipe (DD).
# One clip, 33.24 s at 25 fps, silent (the act's bed plays under it).
#   A  0-11.24 s   the library's cern_overview_short.mp4 master (CERN; the Earth, Europe, the fields, the LHC ring
#                  drawn over them with its four experiments named, CERN's own burned-in names kept, as the 27 Oct
#                  ruling kept the dipole's); over its last 1.4 s it zooms 1 -> 3x about LHCb's point (0.65, 0.80)
#   B  9.84-21.84  CERN-FOOTAGE-2022-013-001 (CERN) from 2:35 (Karjera's and OpenData's cut), the travelling shot
#                  along the magnets: in from 1.5x over its first 1.4 s, out 1 -> 3x over its last 1.4 s, both about
#                  its vanishing point (0.44, 0.53)
#   C  20.44-33.24 CERN-VIDEO-2019-050-008 (CERN), its first 10.8 s (the cryostat cut open, then the two beam pipes,
#                  ending square on the right one, its bore at the frame's middle), its last frame held 2 s; in from
#                  1.5x over its first 1.4 s; from its 9.4 s on it zooms 1 -> 10x into the bore (0.5, 0.5); fades to
#                  black over 12.0-12.8 s of C (clip 32.44-33.24)
# The joins are xfade dissolves inside the clip (storyboard: IX, no dust, no push), each 1.4 s, as Karjera's
# zoom-dissolves (talks/2026_10_26_UzsikraukKarjerai/scripts/remap_zoom.py: "This immediate switch ... doesn't
# work"). The zooms run on a 2x upscale so zoompan's whole-pixel crop does not judder.
# Encode: x264 CRF 17 slow, aq-mode 3 (against blocking in the dark), at most 8 Mbit/s, as dive_atoms.sh.
#   usage: bash videos/clips/way_in.sh [OUT]   (in the talk directory, in the render slot)
set -euo pipefail
R=${RAW:-$HOME/claude_sessions/presentation_tools/videos/raw}
OUT=${1:-$(pwd)/../../videos/raw/act3_way_in.mp4}
X=1.4; N=35   # dissolve seconds and frames
zp() {  # zoompan on a 2x upscale: $1 the z expression (on = the segment's frame), $2 cx, $3 cy
  echo "scale=3840:2160:flags=lanczos,zoompan=z='$1':x='$2*iw-iw/zoom/2':y='$3*ih-ih/zoom/2':d=1:s=1920x1080:fps=25,setsar=1"
}
sm="(st(0,clip(%s,0,1))*ld(0)*(3-2*ld(0)))"   # smoothstep of the given expression
in15() { printf "1.5-0.5*$sm" "on/$N"; }                     # 1.5 -> 1 over the first N frames
out3() { printf "1+2*pow(clip((on-($1-$N))/$N,0,1),2)"; }    # 1 -> 3 over the last N frames of a segment of $1 frames
ZA="$(out3 281)"
ZB="if(lt(on,$N),$(in15),$(out3 300))"
ZC="if(lt(on,$N),$(in15),if(gte(on,235),exp(2.302585*$(printf "$sm" "(on-235)/85")),1))"
ffmpeg -v error -y \
  -i "$R/cern_overview_short.mp4" \
  -ss 155 -t 12 -i "$R/cern_footage_2022_013_001.mp4" \
  -t 10.8 -i "$R/cern_video_2019_050_008.mp4" \
  -filter_complex "
    [0:v]fps=25,trim=end_frame=281,setpts=PTS-STARTPTS,$(zp "$ZA" 0.65 0.80),format=yuv420p[a];
    [1:v]fps=25,trim=end_frame=300,setpts=PTS-STARTPTS,$(zp "$ZB" 0.44 0.53),format=yuv420p[b];
    [2:v]fps=25,trim=end_frame=270,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2,$(zp "$ZC" 0.5 0.5),fade=t=out:st=12.0:d=0.8,format=yuv420p[c];
    [a][b]xfade=transition=fade:duration=$X:offset=9.84[ab];
    [ab][c]xfade=transition=fade:duration=$X:offset=20.44,format=yuv420p[v]" \
  -map '[v]' -an -c:v libx264 -preset slow -crf 17 -x264-params aq-mode=3 -maxrate 8M -bufsize 16M \
  -profile:v high -pix_fmt yuv420p -movflags +faststart -map_metadata -1 "$OUT"
ffprobe -v error -show_entries format=duration,bit_rate -of compact "$OUT"
