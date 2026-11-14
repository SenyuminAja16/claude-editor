"""Generate one voiceover file per scene with Edge TTS, plus word timings.

Usage: python tools/tts.py            (reads script.json, writes assets/vo/*.mp3 + assets/vo/words.json)
"""
import asyncio, json, pathlib, re
import edge_tts

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "vo"


async def one(scene, voice, rate):
    comm = edge_tts.Communicate(scene["vo"], voice, rate=rate, boundary="WordBoundary")
    audio, words = bytearray(), []
    async for chunk in comm.stream():
        if chunk["type"] == "audio":
            audio += chunk["data"]
        elif chunk["type"] == "WordBoundary":
            start = chunk["offset"] / 1e7
            words.append({"text": chunk["text"], "start": round(start, 3),
                          "end": round(start + chunk["duration"] / 1e7, 3)})
    (OUT / f"{scene['id']}.mp3").write_bytes(audio)
    # Edge TTS returns words without punctuation; re-attach it from the script text by position.
    tokens = re.findall(r"\S+", scene["vo"])
    if len(tokens) == len(words):
        for w, t in zip(words, tokens):
            w["text"] = t
    else:
        print(f"warning {scene['id']}: {len(tokens)} tokens vs {len(words)} boundaries")
    return words


async def main():
    cfg = json.loads((ROOT / "script.json").read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    import sys
    only = set(sys.argv[1:])            # e.g. `tts.py s5` regenerates just that scene
    wpath = OUT / "words.json"
    result = json.loads(wpath.read_text()) if (only and wpath.exists()) else {}
    for s in cfg["scenes"]:
        if only and s["id"] not in only:
            continue
        result[s["id"]] = await one(s, cfg["voice"], cfg["rate"])
        w = result[s["id"]]
        print(s["id"], len(w), "words, last ends", w[-1]["end"] if w else None)
    (OUT / "words.json").write_text(json.dumps(result, ensure_ascii=False, indent=1))


asyncio.run(main())
