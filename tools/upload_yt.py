# /// script
# requires-python = ">=3.10"
# dependencies = ["google-api-python-client>=2.100", "google-auth-oauthlib>=1.2"]
# ///
"""Upload & jadwal ke YouTube lewat YouTube Data API (OAuth Desktop app milik studio).

Jalankan dengan uv (dependensi dipasang otomatis, Python sistem tidak diubah):
  uv run tools/upload_yt.py login gara-gara                      # sekali per channel: login di browser, pilih channel "Jarum Sejarah"
  uv run tools/upload_yt.py setup gara-gara [--dry-run]          # deskripsi, kata kunci, banner, tanda air dari brand/final
  uv run tools/upload_yt.py update <folder-video> [--dry-run]     # judul/deskripsi/tag dari upload.md (jadwal tetap)
  uv run tools/upload_yt.py thumbnail <folder-video>             # pasang ulang thumbnail (mis. sesudah verifikasi HP)
  uv run tools/upload_yt.py upload <folder-video> --dry-run       # lihat metadata tanpa mengirim apa pun
  uv run tools/upload_yt.py upload <folder-video> --jadwal "2026-11-11 18:00"   # private + tayang otomatis (WIB)
  uv run tools/upload_yt.py upload <folder-video>                 # private tanpa jadwal (pemilik publish manual)

Aturan (guidelines/upload.md):
- Hanya video berstatus `siap-upload` dan hanya atas perintah pemilik (upload = publikasi).
- Token harus milik channel di channel.json → platforms.youtube.channel_id; kalau beda, dihentikan sebelum mengirim.
- Metadata dari final/<channel>/upload.md (judul + blok Deskripsi bagian YouTube). Thumbnail + captions.srt ikut diunggah.
- Komentar sematan TIDAK dikirim lewat API (API tidak bisa menyematkan): pemilik tempel & sematkan dari upload.md.
- Hasil (id, url, jadwal) dicatat di meta.json → channels.<slug>.uploads.youtube.

Rahasia di luar repo: ~/.config/stok/youtube-client.json (OAuth client, project quiet-canto-498415-g6
"Turis Apes Uploader", In production) dan ~/.config/stok/youtube-token-<channel>.json.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
CONF = Path.home() / ".config" / "stok"
CLIENT = CONF / "youtube-client.json"
SCOPES = ["https://www.googleapis.com/auth/youtube.upload",
          "https://www.googleapis.com/auth/youtube.force-ssl",   # force-ssl: unggah subtitle + baca channel
          "https://www.googleapis.com/auth/yt-analytics.readonly"]   # metrik & retensi (tools/ambil_metrik.py), 2026-11-11
WIB = ZoneInfo("Asia/Jakarta")
CATEGORY_EDUCATION = "27"   # brand/final/about.md: kategori Pendidikan


def channel_cfg(slug: str) -> dict:
    for p in (ROOT / "channels").glob(f"*/{slug}/channel.json"):
        return json.loads(p.read_text())
    sys.exit(f"channel {slug} tidak ditemukan (channels/*/{slug}/channel.json)")


def creds(slug: str, login: bool = False):
    from google.auth.exceptions import RefreshError
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    token = CONF / f"youtube-token-{slug}.json"
    c = Credentials.from_authorized_user_file(token, SCOPES) if token.exists() and not login else None
    if c and not c.valid and c.expired and c.refresh_token:
        try:
            c.refresh(Request())
        except RefreshError:
            c = None
    if not c or not c.valid:
        if not login:
            sys.exit(f"Belum login / token kedaluwarsa. Jalankan: uv run tools/upload_yt.py login {slug}")
        if not CLIENT.exists():
            sys.exit(f"{CLIENT} belum ada (OAuth client Desktop dari Google Cloud Console)")
        nama = json.loads(next((ROOT / "channels").glob(f"*/{slug}/channel.json")).read_text())["name"]
        print(f"Browser akan terbuka: di daftar akun pilih CHANNEL '{nama}' (bukan channel lain di akun yang sama) "
              "→ 'Lanjutkan' di layar 'aplikasi belum diverifikasi'.")
        c = InstalledAppFlow.from_client_secrets_file(str(CLIENT), SCOPES).run_local_server(
            port=0, prompt="select_account consent")   # selalu tampilkan pemilih akun/channel
        token.write_text(c.to_json())
        token.chmod(0o600)
    return c


def client(slug: str, login: bool = False):
    from googleapiclient.discovery import build
    yt = build("youtube", "v3", credentials=creds(slug, login), cache_discovery=False)
    cfg = channel_cfg(slug)
    want = cfg["platforms"]["youtube"].get("channel_id")
    items = yt.channels().list(part="id,snippet", mine=True).execute().get("items", [])
    got = items[0]["id"] if items else None
    name = items[0]["snippet"]["title"] if items else "?"
    if not want and login and got and name.strip().lower() == cfg["name"].strip().lower():
        # login pertama channel baru: catat channel_id bila judul channel sama persis dengan channel.json → name
        p = next((ROOT / "channels").glob(f"*/{slug}/channel.json"))
        d = json.loads(p.read_text())
        d["platforms"]["youtube"] = {"status": "aktif", "channel_id": got, "url": f"https://www.youtube.com/channel/{got}"}
        p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
        print(f"channel_id {got} ('{name}') dicatat di {p.relative_to(ROOT)}")
        want = got
    if got != want:
        (CONF / f"youtube-token-{slug}.json").unlink(missing_ok=True)
        sys.exit(f"Token milik channel {name} ({got}), bukan {slug} ({want}). Token dihapus, tidak ada yang dikirim. "
                 f"Login ulang dan pilih channel yang benar.")
    return yt, name


def parse_upload_md(path: Path) -> tuple[str, str]:
    t = path.read_text()
    sec = t.split("## YouTube", 1)[1].split("\n## ", 1)[0]
    title = re.search(r"^Judul:\s*(.+)$", sec, re.M).group(1).strip()
    desc = re.search(r"Deskripsi:\s*```\n(.*?)```", sec, re.S).group(1).strip()
    return title, desc


def video_parts(vid: Path, slug: str) -> dict:
    meta = json.loads((vid / "meta.json").read_text())
    fin = vid / "final" / slug
    title, desc = parse_upload_md(fin / "upload.md")
    tags = re.findall(r"#(\w+)", desc)
    sec = (fin / "upload.md").read_text().split("## YouTube", 1)[1].split("\n## ", 1)[0]
    for m in re.finditer(r"^Tag(?: tambahan)?[^:\n]*:\s*(.+)$", sec, re.M):   # "Tag: a, b" / "Tag tambahan (…): a, b"
        tags += [t.strip() for t in m.group(1).split(",") if t.strip() and t.strip().lower() not in map(str.lower, tags)]
    while len(",".join(tags)) > 480:   # batas YouTube 500 karakter
        tags.pop()
    return {"meta": meta, "fin": fin, "title": title, "desc": desc, "tags": tags}


def when_utc(jadwal: str) -> str:
    t = datetime.strptime(jadwal, "%Y-%m-%d %H:%M").replace(tzinfo=WIB)
    if t < datetime.now(WIB) + timedelta(minutes=30):
        sys.exit(f"Jadwal {jadwal} WIB terlalu dekat/lewat (minimal 30 menit dari sekarang).")
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def cmd_login(a):
    yt, name = client(a.channel, login=True)
    print(f"OK: token untuk channel '{name}' tersimpan di {CONF}/youtube-token-{a.channel}.json")


def cmd_upload(a):
    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaFileUpload
    vid = Path(a.video).resolve()
    p = video_parts(vid, a.channel)
    meta, fin = p["meta"], p["fin"]
    if meta.get("status") != "siap-upload" and not a.dry_run:
        sys.exit(f"Status video '{meta.get('status')}', bukan siap-upload. Dihentikan.")
    up = meta["channels"][a.channel]["uploads"]["youtube"]
    if up.get("id") and not a.dry_run:
        sys.exit(f"Sudah pernah diupload: {up.get('url')}. Dihentikan (hindari video ganda).")
    status = {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "embeddable": True,
              "containsSyntheticMedia": a.sintetis}
    if a.jadwal:
        status["publishAt"] = when_utc(a.jadwal)
    body = {"snippet": {"title": p["title"][:100], "description": p["desc"][:4900], "tags": p["tags"],
                        "categoryId": CATEGORY_EDUCATION, "defaultLanguage": "id", "defaultAudioLanguage": "id"},
            "status": status}
    print(json.dumps(body, ensure_ascii=False, indent=1))
    print("file:", fin / "video.mp4", f"{(fin / 'video.mp4').stat().st_size / 1e6:.1f} MB")
    if a.dry_run:
        print("\n--dry-run: tidak ada yang dikirim.")
        return
    yt, name = client(a.channel)
    print(f"Mengunggah ke channel '{name}' …")
    req = yt.videos().insert(part="snippet,status", body=body,
                             media_body=MediaFileUpload(str(fin / "video.mp4"), chunksize=8 << 20, resumable=True))
    resp = None
    while resp is None:
        prog, resp = req.next_chunk()
        if prog:
            print(f"  {int(prog.progress() * 100)}%")
    vid_id = resp["id"]
    got = resp.get("status", {})
    print("video id:", vid_id, "· privacy:", got.get("privacyStatus"), "· publishAt:", got.get("publishAt"),
          "· uploadStatus:", got.get("uploadStatus"))
    notes = []
    # Thumbnail dipasang SESUDAH YouTube selesai memproses video. Bila dipasang langsung setelah insert, Short hanya
    # mendapat versi 16:9 (sardefault/shortsAspectRatio tidak dibuat) → feed Shorts memakai frame video (S002–S005, 2026-11-17).
    import time
    for _ in range(60):   # maks ±15 menit
        pd = yt.videos().list(part="processingDetails", id=vid_id).execute()["items"]
        if pd and pd[0].get("processingDetails", {}).get("processingStatus") in ("succeeded", "failed", "terminated"):
            break
        print("  menunggu YouTube selesai memproses video …")
        time.sleep(15)
    try:
        th = fin / "thumbnail-1280.jpg" if (fin / "thumbnail-1280.jpg").exists() else fin / "thumbnail.jpg"   # video panjang: tools/hf/thumb.py
        yt.thumbnails().set(videoId=vid_id, media_body=MediaFileUpload(str(th))).execute()
    except HttpError as e:
        notes.append(f"thumbnail gagal ({e.status_code}): perlu verifikasi nomor HP channel? Pasang manual di Studio.")
    try:
        yt.captions().insert(part="snippet", body={"snippet": {"videoId": vid_id, "language": "id",
                                                               "name": "Indonesia", "isDraft": False}},
                             media_body=MediaFileUpload(str(fin / "captions.srt"))).execute()
    except HttpError as e:
        notes.append(f"subtitle gagal ({e.status_code}): unggah captions.srt manual di Studio.")
    import subprocess   # tegak (Short) → /shorts/, mendatar → watch; dibaca dari video, bukan script.json (bisa salah)
    wh = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                         "-of", "csv=p=0", str(fin / "video.mp4")], capture_output=True, text=True).stdout.strip().split(",")
    wide = len(wh) == 2 and int(wh[0]) > int(wh[1])
    url = f"https://youtu.be/{vid_id}" if wide else f"https://youtube.com/shorts/{vid_id}"
    up.update({"id": vid_id, "url": url, "uploaded": datetime.now(WIB).strftime("%Y-%m-%d %H:%M WIB"),
               "date": a.jadwal[:10] if a.jadwal else None, "scheduled_wib": a.jadwal,
               "privacy": got.get("privacyStatus")})
    meta.setdefault("history", []).append({"date": datetime.now(WIB).strftime("%Y-%m-%d"), "status": meta["status"],
                                           "note": f"YouTube upload API {vid_id}" + (f", jadwal {a.jadwal} WIB" if a.jadwal else ", private")})
    (vid / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    print("Tercatat di meta.json:", url)
    for n in notes:
        print("!", n)
    print("Ingat: komentar sematan (upload.md) ditempel & disematkan manual setelah tayang.")


def about(slug: str) -> tuple[str, str]:
    """Deskripsi + kata kunci channel dari <channel>/brand/final/about.md."""
    p = next((ROOT / "channels").glob(f"*/{slug}/brand/final/about.md"))
    t = p.read_text()
    desc = re.search(r"## Deskripsi YouTube[^\n]*\n```\n(.*?)```", t, re.S).group(1).strip()
    kw = re.search(r"## Kata kunci channel[^\n]*\n(.+)", t).group(1)
    words = [w.strip() for w in kw.split(",") if w.strip()]
    return desc, " ".join(f'"{w}"' if " " in w else w for w in words)


def cmd_update(a):
    """Perbarui judul/deskripsi/tag video yang sudah diunggah dari upload.md (status & jadwal tidak disentuh)."""
    vid = Path(a.video).resolve()
    p = video_parts(vid, a.channel)
    vid_id = p["meta"]["channels"][a.channel]["uploads"]["youtube"].get("id")
    if not vid_id:
        sys.exit("Video ini belum diunggah (tidak ada id di meta.json).")
    snip = {"title": p["title"][:100], "description": p["desc"][:4900], "tags": p["tags"],
            "categoryId": CATEGORY_EDUCATION, "defaultLanguage": "id", "defaultAudioLanguage": "id"}
    print(json.dumps(snip, ensure_ascii=False, indent=1))
    if a.dry_run:
        print("\n--dry-run: tidak ada yang dikirim.")
        return
    yt, name = client(a.channel)
    r = yt.videos().update(part="snippet", body={"id": vid_id, "snippet": snip}).execute()
    print(f"diperbarui {vid_id} ('{name}'):", r["snippet"]["title"])


def cmd_thumbnail(a):
    """Pasang (ulang) thumbnail video yang sudah diunggah, mis. sesudah verifikasi nomor HP."""
    from googleapiclient.http import MediaFileUpload
    vid = Path(a.video).resolve()
    meta = json.loads((vid / "meta.json").read_text())
    vid_id = meta["channels"][a.channel]["uploads"]["youtube"].get("id")
    if not vid_id:
        sys.exit("Video ini belum diunggah (tidak ada id di meta.json).")
    fin = vid / "final" / a.channel
    th = fin / "thumbnail-1280.jpg" if (fin / "thumbnail-1280.jpg").exists() else fin / "thumbnail.jpg"
    yt, name = client(a.channel)
    r = yt.thumbnails().set(videoId=vid_id, media_body=MediaFileUpload(str(th))).execute()
    print(f"thumbnail {th.name} → {vid_id} ('{name}'):", r.get("items", [{}])[0].get("maxres", r.get("items", [{}])[0].get("high", {})).get("url"))
    sn = yt.videos().list(part="snippet", id=vid_id).execute()["items"][0]["snippet"]["thumbnails"]
    if "/shorts/" in (meta["channels"][a.channel]["uploads"]["youtube"].get("url") or ""):
        print("versi tegak Shorts (shortsAspectRatio):", "ADA" if "shortsAspectRatio" in sn else
              "BELUM ADA — video mungkin belum selesai diproses; ulangi beberapa menit lagi")


def cmd_setup(a):
    """Isi profil channel lewat API: deskripsi, kata kunci, negara, bahasa, banner, tanda air.
    Foto profil & handle TIDAK bisa lewat API → pasang manual di YouTube Studio (about.md)."""
    from googleapiclient.http import MediaFileUpload
    yt, name = client(a.channel)
    fin = next((ROOT / "channels").glob(f"*/{a.channel}/brand/final"))
    cid = channel_cfg(a.channel)["platforms"]["youtube"]["channel_id"]
    desc, kw = about(a.channel)
    cur = yt.channels().list(part="brandingSettings", id=cid).execute()["items"][0]["brandingSettings"]
    ch = cur.setdefault("channel", {})
    ch.update({"description": desc, "keywords": kw, "country": "ID", "defaultLanguage": "id"})
    if not a.dry_run:
        r = yt.channelBanners().insert(media_body=MediaFileUpload(str(fin / "banner.png"), mimetype="image/png")).execute()
        cur.setdefault("image", {})["bannerExternalUrl"] = r["url"]
    print(json.dumps({"channel": ch, "banner": bool(cur.get("image"))}, ensure_ascii=False, indent=1))
    if a.dry_run:
        return
    yt.channels().update(part="brandingSettings", body={"id": cid, "brandingSettings": cur}).execute()
    print(f"OK: deskripsi, kata kunci, negara ID, bahasa id, banner → {name}")
    try:
        yt.watermarks().set(channelId=cid, body={"timing": {"type": "offsetFromStart", "offsetMs": "0"},
                                                 "position": {"type": "corner", "cornerPosition": "topRight"}},
                            media_body=MediaFileUpload(str(fin / "watermark.png"), mimetype="image/png")).execute()
        print("OK: tanda air (pojok kanan atas, sepanjang video)")
    except Exception as e:   # API tanda air kadang ditolak untuk channel baru → pasang manual di Studio
        print(f"tanda air gagal ({e}); pasang manual: Studio → Penyesuaian → Branding")
    print("Manual di Studio: foto profil (logo.png), handle (about.md), verifikasi nomor HP.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("login"); s.add_argument("channel"); s.set_defaults(fn=cmd_login)
    s = sub.add_parser("upload"); s.add_argument("video"); s.add_argument("--channel", default="gara-gara")
    s.add_argument("--jadwal", help='waktu tayang WIB "YYYY-MM-DD HH:MM" (tanpa = private)')
    s.add_argument("--sintetis", action="store_true", help="centang label konten sintetis/realistis (default: tidak, about.md)")
    s.add_argument("--dry-run", action="store_true"); s.set_defaults(fn=cmd_upload)
    s = sub.add_parser("update"); s.add_argument("video"); s.add_argument("--channel", default="gara-gara")
    s.add_argument("--dry-run", action="store_true"); s.set_defaults(fn=cmd_update)
    s = sub.add_parser("thumbnail"); s.add_argument("video"); s.add_argument("--channel", default="gara-gara")
    s.set_defaults(fn=cmd_thumbnail)
    s = sub.add_parser("setup"); s.add_argument("channel"); s.add_argument("--dry-run", action="store_true"); s.set_defaults(fn=cmd_setup)
    a = ap.parse_args(); a.fn(a)


if __name__ == "__main__":
    main()
