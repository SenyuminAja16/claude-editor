# /// script
# requires-python = ">=3.10"
# dependencies = ["requests>=2.31"]
# ///
"""Upload & jadwal ke Facebook Page lewat Graph API (Meta app "Turis Apes Uploader", development mode).

  uv run tools/upload_fb.py login turis-apes                       # sekali: login Facebook di browser, pilih Page
  uv run tools/upload_fb.py upload <folder-video> --dry-run
  uv run tools/upload_fb.py upload <folder-video> --jadwal "2026-11-10 18:00"   # WIB
  uv run tools/upload_fb.py cek <folder-video>                     # status video yang sudah diupload

Jalur (guidelines/upload.md):
- video ≤ 90 dtk → Reels API  (/{page}/video_reels, video_state=SCHEDULED, maks. 29 hari ke depan)
- video > 90 dtk → video Page (/{page}/videos, published=false + scheduled_publish_time; batas durasi tidak disebut Meta)
  `--jalur reels|video` untuk memaksa.
Hanya video `siap-upload` dan atas perintah pemilik (upload = publikasi). Caption dari upload.md bagian Facebook.

Rahasia di luar repo: ~/.config/stok/env (FB_APP_ID, FB_APP_SECRET), token Page di ~/.config/stok/facebook-token-<channel>.json.
Token Page dari token user jangka panjang tidak kedaluwarsa (kecuali kata sandi diganti / izin dicabut → login ulang).
"""
from __future__ import annotations

import argparse
import http.server
import json
import re
import secrets
import subprocess
import sys
import urllib.parse
import webbrowser
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

ROOT = Path(__file__).resolve().parent.parent
CONF = Path.home() / ".config" / "stok"
VER = "v25.0"
GRAPH = f"https://graph.facebook.com/{VER}"
SCOPES = "pages_show_list,pages_read_engagement,pages_manage_posts,read_insights"   # read_insights: tools/ambil_metrik.py (2026-11-11)
PORT = 8765
REDIRECT = f"http://localhost:{PORT}/"
WIB = ZoneInfo("Asia/Jakarta")


def env() -> dict:
    p = CONF / "env"
    d = {}
    if p.exists():
        for line in p.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                d[k.strip()] = v.strip().strip('"').strip("'")
    for k in ("FB_APP_ID", "FB_APP_SECRET"):
        if not d.get(k):
            sys.exit(f"{k} belum ada di {p} (Meta for Developers → app → Setelan aplikasi → Dasar).")
    return d


def channel_cfg(slug: str) -> dict:
    for p in (ROOT / "channels").glob(f"*/{slug}/channel.json"):
        return json.loads(p.read_text())
    sys.exit(f"channel {slug} tidak ditemukan")


def g(method: str, path: str, **kw) -> dict:
    r = requests.request(method, path if path.startswith("http") else f"{GRAPH}/{path}", timeout=600, **kw)
    try:
        d = r.json()
    except ValueError:
        d = {"raw": r.text}
    if r.status_code >= 400 or "error" in d:
        sys.exit(f"Graph API {r.status_code}: {json.dumps(d.get('error', d), ensure_ascii=False)}")
    return d


