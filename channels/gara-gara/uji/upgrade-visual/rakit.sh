#!/usr/bin/env bash
# Rakit frame uji upgrade visual + SFX (tanpa musik, tanpa ducking) → uji-upgrade-visual.mp4 (1080x1920, 30 fps)
set -euo pipefail
R=$(cd "$(dirname "$0")/../../../.." && pwd)
F=$R/tools/.cache/b3d/uji-upgrade-visual
S=$R/library/sfx
OUT=$(dirname "$0")/uji-upgrade-visual.mp4
ffmpeg -y -loglevel error -framerate 30 -i "$F/f_%04d.png" \
  -i "$S/crowd-square-fs640625.mp3" -i "$S/wind-gusty-fs454369.mp3" -i "$S/chicken-cluck-fs155145.mp3" \
  -i "$S/motorcycle-pass-fs251965.mp3" -i "$S/window-rattle-fs104347.mp3" -i "$S/metal-creak-fs552026.mp3" \
  -filter_complex "\
[0:v]scale=1080:1920:flags=lanczos,format=yuv420p[v];\
[1:a]atrim=0:12.5,volume=-14dB,afade=t=in:d=0.5[a1];\
[2:a]atrim=0:12.5,volume=-20dB[a2];\
[3:a]atrim=2:5,asetpts=PTS-STARTPTS,volume=-18dB,afade=t=out:st=2.5:d=0.5[a3];\
[4:a]atrim=1:7,asetpts=PTS-STARTPTS,volume=-12dB,afade=t=in:d=0.4,afade=t=out:st=5.2:d=0.8,adelay=3300:all=1[a4];\
[5:a]atrim=0:1.4,asetpts=PTS-STARTPTS,volume=-4dB,afade=t=out:st=1.0:d=0.4,adelay=7700:all=1[a5];\
[6:a]atrim=0:1.6,asetpts=PTS-STARTPTS,volume=-10dB,afade=t=out:st=1.2:d=0.4,adelay=7750:all=1[a6];\
[a1][a2][a3][a4][a5][a6]amix=inputs=6:normalize=0,atrim=0:12.5,afade=t=out:st=12.0:d=0.5[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -movflags +faststart "$OUT"
echo "SELESAI $OUT"
