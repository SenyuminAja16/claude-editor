"""Buat contoh suara ElevenLabs per channel → <channel>/<nama>.mp3 + index.html. Jalankan: python3 buat_contoh.py"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools/hf"))
sys.argv = [sys.argv[0], "."]  # tts.py membaca argv[1] saat diimpor
import importlib.util
spec = importlib.util.spec_from_file_location("tts", pathlib.Path(__file__).resolve().parents[2] / "tools/hf/tts.py")
src = spec.loader.get_source("tts").replace("asyncio.run(main())", "")
tts = {}; exec(compile(src, "tts.py", "exec"), tts)
HERE = pathlib.Path(__file__).resolve().parent
C = json.loads((HERE / "kandidat.json").read_text())
for ch, c in C.items():
    d = HERE / ch; d.mkdir(exist_ok=True)
    for v in c["voices"]:
        out = d / f"{v['name'].lower()}.mp3"
        if out.exists(): continue
        print("  ", ch, v["name"])
        tts["el_one"](c["text"], {"voice_id": v["id"], "model": "eleven_multilingual_v2", "speed": c.get("speed", 1.0)}, c["lang"], out)
rows = []
for ch, c in C.items():
    rows.append(f"<h2>{c['title']}</h2><p class=p>{c['persona']}</p><blockquote>{c['text']}</blockquote>")
    for v in c["voices"]:
        rows.append(f"<div class=v><b>{v['name']}</b> <span>{v['note']}</span><audio controls preload=none src='{ch}/{v['name'].lower()}.mp3'></audio></div>")
(HERE / "index.html").write_text("""<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Tes Suara ElevenLabs</title>
<style>body{font:16px system-ui;max-width:760px;margin:auto;padding:16px;background:#faf8f3;color:#222}h2{margin-top:2em;border-bottom:2px solid #ccc}
.p{color:#666;font-size:14px}blockquote{background:#fff;border-left:4px solid #c96;margin:0;padding:8px 12px;font-style:italic}
.v{background:#fff;margin:8px 0;padding:10px;border-radius:8px}.v span{color:#666;font-size:13px}audio{width:100%;margin-top:6px}</style>
<h1>Tes Suara ElevenLabs</h1><p>Model eleven_multilingual_v2. Kalimat sama per channel. Angka = pemakaian 1 tahun di Voice Library.</p>""" + "\n".join(rows))
print(" ", tts["el_quota"]())
