"""Edge TTS per scene per voice-set + word timings.
Usage: tools/.venv/bin/python tools/hf/tts.py <composition-dir> [id|en|id-ardi ...]  -> assets/vo/<set>/<scene>.mp3 + words.json
A set whose name starts with 'id' speaks the 'id' text. Scenes are cached: unchanged text+voice is not re-synthesised."""
import asyncio, json, pathlib, re, sys
import edge_tts
ROOT = pathlib.Path(sys.argv[1]).resolve()

async def one(text, voice, rate, out, say=None):
    for k in range(5):
        try:
            return await _one(text, voice, rate, out, say)
        except edge_tts.exceptions.NoAudioReceived:
            print(f'  retry {out.name}'); await asyncio.sleep(2 + k * 2)
    raise SystemExit(f'TTS failed: {out}')

async def _one(text, voice, rate, out, say=None):
    comm = edge_tts.Communicate(say or text, voice, rate=rate, boundary="WordBoundary")
    audio, words = bytearray(), []
    async for ch in comm.stream():
        if ch["type"] == "audio": audio += ch["data"]
        elif ch["type"] == "WordBoundary":
            s = ch["offset"] / 1e7
            words.append({"text": ch["text"], "start": round(s, 3), "end": round(s + ch["duration"] / 1e7, 3)})
    out.write_bytes(audio)
    toks = re.findall(r"\S+", text)
    if len(toks) == len(words):
        for w, t in zip(words, toks): w["text"] = t
    elif words:
        # spoken text differs from caption text (numbers spelled out): spread caption tokens
        # over the spoken span by character weight, keeping pauses at sentence punctuation small.
        t0, t1 = words[0]["start"], words[-1]["end"]
        wts = [len(t) + 2 for t in toks]; tot = sum(wts); acc = t0; words = []
        for t, w in zip(toks, wts):
            d = (t1 - t0) * w / tot
            words.append({"text": t, "start": round(acc, 3), "end": round(acc + d * 0.92, 3)}); acc += d
        print(f"  note {out.name}: say-text differs, {len(toks)} caption tokens spread")
    return words

async def main():
    cfg = json.loads((ROOT / "script.json").read_text())
    sets = sys.argv[2:] or list(cfg["voices"])
    for vs in sets:
        v = cfg["voices"][vs]; lang = "id" if vs.startswith("id") else "en"
        d = ROOT / "assets" / "vo" / vs; d.mkdir(parents=True, exist_ok=True)
        res, cache_f = {}, d / "cache.json"
        old = json.loads((d / "words.json").read_text()) if (d / "words.json").exists() else {}
        cache = json.loads(cache_f.read_text()) if cache_f.exists() else {}
        new_cache = {}
        for s in cfg["scenes"]:
            if s.get("lang", lang) != lang or not s.get("vo", {}).get(lang): continue
            key = json.dumps([s["vo"][lang], s.get("say", {}).get(lang), v["voice"], v["rate"]], ensure_ascii=False)
            mp3 = d / f"{s['id']}.mp3"
            if cache.get(s["id"]) == key and s["id"] in old and mp3.exists():
                res[s["id"]] = old[s["id"]]
            else:
                print(f"  tts {vs}/{s['id']}")
                res[s["id"]] = await one(s["vo"][lang], v["voice"], v["rate"], mp3, s.get("say", {}).get(lang))
            new_cache[s["id"]] = key
        (d / "words.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
        cache_f.write_text(json.dumps(new_cache, ensure_ascii=False, indent=1))
        tot = sum(w[-1]["end"] for w in res.values())
        print(vs, v["voice"], f"speech {tot:.1f}s")

asyncio.run(main())
