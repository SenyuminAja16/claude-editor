#!/usr/bin/env bash
# Produksi satu atau beberapa video (batch) dengan satu perintah.
#
#   tools/produce.sh [opsi] <folder-video> [<folder-video> ...]
#
# Opsi:
#   --langs "id en"   bahasa yang dibuat (default: meta.json "bahasa" video itu; video lama tanpa kunci = id en)
#   --preview         hanya TTS + build + check + lembar kontak (tanpa render). Untuk review cepat.
#   --animatic        seperti --preview tapi tanpa TTS (durasi dari "dur" di script.json). Untuk storyboard.
#   --no-pack         lewati paket upload
#   --force           tetap jalan walau cek GAGAL (naskah, kepatuhan, variasi, duplikat, sumber)
#
# Langkah per video: cek naskah + kepatuhan → TTS (cache) → tekstur globe → script.<lang>.md → build → hyperframes check →
#   lembar kontak renders/<ep>-<lang>.sheet.jpg → render → loudnorm −14 LUFS → QA → final/<channel>/ (upload_pack).
# Log: renders/produce.log. Berhenti di video yang gagal, lanjut ke video berikutnya.
set -uo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
HF="npx --yes hyperframes@0.9.19"
PY="$REPO/tools/.venv/bin/python"
LANGS=""; MODE=full; PACK=1; FORCE=0; VIDS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --langs) LANGS="$2"; shift 2;;
    --preview) MODE=preview; shift;;
    --animatic) MODE=animatic; shift;;
    --no-pack) PACK=0; shift;;
    --force) FORCE=1; shift;;
    -h|--help) sed -n 2,16p "$0"; exit 0;;
    *) VIDS+=("$(cd "$1" && pwd)"); shift;;
  esac
