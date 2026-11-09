#!/usr/bin/env python3
"""Cari & ambil foto/video asli BERLISENSI lewat API resmi (bukan scraping halaman), catat lisensi + kredit per file.

Sumber: Wikimedia Commons, Openverse (tanpa kunci) · Pexels, Pixabay (kunci API opsional di ~/.config/stok/env:
PEXELS_API_KEY=..., PIXABAY_API_KEY=...; kunci tidak pernah dicetak). Dibuat untuk Turis Apes (rombak 2026-11-09).

  python3 tools/foto_lisensi.py cari <video_dir> "helsinki street winter" [--sumber commons,openverse,pexels,pixabay] [--video] [--n 12]
      → <video>/composition/assets/foto/kandidat.json + kandidat.html (lembar kontak bernomor; buka di browser)
  python3 tools/foto_lisensi.py ambil <video_dir> 3 7 12
      → unduh kandidat no. 3, 7, 12 ke assets/foto/, catat di assets/foto/foto.json
  python3 tools/foto_lisensi.py kredit <video_dir>
      → baris kredit untuk deskripsi (dipakai juga oleh tools/hf/upload_pack.py)

Lisensi diterima: CC0, Public Domain/PDM, CC BY, CC BY-SA (ditandai "SA": wajib kredit + nama lisensi; pilih yang lain bila ada),
Pexels License, Pixabay Content License. Ditolak: NC, ND, GFDL saja, "fair use", tanpa lisensi jelas.
Foto Commons bertanda personality/trademark rights diberi peringatan (orang yang bisa dikenali / merek → hindari atau samarkan).
"""
import argparse, datetime, html, json, os, pathlib, re, sys, urllib.parse, urllib.request

UA = "claude-editor-foto/1.0 (alat studio video pribadi; python-urllib)"
ENV = pathlib.Path.home() / ".config/stok/env"
OK_PREFIX = ("cc0", "public domain", "pdm", "cc by", "cc-by", "pexels", "pixabay", "by", "by-sa")


def keys():
    out = {k: os.environ.get(k) for k in ("PEXELS_API_KEY", "PIXABAY_API_KEY")}
    if ENV.exists():
        for line in ENV.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                out.setdefault(k.strip(), None)
                out[k.strip()] = out.get(k.strip()) or v.strip().strip('"\'')
    return out


