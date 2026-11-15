"""Jalankan render (Blender) sambil mencatat pemakaian GPU lokal — permintaan pemilik 2026-11-15 ("pakai GPU, tapi catat penggunaannya").

Pakai (dari akar repo):
  python3 tools/b3d/catat_gpu.py --video channels/gara-gara/videos/S002-satpam-mal --label "set A anim" -- \
      blender -b --gpu-backend vulkan -P .../adegan_satpam.py -- --set A --anim
  python3 tools/b3d/catat_gpu.py --video <folder video> --ringkas      # hanya tulis ulang ringkasan

Selama perintah berjalan, nvidia-smi dibaca tiap --tiap detik (VRAM terpakai, utilisasi, suhu, daya, clock).
Setiap render = satu baris JSON di <video>/render-gpu.jsonl; <video>/render-gpu.md = tabel semua render + total
(waktu GPU, energi Wh, puncak VRAM, suhu tertinggi). Keluaran perintah diteruskan ke layar; kode keluar ikut perintah.
Frame terhitung dari baris "Saved:" / "Fra:" Blender. Peringatan bila VRAM ≥ 95 % atau suhu ≥ 87 °C.
"""
import argparse, datetime as dt, json, os, re, subprocess, sys, threading, time

KOLOM = "memory.used,memory.total,utilization.gpu,temperature.gpu,power.draw,clocks.sm"


def baca_gpu():
    try:
        r = subprocess.run(["nvidia-smi", f"--query-gpu={KOLOM}", "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=5)
        v = [x.strip() for x in r.stdout.strip().split("\n")[0].split(",")]
        f = lambda x: float(x) if x not in ("[N/A]", "N/A", "") else None
        return dict(vram=f(v[0]), vram_total=f(v[1]), util=f(v[2]), suhu=f(v[3]), daya=f(v[4]), clock=f(v[5]))
    except Exception:
        return None


def nama_gpu():
    try:
        return subprocess.run(["nvidia-smi", "--query-gpu=name,driver_version", "--format=csv,noheader"], capture_output=True, text=True,
                              timeout=5).stdout.strip()
    except Exception:
        return "?"


def ringkas(video):
    js = os.path.join(video, "render-gpu.jsonl")
    rows = [json.loads(l) for l in open(js, encoding="utf-8")] if os.path.exists(js) else []
    L = ["# Catatan pemakaian GPU lokal", "",
         "Ditulis otomatis oleh `tools/b3d/catat_gpu.py` (pemilik 2026-11-15: render pakai GPU lokal, catat pemakaiannya). Jangan diedit tangan.", "",
         "| # | Mulai | Label | Durasi | Frame | dtk/frame | VRAM puncak | Util rata² | Suhu maks | Daya rata² / puncak | Energi | Keluar |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    tot_s = tot_wh = tot_f = 0; vmax = smax = 0
    for i, r in enumerate(rows, 1):
        d = r["durasi_dtk"]; tot_s += d; tot_wh += r.get("energi_wh") or 0; tot_f += r.get("frame") or 0
        vmax = max(vmax, r.get("vram_puncak_mib") or 0); smax = max(smax, r.get("suhu_maks") or 0)
        dpf = f"{d / r['frame']:.1f}" if r.get("frame") else "–"
        L.append(f"| {i} | {r['mulai'][:16].replace('T', ' ')} | {r['label']} | {d / 60:.1f} mnt | {r.get('frame') or '–'} | {dpf} | "
                 f"{r.get('vram_puncak_mib') or '–'} / {r.get('vram_total_mib') or '–'} MiB | {r.get('util_rata') or '–'} % | "
                 f"{r.get('suhu_maks') or '–'} °C | {r.get('daya_rata') or '–'} / {r.get('daya_puncak') or '–'} W | "
                 f"{r.get('energi_wh') or '–'} Wh | {r['kode_keluar']} |")
    L += ["", f"**Total:** {len(rows)} render · {tot_s / 3600:.2f} jam GPU · {tot_f} frame · {tot_wh:.0f} Wh (±{tot_wh / 1000:.2f} kWh) · "
          f"VRAM puncak {vmax:.0f} MiB · suhu tertinggi {smax:.0f} °C", ""]
    if rows: L.append(f"GPU: {rows[-1].get('gpu', '?')}")
    open(os.path.join(video, "render-gpu.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True); ap.add_argument("--label", default="render"); ap.add_argument("--tiap", type=float, default=2.0)
    ap.add_argument("--ringkas", action="store_true"); ap.add_argument("cmd", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    if a.ringkas or not a.cmd:
        ringkas(a.video); return
    cmd = a.cmd[1:] if a.cmd[0] == "--" else a.cmd
    sampel = []; stop = threading.Event()

    def poll():
        while not stop.is_set():
            g = baca_gpu()
            if g: sampel.append((time.time(), g))
            stop.wait(a.tiap)
    th = threading.Thread(target=poll, daemon=True); th.start()
    t0 = time.time(); mulai = dt.datetime.now().isoformat(timespec="seconds")
    frame = 0; fra = set()
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
    for line in p.stdout:
        sys.stdout.write(line)
        if line.startswith("Saved:"): frame += 1
        m = re.match(r"Fra:(\d+)", line)
        if m: fra.add(int(m.group(1)))
    p.wait(); stop.set(); th.join(timeout=5)
    d = time.time() - t0
    g = [s for _, s in sampel]
    av = lambda k: round(sum(x[k] for x in g if x[k] is not None) / max(1, sum(1 for x in g if x[k] is not None)), 1) if g else None
    mx = lambda k: max((x[k] for x in g if x[k] is not None), default=None)
    wh = 0.0
    for (t1, s1), (t2, s2) in zip(sampel, sampel[1:]):
        if s1["daya"] is not None and s2["daya"] is not None: wh += (s1["daya"] + s2["daya"]) / 2 * (t2 - t1) / 3600
    rec = dict(mulai=mulai, selesai=dt.datetime.now().isoformat(timespec="seconds"), label=a.label, perintah=" ".join(cmd),
               durasi_dtk=round(d, 1), frame=frame or len(fra) or None, vram_puncak_mib=mx("vram"), vram_total_mib=mx("vram_total"),
               util_rata=av("util"), util_maks=mx("util"), suhu_maks=mx("suhu"), daya_rata=av("daya"), daya_puncak=mx("daya"),
               energi_wh=round(wh, 1), sampel=len(g), kode_keluar=p.returncode, gpu=nama_gpu())
    with open(os.path.join(a.video, "render-gpu.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    ringkas(a.video)
    peringatan = []
    if rec["vram_puncak_mib"] and rec["vram_total_mib"] and rec["vram_puncak_mib"] >= 0.95 * rec["vram_total_mib"]: peringatan.append("VRAM ≥95 %")
    if rec["suhu_maks"] and rec["suhu_maks"] >= 87: peringatan.append("suhu ≥87 °C")
    print(f"[catat_gpu] {a.label}: {d / 60:.1f} mnt, {rec['frame']} frame, VRAM puncak {rec['vram_puncak_mib']} MiB, "
          f"suhu maks {rec['suhu_maks']} °C, {rec['energi_wh']} Wh" + (f"  ⚠ {', '.join(peringatan)}" if peringatan else ""))
    sys.exit(p.returncode)


if __name__ == "__main__":
    main()
