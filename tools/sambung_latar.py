#!/usr/bin/env python3
"""Sambung potongan 3D per shot (seg/<id>.mp4, 4:4:4 crf 8) menjadi latar.mp4 (4:2:0 crf 8), dengan TRANSISI.

  python3 tools/sambung_latar.py <folder-video> --seg <folder seg> --keluar <latar.mp4> [--cek]

Membaca <folder-video>/shots-rencana.json. Kolom opsional per shot:
  "transisi": {"jenis": "larut" | "gelap" | "putih", "dtk": 0.6}   transisi MASUK ke shot ini (default: potong)
  "ekor_beku": true                                                 frame terakhir bocor ke shot berikutnya → bekukan
Durasi total TIDAK berubah (narasi tetap sinkron):
  larut = frame terakhir shot sebelumnya memudar di atas awal shot ini selama `dtk` (shot ini sudah bergerak);
  gelap/putih = shot sebelumnya memudar ke hitam/putih di dtk/2 terakhirnya, shot ini muncul dari warna itu di dtk/2 pertama.
Pakai transisi di setiap PINDAH tempat/waktu (gaya-visual.md "Transisi"): larut untuk pindah tempat di hari yang sama,
gelap untuk lompatan waktu/babak, putih hanya untuk kilatan (ledakan).
Shot yang diubah dienkode ulang 4:4:4 crf 8 (folder <keluar>/../seg-transisi), lainnya disalin; kompresi 4:2:0 hanya sekali di akhir.
"""
import argparse, json, os, subprocess, sys

ENC = ["-c:v", "libx264", "-crf", "8", "-tune", "grain", "-preset", "slow", "-pix_fmt", "yuv444p"]


def nf(p):
    return int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                               "stream=nb_read_frames", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip())


def ukuran(p):
    w, h = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                           "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().split(",")
    return int(w), int(h)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--seg", required=True); ap.add_argument("--keluar", required=True)
    ap.add_argument("--cek", action="store_true", help="hanya cek kelengkapan & jumlah frame")
    o = ap.parse_args()
    r = json.load(open(os.path.join(o.video, "shots-rencana.json"), encoding="utf-8"))
    fps = r.get("fps", 24); shots = r["shots"]
    F = lambda s: int(round(s * fps)) + 1
    seg = {s["id"]: os.path.join(o.seg, f"{s['id']}.mp4") for s in shots}
    kurang = [i for i, p in seg.items() if not os.path.exists(p)]
    if kurang:
        sys.exit(f"segmen kurang ({len(kurang)}): {kurang}")
    salah = []
    n = {}
    for s in shots:
        n[s["id"]] = nf(seg[s["id"]]); harap = F(s["selesai"]) - F(s["mulai"])
        if n[s["id"]] != harap: salah.append(f"{s['id']} {n[s['id']]}≠{harap}")
    trans = [(s["id"], s["transisi"]) for s in shots if s.get("transisi")]
    print(f"{len(shots)} shot, {sum(n.values())} frame, {len(trans)} transisi:",
          ", ".join(f"{i} {t['jenis']} {t.get('dtk', 0.6)}s" for i, t in trans) or "-")
    if salah:
        print("PERINGATAN jumlah frame beda dari rencana:", "; ".join(salah))
    if o.cek:
        return
    tmp = os.path.join(os.path.dirname(os.path.abspath(o.keluar)), "seg-transisi"); os.makedirs(tmp, exist_ok=True)
    pakai = dict(seg)
    # 1) ekor beku
    for s in shots:
        if s.get("ekor_beku"):
            i = s["id"]; out = os.path.join(tmp, f"{i}.ekor.mp4")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", pakai[i], "-vf",
                            f"trim=end_frame={n[i] - 1},tpad=stop_mode=clone:stop=1", *ENC, out], check=True)
            pakai[i] = out
    # 2) transisi: ubah ekor shot sebelumnya (gelap/putih) dan awal shot ini
    for k, s in enumerate(shots):
        t = s.get("transisi")
        if not t or k == 0:
            continue
        i, prev = s["id"], shots[k - 1]["id"]
        d = float(t.get("dtk", 0.6)); jenis = t["jenis"]
        w, h = ukuran(pakai[i])
        if jenis in ("gelap", "putih"):
            warna = "black" if jenis == "gelap" else "white"; half = d / 2
            dur_prev = n[prev] / fps
            out_p = os.path.join(tmp, f"{prev}.keluar.mp4")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", pakai[prev], "-vf",
                            f"fade=t=out:st={dur_prev - half:.4f}:d={half:.4f}:color={warna}", *ENC, out_p], check=True)
            pakai[prev] = out_p
            out_i = os.path.join(tmp, f"{i}.masuk.mp4")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", pakai[i], "-vf",
                            f"fade=t=in:st=0:d={half:.4f}:color={warna}", *ENC, out_i], check=True)
            pakai[i] = out_i
        elif jenis == "larut":
            akhir = os.path.join(tmp, f"{prev}.akhir.png")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", pakai[prev], "-vf", f"select=eq(n\\,{n[prev] - 1})",
                            "-frames:v", "1", akhir], check=True)
            out_i = os.path.join(tmp, f"{i}.larut.mp4")
            fc = (f"[1:v]scale={w}:{h},format=yuva444p,fade=t=out:st=0:d={d:.4f}:alpha=1[a];"
                  f"[0:v][a]overlay=eof_action=pass:format=auto,format=yuv444p[v]")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", pakai[i], "-loop", "1", "-framerate", str(fps), "-t", f"{d:.4f}",
                            "-i", akhir, "-filter_complex", fc, "-map", "[v]", *ENC, out_i], check=True)
            pakai[i] = out_i
        else:
            sys.exit(f"{i}: jenis transisi tidak dikenal: {jenis}")
        for j in (prev, i):
            if nf(pakai[j]) != n[j]:
                sys.exit(f"transisi {jenis} mengubah jumlah frame {j}: {nf(pakai[j])}≠{n[j]}")
    daftar = os.path.join(tmp, "daftar.txt")
    with open(daftar, "w") as f:
        for s in shots:
            f.write(f"file '{os.path.abspath(pakai[s['id']])}'\n")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", daftar, "-r", str(fps), "-c:v", "libx264",
                    "-crf", "8", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", o.keluar], check=True)
    total = nf(o.keluar)
    print("latar", o.keluar, "frame", total, "(harap", sum(n.values()), ")")
    if total != sum(n.values()):
        sys.exit("jumlah frame latar tidak cocok")


if __name__ == "__main__":
    main()
