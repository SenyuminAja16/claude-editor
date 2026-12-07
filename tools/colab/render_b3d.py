"""Render adegan Blender (tools/b3d) di VM Colab G4, dengan QA per set selagi render berjalan — dijalankan di VM lewat
`colab exec -f`. Dari laptop pakai pembungkusnya: python3 tools/colab/colab_b3d.py (lihat docstring di sana).

TAHAP (env, default "render"):
  render  pasang Blender 4.5.16 (sama dengan laptop) → ekstrak /content/bundel.zip → (opsional PRATINJAU) render seluruh
          video resolusi rendah ke /content/pratinjau + lembar QA → render produksi per set ke /content/hasil/frames.
          Sesudah TIAP set selesai: lembar_qa mode folder untuk set itu → /content/hasil/qa-<set>.zip (unduh & periksa
          selagi set berikutnya dirender). TIDAK merakit video: tunggu perintah "rakit" supaya perbaikan masuk dulu.
  ulang   ekstrak ulang bundel (skrip yang sudah diperbaiki), render ulang SHOT tertentu (menimpa frame-nya), QA shot itu
          → /content/hasil/qa-ulang-<n>.zip. Bisa berjalan bersamaan dengan render utama (GPU cukup besar).
  rakit   semua frame → /content/hasil/video.mkv (x264rgb qp0, identik bit-demi-bit dengan PNG; MUTU=crf12 → x264 crf 12
          yuv420p, jauh lebih kecil untuk video panjang).
  JOBS    (tahap render) JSON [[nama, set, "argumen"], ...] mis. "--shot 3a,3b" → PAR proses Blender paralel di satu GPU;
          tiap job selesai → QA shot-nya → qa-<nama>.zip.
  cek     pasang Blender bila belum → ekstrak bundel → gambar diam `--cek` tiap set di SETS (+ ARGS, mis. "--tiga --shot 20a")
          → /content/hasil/cek-<LABEL>.zip (<set>/cek/*.png + log). Tidak menghapus hasil render lain. Untuk membangun set:
          semua render (termasuk cek kecil) di GPU Colab, bukan di laptop.
Env: SKRIP (adegan .py relatif akar repo), SETS ("A B C"), RES (1080x1920), SAMPLES (64), STORYBOARD (md, untuk QA),
     PRATINJAU ("270x480:8" = res:sampel; kosong = tanpa pratinjau), SHOT ("5b,6a" untuk ulang), LABEL & ARGS (cek), JOBS & PAR (cek paralel).
Status: /content/hasil/STATUS (dibaca status_b3d.py). Tidak menunggu render (batas waktu sel exec).
"""
import os, subprocess, zipfile, shutil, textwrap, time

E = os.environ.get
TAHAP = E("TAHAP", "render")
SKRIP = E("SKRIP"); SETS = E("SETS", "A"); RES = E("RES", "1080x1920"); SAMPLES = E("SAMPLES", "64")
SB = E("STORYBOARD", ""); PRAT = E("PRATINJAU", ""); SHOT = E("SHOT", ""); LABEL = E("LABEL", "cek"); ARGS = E("ARGS", "")
D = E("VM_DASAR", "/content")                 # UJI_LOKAL=1 VM_DASAR=<folder> BLENDER=<path>: uji alur di laptop
LOKAL = bool(E("UJI_LOKAL"))
H = f"{D}/hasil"; ST = f"{D}/studio"; BLENDER = E("BLENDER", f"{D}/blender/blender")
sh = lambda c: subprocess.run(c, shell=True, check=True, capture_output=True, text=True).stdout


def lepas(cmd, nama):
    path = f"{D}/{nama}.sh"
    open(path, "w").write(cmd); os.chmod(path, 0o755)
    subprocess.Popen(f"nohup {path} > {H}/{nama}.log 2>&1 &", shell=True)


def ekstrak():
    shutil.rmtree(ST, ignore_errors=True)
    zipfile.ZipFile(f"{D}/bundel.zip").extractall(ST)


QA = textwrap.dedent(f"""\
    qa() {{  # qa <folder frame> <shots.json> <keluar> <argumen lembar_qa...> ; hasil di-zip tanpa folder frames/
      local fr=$1 js=$2 out=$3; shift 3
      [ -n "{SB}" ] || return 0
      python3 {ST}/tools/b3d/lembar_qa.py $fr {ST}/{SB} $out --shots $js "$@" >> {H}/log_qa.txt 2>&1 \\
        && (cd $out && zip -q -r {H}/$(basename $out).zip . -x 'frames/*') \\
        && echo "QA $(basename $out) $(date +%s)" >> {H}/STATUS || echo "GAGAL QA $(basename $out)" >> {H}/STATUS
    }}
    """)
