#!/usr/bin/env python3
"""Paket upload per channel: final/<channel>/{video.mp4, captions.srt, thumbnail.jpg, upload.md}.

Usage: python3 tools/hf/upload_pack.py <video-dir> [id en]
- video.mp4    : renders/<ep>-<lang>.mp4 di-encode ulang H.264 (CRF 20, maks 12 Mbps, 30 fps, faststart) agar
                 ukuran wajar untuk 4 platform (kulit doodle EN menghasilkan file besar karena garis bergetar).
- captions.srt : dari composition/build-<lang>.json (kelompok caption yang sama dengan yang tampil di video).
- thumbnail.jpg: frame dari meta.json "thumb_at": {"id": dtk, "en": dtk}; default akhir adegan pertama.
- upload.md    : judul, deskripsi, hashtag, catatan per platform. Diisi otomatis lalu DICEK pemilik.
Tidak mengunggah apa pun.
"""
import json, pathlib, re, subprocess, sys

vid = pathlib.Path(sys.argv[1]).resolve()
langs = sys.argv[2:] or ["id", "en"]
comp = vid / "composition"
cfg = json.loads((comp / "script.json").read_text())
meta = json.loads((vid / "meta.json").read_text())
ep = cfg["episode"]
pilar = vid.parents[1]
chans = {c["language"]: c for c in (json.loads(p.read_text()) for p in pilar.glob("*/channel.json"))}
country = cfg.get("country", {})


def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"


def tag(s):
    return "#" + re.sub(r"[^0-9A-Za-z]", "", s.title() if " " in s else s).lower()


def sources():
    r = vid / "research.md"
    if not r.exists():
        return []
    urls = re.findall(r"https?://[^\s)>\]|]+", r.read_text())
    seen = []
    for u in urls:
        u = u.rstrip(".,;")
        if u not in seen:
            seen.append(u)
    return seen[:8]


for lang in langs:
    ch = chans[lang]
    src = vid / "renders" / f"{ep}-{lang}.mp4"
    if not src.exists():
        print(f"! {src.name} belum ada, lewati {lang}")
        continue
    out = vid / "final" / ch["slug"]
    out.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-c:v", "libx264", "-preset", "slow", "-crf", "20",
                    "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p", "-profile:v", "high", "-r", "30",
                    "-c:a", "copy", "-movflags", "+faststart", str(out / "video.mp4")], check=True)
    b = json.loads((comp / f"build-{lang}.json").read_text())
    (out / "captions.srt").write_text("\n".join(f"{i}\n{ts(c['start'])} --> {ts(c['end'])}\n{c['text']}\n"
                                                for i, c in enumerate(b["captions"], 1)))
    first = b["timing"][0]
    at = meta.get("thumb_at", {}).get(lang, round(first["start"] + first["dur"] * 0.85, 2))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", str(out / "video.mp4"), "-frames:v", "1", "-q:v", "2",
                    str(out / "thumbnail.jpg")], check=True)
    title = meta.get("title", {}).get(lang, "")
    hook = next((s["vo"][lang] for s in cfg["scenes"] if s["id"] == first["id"]), "")
    cname = country.get("name_" + lang, "")
    base = {"id": [tag(ch["name"]), tag(cname) if cname else "", "#faktaunik", "#faktadunia"],
            "en": [tag(ch["name"]), tag(cname) if cname else "", "#didyouknow", "#travelfacts"]}[lang]
    tags = meta.get("hashtags", {}).get(lang) or [t for t in base if t]
    srcs = sources()
    mb = (out / "video.mp4").stat().st_size / 1e6
    L = {"id": {"src": "Sumber", "note": "Catatan unggah", "ai": "Narasi memakai suara sintetis (TTS): ikuti label AI tiap platform."},
         "en": {"src": "Sources", "note": "Upload notes", "ai": "Narration uses a synthetic (TTS) voice: follow each platform's AI label rule."}}[lang]
    md = [f"# Upload — {ch['name']} ({ch['handle']}) · {meta['id']}", "",
          "> Dibuat otomatis oleh `tools/hf/upload_pack.py`. **Cek dan sunting sebelum unggah.**", "",
          f"- File: `video.mp4` ({mb:.1f} MB, {b['total']:.1f} dtk) · `captions.srt` · `thumbnail.jpg` (frame {at} dtk)",
          f"- Judul (≤ 60 karakter ideal): **{title}** ({len(title)} karakter)", "",
          "## YouTube Shorts", f"Judul: {title}", "", "Deskripsi:", "```", hook, "", " ".join(tags), "",
          f"{L['src']}:", *[f"- {u}" for u in srcs], "```", "",
          "## TikTok / Instagram Reels / Facebook Reels", "Caption:", "```", f"{hook} {' '.join(tags)}", "```", "",
          f"## {L['note']}",
          f"- {L['ai']}",
          "- Jadwal tidak bersamaan dengan channel saudara (lihat profile.md). Tanpa #fyp/#viral/#Shorts.",
          f"- Durasi {b['total']:.0f} dtk" + (" > 90 dtk: aman bila upload langsung di aplikasi/web Facebook; jangan pakai penjadwal pihak ketiga (API Reels FB maks. 90 dtk)." if b["total"] > 90 else "."),
          "- Setelah tayang: isi URL + tanggal di meta.json → channels." + ch["slug"] + ".uploads.", ""]
    (out / "upload.md").write_text("\n".join(md))
    print(f"{out.relative_to(vid)}: video.mp4 {mb:.1f} MB, {len(b['captions'])} caption, thumbnail @ {at}s")
