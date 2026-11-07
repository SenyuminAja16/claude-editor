#!/usr/bin/env python3
"""Paket reviu ustaz untuk episode Kisah Islami (naskah + dalil + visual) dan pencatatan hasilnya.

  python3 tools/reviu_ustaz.py <video-dir>                → renders/reviu-ustaz.html + .pdf (Chrome headless)
  python3 tools/reviu_ustaz.py <video-dir> --hasil disetujui|revisi|ditolak [--peninjau "…"] [--catatan "…"]
      → meta.json "reviu_ustaz" {status, tanggal, peninjau, catatan, naskah_md5}

Persetujuan terkunci ke md5 script.json: naskah diubah setelah disetujui → status gugur (cek_kepatuhan --final GAGAL).
Lembar kontak visual: jalankan dulu `tools/produce.sh --animatic <video>` agar renders/<ep>-id.sheet.jpg ada.
"""
import datetime as dt, hashlib, html, json, shutil, subprocess, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from studio import L, ordered, research_claims, video

RULES = [
    "Nabi ﷺ, keluarga beliau, para sahabat (termasuk tokoh yang kelak menjadi sahabat) tidak divisualkan dalam bentuk apa pun: "
    "gambar, siluet, bayangan, cahaya berbentuk manusia, atau aktor suara.",
    "Malaikat tidak digambar.",
    "Ayat ditulis dari sumber resmi dengan tasykil + rujukan QS [surah]: [ayat]; tidak dianimasikan per huruf; tidak di atas musik.",
    "Hadis dengan rujukan kitab + nomor + derajat; hanya yang sahih/hasan untuk inti cerita.",
    "Tanpa musik melodis.",
]


def md5(v):
    return hashlib.md5((v["dir"] / "composition/script.json").read_bytes()).hexdigest()


def paket(v):
    C = research_claims(v["dir"])
    meta = v["meta"]; ep = v["cfg"].get("episode", v["name"][:3])
    e = html.escape
    rows = []
    for i, s in enumerate(ordered(v["cfg"], "id"), 1):
        vo = L(s.get("vo", {}), "id")
        if not vo:
            continue
        k = s.get("klaim")
        refs = "".join(f"<li><b>[{n}]</b> {e(C.get(n, {}).get('text', '— tidak ada di research.md —'))}</li>"
                       for n in (k if isinstance(k, list) else []))
        tx = s.get("text", {})
        layar = " · ".join(str(x) for kk, x in (tx.items() if isinstance(tx, dict) else []) if kk == "id" or kk.endswith("_id"))
        rows.append(f"<tr><td>{i}<br><small>{e(s['id'])}</small></td><td><p>{e(vo)}</p>"
                    f"{'<p class=l>Teks layar: ' + e(layar) + '</p>' if layar else ''}"
                    f"<ul>{refs or '<li><i>' + e(str(k or 'tanpa rujukan')) + '</i></li>'}</ul></td>"
                    f"<td class=box>☐ Sesuai<br>☐ Revisi<br><br><br></td></tr>")
    sheet = v["dir"] / "renders" / f"{ep}-id.sheet.jpg"
    img = f'<h2>Visual (lembar kontak)</h2><img src="{sheet.name}">' if sheet.exists() else \
        "<h2>Visual</h2><p><b>Lembar kontak belum ada.</b> Jalankan <code>tools/produce.sh --animatic</code> lalu buat ulang paket.</p>"
    doc = f"""<!doctype html><html lang="id"><meta charset="utf-8"><title>Reviu ustaz — {e(v['name'])}</title>
<style>body{{font:11pt/1.5 "Noto Sans",Arial,sans-serif;margin:18mm;color:#111}}h1{{font-size:16pt;margin:0}}
table{{border-collapse:collapse;width:100%}}td,th{{border:1px solid #999;padding:6px;vertical-align:top}}
td.box{{width:22%}}small{{color:#666}}p.l{{color:#555;font-size:9.5pt}}ul{{font-size:9pt;color:#333;margin:4px 0 0 16px;padding:0}}
img{{max-width:100%}}.meta td{{border:none;padding:2px 8px 2px 0}}</style>
<h1>Lembar reviu ustaz</h1>
<table class=meta><tr><td>Episode</td><td><b>{e(v['name'])}</b> — {e(L(meta.get('title', {}), 'id'))}</td></tr>
<tr><td>Seri</td><td>Kisah Islami (Lembar Zaman)</td></tr><tr><td>Tanggal paket</td><td>{dt.date.today().isoformat()}</td></tr>
<tr><td>Versi naskah</td><td><code>{md5(v)[:10]}</code> (persetujuan berlaku untuk versi ini)</td></tr></table>
<h2>Aturan yang kami pegang</h2><ol>{''.join(f'<li>{e(r)}</li>' for r in RULES)}</ol>
<h2>Naskah per adegan + rujukan</h2>
<table><tr><th>#</th><th>Narasi (dibacakan TTS) dan rujukan</th><th>Penilaian & catatan</th></tr>{''.join(rows)}</table>
{img}
<h2>Kesimpulan peninjau</h2><p>☐ Disetujui &nbsp; ☐ Disetujui dengan revisi kecil &nbsp; ☐ Perlu revisi besar &nbsp; ☐ Ditolak</p>
<p>Catatan umum:</p><div style="height:40mm;border:1px solid #999"></div>
<p>Nama & tanggal: ______________________________</p></html>"""
    out = v["dir"] / "renders" / "reviu-ustaz.html"
    out.parent.mkdir(exist_ok=True); out.write_text(doc)
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    pdf = out.with_suffix(".pdf")
    if chrome:
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf}", out.as_uri()], capture_output=True, timeout=120)
    print(f"paket: {out}" + (f"\nPDF: {pdf}" if pdf.exists() else "\n(PDF gagal dibuat; buka HTML lalu cetak ke PDF)"))
    if not any(isinstance(s.get("klaim"), list) for s in ordered(v["cfg"], "id")):
        print("PERINGATAN: naskah belum punya rujukan klaim per adegan (jalankan /naskah).")


def hasil(v, a):
    st = a[a.index("--hasil") + 1]
    if st not in ("disetujui", "revisi", "ditolak"):
        sys.exit("--hasil harus disetujui|revisi|ditolak")
    g = lambda f: a[a.index(f) + 1] if f in a else ""
    m = v["meta"]
    m["reviu_ustaz"] = {"status": st, "tanggal": dt.date.today().isoformat(), "peninjau": g("--peninjau"),
                        "catatan": g("--catatan"), "naskah_md5": md5(v)}
    m.setdefault("history", []).append({"date": dt.date.today().isoformat(), "status": m.get("status"), "note": f"reviu ustaz: {st}"})
    (v["dir"] / "meta.json").write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n")
    fb = v["dir"] / "feedback.md"
    if fb.exists():
        lines = fb.read_text().rstrip().split("\n")
        idx = max((i for i, l in enumerate(lines) if l.startswith("|")), default=len(lines) - 1)
        lines.insert(idx + 1, f"| {dt.date.today().isoformat()} | ustaz | Reviu ustaz: **{st}**. {g('--catatan')} | "
                              f"{'—' if st == 'disetujui' else 'revisi naskah/visual, kirim ulang'} | hanya video ini |")
        fb.write_text("\n".join(lines) + "\n")
    print(f"reviu_ustaz = {m['reviu_ustaz']}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    v = video(a[0])
    hasil(v, a) if "--hasil" in a else paket(v)
