"""Catat pemakaian compute unit (CU) Colab per sesi render — permintaan pemilik 2026-11-15 ("render di GPU Colab dan dicatat CU-nya").

Pakai (dari akar repo), mengapit satu sesi Colab:
  python3 tools/colab/catat_cu.py mulai   -s gg --video channels/gara-gara/videos/S002-satpam-mal --label "produksi A-D" --gpu G4
  python3 tools/colab/catat_cu.py cek     -s gg      # sampel saldo + laju sekarang (boleh berkali-kali selama render)
  python3 tools/colab/catat_cu.py selesai -s gg      # SESUDAH `colab stop -s gg`: saldo akhir → baris di render-colab.jsonl
  python3 tools/colab/catat_cu.py ringkas --video V  # tulis ulang render-colab.md saja

Sumber angka: `colab usage` (saldo CU + laju CU/jam akun). CU terpakai = saldo awal − saldo akhir; juga perkiraan dari
laju × waktu (saldo kadang telat diperbarui). Status sesi berjalan disimpan di tools/.cache/colab/cu-<sesi>.json.
<video>/render-colab.jsonl = satu baris per sesi; <video>/render-colab.md = tabel + total (otomatis, jangan diedit tangan).
"""
import argparse, datetime as dt, json, os, re, subprocess, sys, time

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CACHE = os.path.join(AKAR, "tools", ".cache", "colab")


def usage():
    r = subprocess.run(["colab", "usage"], capture_output=True, text=True, timeout=120)
    t = r.stdout + r.stderr
    sal = re.search(r"balance:\s*([\d.]+)", t); laju = re.search(r"rate:\s*([\d.]+)", t); akt = re.search(r"assignments:\s*(\d+)", t)
    if not sal:
        raise SystemExit("colab usage tidak terbaca:\n" + t[-400:])
    return dict(t=time.time(), waktu=dt.datetime.now().isoformat(timespec="seconds"), saldo=float(sal.group(1)),
                laju=float(laju.group(1)) if laju else None, aktif=int(akt.group(1)) if akt else None)


def berkas(sesi):
    return os.path.join(CACHE, f"cu-{sesi}.json")


def ringkas(video):
    js = os.path.join(AKAR, video, "render-colab.jsonl")
    rows = [json.loads(l) for l in open(js, encoding="utf-8")] if os.path.exists(js) else []
    L = ["# Catatan pemakaian GPU Colab (compute unit)", "",
         "Ditulis otomatis oleh `tools/colab/catat_cu.py` (pemilik 2026-11-15: render di GPU Colab, catat CU-nya). Jangan diedit tangan.", "",
         "| # | Mulai | Label | GPU | Durasi | Laju CU/jam | CU terpakai (saldo) | CU perkiraan (laju×waktu) | Saldo awal → akhir |",
         "|---|---|---|---|---|---|---|---|---|"]
    tot = tot_p = tot_s = 0
    for i, r in enumerate(rows, 1):
        tot += r["cu_saldo"]; tot_p += r["cu_perkiraan"] or 0; tot_s += r["durasi_dtk"]
        L.append(f"| {i} | {r['mulai'][:16].replace('T', ' ')} | {r['label']} | {r.get('gpu') or '–'} | {r['durasi_dtk'] / 60:.0f} mnt | "
                 f"{r.get('laju_maks') or '–'} | {r['cu_saldo']:.2f} | {r['cu_perkiraan'] if r['cu_perkiraan'] is not None else '–'} | "
                 f"{r['saldo_awal']:.2f} → {r['saldo_akhir']:.2f} |")
    L += ["", f"**Total:** {len(rows)} sesi · {tot_s / 3600:.2f} jam · **{tot:.2f} CU** (perkiraan laju×waktu {tot_p:.2f} CU)"
          + (f" · saldo terakhir {rows[-1]['saldo_akhir']:.2f} CU" if rows else ""), ""]
    open(os.path.join(AKAR, video, "render-colab.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("perintah", choices=["mulai", "cek", "selesai", "ringkas"])
    ap.add_argument("-s", default="gg"); ap.add_argument("--video"); ap.add_argument("--label", default="render"); ap.add_argument("--gpu", default="G4")
    a = ap.parse_args()
    os.makedirs(CACHE, exist_ok=True)
    if a.perintah == "ringkas":
        ringkas(a.video); return
    if a.perintah == "mulai":
        if not a.video:
            raise SystemExit("--video wajib")
        u = usage()
        json.dump(dict(sesi=a.s, video=a.video, label=a.label, gpu=a.gpu, sampel=[u]), open(berkas(a.s), "w"), indent=2)
        print(f"[catat_cu] mulai {a.label}: saldo {u['saldo']:.2f} CU, laju {u['laju']}/jam"); return
    if not os.path.exists(berkas(a.s)):
        raise SystemExit(f"belum ada `mulai` untuk sesi {a.s}")
    st = json.load(open(berkas(a.s)))
    u = usage(); st["sampel"].append(u)
    json.dump(st, open(berkas(a.s), "w"), indent=2)
    s0 = st["sampel"][0]
    if a.perintah == "cek":
        print(f"[catat_cu] {st['label']}: {(u['t'] - s0['t']) / 60:.0f} mnt, saldo {u['saldo']:.2f} CU "
              f"(terpakai {s0['saldo'] - u['saldo']:.2f}), laju {u['laju']}/jam"); return
    # selesai: perkiraan laju × waktu (trapesium antar sampel yang lajunya terbaca)
    sp = st["sampel"]; perk = 0.0; ada = False
    for p, q in zip(sp, sp[1:]):
        if p["laju"] is not None and q["laju"] is not None:
            perk += (p["laju"] + q["laju"]) / 2 * (q["t"] - p["t"]) / 3600; ada = True
    rec = dict(mulai=s0["waktu"], selesai=u["waktu"], label=st["label"], sesi=a.s, gpu=st["gpu"], durasi_dtk=round(u["t"] - s0["t"]),
               saldo_awal=s0["saldo"], saldo_akhir=u["saldo"], cu_saldo=round(s0["saldo"] - u["saldo"], 2),
               cu_perkiraan=round(perk, 2) if ada else None, laju_maks=max((x["laju"] or 0 for x in sp), default=None), sampel=len(sp))
    with open(os.path.join(AKAR, st["video"], "render-colab.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    ringkas(st["video"]); os.remove(berkas(a.s))
    print(f"[catat_cu] {st['label']} selesai: {rec['durasi_dtk'] / 60:.0f} mnt, {rec['cu_saldo']:.2f} CU dari saldo "
          f"(perkiraan {rec['cu_perkiraan']}), saldo kini {u['saldo']:.2f} CU")


if __name__ == "__main__":
    sys.exit(main())
