"""SIGAP: naskah.json -> audio/NN.mp3 (ElevenLabs) + gabungan pratinjau. Cache per teks di raw/."""
import base64, hashlib, json, os, pathlib, subprocess, sys, urllib.request, urllib.error
d = pathlib.Path(sys.argv[1]); cfg = json.loads((d / "naskah.json").read_text()); s = cfg["suara"]
k = os.environ.get("ELEVENLABS_API_KEY")
if not k:
    for l in (pathlib.Path.home() / ".config/elevenlabs/env").read_text().splitlines():
        if l.startswith("ELEVENLABS_API_KEY="): k = l.split("=", 1)[1].strip().strip("'\"")
raw = d / "raw"; raw.mkdir(exist_ok=True); out = d / "audio"; out.mkdir(exist_ok=True)
for a in cfg["adegan"]:
    body = {"text": f"{a['nada']} {a['teks']}", "model_id": s["model"], "language_code": "id", "seed": s["seed"],
            "voice_settings": {"stability": s["stability"], "similarity_boost": s["similarity"], "speed": s["speed"]}}
    h = hashlib.sha1(json.dumps([body, s["voice_id"]], sort_keys=True).encode()).hexdigest()[:12]
    p = raw / f"{a['no']}-{h}.mp3"
    if not p.exists():
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{s['voice_id']}?output_format=mp3_44100_128",
            data=json.dumps(body).encode(), headers={"xi-api-key": k, "Content-Type": "application/json", "User-Agent": "claude-editor-tts/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r: p.write_bytes(r.read())
        except urllib.error.HTTPError as e: sys.exit(f"{a['no']}: ElevenLabs {e.code} {e.read()[:300]!r}")
    # rapikan hening di awal/akhir, sisakan sedikit
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(p), "-af",
        "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,adelay=150,apad=pad_dur=0.3",
        "-b:a", "192k", str(out / f"{a['no']}.mp3")], check=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out / f"{a['no']}.mp3")], capture_output=True, text=True).stdout)
    print(f"{a['no']} {a['judul']:<38} {dur:5.1f} dtk  {len(a['teks'].split())} kata")
