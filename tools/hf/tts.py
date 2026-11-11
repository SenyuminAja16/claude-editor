"""TTS per scene per voice-set + word timings (Edge TTS or ElevenLabs).
Usage: tools/.venv/bin/python tools/hf/tts.py <composition-dir> [id|en|id-ardi ...]  -> assets/vo/<set>/<scene>.mp3 + words.json
A set whose name starts with 'id' speaks the 'id' text. Scenes are cached: unchanged text+voice settings are not re-synthesised.

Voice set in script.json → "voices":
  Edge (default):  {"voice": "id-ID-ArdiNeural", "rate": "+18%"}
  ElevenLabs:      {"engine": "elevenlabs", "voice_id": "<id>", "model": "eleven_multilingual_v2",
                    "speed": 1.1, "stability": 0.5, "similarity": 0.75, "style": 0.0, "context": true}
  "context": true → kalimat adegan sebelum/sesudah dikirim sebagai previous_text/next_text agar intonasi menyambung
  (tidak dipakai untuk eleven_v3, yang tidak mendukungnya; di v3 penekanan lewat tanda baca di "say").
  "ucapan": {"Om Apes": "Om A-pes"} → ejaan khusus TTS (juga dari channel.json → voice.ucapan); caption tetap teks asli.
  ElevenLabs key: env ELEVENLABS_API_KEY, else ~/.config/elevenlabs/env (line ELEVENLABS_API_KEY=...). Never in the repo."""
import asyncio, base64, json, os, pathlib, re, sys, time, urllib.error, urllib.request
ROOT = pathlib.Path(sys.argv[1]).resolve()
EL_URL = "https://api.elevenlabs.io/v1"
UA = "claude-editor-tts/1.0"


def ucapan_map(v):
    """Kamus pengucapan: channel.json → voice.ucapan (mis. {"Om Apes": "Om A-pes"}) + script.json voices.<set>.ucapan.
    Dipakai hanya di teks yang dikirim ke TTS; caption tetap tulisan aslinya (2026-11-11: "Om Apes" terbaca Inggris)."""
    m = {}
    meta = ROOT.parent / "meta.json"
    if meta.exists():
        for slug in json.loads(meta.read_text()).get("channels", {}):
            cj = ROOT.parents[2] / slug / "channel.json"
            if cj.exists():
                m.update(json.loads(cj.read_text()).get("voice", {}).get("ucapan", {}))
    m.update(v.get("ucapan", {}))
    return m


def ucap(t, m):
    for a, b in m.items():
        t = re.sub(rf"(?<!\w){re.escape(a)}(?!\w)", b, t)
    return t


def _nrm(t):
    return re.sub(r"[^0-9a-zà-ÿ]", "", t.lower())


def _spread(toks, ws):
    """Bagi rentang waktu kata-kata ucapan `ws` ke token tampilan `toks` menurut panjang huruf."""
    t0, t1 = ws[0]["start"], ws[-1]["end"]
    wts = [len(t) + 2 for t in toks]; tot = sum(wts); acc = t0; out = []
    for t, w in zip(toks, wts):
        d = (t1 - t0) * w / tot
        out.append({"text": t, "start": round(acc, 3), "end": round(acc + d * 0.92, 3)}); acc += d
    return out


def caption_words(text, words):
    """Map engine word timings onto the caption tokens of `text` (the shown text).
    Teks ucapan beda (angka dieja, singkatan "pe em ka"): token yang sama dengan kata ucapan memakai waktunya sendiri;
    hanya token yang beda (mis. "2022," ↔ "dua ribu dua puluh dua,") memakai rentang kata-kata ucapan penggantinya.
    (Dulu seluruh kalimat dibagi rata per huruf → subtitle telat sebelum angka; pemilik 2026-11-09 "subtitle agak terlambat".)"""
    toks = re.findall(r"\S+", text)
    if len(toks) == len(words):
        for w, t in zip(words, toks): w["text"] = t
        return words, False
    if not words: return words, False
    tn, wn = [_nrm(t) for t in toks], [_nrm(w["text"]) for w in words]
    out, i, j = [], 0, 0
    while i < len(toks):
        if j < len(words) and tn[i] and tn[i] == wn[j]:
            out.append({"text": toks[i], "start": words[j]["start"], "end": words[j]["end"]}); i += 1; j += 1; continue
        # cari pasangan berikutnya (token i2 == kata j2) sebagai jangkar
        anchor = next(((i2, j2) for i2 in range(i + 1, len(toks)) if tn[i2]
                       for j2 in range(j + 1, len(words)) if wn[j2] == tn[i2]), None)
        i2, j2 = anchor if anchor else (len(toks), len(words))
        if j2 <= j:  # tak ada kata ucapan tersisa untuk token ini: tempel di ujung kata terakhir
            last = out[-1]["end"] if out else words[0]["start"]
            out += [{"text": t, "start": last, "end": last} for t in toks[i:i2]]
        else:
            out += _spread(toks[i:i2], words[j:j2])
        i, j = i2, j2
    return out, True


