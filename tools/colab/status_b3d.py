"""Kemajuan render di VM Colab (pasangan render_b3d.py): colab exec -s NAMA -f tools/colab/status_b3d.py
Mencetak STATUS (waktu relatif), jumlah frame, zip QA yang siap diunduh (baris "QA_ZIP <path>"), error di log, GPU."""
import os, subprocess, glob, time

D = os.environ.get("VM_DASAR", "/content")
H = f"{D}/hasil"
st = open(f"{H}/STATUS").read() if os.path.exists(f"{H}/STATUS") else "belum mulai"
t0 = None
for l in st.strip().splitlines():
    b = l.split()
    waktu = next((int(x) for x in b if x.isdigit() and len(x) == 10), None)
    if waktu and t0 is None:
        t0 = waktu
    print(("%6.1f mnt  " % ((waktu - t0) / 60) if waktu else " " * 12) + " ".join(x for x in b if x != str(waktu)))
fr = glob.glob(f"{H}/frames/f_*.png")
pr = glob.glob(f"{D}/pratinjau/frames/f_*.png")
print("frame produksi:", len(fr), "| frame pratinjau:", len(pr), "| sekarang", "%.1f mnt" % ((time.time() - t0) / 60) if t0 else "")
for z in sorted(glob.glob(f"{H}/qa-*.zip"), key=os.path.getmtime):
    print("QA_ZIP", z)
for z in sorted(glob.glob(f"{H}/cek-*.zip"), key=os.path.getmtime):
    print("CEK_ZIP", z)
for f in sorted(glob.glob(f"{H}/log_*.txt")):
    t = open(f, errors="ignore").read().splitlines()
    err = [l for l in t if "Error" in l or "Traceback" in l or "GAGAL" in l]
    print(os.path.basename(f), "| baris:", len(t), "| error:", err[:3] if err else "-")
print(subprocess.run("nvidia-smi --query-gpu=utilization.gpu,memory.used,power.draw --format=csv,noheader", shell=True,
                     capture_output=True, text=True).stdout.strip())
if os.path.exists(f"{H}/video.mkv"):
    print("video.mkv:", round(os.path.getsize(f"{H}/video.mkv") / 1e6), "MB")