NV = "/usr/lib64-nvidia" if os.path.isdir("/usr/lib64-nvidia") else "/usr/lib/x86_64-linux-gnu"
ENV = f"export STUDIO_ROOT={ST} LD_LIBRARY_PATH={NV}:$LD_LIBRARY_PATH\n"
BL = f"{BLENDER} -b --gpu-backend vulkan -P {ST}/{SKRIP} --"

def pasang():
    if LOKAL:
        return
    if not os.path.exists(f"{D}/blender/blender"):
        sh("cd /content && wget -q https://download.blender.org/release/Blender4.5/blender-4.5.16-linux-x64.tar.xz && "
           "tar xf blender-4.5.16-linux-x64.tar.xz && mv blender-4.5.16-linux-x64 blender && rm blender-4.5.16-linux-x64.tar.xz")
    sh("apt-get -qq update > /dev/null && apt-get -qq install -y libegl1 libgl1 libglvnd0 libvulkan1 libxi6 libxxf86vm1 libxfixes3 "
       "libxrender1 libxkbcommon0 libsm6 libice6 ffmpeg zip fonts-dejavu-core > /dev/null")
    os.makedirs("/usr/share/glvnd/egl_vendor.d", exist_ok=True); os.makedirs("/usr/share/vulkan/icd.d", exist_ok=True)
    for p, isi in (("/usr/share/glvnd/egl_vendor.d/10_nvidia.json", '{"file_format_version":"1.0.0","ICD":{"library_path":"libEGL_nvidia.so.0"}}'),
                   ("/usr/share/vulkan/icd.d/nvidia_icd.json", '{"file_format_version":"1.0.0","ICD":{"library_path":"libGLX_nvidia.so.0","api_version":"1.3.0"}}')):
        if not os.path.exists(p): open(p, "w").write(isi)


if TAHAP == "rakit":
    n = len([f for f in os.listdir(f"{H}/frames") if f.endswith(".png")])
    lepas(textwrap.dedent(f"""\
        #!/bin/bash
        echo "RAKIT $(date +%s)" >> {H}/STATUS
        ffmpeg -y -loglevel error -framerate 24 -i {H}/frames/f_%04d.png {"-c:v libx264 -crf 12 -preset slow -pix_fmt yuv420p" if E("MUTU") == "crf12" else "-c:v libx264rgb -qp 0 -preset medium"} {H}/video.mkv \\
          && echo "VIDEO_SIAP $(date +%s)" >> {H}/STATUS || echo "GAGAL rakit" >> {H}/STATUS
        """), "rakit")
    print(f"merakit {n} frame → {H}/video.mkv (cek status)")
    raise SystemExit

assert SKRIP, "SKRIP belum diisi (--env SKRIP=...)"
if not LOKAL:
    gpu = sh("nvidia-smi --query-gpu=name,memory.total --format=csv,noheader").strip()
    print("GPU:", gpu)
    assert "RTX PRO 6000" in gpu or "Blackwell" in gpu, "Bukan G4 — hentikan sesi."

# Tiap shot yang selesai langsung jadi potongan kecil <H>/seg/<id>.mp4 (x264 crf 8 grain yuv444p: warna resolusi penuh,
# SSIM 0,96 / PSNR 48 dB vs PNG; 4:2:0 hanya terjadi sekali di ekspor akhir) → bisa diunduh selagi render
# berjalan, jadi sesi yang mati tidak menghapus semua hasil.  seg.py <H> <shot,shot|-> <set>
SEG = r'''import json, os, subprocess, sys, time
H, shot, st = sys.argv[1:4]
d = json.load(open(f"{H}/shots.json")); os.makedirs(f"{H}/seg", exist_ok=True)
mau = shot.split(",") if shot != "-" else [s["id"] for s in d["shots"] if s.get("set") == st]
for s in d["shots"]:
    if s["id"] not in mau: continue
    a, b = s["mulai"], s["selesai"]; out = f"{H}/seg/{s['id']}.mp4"
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(d["fps"]), "-start_number", str(a),
                        "-i", f"{H}/frames/f_%04d.png", "-frames:v", str(b - a + 1), "-c:v", "libx264", "-crf", "8",
                        "-tune", "grain", "-preset", "slow", "-pix_fmt", "yuv444p", "-movflags", "+faststart", out + ".tmp.mp4"])
    if r.returncode == 0: os.replace(out + ".tmp.mp4", out)
    open(f"{H}/STATUS", "a").write(("SEG " if r.returncode == 0 else "GAGAL SEG ") + f"{s['id']} {int(time.time())}\n")
'''

