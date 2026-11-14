#!/usr/bin/env python3
"""Paket upload satu video Gara-Gara: final/<kanal>/{video.mp4, captions.srt} + daftar sumber untuk deskripsi.

  python3 tools/paket_upload.py <folder-video> --render renders/krakatau-v2.mp4 [--kanal gara-gara]

- video.mp4    : hard link ke render final (tidak memakan ruang tambahan; render sudah H.264 + faststart dari kenyaringan.py).
- captions.srt : dari frasa subtitel komposisi (`composition/rakit.py`, ejaan tulis seperti di layar: 10.02, 4.800 km),
                 digabung jadi baris ≤ 42 huruf yang berhenti di akhir kalimat.
- Sumber       : URL dari research.md (sebelum "## Dibuang") dicetak untuk ditempel di deskripsi.
upload.md (judul, deskripsi, tagar, komentar sematan, catatan FB) ditulis manual — format dibaca tools/upload_yt.py.
Tidak mengunggah apa pun.
"""
import argparse, os, re, subprocess, sys
from pathlib import Path

BARIS = re.compile(r"^\s*(\d+\.\d+)\s*[–-]\s*(\d+\.\d+)\s{2}(.+?)\s*$")
MAKS = 42


def frasa(vid: Path):
    out = subprocess.run([sys.executable, "rakit.py"], cwd=vid / "composition", env={**os.environ, "DAFTAR": "1"},
                         capture_output=True, text=True, check=True).stdout
    return [(float(a), float(b), t) for a, b, t in (m.groups() for m in map(BARIS.match, out.splitlines()) if m)]


def isyarat(fr):
    cues, cur = [], None
    for a, b, t in fr:
        if cur and len(cur[2]) + 1 + len(t) <= MAKS and a - cur[1] <= 0.6 and not re.search(r"[.?!…]$", cur[2]):
            cur = (cur[0], b, cur[2] + " " + t)
        else:
            if cur:
                cues.append(cur)
            cur = (a, b, t)
    cues.append(cur)
    return cues


def ts(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3_600_000); m, ms = divmod(ms, 60_000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--render", required=True)
    ap.add_argument("--kanal", default="gara-gara")
    a = ap.parse_args()
    vid = Path(a.video).resolve()
    src = (vid / a.render).resolve()
    fin = vid / "final" / a.kanal
    fin.mkdir(parents=True, exist_ok=True)
    dst = fin / "video.mp4"
    if dst.exists():
        dst.unlink()
    try:
        os.link(src, dst)
    except OSError:
        import shutil
        shutil.copy2(src, dst)
    cues = isyarat(frasa(vid))
    (fin / "captions.srt").write_text("".join(f"{i}\n{ts(a0)} --> {ts(b0)}\n{t}\n\n" for i, (a0, b0, t) in enumerate(cues, 1)))
    print(f"{dst.relative_to(vid)} ← {src.name} ({src.stat().st_size / 1e6:.0f} MB) | captions.srt {len(cues)} baris")
    r = vid / "research.md"
    if r.exists():
        urls = []
        for u in re.findall(r"https?://[^\s)>\]|,]+", r.read_text().split("## Dibuang")[0]):
            u = u.rstrip(".,;")
            if u not in urls:
                urls.append(u)
        print("sumber:", *urls, sep="\n  ")


if __name__ == "__main__":
    main()
