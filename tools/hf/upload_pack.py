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
    txt = r.read_text()
    txt = txt.split("## Dibuang")[0]          # hanya bagian Klaim (bukan sumber fakta yang dibuang)
    urls = re.findall(r"https?://[^\s)>\]|]+", txt)
    seen = []
    for u in urls:
        u = u.rstrip(".,;")
        if u not in seen:
            seen.append(u)
    return seen[:15]                         # semua sumber klaim (001 Finlandia: batas 8 memotong sumber UU LLAJ)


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
    caps = b["captions"]
    if b.get("format") == "16:9":   # video panjang: CC per frasa (≤ 84 huruf, putus di jeda > 0,6 dtk/titik), bukan potongan karaoke 2–3 kata
        caps, cur = [], None
        for c in b["captions"]:
            if cur and (len(cur["text"]) + len(c["text"]) < 84 and c["start"] - cur["end"] < 0.6 and not cur["text"].rstrip().endswith((".", "?", "!"))):
                cur["text"] += " " + c["text"]; cur["end"] = c["end"]
            else:
                cur = dict(c); caps.append(cur)
    (out / "captions.srt").write_text("\n".join(f"{i}\n{ts(c['start'])} --> {ts(c['end'])}\n{c['text']}\n"
                                                for i, c in enumerate(caps, 1)))
    first = b["timing"][0]
    at = meta.get("thumb_at", {}).get(lang, round(first["start"] + first["dur"] * 0.85, 2))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", str(out / "video.mp4"), "-frames:v", "1", "-q:v", "2",
                    str(out / "thumbnail.jpg")], check=True)
    title = meta.get("title", {}).get(lang, "")
    hook = next((s["vo"][lang] for s in cfg["scenes"] if s["id"] == first["id"]), "")
    # CTA bersuara outro = ajakan di caption + komentar sematan (guidelines/naskah-dan-hook.md)
    cta = next((s["vo"].get(lang, "") for s in cfg["scenes"] if s.get("klaim") == "cta" or s.get("beat") == "cta"), "")
    cname = country.get("name_" + lang, "")
    base = {"id": [tag(ch["name"]), tag(cname) if cname else "", "#faktaunik", "#faktadunia"],
            "en": [tag(ch["name"]), tag(cname) if cname else "", "#didyouknow", "#travelfacts"]}[lang]
    tags = meta.get("hashtags", {}).get(lang) or [t for t in base if t]
    srcs = sources()
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
    from foto_lisensi import kredit_lines   # kredit foto/video berlisensi (assets/foto/foto.json)
    fotos = kredit_lines(vid)
    mb = (out / "video.mp4").stat().st_size / 1e6
    L = {"id": {"src": "Sumber", "note": "Catatan unggah", "ai": "Narasi memakai suara sintetis (TTS): ikuti label AI tiap platform."},
         "en": {"src": "Sources", "note": "Upload notes", "ai": "Narration uses a synthetic (TTS) voice: follow each platform's AI label rule."}}[lang]
    # platform aktif dari channel.json → platforms (tanpa daftar = 4 platform); Turis Apes: YouTube + Facebook saja
    SOC = {"tiktok": "TikTok", "instagram": "Instagram Reels", "facebook": "Facebook Reels"}
    social = [k for k in SOC if k in (ch.get("platforms") or SOC)]
    WIDE = b.get("format") == "16:9"
    # caption Facebook: tanpa link, maks. 5 tagar (tips resmi Meta; reports/Monetisasi YouTube Facebook Turis Apes.md #14)
    nolink = lambda t: re.sub(r"\s*https?://\S+", "", t).strip()
    md = [f"# Upload — {ch['name']} ({ch['handle']}) · {meta['id']}", "",
          "> Dibuat otomatis oleh `tools/hf/upload_pack.py`. **Cek dan sunting sebelum unggah.**", "",
          f"- File: `video.mp4` ({mb:.1f} MB, {b['total']:.1f} dtk) · `captions.srt` · `thumbnail.jpg` (frame {at} dtk)",
          f"- Judul (≤ 60 karakter ideal): **{title}** ({len(title)} karakter)", "",
          "## YouTube" + (" (video panjang 16:9)" if WIDE else " Shorts"), f"Judul: {title}", "", "Deskripsi:", "```", hook, *(["", cta] if cta else []), "", " ".join(tags), "",
          f"{L['src']}:", *[f"- {u}" for u in srcs], *(["", "Foto/video:", *fotos] if fotos else []), "```", "",
          *(["## " + " / ".join(SOC[k] for k in social), "Caption:", "```", nolink(hook), *([nolink(cta)] if cta else []), " ".join(tags[:5]), "```",
             "> Facebook: tambah 1–2 kalimat penjelasan fakta (penonton FB lebih tua, profile.md).", ""] if social else []),
          *(["## Komentar sematan", "```", cta, "```", ""] if cta else []),
          f"## {L['note']}",
          f"- {L['ai']}",
          *(["- Video panjang: thumbnail.jpg di atas hanya frame cadangan. Buat 2–3 varian 1280×720: `python3 tools/hf/thumb.py <video> --teks \"≤3 KATA\" --objek … --varian a`, pilih satu → salin jadi `thumbnail-1280.jpg` (diunggah otomatis; uji A/B di Studio bila tersedia).",
             "- Pengaturan: Bukan untuk anak · Pendidikan · tanpa bab manual (v1). Pasang Related Video dari Short setopik ke video ini (Studio → Shorts → Related video; tidak bisa lewat API)."] if WIDE else []),
          *(["- Facebook diunggah **bersamaan atau lebih dulu** dari YouTube; caption FB tanpa link, ≤ 5 tagar (guidelines/upload.md)."] if social else []),
          "- Jadwal tidak bersamaan dengan channel saudara (lihat profile.md). Tanpa #fyp/#viral/#Shorts.",
          f"- Durasi {b['total']:.0f} dtk" + (" > 90 dtk: aman bila upload langsung di aplikasi/web Facebook; jangan pakai penjadwal pihak ketiga (API Reels FB maks. 90 dtk)." if b["total"] > 90 else "."),
          "- Setelah tayang: isi URL + tanggal di meta.json → channels." + ch["slug"] + ".uploads.", ""]
    (out / "upload.md").write_text("\n".join(md))
    print(f"{out.relative_to(vid)}: video.mp4 {mb:.1f} MB, {len(b['captions'])} caption, thumbnail @ {at}s")