if TAHAP == "ulang":
    assert SHOT, "SHOT belum diisi"
    pasang(); os.makedirs(H, exist_ok=True)     # VM baru (S010 2026-11-22): tanpa ini Blender tak ada & STATUS tak tertulis → skrip gagal diam-diam
    ekstrak()
    # nomor unik per pemanggilan (S010 2026-11-22): dulu = jumlah zip qa-ulang + 1 → tiga `ulang` beruntun sebelum yang pertama selesai
    # semuanya "ulang1" → skrip latar yang masih berjalan ditimpa (bash membaca skrip sambil jalan) → hanya shot terakhir yang dirender
    k = time.strftime("%H%M%S")
    baris = [f'echo "ULANG {SHOT} $(date +%s)" >> {H}/STATUS']
    # set mana yang memuat shot itu: dari shots.json (kolom set); render per shot dengan --shot
    import json
    js = json.load(open(f"{H}/shots.json")) if os.path.exists(f"{H}/shots.json") else {"shots": []}
    rencana = f"{ST}/{os.path.dirname(SB)}/shots-rencana.json"     # cadangan: shot yang dirender di VM lain
    js2 = json.load(open(rencana)) if SB and os.path.exists(rencana) else {"shots": []}
    J = f"{D}/jobs"; os.makedirs(J, exist_ok=True); open(f"{J}/seg.py", "w").write(SEG)
    for s in SHOT.split(","):          # paralel per shot; tiap shot langsung dijadikan segmen 444 (seg/<shot>.mp4)
        st = next((x.get("set") for x in js["shots"] + js2["shots"] if x["id"] == s), None)
        assert st, f"shot {s} tidak ada / tanpa kolom set di shots.json"
        baris.append(f"( {BL} --set {st} --anim --shot {s} --res {RES} --samples {SAMPLES} --out {H} > {H}/log_ulang_{s}.txt 2>&1 "
                     f"|| echo 'GAGAL ulang {s}' >> {H}/STATUS; python3 {J}/seg.py {H} {s} {st} ) &")
    baris.append("wait")
    baris.append(f"qa {H}/frames {H}/shots.json {D}/qa-ulang-{k} --shot {SHOT}")
    baris.append(f'echo "ULANG_SELESAI {SHOT} $(date +%s)" >> {H}/STATUS')
    lepas("#!/bin/bash\n" + ENV + QA + "\n".join(baris) + "\n", f"ulang{k}")
    print("render ulang berjalan:", SHOT, f"→ qa-ulang-{k}.zip")
    raise SystemExit

if TAHAP == "cek":
    if not os.path.exists(f"{D}/blender/blender") or not os.path.exists("/usr/share/vulkan/icd.d/nvidia_icd.json"):
        pasang()
    ekstrak()
    os.makedirs(H, exist_ok=True)
    C = f"{D}/cek-{LABEL}"
    shutil.rmtree(C, ignore_errors=True); os.makedirs(C)
    if os.path.exists(f"{H}/cek-{LABEL}.zip"): os.remove(f"{H}/cek-{LABEL}.zip")
    baris = [ENV.strip(), f'echo "CEK {LABEL} {SETS} $(date +%s)" >> {H}/STATUS']
    JOBS = E("JOBS", "")                      # JSON [[nama, set, argumen], ...] → paralel PAR proses (GPU besar)
    if JOBS:
        import json
        for i, (nm, st_, ar) in enumerate(json.loads(JOBS)):
            open(f"{C}/job_{i:03d}.sh", "w").write(
                f"#!/bin/bash\n{ENV}{BL} --set {st_} {ar} --res {RES} --samples {SAMPLES} --out {C}/{nm} > {C}/log_{nm}.txt 2>&1 "
                f"|| echo 'GAGAL cek {LABEL} {nm}' >> {H}/STATUS\n")
        baris.append(f"ls {C}/job_*.sh | xargs -P {E('PAR', '4')} -n 1 bash")
    for s in ([] if JOBS else SETS.split()):
        baris.append(f"{BL} --set {s} --cek {ARGS} --res {RES} --samples {SAMPLES} --out {C}/{s} > {C}/log_{s}.txt 2>&1 "
                     f"|| echo 'GAGAL cek {LABEL} {s}' >> {H}/STATUS")
    baris += [f"(cd {C} && zip -q -r {H}/cek-{LABEL}.zip . -i '*/cek/*.png' 'log_*.txt')",
              f'echo "CEK_SELESAI {LABEL} $(date +%s)" >> {H}/STATUS']
    lepas("#!/bin/bash\n" + "\n".join(baris) + "\n", f"cek-{LABEL}")
    print("cek berjalan:", LABEL, "| set", SETS, "|", RES, "| sampel", SAMPLES, "|", ARGS or "-")
    raise SystemExit