done
[ ${#VIDS[@]} -gt 0 ] || { sed -n 2,16p "$0"; exit 1; }
LANGS_ARG="$LANGS"
[ -x "$PY" ] || { python3 -m venv "$REPO/tools/.venv" && "$PY" -m pip -q install edge-tts pillow; }

produce_one() {
  local V="$1" C="$1/composition"
  local LANGS="$LANGS_ARG"
  [ -n "$LANGS" ] || LANGS=$(python3 -c "import json;print(' '.join(json.load(open('$V/meta.json')).get('bahasa',['id','en'])))")
  local EP; EP=$(python3 -c "import json;print(json.load(open('$C/script.json'))['episode'])")
  mkdir -p "$V/renders"
  echo "=== $(basename "$V") ($MODE, $LANGS)"
  # gerbang naskah & kepatuhan SEBELUM TTS (hemat kredit TTS): renders/naskah.md, renders/kepatuhan.md
  local GATE=0
  python3 "$REPO/tools/cek_naskah.py" "$V" --strict > /dev/null || GATE=1
  grep -E "GAGAL|PERINGATAN" "$V/renders/naskah.md" | sed 's/^/  naskah: /'
  python3 "$REPO/tools/cek_kepatuhan.py" "$V" --strict $([ "$MODE" = full ] && echo --final) > /dev/null || GATE=1
  grep -E "GAGAL|PERINGATAN" "$V/renders/kepatuhan.md" | sed 's/^/  kepatuhan: /'
  if [ $GATE = 1 ] && [ "$MODE" != animatic ] && [ $FORCE = 0 ]; then
    echo "  cek naskah/kepatuhan GAGAL → TTS & render dibatalkan (renders/naskah.md, kepatuhan.md). Perbaiki atau pakai --force."; return 1
  fi
  if [ "$MODE" != animatic ]; then
    local SETS; SETS=$(python3 -c "
import json; c=json.load(open('$C/script.json')); L='$LANGS'.split()
s=[]
if 'id' in L: s.append(c.get('default_voice',{}).get('id') or next(k for k in c['voices'] if k.startswith('id')))
if 'en' in L: s.append('en')
print(' '.join(s))")
    "$PY" "$REPO/tools/hf/tts.py" "$C" $SETS || return 1
  fi
  if grep -q '"type": *"globe"' "$C/script.json" && [ ! -f "$C/assets/globe-texture.png" -o "$C/script.json" -nt "$C/assets/globe-texture.png" ]; then
    "$PY" "$REPO/tools/hf/globe_texture.py" "$C" >/dev/null || return 1
  fi
  for L in $LANGS; do
    python3 "$REPO/tools/hf/build.py" "$C" "$L" --quiet || return 1
    (cd "$C" && $HF check --json > "$V/renders/check-$L.json" 2>/dev/null)
    python3 - "$V/renders/check-$L.json" "$L" <<'PY' || return 1
import json, sys
t = open(sys.argv[1]).read(); d = json.loads(t[t.find("{"):])
errs = sum(v.get("errorCount", 0) for v in d.values() if isinstance(v, dict))
warn = sum(v.get("warningCount", 0) for v in d.values() if isinstance(v, dict))
print(f"  check {sys.argv[2]}: {errs} error, {warn} warning")
sys.exit(1 if errs else 0)
PY
    python3 "$REPO/tools/hf/sheet.py" "$C" "$L" "$V/renders/$EP-$L.sheet.jpg" >/dev/null && echo "  sheet renders/$EP-$L.sheet.jpg"
  done
  python3 "$REPO/tools/hf/script_md.py" "$V" >/dev/null
  local VAR=0
  python3 "$REPO/tools/hf/variasi.py" "$V" --strict > /dev/null || VAR=1
  grep -E "GAGAL|PERINGATAN" "$V/renders/variasi.md" | sed 's/^/  variasi: /'
  python3 "$REPO/tools/cek_duplikat.py" "$V" --strict > /dev/null || VAR=1
  grep -E "GAGAL|PERINGATAN" "$V/renders/duplikat.md" | sed 's/^/  duplikat: /'
  [ "$MODE" = full ] || return 0
  python3 "$REPO/tools/cek_sumber.py" "$V" --strict --final > /dev/null || VAR=1
  grep -E "GAGAL|PERINGATAN" "$V/renders/sumber.md" | sed 's/^/  sumber: /'
  if [ $VAR = 1 ] && [ $FORCE = 0 ]; then echo "  cek variasi/duplikat/sumber GAGAL (renders/variasi.md, duplikat.md, sumber.md). Perbaiki atau pakai --force."; return 1; fi
  for L in $LANGS; do
    python3 "$REPO/tools/hf/build.py" "$C" "$L" --quiet || return 1
    (cd "$C" && $HF render -f 30 -q delivery --skill=hyperframes -o "$V/renders/$EP-$L.raw.mp4" 2>&1 | grep -E "rror" )
    [ -f "$V/renders/$EP-$L.raw.mp4" ] || { echo "  render $L gagal"; return 1; }
    ffmpeg -v error -y -i "$V/renders/$EP-$L.raw.mp4" -c:v copy -af loudnorm=I=-14:TP=-2.5:LRA=11 -ar 48000 -c:a aac -b:a 192k \
      -movflags +faststart "$V/renders/$EP-$L.mp4" && rm "$V/renders/$EP-$L.raw.mp4"
    python3 "$REPO/tools/qa_render.py" "$V/renders/$EP-$L.mp4" 2>&1 | grep -E "loudness |peak|duration|PASS|FAIL|WARN" | sed 's/^/  /'
  done
  [ $PACK = 1 ] && python3 "$REPO/tools/hf/upload_pack.py" "$V" $LANGS | sed 's/^/  /'
  return 0
}

FAILED=()
for V in "${VIDS[@]}"; do
  mkdir -p "$V/renders"
  if ! produce_one "$V" > >(tee -a "$V/renders/produce.log") 2>&1; then
    echo "  !! GAGAL: $(basename "$V")" | tee -a "$V/renders/produce.log"; FAILED+=("$(basename "$V")")
  fi
done
[ ${#FAILED[@]} -eq 0 ] && echo "selesai: ${#VIDS[@]} video" || { echo "gagal: ${FAILED[*]}"; exit 1; }
