"""Tulis shots-rencana.json (dibaca skrip 3D, sambung_latar.py, rakit.py, cek_tempo.py) + cek transisi pindah tempat.

Di storyboard_data.py tiap video:
    sys.path.insert(0, <repo>/tools); from rencana_shot import simpan
    TRANSISI = {"9a": ("larut", 0.8), "35a": ("gelap", 1.5)}      # transisi MASUK ke shot itu
    EKOR_BEKU = ["7f"]                                           # frame terakhir bocor → dibekukan saat disambung
    simpan(HERE, shots, total, transisi=TRANSISI, ekor_beku=EKOR_BEKU)
shots = daftar dict dengan minimal id, set, mulai, selesai (detik). Jenis transisi: larut | gelap | putih (gaya-visual.md "Transisi").
Peringatan (dicetak, tidak menghentikan):
  - ganti set tanpa transisi (potong langsung hanya di dalam satu tempat)
  - adegan `pindah` di audio/narasi/timing.json tanpa shot bertransisi dalam ±2,5 dtk dari awal adegannya
  - shot pembuka sesudah pindah < 3 dtk (penonton butuh waktu membaca tempat baru)
  - transisi dengan jenis tidak dikenal / di shot pertama
"""
import json, os

JENIS = ("larut", "gelap", "putih")


def simpan(folder_video, shots, total, fps=24, transisi=None, ekor_beku=(), lapor=True):
    transisi = transisi or {}
    out = []
    for s in shots:
        d = {k: s[k] for k in ("id", "set", "mulai", "selesai")}
        if s["id"] in transisi:
            j, dtk = transisi[s["id"]]
            d["transisi"] = {"jenis": j, "dtk": dtk}
        if s["id"] in ekor_beku:
            d["ekor_beku"] = True
        out.append(d)
    json.dump({"fps": fps, "durasi": total, "shots": out}, open(os.path.join(folder_video, "shots-rencana.json"), "w", encoding="utf-8"), indent=2)
    p = cek(folder_video, out)
    if lapor:
        print(f"shots-rencana.json: {len(out)} shot, {len(transisi)} transisi, {len(ekor_beku)} ekor beku")
        for x in p: print("⚠", x)
    return p


def cek(folder_video, shots):
    p = []
    ids = {s["id"] for s in shots}
    for k, s in enumerate(shots):
        t = s.get("transisi")
        if t and (t["jenis"] not in JENIS): p.append(f"{s['id']}: jenis transisi '{t['jenis']}' tidak dikenal ({'/'.join(JENIS)})")
        if t and k == 0: p.append(f"{s['id']}: transisi di shot pertama tidak berguna")
    ganti = [s for k, s in enumerate(shots) if k and s["set"] != shots[k - 1]["set"] and not s.get("transisi") and s["id"] != "akhir"]
    if ganti:
        p.append(f"{len(ganti)} ganti set tanpa transisi: " + ", ".join(f"{s['id']}@{s['mulai']:.0f}s" for s in ganti[:15]) + (" …" if len(ganti) > 15 else ""))
    tj = os.path.join(folder_video, "audio", "narasi", "timing.json")
    if os.path.exists(tj):
        for a in json.load(open(tj, encoding="utf-8"))["adegan"]:
            if not a.get("pindah"): continue
            dekat = [s for s in shots if abs(s["mulai"] - a["mulai"]) <= 2.5 and s.get("transisi")]
            if not dekat:
                p.append(f"pindah \"{a['pindah']}\" @{a['mulai']:.0f}s tanpa shot bertransisi (±2,5 dtk)")
            else:
                s = dekat[0]
                if s["selesai"] - s["mulai"] < 3.0:
                    p.append(f"{s['id']}: shot pembuka \"{a['pindah']}\" hanya {s['selesai'] - s['mulai']:.1f} dtk (< 3)")
    return p