# ---------------- TAHAP render ----------------
pasang()
print(sh(f"{BLENDER} --version").splitlines()[0])
ekstrak()
shutil.rmtree(H, ignore_errors=True); os.makedirs(H)
shutil.rmtree(f"{D}/pratinjau", ignore_errors=True)

baris = [ENV.strip(), f'echo "MULAI $(date +%s)" > {H}/STATUS']
if PRAT:
    pr, ps = PRAT.split(":")
    baris += [f'echo "PRATINJAU {PRAT} $(date +%s)" >> {H}/STATUS']
    for s in SETS.split():
        baris.append(f"{BL} --set {s} --anim --res {pr} --samples {ps} --out {D}/pratinjau >> {H}/log_pratinjau.txt 2>&1 "
                     f"|| echo 'GAGAL pratinjau {s}' >> {H}/STATUS")
    baris.append(f"qa {D}/pratinjau/frames {D}/pratinjau/shots.json {D}/qa-pratinjau")
JOBS = E("JOBS", "")
if JOBS:
    import json, shlex
    J = f"{D}/jobs"; shutil.rmtree(J, ignore_errors=True); os.makedirs(J)
    for i, (nm, st_, ar) in enumerate(json.loads(JOBS)):
        a_ = shlex.split(ar); shot = a_[a_.index("--shot") + 1] if "--shot" in a_ else ""
        qa_ = f"qa {H}/frames {H}/shots.json {D}/qa-{nm} " + (f"--shot {shot}" if shot else f"--set {st_}")
        open(f"{J}/job_{i:03d}.sh", "w").write(
            f"#!/bin/bash\n{ENV}{QA}\necho \"JOB {nm} $(date +%s)\" >> {H}/STATUS\n"
            f"{BL} --set {st_} --anim {ar} --res {RES} --samples {SAMPLES} --out {H} > {H}/log_{nm}.txt 2>&1 || echo 'GAGAL {nm}' >> {H}/STATUS\n"
            f"echo \"JOB_SELESAI {nm} $(date +%s)\" >> {H}/STATUS\n"
            f"python3 {J}/seg.py {H} {shot or '-'} {st_}\n{qa_}\n")
    open(f"{J}/seg.py", "w").write(SEG)
    baris.append(f"ls {J}/job_*.sh | xargs -P {E('PAR', '4')} -n 1 bash")
for s in ([] if JOBS else SETS.split()):
    baris += [f'echo "SET {s} $(date +%s)" >> {H}/STATUS',
              f"{BL} --set {s} --anim --res {RES} --samples {SAMPLES} --out {H} >> {H}/log_{s}.txt 2>&1 || echo 'GAGAL {s}' >> {H}/STATUS",
              f'echo "SET_SELESAI {s} $(date +%s)" >> {H}/STATUS',
              f"qa {H}/frames {H}/shots.json {D}/qa-{s} --set {s} &"]          # QA di latar: set berikutnya langsung mulai
baris += ["wait", f'echo "RENDER_SELESAI $(date +%s)  (rakit: TAHAP=rakit)" >> {H}/STATUS']
lepas("#!/bin/bash\n" + QA + "\n".join(baris) + "\n", "jalan")
print("render berjalan di latar:", SKRIP, "| set", SETS, "|", RES, "| sampel", SAMPLES, "| pratinjau", PRAT or "-",
      "| QA", "ya" if SB else "TIDAK (STORYBOARD kosong)")