# ---------- Edge TTS ----------
async def edge_one(text, v, out, say=None):
    import edge_tts
    for k in range(5):
        try:
            comm = edge_tts.Communicate(say or text, v["voice"], rate=v.get("rate", "+0%"), boundary="WordBoundary")
            audio, words = bytearray(), []
            async for ch in comm.stream():
                if ch["type"] == "audio": audio += ch["data"]
                elif ch["type"] == "WordBoundary":
                    s = ch["offset"] / 1e7
                    words.append({"text": ch["text"], "start": round(s, 3), "end": round(s + ch["duration"] / 1e7, 3)})
            out.write_bytes(audio)
            return words
        except edge_tts.exceptions.NoAudioReceived:
            print(f'  retry {out.name}'); await asyncio.sleep(2 + k * 2)
    raise SystemExit(f'TTS failed: {out}')


# ---------- ElevenLabs ----------
def el_key():
    k = os.environ.get("ELEVENLABS_API_KEY")
    f = pathlib.Path.home() / ".config/elevenlabs/env"
    if not k and f.exists():
        for line in f.read_text().splitlines():
            if line.startswith("ELEVENLABS_API_KEY="): k = line.split("=", 1)[1].strip().strip("'\"")
    if not k: raise SystemExit("ElevenLabs: API key tidak ada (env ELEVENLABS_API_KEY atau ~/.config/elevenlabs/env)")
    return k


def el_words(al):
    """Character alignment → word timings (split on whitespace)."""
    words, cur = [], None
    for c, s, e in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if c.isspace():
            if cur: words.append(cur); cur = None
            continue
        if cur is None: cur = {"text": "", "start": round(s, 3), "end": round(e, 3)}
        cur["text"] += c; cur["end"] = round(e, 3)
    if cur: words.append(cur)
    return words


def el_one(text, v, lang, out, say=None, ctx=(None, None)):
    body = {"text": say or text, "model_id": v.get("model", "eleven_multilingual_v2"),
            "voice_settings": {"stability": v.get("stability", 0.5), "similarity_boost": v.get("similarity", 0.75),
                               "style": v.get("style", 0.0), "use_speaker_boost": True, "speed": v.get("speed", 1.0)}}
    if ctx[0]: body["previous_text"] = ctx[0]
    if ctx[1]: body["next_text"] = ctx[1]
    if v.get("language_code", True): body["language_code"] = lang  # some models reject it → set "language_code": false
    req = urllib.request.Request(f"{EL_URL}/text-to-speech/{v['voice_id']}/with-timestamps?output_format=mp3_44100_128",
                                 data=json.dumps(body).encode(), method="POST",
                                 headers={"xi-api-key": el_key(), "Content-Type": "application/json", "User-Agent": UA})
    for k in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r: d = json.load(r)
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:400]
            if e.code in (429, 500, 502, 503) and k < 3:
                print(f"  retry {out.name} ({e.code})"); time.sleep(3 + k * 4); continue
            raise SystemExit(f"ElevenLabs {e.code} untuk {out.name}: {msg}")
    out.write_bytes(base64.b64decode(d["audio_base64"]))
    return el_words(d.get("alignment") or d.get("normalized_alignment"))


def el_quota():
    try:
        req = urllib.request.Request(f"{EL_URL}/user/subscription", headers={"xi-api-key": el_key(), "User-Agent": UA})
        with urllib.request.urlopen(req, timeout=20) as r: d = json.load(r)
        return f"kuota ElevenLabs ({d['tier']}): {d['character_count']}/{d['character_limit']} karakter terpakai"
    except Exception as e:
        return f"kuota ElevenLabs: tidak terbaca ({e})"


VO_LUFS = -17.0  # level narasi Edge (acuan saat music_vol 0.16 disetel); semua suara disamakan ke sini


