#!/usr/bin/env python3
"""Dasbor status studio: semua video per pilar, stok siap-upload, antrean berikutnya, tenggat, cek yang GAGAL.

  python3 tools/status.py [<pilar>] [--md]      --md: juga tulis docs/status.md
"""
import datetime as dt, json, re, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from studio import CH, REPO, STATUSES, L, jload, video, videos

today = dt.date.today()


def queue(pilar):
    """{judul_bagian: [(no, cells)]} dari bagian Antrean bank-topik.md (per channel bila ada sub-judul ###). Baris ber-✓ dilewati."""
    f = CH / pilar / "bank-topik.md"
    out, on, cur = {}, False, "antrean"
    if not f.exists():
        return out
    for line in f.read_text().splitlines():
        if line.startswith("## "):
            on = line.lower().startswith("## antrean"); continue
        if not on:
            continue
        if line.startswith("### "):
            cur = line[4:].strip(); continue
        m = re.match(r"\|\s*S?(\d{3})\s*\|(.*)", line)
        if m and "✓" not in line:
            out.setdefault(cur, []).append((m.group(1), [c.strip() for c in m.group(2).strip("|").split("|")]))
    return out


def checks(vdir):
    out = []
    for n in ("naskah", "kepatuhan", "duplikat", "variasi"):
        f = vdir / "renders" / f"{n}.md"
        if f.exists():
            g = f.read_text().count("**GAGAL**")
            if g:
                out.append(f"{n}:{g}✗")
    return " ".join(out)


def main(a):
    only = next((x for x in a if not x.startswith("--")), None)
    T = jload(REPO / "docs/tenggat.json", {"tenggat": [], "stok_target": [6, 9]})
    lo, hi = T.get("stok_target", [6, 9])
    out = [f"# Status studio — {today.isoformat()}", ""]
    pilars = [p.name for p in sorted(CH.iterdir()) if (p / "pilar.md").exists() and (not only or p.name == only)]
    for pil in pilars:
        vs = [video(p) for p in videos(pil)]
        cnt = {s: 0 for s in STATUSES}
        for v in vs:
            cnt[v["meta"].get("status", "riset")] = cnt.get(v["meta"].get("status", "riset"), 0) + 1
        stok = cnt.get("siap-upload", 0)
        flag = "🔴" if stok < 3 else ("🟡" if stok < lo else "🟢")
        out += [f"## {pil}", f"Stok siap-upload: **{stok}** {flag} (target {lo}–{hi}) · " +
                " · ".join(f"{s} {n}" for s, n in cnt.items() if n), ""]
        if vs:
            out += ["| Video | Channel (no.) | Seri | Status | Judul | Cek GAGAL |", "|---|---|---|---|---|---|"]
            for v in vs:
                bh = v["meta"].get("bahasa", ["id", "en"]); no = v["meta"].get("nomor", {})
                ttl = next((L(v["meta"].get("title", {}), l) for l in bh if L(v["meta"].get("title", {}), l)), "")
                chs = " + ".join(f"{l.upper()} {no.get(l, str(v['num']).zfill(3))}" for l in bh)
                m = v["meta"]; ser = v["series"] + (f" · {m['lengan']}" if m.get("lengan") else "")
                out.append(f"| {v['name']} | {chs} | {ser} | {m.get('status', '?')} | {ttl[:45]} | {checks(v['dir']) or '—'} |")
            out.append("")
        for sec, rows in queue(pil).items():
            nxt = rows[:3]
            if nxt:
                out.append(f"Berikutnya — {sec}: " + " · ".join(
                    f"{n} {c[0]} {next((x for x in c[1:3] if len(x) > 8), c[1])[:40]}" for n, c in nxt))  # kolom topik = sel panjang pertama
        out.append("")
    td = [t for t in T.get("tenggat", []) if not only or t.get("pilar") == only]
    if td:
        out += ["## Tenggat", ""]
        for t in sorted(td, key=lambda t: t["tanggal"]):
            d = (dt.date.fromisoformat(t["tanggal"]) - today).days
            mark = "🔴" if d < 14 else ("🟡" if d < 45 else "")
            out.append(f"- {t['tanggal']} ({'lewat ' + str(-d) + ' hari' if d < 0 else str(d) + ' hari lagi'}) {mark} {t['apa']}")
    text = "\n".join(out) + "\n"
    print(text)
    if "--md" in a:
        (REPO / "docs/status.md").write_text(text)


if __name__ == "__main__":
    main(sys.argv[1:])
