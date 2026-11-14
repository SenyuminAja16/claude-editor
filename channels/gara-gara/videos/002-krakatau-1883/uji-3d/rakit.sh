#!/usr/bin/env bash
# Rakit uji 3D: frame Blender + overlay + suara (narasi sementara, suasana, petir; tanpa musik) → uji-loudon.mp4
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd)
SX=/home/ahmad-mafaza-afnani/Documents/claude-editor/library/sfx
FR=${1:-/tmp/claude-1000/-home-ahmad-mafaza-afnani-Documents-claude-editor/dd5c2d85-b38b-4bdd-950c-eb185fe6f6f8/scratchpad/b3d/out/frames}
OV=$H/ov; python3 "$H/overlay.py" "$OV"
D=20.5
# kata kunci: (mulai, selesai) detik, dari narasi.srt + 0,5 dtk
T=("1.0 3.4" "4.6 7.8" "8.9 10.4" "11.6 14.6" "15.4 17.2" "17.3 20.0")
VF="[0:v]fade=t=in:st=0:d=0.6,fade=t=out:st=19.9:d=0.6[v0];[v0][1:v]overlay=enable='between(t,0.4,20.5)'[v1]"
last=v1
for i in 0 1 2 3 4 5; do
  set -- ${T[$i]}
  VF="$VF;[$last][$((i+2)):v]overlay=enable='between(t,$1,$2)'[w$i]"; last=w$i
done
th(){ # th <puncak_dalam_file> <detik_tujuan> <volume>
  echo "[t]atrim=start=$(python3 -c "print(max(0,$1-0.35))"):duration=3.6,asetpts=PTS-STARTPTS,afade=t=out:st=2.4:d=1.2,volume=$3,adelay=$(python3 -c "print(int(($2-0.05)*1000))")|$(python3 -c "print(int(($2-0.05)*1000))")"
}
A="[8:a]adelay=500|500,volume=1.0[n];"
A+="[9:a]atrim=start=20:duration=$D,asetpts=PTS-STARTPTS,volume='if(lt(t,3.4),0.55,0.3)':eval=frame[wv];"
A+="[10:a]aloop=loop=-1:size=2e6,atrim=duration=$D,asetpts=PTS-STARTPTS,volume='if(lt(t,3.4),0.25,0.6)':eval=frame[rn];"
A+="[11:a]asplit=7[t1][t2][t3][t4][t5][t6][t7];"
i=0
for spec in "2.9 1.2 0.3" "9.5 12.9 0.45" "9.5 14.1 0.4" "14.6 15.3 1.0" "20.3 17.2 0.9" "14.6 18.1 0.75" "2.9 19.2 0.85"; do
  i=$((i+1)); A+="$(th $spec | sed "s/^\[t\]/[t$i]/")[th$i];"
done
A+="[n][wv][rn][th1][th2][th3][th4][th5][th6][th7]amix=inputs=10:normalize=0:duration=first,apad=whole_dur=$D,atrim=duration=$D,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
ffmpeg -v error -y -framerate 24 -start_number 1 -i "$FR/f_%04d.png" \
  -i "$OV/hud.png" -i "$OV/kata0.png" -i "$OV/kata1.png" -i "$OV/kata2.png" -i "$OV/kata3.png" -i "$OV/kata4.png" -i "$OV/kata5.png" \
  -i "$H/narasi.mp3" -i "$SX/ocean-waves-fs164767.mp3" -i "$SX/rain-fs188655.mp3" -i "$SX/thunder-storm-fs238563.mp3" \
  -filter_complex "$VF;$A" -map "[$last]" -map "[a]" -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -t $D "$H/uji-loudon.mp4"
echo "selesai: $H/uji-loudon.mp4"