def normalize(mp3):
    """Samakan kerasnya narasi ke VO_LUFS (gain + limiter -1.5 dBTP). Durasi & timing kata tidak berubah."""
    import subprocess
    o = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mp3), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    try:
        i = float(json.loads(o[o.rfind("{"):o.rfind("}") + 1])["input_i"])
    except (ValueError, KeyError):
        return
    if i == float("-inf") or abs(i - VO_LUFS) < 0.5: return
    tmp = mp3.with_suffix(".norm.mp3")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-af", f"volume={VO_LUFS - i:.2f}dB,alimiter=limit=0.84:level=false",
                    "-c:a", "libmp3lame", "-b:a", "128k", "-ar", "44100", str(tmp)], check=True)
    tmp.replace(mp3)


def voice_key(v):
    if v.get("engine") == "elevenlabs":
        return ["elevenlabs", v["voice_id"], v.get("model", "eleven_multilingual_v2"), v.get("speed", 1.0),
                v.get("stability", 0.5), v.get("similarity", 0.75), v.get("style", 0.0), f"norm{VO_LUFS:g}"] + ([v["language_code"]] if v.get("language_code") else []) + \
               (["ctx"] if uses_ctx(v) else [])
    return [v["voice"], v.get("rate"), f"norm{VO_LUFS:g}"]


def uses_ctx(v):
    return v.get("engine") == "elevenlabs" and v.get("context") and "v3" not in v.get("model", "")


async def main():
    cfg = json.loads((ROOT / "script.json").read_text())
    sets = sys.argv[2:] or list(cfg["voices"])
    used_el = False
    for vs in sets:
        v = cfg["voices"][vs]; lang = "id" if vs.startswith("id") else "en"
        el = v.get("engine") == "elevenlabs"; used_el |= el
        d = ROOT / "assets" / "vo" / vs; d.mkdir(parents=True, exist_ok=True)
        res, cache_f = {}, d / "cache.json"
        old = json.loads((d / "words.json").read_text()) if (d / "words.json").exists() else {}
        raw_f = d / "words_raw.json"
        raws = json.loads(raw_f.read_text()) if raw_f.exists() else {}
        new_raws = {}
        cache = json.loads(cache_f.read_text()) if cache_f.exists() else {}
        new_cache, chars = {}, 0
        by_id = {s["id"]: s for s in cfg["scenes"] if s.get("lang", lang) == lang and s.get("vo", {}).get(lang)}
        seq = [by_id[i] for i in cfg.get("order", {}).get(lang, list(by_id)) if i in by_id]   # urutan tayang (untuk konteks)
        UM = ucapan_map(v)
        spoken = [ucap(s.get("say", {}).get(lang) or s["vo"][lang], UM) for s in seq]
        for n, s in enumerate(seq):
            text, say = s["vo"][lang], s.get("say", {}).get(lang)
            if UM and ucap(say or text, UM) != (say or text):
                say = ucap(say or text, UM)
            ctx = (spoken[n - 1] if n else None, spoken[n + 1] if n + 1 < len(seq) else None) if uses_ctx(v) else (None, None)
            key = json.dumps([text, say, *voice_key(v)] + (list(ctx) if uses_ctx(v) else []), ensure_ascii=False)   # tanpa konteks: kunci lama tetap
            mp3 = d / f"{s['id']}.mp3"
            if cache.get(s["id"]) == key and s["id"] in old and mp3.exists():
                if s["id"] in raws:   # petakan ulang dari waktu mentah (algoritme caption bisa berubah)
                    new_raws[s["id"]] = raws[s["id"]]
                    res[s["id"]], _ = caption_words(text, json.loads(json.dumps(raws[s["id"]])))
                else:
                    res[s["id"]] = old[s["id"]]
            else:
                print(f"  tts {vs}/{s['id']}" + (" (elevenlabs)" if el else ""))
                raw = el_one(text, v, lang, mp3, say, ctx) if el else await edge_one(text, v, mp3, say)
                normalize(mp3)
                chars += len(say or text)
                new_raws[s["id"]] = json.loads(json.dumps(raw))
                res[s["id"]], spread = caption_words(text, raw)
                if spread: print(f"  note {mp3.name}: say-text differs, caption tokens spread")
            new_cache[s["id"]] = key
        (d / "words.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
        cache_f.write_text(json.dumps(new_cache, ensure_ascii=False, indent=1))
        raw_f.write_text(json.dumps(new_raws, ensure_ascii=False, indent=1))
        tot = sum(w[-1]["end"] for w in res.values() if w)
        print(vs, v.get("voice_id") if el else v["voice"], f"speech {tot:.1f}s", f"(baru {chars} karakter)" if el else "")
    if used_el: print(" ", el_quota())

asyncio.run(main())
