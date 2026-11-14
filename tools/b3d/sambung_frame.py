"""Ganti rentang frame di video lossless (x264rgb qp0) dengan frame PNG hasil render ulang — tanpa render ulang semuanya.

Pakai:
  python3 tools/b3d/sambung_frame.py LAMA.mkv FOLDER_FRAMES BARU.mkv 156-262 375-495 1015-1092
FOLDER_FRAMES berisi f_NNNN.png bernomor global (1-based, sama dengan nomor frame Blender, keluaran `--range`).
Frame di luar rentang disalin apa adanya; hasil diperiksa: jumlah frame sama, frame di luar rentang identik bit-demi-bit.
"""
import os, subprocess, sys, hashlib

lama, folder, baru, *rentang = sys.argv[1:]
seg = sorted(tuple(int(v) for v in r.split("-")) for r in rentang)
n_lama = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                             "stream=nb_read_frames", "-of", "csv=p=0", lama], capture_output=True, text=True, check=True).stdout)
for a, b in seg:
    hilang = [f for f in range(a, b + 1) if not os.path.exists(os.path.join(folder, f"f_{f:04d}.png"))]
    assert not hilang, f"frame tidak ada: {hilang[:5]}…"

inp, fc, lab, prev = ["-i", lama], [], [], 1
for a, b in seg:
    if a > prev:
        fc.append(f"[0:v]trim=start_frame={prev - 1}:end_frame={a - 1},setpts=PTS-STARTPTS,format=gbrp[v{len(lab)}]"); lab.append(f"[v{len(lab)}]")
    k = len(inp) // 2
    inp += ["-framerate", "24", "-start_number", str(a), "-i", os.path.join(folder, "f_%04d.png")]
    fc.append(f"[{k}:v]trim=end_frame={b - a + 1},setpts=PTS-STARTPTS,format=gbrp[v{len(lab)}]"); lab.append(f"[v{len(lab)}]")
    prev = b + 1
if prev <= n_lama:
    fc.append(f"[0:v]trim=start_frame={prev - 1},setpts=PTS-STARTPTS,format=gbrp[v{len(lab)}]"); lab.append(f"[v{len(lab)}]")
fc.append("".join(lab) + f"concat=n={len(lab)}:v=1[out]")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[out]", "-r", "24",
                "-c:v", "libx264rgb", "-qp", "0", "-preset", "medium", baru], check=True)


def md5(path, n):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-vf", f"select=eq(n\\,{n - 1})", "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return hashlib.md5(raw).hexdigest()


n_baru = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                             "stream=nb_read_frames", "-of", "csv=p=0", baru], capture_output=True, text=True, check=True).stdout)
assert n_baru == n_lama, (n_lama, n_baru)
cek = sorted({1, n_lama} | {f for a, b in seg for f in (a - 1, b + 1) if 1 <= f <= n_lama})
for f in cek:
    assert md5(lama, f) == md5(baru, f), f"frame {f} di luar rentang berubah"
for a, b in seg:
    print(f"rentang {a}-{b}: frame {a} {'berubah' if md5(lama, a) != md5(baru, a) else 'SAMA (periksa!)'}")
print(f"ok: {n_baru} frame, frame di luar rentang identik ({len(cek)} titik dicek)")
