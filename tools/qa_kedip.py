#!/usr/bin/env python3
"""QA kedip.

Mode biasa: tiap frame (64x36) dibandingkan dengan median 9 frame di sekitarnya, lalu frame yang menyimpang > 4 dicetak.
  uv run --with numpy python3 tools/qa_kedip.py video.mp4      # numpy tidak ada di python sistem
Frame lonjak yang SAMA di setiap render ulang berarti penyebabnya deterministik (scene/kamera), bukan acak.

Mode --pse: cek keamanan kejang fotosensitif, mengikuti ambang umum WCAG 2.x / ITU-R BT.1702 (disederhanakan).
  uv run --with numpy python3 tools/qa_kedip.py video.mp4 --pse [--ambang 0.10] [--luas 0.25] [--maks 3] [--json hasil.json]
- Luminans relatif tiap piksel (sRGB → linear, Y = 0,2126R + 0,7152G + 0,0722B; skala 0–1), video diperkecil ke 96x54.
- Transisi: ≥ --luas layar berubah |ΔY| ≥ --ambang dalam ≤ 3 frame dengan arah sama, dan sisi gelapnya < 0,8. Frame berurutan
  yang searah digabung menjadi satu transisi.
- Kedip = sepasang transisi berlawanan arah. GAGAL bila ada jendela 1 detik dengan lebih dari --maks kedip.
- Kedip merah: ≥ --luas layar masuk/keluar "merah jenuh" (R/(R+G+B) ≥ 0,8 dalam linear, R ≥ 0,1) dengan batas jumlah yang sama.
- Potongan antar-shot (gelap ke terang) ikut terhitung sebagai transisi. Itu disengaja, karena potongan cepat juga terasa sebagai kedip.
Kode keluar 1 bila GAGAL. Aturan video Short 003: kecerahan berubah > 20 % pada > ¼ layar paling banyak 3×/detik, tanpa kedip merah.
Ambang bawaan 0,10 lebih ketat daripada 20 % itu.
"""
import argparse, json, subprocess, sys
import numpy as np


def baca(f, W, H):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)


def fps_video(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", f],
                       capture_output=True, text=True).stdout.strip()
    a, _, b = r.partition("/")
    return float(a) / float(b or 1) if a else 30.0


def mode_lama(f):
    W, H = 64, 36
    a = baca(f, W, H).astype(float)
    d = [np.abs(a[i] - a[i - 1]).mean() for i in range(1, len(a))]
    med = np.stack([np.median(a[max(0, i - 4):i + 5], axis=0) for i in range(len(a))])     # median 9 frame per piksel
    e = np.abs(a - med).mean(axis=(1, 2, 3))
    bad = [i for i in range(len(a)) if e[i] > 4]
    print(len(a), "frame; beda median", round(float(np.median(d)), 2), "maks", round(max(d), 2), "| simpang median maks", round(float(e.max()), 2),
          "| frame lonjak:", bad[:40])


def transisi(seri_fraksi_tanda):
    """seri: list (fraksi, tanda) per frame → daftar (frame, tanda) transisi; frame berurutan searah digabung."""
    out = []
    aktif = 0
    for i, (fr, s) in enumerate(seri_fraksi_tanda):
        if s != 0 and s != aktif:
            out.append((i, s))
        aktif = s if s != 0 else 0
    return out


def hitung_kedip(trans, fps, maks):
    """Kedip = pasangan transisi berlawanan. Kembalikan (kedip terbanyak dalam 1 dtk, frame awal jendela itu, daftar jendela gagal)."""
    # transisi selalu bergantian arah (yang searah sudah digabung) → kedip dalam jendela = jumlah transisi // 2
    t = [f for f, _ in trans]
    terbanyak, awal, gagal = 0, None, []
    j = 0
    for i, f in enumerate(t):
        while t[j] <= f - fps:
            j += 1
        n = (i - j + 1) // 2
        if n > terbanyak:
            terbanyak, awal = n, t[j]
        if n > maks:
            gagal.append(t[j])
    return terbanyak, awal, sorted(set(gagal)), len(t) // 2