def get(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def strip_html(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()


def lic_ok(lic):
    """(diterima?, catatan) untuk nama lisensi pendek."""
    l = (lic or "").lower().replace("-", " ").strip()
    if not l:
        return False, "lisensi kosong"
    if re.search(r"\bnc\b|\bnd\b|non ?commercial|no ?deriv|fair use", l):
        return False, "NC/ND/fair use"
    if l.startswith("gfdl") and "cc" not in l:
        return False, "GFDL saja"
    if "sa" in l.split() or "by sa" in l:
        return True, "SA"
    if any(l.startswith(p.replace("-", " ")) for p in OK_PREFIX) or "public domain" in l or "cc0" in l:
        return True, ""
    return False, f"lisensi tidak dikenal: {lic}"


def commons(q, n, video):
    ft = "filetype:video" if video else "filetype:bitmap"
    u = ("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrsearch": f"{q} {ft}",
        "gsrlimit": n * 2, "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 1600}))
    out = []
    for p in sorted(get(u).get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0)):
        ii = (p.get("imageinfo") or [{}])[0]
        md = {k: v.get("value") for k, v in (ii.get("extmetadata") or {}).items()}
        lic = strip_html(md.get("LicenseShortName"))
        restr = strip_html(md.get("Restrictions"))
        out.append({"sumber": "commons", "judul": p["title"].removeprefix("File:"), "halaman": ii.get("descriptionurl"),
                    "unduh": ii.get("url") if video else (ii.get("thumburl") or ii.get("url")), "pratinjau": ii.get("thumburl") or ii.get("url"),
                    "pembuat": strip_html(md.get("Artist")) or strip_html(md.get("Credit")), "lisensi": lic,
                    "lisensi_url": md.get("LicenseUrl") or "", "w": ii.get("width"), "h": ii.get("height"),
                    "video": video, "peringatan": restr})
    return out


def openverse(q, n, video):
    if video:
        return []
    u = "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(
        {"q": q, "license_type": "commercial,modification", "page_size": n, "mature": "false"})
    out = []
    for r in get(u).get("results", []):
        lic = f"CC {r.get('license', '').upper()} {r.get('license_version') or ''}".strip()
        if r.get("license") in ("cc0", "pdm"):
            lic = r["license"].upper()
        out.append({"sumber": "openverse/" + (r.get("source") or "?"), "judul": r.get("title") or "", "halaman": r.get("foreign_landing_url"),
                    "unduh": r.get("url"), "pratinjau": r.get("thumbnail") or r.get("url"), "pembuat": r.get("creator") or "",
                    "lisensi": lic, "lisensi_url": r.get("license_url") or "", "w": r.get("width"), "h": r.get("height"),
                    "video": False, "peringatan": ""})
    return out


def pexels(q, n, video, key):
    if not key:
        return []
    base = "https://api.pexels.com/videos/search?" if video else "https://api.pexels.com/v1/search?"
    d = get(base + urllib.parse.urlencode({"query": q, "per_page": n, "orientation": "portrait"}), {"Authorization": key})
    out = []
    for r in d.get("videos" if video else "photos", []):
        if video:
            fs = sorted((f for f in r.get("video_files", []) if f.get("height")), key=lambda f: abs(f["height"] - 1920))
            dl, prev, who = (fs[0]["link"] if fs else None), r.get("image"), (r.get("user") or {}).get("name", "")
        else:
            dl, prev, who = r["src"].get("large2x") or r["src"]["original"], r["src"].get("medium"), r.get("photographer", "")
        out.append({"sumber": "pexels", "judul": r.get("alt") or str(r.get("id")), "halaman": r.get("url"), "unduh": dl, "pratinjau": prev,
                    "pembuat": who, "lisensi": "Pexels License", "lisensi_url": "https://www.pexels.com/license/",
                    "w": r.get("width"), "h": r.get("height"), "video": video, "peringatan": ""})
    return out


def pixabay(q, n, video, key):
    if not key:
        return []
    base = "https://pixabay.com/api/videos/?" if video else "https://pixabay.com/api/?"
    p = {"key": key, "q": q, "per_page": max(3, n), "safesearch": "true"}
    if not video:
        p.update(image_type="photo")
    out = []
    for r in get(base + urllib.parse.urlencode(p)).get("hits", []):
        if video:
            v = r.get("videos", {}).get("large") or r.get("videos", {}).get("medium") or {}
            dl, prev, w, h = v.get("url"), v.get("thumbnail"), v.get("width"), v.get("height")
        else:
            dl, prev, w, h = r.get("largeImageURL"), r.get("webformatURL"), r.get("imageWidth"), r.get("imageHeight")
        out.append({"sumber": "pixabay", "judul": r.get("tags", ""), "halaman": r.get("pageURL"), "unduh": dl, "pratinjau": prev,
                    "pembuat": r.get("user", ""), "lisensi": "Pixabay Content License", "lisensi_url": "https://pixabay.com/service/license-summary/",
                    "w": w, "h": h, "video": video, "peringatan": ""})
    return out


def fdir(vid):
    d = pathlib.Path(vid) / "composition/assets/foto"
    d.mkdir(parents=True, exist_ok=True)
    return d


def cmd_cari(a):
    k = keys()
    srcs = a.sumber.split(",")
    res, skipped, seen = [], [], set()
    for s in srcs:
        try:
            got = {"commons": lambda: commons(a.q, a.n, a.video), "openverse": lambda: openverse(a.q, a.n, a.video),
                   "pexels": lambda: pexels(a.q, a.n, a.video, k.get("PEXELS_API_KEY")),
                   "pixabay": lambda: pixabay(a.q, a.n, a.video, k.get("PIXABAY_API_KEY"))}[s]()
        except Exception as e:   # satu sumber gagal tidak menghentikan yang lain
            print(f"! {s}: {type(e).__name__}: {e}")
            continue
        if s in ("pexels", "pixabay") and not k.get(s.upper() + "_API_KEY"):
            print(f"· {s}: kunci API belum ada di {ENV} (lewati)")
        for r in got:
            key = re.sub(r"^file:", "", (r["judul"] or "").lower()).rsplit(".", 1)[0]
            if r["sumber"] == "openverse/wikimedia" and "commons" in srcs or any(key and key == x for x in seen):
                continue   # duplikat (Openverse ikut mengindeks Commons)
            seen.add(key)
            ok, note = lic_ok(r["lisensi"])
            if not ok or not r["unduh"]:
                skipped.append((r["judul"], note or "tanpa URL"))
                continue
            r["catatan"] = note
            res.append(r)
    d = fdir(a.video_dir)
    for i, r in enumerate(res, 1):
        r["no"] = i
    (d / "kandidat.json").write_text(json.dumps({"kueri": a.q, "video": a.video, "dicari": str(datetime.date.today()), "kandidat": res},
                                                ensure_ascii=False, indent=1))
    cards = "".join(
        f'<figure><img src="{html.escape(r["pratinjau"] or "")}" loading="lazy"><figcaption><b>#{r["no"]}</b> {html.escape(r["sumber"])} · '
        f'{r["w"]}×{r["h"]} · {html.escape(r["lisensi"])}{" ⚠SA" if r["catatan"] == "SA" else ""}'
        f'{" ⚠" + html.escape(r["peringatan"][:60]) if r["peringatan"] else ""}<br><small>{html.escape(r["judul"][:70])}</small></figcaption></figure>'
        for r in res)
    (d / "kandidat.html").write_text(f"""<!doctype html><meta charset="utf-8"><title>Kandidat foto — {html.escape(a.q)}</title><style>
body{{font:14px sans-serif;margin:16px;background:#111;color:#eee}}.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}}
figure{{margin:0;background:#222;border-radius:8px;overflow:hidden}}img{{width:100%;height:300px;object-fit:cover;display:block}}figcaption{{padding:6px}}
</style><h3>{html.escape(a.q)} — {len(res)} kandidat (lisensi lolos)</h3><div class="g">{cards}</div>""")
    print(f"{len(res)} kandidat lolos lisensi, {len(skipped)} ditolak → {d / 'kandidat.html'}")
    for r in res:
        print(f"  #{r['no']:>2} {r['sumber']:<22} {str(r['w'])+'×'+str(r['h']):<11} {r['lisensi']:<24} {r['catatan']:<3} {r['judul'][:50]}")


def slug(s):
    s = re.sub(r"\.(jpe?g|png|tiff?|webp|webm|ogv|mp4)$", "", s.strip(), flags=re.I)
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:40] or "foto"