def cmd_login(a):
    e = env()
    fb = channel_cfg(a.channel)["platforms"]["facebook"]
    want = {fb.get("graph_page_id"), fb.get("page_id")} - {None}
    state = secrets.token_urlsafe(16)
    got = {}

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            got.update({k: v[0] for k, v in q.items()})
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers()
            self.wfile.write("<p>Selesai. Tutup tab ini dan kembali ke terminal.</p>".encode())

        def log_message(self, *x):
            pass

    url = "https://www.facebook.com/" + VER + "/dialog/oauth?" + urllib.parse.urlencode(
        {"client_id": e["FB_APP_ID"], "redirect_uri": REDIRECT, "scope": SCOPES, "state": state, "response_type": "code"})
    print("Buka (otomatis): login Facebook, pilih Page Turis Apes, izinkan semua.\n", url)
    webbrowser.open(url)
    srv = http.server.HTTPServer(("localhost", PORT), H)
    while "code" not in got and "error" not in got:
        srv.handle_request()
    if got.get("state") != state or "code" not in got:
        sys.exit(f"Login gagal/dibatalkan: {got}")
    short = g("GET", "oauth/access_token", params={"client_id": e["FB_APP_ID"], "client_secret": e["FB_APP_SECRET"],
                                                    "redirect_uri": REDIRECT, "code": got["code"]})["access_token"]
    long = g("GET", "oauth/access_token", params={"grant_type": "fb_exchange_token", "client_id": e["FB_APP_ID"],
                                                   "client_secret": e["FB_APP_SECRET"], "fb_exchange_token": short})["access_token"]
    pages = g("GET", "me/accounts", params={"access_token": long, "fields": "id,name,username,access_token,tasks"}).get("data", [])
    # page_id di channel.json bisa ID profil Page versi baru (beda dari ID Graph) → cocokkan juga lewat username (= handle)
    page = next((p for p in pages if p["id"] in want or p.get("username", "").lower() == fb["handle"].lower()), None)
    if not page:
        sys.exit(f"Page {fb['handle']} tidak ada di daftar izin ({[p['name'] for p in pages]}). Login ulang dan centang Page-nya.")
    if fb.get("graph_page_id") != page["id"]:
        cp = next((ROOT / "channels").glob(f"*/{a.channel}/channel.json"))
        cfg = json.loads(cp.read_text())
        cfg["platforms"]["facebook"]["graph_page_id"] = page["id"]
        cp.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n")
        print(f"graph_page_id {page['id']} dicatat di {cp.relative_to(ROOT)}")
    tok = CONF / f"facebook-token-{a.channel}.json"
    tok.write_text(json.dumps({"page_id": page["id"], "page_name": page["name"], "page_token": page["access_token"],
                               "saved": datetime.now(WIB).isoformat(timespec="minutes")}))
    tok.chmod(0o600)
    dbg = g("GET", "debug_token", params={"input_token": page["access_token"],
                                          "access_token": f"{e['FB_APP_ID']}|{e['FB_APP_SECRET']}"})["data"]
    exp = dbg.get("expires_at", 0)
    print(f"OK: token Page '{page['name']}' tersimpan ({tok}); kedaluwarsa: {'tidak' if not exp else datetime.fromtimestamp(exp)}")


def page_token(slug: str) -> dict:
    tok = CONF / f"facebook-token-{slug}.json"
    if not tok.exists():
        sys.exit(f"Belum login. Jalankan: uv run tools/upload_fb.py login {slug}")
    d = json.loads(tok.read_text())
    fb = channel_cfg(slug)["platforms"]["facebook"]
    if d["page_id"] != fb.get("graph_page_id", fb["page_id"]):
        sys.exit("Token bukan untuk Page channel ini. Dihentikan.")
    return d


def caption(fin: Path) -> str:
    t = (fin / "upload.md").read_text()
    sec = t.split("## Facebook", 1)[1].split("\n## ", 1)[0]
    cap = re.search(r"```\n(.*?)```", sec, re.S).group(1).strip()
    # tips resmi Meta (reports/Monetisasi YouTube Facebook Turis Apes.md #14): caption tanpa link, maks. 5 tagar
    if re.search(r"https?://", cap):
        print("⚠️  caption FB berisi link → dibuang otomatis.")
        cap = re.sub(r"\s*https?://\S+", "", cap).strip()
    tags = re.findall(r"(?<!\w)#\w+", cap)
    if len(tags) > 5:
        print(f"⚠️  {len(tags)} tagar → dipotong jadi 5.")
        for t in tags[5:]:
            cap = re.sub(r"\s*" + re.escape(t) + r"(?!\w)", "", cap, count=1)
    return cap.strip()