def mode_pse(a_):
    W, H = 96, 54
    a = baca(a_.video, W, H).astype(np.float32) / 255.0
    fps = fps_video(a_.video)
    lin = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    Y = lin[..., 0] * 0.2126 + lin[..., 1] * 0.7152 + lin[..., 2] * 0.0722
    jum = lin.sum(-1) + 1e-6
    merah = (lin[..., 0] / jum >= 0.8) & (lin[..., 0] >= 0.1)
    n = len(Y)
    umum, red = [], []
    for i in range(n):
        best = (0.0, 0)
        for k in (1, 2, 3):
            if i - k < 0:
                break
            d = Y[i] - Y[i - k]
            gelap = np.minimum(Y[i], Y[i - k])
            m = (np.abs(d) >= a_.ambang) & (gelap < 0.8)
            fr = float(m.mean())
            if fr >= a_.luas:
                s = 1 if float(d[m].mean()) > 0 else -1
                if fr > best[0]:
                    best = (fr, s)
        umum.append(best)
        if i == 0:
            red.append((0.0, 0))
        else:
            masuk = float((merah[i] & ~merah[i - 1]).mean()); keluar = float((merah[i - 1] & ~merah[i]).mean())
            if max(masuk, keluar) >= a_.luas:
                red.append((max(masuk, keluar), 1 if masuk >= keluar else -1))
            else:
                red.append((0.0, 0))
    tu, tr = transisi(umum), transisi(red)
    ku = hitung_kedip(tu, fps, a_.maks)
    kr = hitung_kedip(tr, fps, a_.maks)
    dt = lambda f: f"{f / fps:.2f}s"
    lulus = not ku[2] and not kr[2]
    print(f"{a_.video}: {n} frame @ {fps:g} fps | ambang ΔY {a_.ambang} pada ≥{a_.luas:.0%} layar | batas {a_.maks} kedip/dtk")
    print(f"  transisi umum: {len(tu)} · kedip {ku[3]} · terbanyak dalam 1 dtk: {ku[0]}" + (f" (mulai {dt(ku[1])})" if ku[1] is not None else ""))
    if tu:
        print("  transisi di:", ", ".join(f"{dt(f)}{'↑' if s > 0 else '↓'}" for f, s in tu[:60]))
    print(f"  transisi merah: {len(tr)} · kedip merah {kr[3]} · terbanyak dalam 1 dtk: {kr[0]}")
    if ku[2]:
        print("  GAGAL kedip umum, jendela mulai:", ", ".join(dt(f) for f in ku[2][:30]))
    if kr[2]:
        print("  GAGAL kedip merah, jendela mulai:", ", ".join(dt(f) for f in kr[2][:30]))
    print("  LULUS" if lulus else "  GAGAL")
    if a_.json:
        json.dump(dict(video=a_.video, fps=fps, frame=n, ambang=a_.ambang, luas=a_.luas, maks=a_.maks, lulus=lulus,
                       transisi=[dict(t=round(f / fps, 3), arah=s) for f, s in tu], kedip_terbanyak=ku[0],
                       transisi_merah=[dict(t=round(f / fps, 3), arah=s) for f, s in tr], kedip_merah_terbanyak=kr[0],
                       gagal=[round(f / fps, 3) for f in ku[2]], gagal_merah=[round(f / fps, 3) for f in kr[2]]),
                  open(a_.json, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    return 0 if lulus else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--pse", action="store_true", help="cek keamanan kejang fotosensitif")
    ap.add_argument("--ambang", type=float, default=0.10, help="perubahan luminans relatif (0–1) yang dihitung")
    ap.add_argument("--luas", type=float, default=0.25, help="fraksi layar minimum")
    ap.add_argument("--maks", type=int, default=3, help="kedip maksimum per detik")
    ap.add_argument("--json")
    a = ap.parse_args()
    if a.pse:
        sys.exit(mode_pse(a))
    mode_lama(a.video)