def cmd_ambil(a):
    d = fdir(a.video_dir)
    kand = {r["no"]: r for r in json.loads((d / "kandidat.json").read_text())["kandidat"]}
    reg_f = d / "foto.json"
    reg = json.loads(reg_f.read_text()) if reg_f.exists() else []
    k = keys()
    for no in a.no:
        r = kand.get(no)
        if not r:
            print(f"! #{no} tidak ada di kandidat.json")
            continue
        url = r["unduh"]
        ext = (pathlib.PurePosixPath(urllib.parse.urlparse(url).path).suffix or (".mp4" if r["video"] else ".jpg")).lower()
        if ext not in (".jpg", ".jpeg", ".png", ".webp", ".mp4", ".webm", ".ogv", ".tif", ".tiff"):
            ext = ".mp4" if r["video"] else ".jpg"
        name = f"{r['sumber'].split('/')[0]}-{slug(r['judul'])}{ext}"
        hdr = {"User-Agent": UA}
        req = urllib.request.Request(url, headers=hdr)
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = resp.read()
        (d / name).write_bytes(data)
        credit = f"{r['judul'] or 'Foto'} — {r['pembuat'] or 'tanpa nama'} ({r['sumber'].split('/')[0]}), {r['lisensi']}"
        entry = {"file": name, **{x: r[x] for x in ("sumber", "judul", "halaman", "pembuat", "lisensi", "lisensi_url", "w", "h", "video")},
                 "kredit_wajib": not r["lisensi"].lower().startswith(("cc0", "pdm", "public domain", "pexels", "pixabay")),
                 "share_alike": r.get("catatan") == "SA", "peringatan": r.get("peringatan", ""), "kredit": credit,
                 "diunduh": str(datetime.date.today()), "bytes": len(data)}
        reg = [e for e in reg if e["file"] != name] + [entry]
        print(f"✓ #{no} → {name} ({len(data) / 1e6:.1f} MB) · {r['lisensi']}{' · KREDIT WAJIB' if entry['kredit_wajib'] else ''}"
              f"{' · ⚠ ' + entry['peringatan'] if entry['peringatan'] else ''}")
    reg_f.write_text(json.dumps(reg, ensure_ascii=False, indent=1))


def kredit_lines(video_dir):
    f = pathlib.Path(video_dir) / "composition/assets/foto/foto.json"
    if not f.exists():
        return []
    return [f"- {e['kredit']} · {e['halaman']}" + (f" · {e['lisensi_url']}" if e.get("lisensi_url") else "") for e in json.loads(f.read_text())]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("cari"); c.add_argument("video_dir"); c.add_argument("q")
    c.add_argument("--sumber", default="commons,openverse,pexels,pixabay"); c.add_argument("--video", action="store_true"); c.add_argument("--n", type=int, default=12)
    g = sp.add_parser("ambil"); g.add_argument("video_dir"); g.add_argument("no", type=int, nargs="+")
    k = sp.add_parser("kredit"); k.add_argument("video_dir")
    a = ap.parse_args()
    if a.cmd == "cari":
        cmd_cari(a)
    elif a.cmd == "ambil":
        cmd_ambil(a)
    else:
        print("\n".join(kredit_lines(a.video_dir)) or "(belum ada foto.json)")


if __name__ == "__main__":
    sys.exit(main())