def duration(f: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def unix_wib(jadwal: str, max_days: int) -> int:
    t = datetime.strptime(jadwal, "%Y-%m-%d %H:%M").replace(tzinfo=WIB)
    now = datetime.now(WIB)
    if not now + timedelta(minutes=20) <= t <= now + timedelta(days=max_days):
        sys.exit(f"Jadwal {jadwal} WIB harus 20 menit s.d. {max_days} hari dari sekarang.")
    return int(t.timestamp())


def cmd_upload(a):
    vid = Path(a.video).resolve()
    meta = json.loads((vid / "meta.json").read_text())
    fin = vid / "final" / a.channel
    f = fin / "video.mp4"
    cap, dur = caption(fin), duration(f)
    jalur = a.jalur or ("reels" if dur <= 90 else "video")
    print(f"file: {f.name} {f.stat().st_size / 1e6:.1f} MB · {dur:.1f} dtk · jalur: {jalur} · jadwal: {a.jadwal or 'langsung tayang'}")
    print("caption:\n" + cap)
    if jalur == "reels" and dur > 90:
        sys.exit("Reels API menolak > 90 dtk. Pakai --jalur video.")
    if a.dry_run:
        print("\n--dry-run: tidak ada yang dikirim.")
        return
    if meta.get("status") != "siap-upload":
        sys.exit(f"Status video '{meta.get('status')}', bukan siap-upload. Dihentikan.")
    up = meta["channels"][a.channel]["uploads"]["facebook"]
    if up.get("id"):
        sys.exit(f"Sudah pernah diupload: {up}. Dihentikan (hindari video ganda).")
    t = page_token(a.channel)
    pid, tok = t["page_id"], t["page_token"]
    if jalur == "reels":
        start = g("POST", f"{pid}/video_reels", data={"upload_phase": "start", "access_token": tok})
        vid_id = start["video_id"]
        with open(f, "rb") as fh:
            g("POST", start.get("upload_url") or f"https://rupload.facebook.com/video-upload/{VER}/{vid_id}",
              headers={"Authorization": f"OAuth {tok}", "offset": "0", "file_size": str(f.stat().st_size)}, data=fh)
        fin_data = {"upload_phase": "finish", "video_id": vid_id, "description": cap, "access_token": tok,
                    "video_state": "SCHEDULED" if a.jadwal else "PUBLISHED"}
        if a.jadwal:
            fin_data["scheduled_publish_time"] = unix_wib(a.jadwal, 29)
        g("POST", f"{pid}/video_reels", data=fin_data)
    else:
        data = {"description": cap, "title": meta.get("title", {}).get("id", ""), "access_token": tok}
        if a.jadwal:
            data.update({"published": "false", "scheduled_publish_time": unix_wib(a.jadwal, 180)})
        with open(f, "rb") as fh:
            vid_id = g("POST", f"https://graph-video.facebook.com/{VER}/{pid}/videos", data=data,
                       files={"source": (f.name, fh, "video/mp4")})["id"]
    up.update({"id": vid_id, "jalur": jalur, "uploaded": datetime.now(WIB).strftime("%Y-%m-%d %H:%M WIB"),
               "scheduled_wib": a.jadwal, "date": a.jadwal[:10] if a.jadwal else datetime.now(WIB).strftime("%Y-%m-%d"),
               "url": f"https://www.facebook.com/{pid}/videos/{vid_id}"})
    meta.setdefault("history", []).append({"date": datetime.now(WIB).strftime("%Y-%m-%d"), "status": meta["status"],
                                           "note": f"Facebook API ({jalur}) {vid_id}" + (f", jadwal {a.jadwal} WIB" if a.jadwal else "")})
    (vid / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    print("video id:", vid_id, "· tercatat di meta.json")
    cmd_cek(a)


def cmd_cek(a):
    vid = Path(a.video).resolve()
    up = json.loads((vid / "meta.json").read_text())["channels"][a.channel]["uploads"]["facebook"]
    if not up.get("id"):
        sys.exit("Belum ada upload Facebook di meta.json.")
    tok = page_token(a.channel)["page_token"]
    d = g("GET", up["id"], params={"access_token": tok,
                                   "fields": "status,published,scheduled_publish_time,permalink_url,length,is_instagram_eligible"})
    print(json.dumps(d, ensure_ascii=False, indent=1))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("login"); s.add_argument("channel"); s.set_defaults(fn=cmd_login)
    for name, fn in (("upload", cmd_upload), ("cek", cmd_cek)):
        s = sub.add_parser(name); s.add_argument("video"); s.add_argument("--channel", default="turis-apes")
        if name == "upload":
            s.add_argument("--jadwal", help='waktu tayang WIB "YYYY-MM-DD HH:MM" (tanpa = langsung tayang)')
            s.add_argument("--jalur", choices=["reels", "video"])
            s.add_argument("--dry-run", action="store_true")
        s.set_defaults(fn=fn)
    a = ap.parse_args(); a.fn(a)


if __name__ == "__main__":
    main()
