#!/usr/bin/env python3
"""Cek sumber di research.md: tautan hidup, tanggal akses, label kekuatan, dan ≥ 2 sumber untuk klaim inti.

  python3 tools/cek_sumber.py <video-dir> [--offline] [--final] [--strict]   → renders/sumber.md
    --offline  tanpa membuka URL (hanya cek format)
    --final    sebelum tayang: akses > 60 hari pada klaim yang dipakai naskah = PERINGATAN (fakta bisa berubah)

Klaim inti = klaim yang dirujuk adegan hook atau ≥ 2 adegan di script.json ("klaim": [..]).
UA jujur, timeout 15 dtk, cache 7 hari di tools/.cache/cek_sumber/. 401/403/429 = situs memblokir bot → cek manual, bukan mati; 5xx = gangguan sementara (INFO, tidak di-cache).
"""
import datetime as dt, hashlib, json, re, sys, time, urllib.error, urllib.parse, urllib.request
sys.path.insert(0, __import__("os").path.dirname(__file__))
from studio import L, REPO, ordered, report, research_claims, video

UA = "claude-editor-source-check/1.0 (+riset fakta studio; satu permintaan per URL)"
CACHE = REPO / "tools/.cache/cek_sumber"


def probe(url):
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / (hashlib.md5(url.encode()).hexdigest() + ".json")
    if f.exists() and time.time() - f.stat().st_mtime < 7 * 86400:
        return json.loads(f.read_text())["code"]
    code = None
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=15) as r:
                code = r.status
            break
        except urllib.error.HTTPError as e:
            code = e.code
            if e.code not in (401, 403, 405, 400):
                break
        except Exception as e:
            code = f"error:{type(e).__name__}"
        time.sleep(0.5)
    if not (isinstance(code, int) and code >= 500):  # 5xx = gangguan sementara; jangan di-cache
        f.write_text(json.dumps({"code": code}))
    return code


def dom(u):
    h = urllib.parse.urlparse(u).hostname or ""
    parts = h.split(".")
    return ".".join(parts[-3:]) if len(parts) > 2 and parts[-2] in ("co", "go", "ac", "or", "gov", "org", "com") and len(parts[-1]) == 2 else ".".join(parts[-2:])


def official_domains(vdir):
    """Daftar domain resmi: guidelines/kepatuhan-cek.json bila ada, selain itu channels/<pilar>/kepatuhan-cek.json (sejak reset 2026-11-11)."""
    for f in (REPO / "guidelines/kepatuhan-cek.json", vdir.parents[1] / "kepatuhan-cek.json"):
        if f.exists():
            return json.loads(f.read_text()).get("sumber_resmi", [])
    return []


OFFICIAL = []


def official(d):
    return ".go." in "." + d + "." or d.endswith(".gov") or ".gov." in d or ".ac." in d or d.endswith(".edu") \
        or any(d == o or d.endswith("." + o.lstrip(".")) for o in OFFICIAL)


def urls_of(C, n, depth=0):
    """URL klaim n + rujukan 'url klaim k' / 'url di atas' (klaim sebelumnya yang punya URL)."""
    c = C.get(n, {}); out = list(c.get("urls", []))
    if depth > 3:
        return out
    for r in re.findall(r"klaim (\d+)", c.get("text", "")):
        if int(r) != n:
            out += urls_of(C, int(r), depth + 1)
    if re.search(r"url di atas", c.get("text", "")):
        k = n - 1
        while k > 0 and not C.get(k, {}).get("urls"):
            k -= 1
        out += C.get(k, {}).get("urls", [])
    return out


def main(a):
    v = video(a[0]); offline, final, strict = "--offline" in a, "--final" in a, "--strict" in a
    OFFICIAL[:] = official_domains(v["dir"])
    rows = []; add = lambda lv, m: rows.append((lv, m))
    C = research_claims(v["dir"])
    if not C:
        add("GAGAL", "research.md tidak punya klaim bernomor."); print(report(v["dir"], "sumber", "Cek sumber", rows)); return 1
    use, hook = {}, set()
    for lang in ("id", "en"):
        sc = [s for s in ordered(v["cfg"], lang) if L(s.get("vo", {}), lang)]
        for i, s in enumerate(sc):
            for n in (s.get("klaim") if isinstance(s.get("klaim"), list) else []):
                use.setdefault(n, set()).add(s["id"])
                if i == 0:
                    hook.add(n)
    inti = hook | {n for n, s in use.items() if len(s) >= 2}
    today = dt.date.today()
    dead = 0
    for n, c in sorted(C.items()):
        t = c["text"]
        if not urls_of(C, n):
            add("PERINGATAN", f"klaim {n}: tanpa URL.")
        if not c["kekuatan"]:
            add("PERINGATAN", f"klaim {n}: tanpa label kuat/sedang/lemah.")
        dates = re.findall(r"diakses (\d{4}-\d{2}-\d{2})", t)
        if c["urls"] and not dates:
            add("PERINGATAN", f"klaim {n}: tanpa tanggal akses.")
        if final and n in use and dates and (today - dt.date.fromisoformat(min(dates))).days > 60:
            add("PERINGATAN", f"klaim {n} (dipakai naskah): diakses {min(dates)} > 60 hari lalu → cek ulang sebelum tayang.")
        if n in inti:
            ds = {dom(u) for u in urls_of(C, n)}
            if len(ds) < 2:
                if ds and all(official(d) for d in ds):
                    add("INFO", f"klaim inti {n}: satu sumber primer resmi ({sorted(ds)}); boleh, tapi tambah sumber kedua bila ada.")
                else:
                    add("PERINGATAN", f"klaim inti {n}: hanya {len(ds)} domain sumber ({sorted(ds)}); inti cerita butuh ≥ 2 sumber independen.")
        if not offline:
            codes = {u: probe(u.rstrip(".")) for u in c["urls"]}
            alive = [u for u, k in codes.items() if isinstance(k, int) and k < 400]
            for u, code in codes.items():
                if code in (401, 403, 429, 405):
                    add("INFO", f"klaim {n}: {u} → {code} (situs memblokir bot; cek manual di browser).")
                elif isinstance(code, int) and code >= 500:
                    add("INFO", f"klaim {n}: {u} → {code} (server sedang error; ulangi nanti, tidak di-cache).")
                elif not (isinstance(code, int) and code < 400):
                    dead += 1
                    lv = "GAGAL" if n in use and not alive else "PERINGATAN"
                    add(lv, f"klaim {n}: {u} → {code}" + (" (sumber lain di klaim ini masih hidup; ganti/arsipkan tautan)." if alive else "."))
    unused = sorted(set(C) - set(use))
    add("OK", f"{len(C)} klaim; {len(use)} dipakai naskah; inti: {sorted(inti) or '—'}; tidak dipakai: {unused or '—'}"
              + ("" if offline else f"; tautan mati: {dead}"))
    print(report(v["dir"], "sumber", "Cek sumber", rows), end="")
    return 1 if strict and any(lv == "GAGAL" for lv, _ in rows) else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
