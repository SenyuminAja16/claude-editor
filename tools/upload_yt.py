# /// script
# requires-python = ">=3.10"
# dependencies = ["google-api-python-client>=2.100", "google-auth-oauthlib>=1.2"]
# ///
"""Upload & jadwal ke YouTube lewat YouTube Data API (OAuth Desktop app milik studio).

Jalankan dengan uv (dependensi dipasang otomatis, Python sistem tidak diubah):
  uv run tools/upload_yt.py login turis-apes                     # sekali per channel: login di browser, pilih channel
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
        print("Browser akan terbuka: pilih AKUN + CHANNEL", slug, "→ 'Lanjutkan' di layar 'aplikasi belum diverifikasi'.")
        c = InstalledAppFlow.from_client_secrets_file(str(CLIENT), SCOPES).run_local_server(port=0)
        token.write_text(c.to_json())
        token.chmod(0o600)
    return c


def client(slug: str, login: bool = False):
    from googleapiclient.discovery import build
    yt = build("youtube", "v3", credentials=creds(slug, login), cache_discovery=False)
    want = channel_cfg(slug)["platforms"]["youtube"]["channel_id"]
    items = yt.channels().list(part="id,snippet", mine=True).execute().get("items", [])
    got = items[0]["id"] if items else None
    name = items[0]["snippet"]["title"] if items else "?"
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
    sj = vid / "composition" / "script.json"   # video panjang 16:9 (2026-11-11) → tautan watch, bukan /shorts/
    wide = sj.exists() and json.loads(sj.read_text()).get("format") == "16:9"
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


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("login"); s.add_argument("channel"); s.set_defaults(fn=cmd_login)
    s = sub.add_parser("upload"); s.add_argument("video"); s.add_argument("--channel", default="turis-apes")
    s.add_argument("--jadwal", help='waktu tayang WIB "YYYY-MM-DD HH:MM" (tanpa = private)')
    s.add_argument("--sintetis", action="store_true", help="centang label konten sintetis/realistis (default: tidak, about.md)")
    s.add_argument("--dry-run", action="store_true"); s.set_defaults(fn=cmd_upload)
    a = ap.parse_args(); a.fn(a)


if __name__ == "__main__":
    main()
