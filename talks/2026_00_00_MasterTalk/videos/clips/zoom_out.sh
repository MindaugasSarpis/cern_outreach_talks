#!/usr/bin/env bash
# act1_zoom_out.mp4's raw: the owner's SpaceEngine zoom (spaceengine/nftmc_zoom.mp4, 1080p60 HEVC) from 0 to
# 253.45 s as one cut (frames 0-15206; the last is source 253.433 s, public/figures/act1_web_last.jpg), video only
# from the source, its audio the hum of zoom_hum_out.py. No metadata, no timecode track. The web copy is then
# `slidev-videos encode --only act1_zoom_out.mp4` (profile high-motion: H.264 high, at most 8 Mbit/s, -16 LUFS,
# faststart).
#
# Provenance: new 4 Dec 2026; the ffmpeg line is notes/storyboard-v2.md's ("The clips"), with -frames:v to make
# the frame count exact.
#
# From the worktree root, in the render slot (OUT defaults to the worktree's raw dir; on 4 Dec it went to the main
# checkout's raw bank, symlinked from the worktree's videos/raw/):
#   pnpm talk render -- bash -c 'cd talks/2026_00_00_MasterTalk && bash videos/clips/zoom_out.sh [OUT]' 
set -euo pipefail
RAW=../../videos/raw
SRC=$RAW/spaceengine/nftmc_zoom.mp4
OUT=${1:-$RAW/act1_zoom_out.mp4}
HUM=$(mktemp --suffix=.wav)
trap 'rm -f "$HUM"' EXIT
python3 -I videos/clips/zoom_hum_out.py "$HUM" "$RAW/spaceengine/nftmc_zoom.motion.npy"
ffmpeg -v error -stats -y -i "$SRC" -i "$HUM" -t 253.45 -frames:v 15207 \
  -map 0:v:0 -map 1:a:0 -map_metadata -1 -map_chapters -1 -write_tmcd 0 \
  -c:v libx264 -preset slow -crf 14 -profile:v high -pix_fmt yuv420p \
  -c:a aac -b:a 256k -movflags +faststart "$OUT"
ffprobe -v error -show_entries format=duration,size:stream=codec_name,nb_frames,r_frame_rate "$OUT"
