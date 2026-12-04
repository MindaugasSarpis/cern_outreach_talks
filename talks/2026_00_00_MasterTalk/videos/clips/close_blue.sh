#!/bin/bash
# The Close's clips without gold (4 Dec, decision 75): a 3D LUT moves saturated reds, oranges and yellows (hue 315-65 deg)
# to light blue (hue 218, value kept); the close only from 36 s (the flag stays), the thanks and the loop whole.
# Audio copied. Run from the talk dir: pnpm talk render -- bash videos/clips/close_blue.sh
set -euo pipefail
export PATH=$HOME/micromamba/envs/outreach_talks/bin:$PATH
R=$(cd "$(dirname "$0")/../../../.." && pwd)/videos/raw
O=$R   # the raw bank
LUT=${LUT:-/tmp/close_blue.cube}; python3 "$(dirname "$0")/close_blue_lut.py" "$LUT"
enc() { # in out enable_expr audio(yes/no)
  local VF="scale=in_color_matrix=bt709:out_color_matrix=bt709,format=gbrp,lut3d=file=$LUT:interp=tetrahedral:enable='$3',scale=in_color_matrix=bt709:out_color_matrix=bt709:out_range=tv,format=yuv420p"
  local A=(-c:a copy); [ "$4" = no ] && A=(-an)
  ffmpeg -v error -y -i $R/$1 -vf "$VF" -c:v libx264 -preset slow -crf 18 -maxrate 7500k -bufsize 15000k -aq-mode 3 \
    -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -g 50 "${A[@]}" -movflags +faststart $O/$2
  echo "done $2"
}
enc mt_close.mp4 mt_close_blue.mp4 'gte(t,36)' yes
enc mt_close_thanks.mp4 mt_close_thanks_blue.mp4 '1' yes
enc mt_close_loop.mp4 mt_close_loop_blue.mp4 '1' no
