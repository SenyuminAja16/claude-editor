#!/usr/bin/env python3
"""Langkah akhir setiap video: samakan kenyaringan ke −14 LUFS (YouTube/FB), puncak ≤ −1 dBTP. Video disalin apa adanya.

  python3 tools/kenyaringan.py renders/<video>-mentah.mp4 renders/<video>.mp4 [--lufs -14] [--tp -1.5]

loudnorm 2 lintasan (linear), target puncak −1,5 karena encode AAC menambah ±0,5 dB (Krakatau v1: −1,5 → hasil −1,35 dBTP;
dengan −1 hasilnya −0,78 = lewat batas). Hasil diukur ulang; gagal (exit 1) bila meleset >0,5 LU atau puncak > −1 dBTP.
Sesudahnya jalankan tools/qa_render.py pada hasilnya.
"""
import argparse, json, re, subprocess, sys


def ukur(path, extra=""):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", f"loudnorm=print_format=json{extra}", "-f", "null", "-"],
                       capture_output=True, text=True)
    return json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr).group(0))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("masuk"); ap.add_argument("keluar")
    ap.add_argument("--lufs", type=float, default=-14.0); ap.add_argument("--tp", type=float, default=-1.5)
    o = ap.parse_args()
    if o.masuk == o.keluar: sys.exit("masuk dan keluar harus berbeda (simpan versi mentah)")
    t = f":I={o.lufs}:TP={o.tp}:LRA=11"
    m = ukur(o.masuk, t)
    af = (f"loudnorm=print_format=summary{t}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", o.masuk, "-c:v", "copy", "-af", af, "-c:a", "aac", "-b:a", "320k",
                    "-movflags", "+faststart", o.keluar], check=True)
    h = ukur(o.keluar)
    print(f"sebelum {m['input_i']} LUFS {m['input_tp']} dBTP → sesudah {h['input_i']} LUFS {h['input_tp']} dBTP")
    if abs(float(h["input_i"]) - o.lufs) > 0.5 or float(h["input_tp"]) > -1.0:
        sys.exit("⚠ kenyaringan/puncak di luar batas — periksa (mis. turunkan --tp)")


if __name__ == "__main__":
    main()
