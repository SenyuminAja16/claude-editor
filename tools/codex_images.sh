#!/usr/bin/env bash
# Minta Codex (image generation) membuat ilustrasi dari <dir>/prompt.md; gambar disimpan di <dir>.
# Pakai: tools/codex_images.sh channels/<pilar>/<channel>/brand/artifacts/codex [dir lain ...]   (paralel)
# Catatan: stdin wajib ditutup (< /dev/null). Tanpa itu `codex exec` di latar belakang menunggu stdin selamanya
# ("Reading additional input from stdin...") — terjadi 2026-11-08.
set -u
for d in "$@"; do
  ( codex exec --skip-git-repo-check -s workspace-write -C "$d" --add-dir "$HOME/.codex/generated_images" \
      -o "$d/codex-last.txt" "$(cat "$d/prompt.md")" < /dev/null > "$d/codex.log" 2>&1
    echo "exit $?" >> "$d/codex.log"; echo "$d: $(ls "$d"/*.png 2>/dev/null | wc -l) png" ) &
done
wait
