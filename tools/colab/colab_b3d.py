"""Render Blender di Colab G4 dengan QA selagi berjalan — pembungkus laptop untuk `colab` CLI + render_b3d.py/status_b3d.py.

Alur satu sesi (Colab dinyalakan SEKALI):
  colab new --gpu G4 -s gg                                            # pemilik / Claude
  python3 tools/colab/colab_b3d.py mulai  -s gg --video V --adegan 3d/adegan_x.py --sets "A B C" --pratinjau 270x480:8
  python3 tools/colab/colab_b3d.py status -s gg --ke DIR             # berkala: unduh & buka zip QA baru (pratinjau, per set)
      → periksa lembar QA (DIR/qa-colab/<nama>/NN_<shot>.jpg + qa*.md); bila ada yang salah: perbaiki skrip di laptop, uji
        resolusi rendah di laptop, lalu
  python3 tools/colab/colab_b3d.py ulang  -s gg --video V --adegan ... --shot 5b,6a   # render ulang shot itu di VM yang sama
  (mulai/ulang dengan --seg SEG menjalankan penjaga `tunggu` ini otomatis di latar — cara bawaan sejak 2026-11-20)
  Penjaga mengunduh potongan PER BAGIAN tiap menit selagi render berjalan (sejak S008, 2026-11-20), dan galat/timeout apa pun
  tidak menghentikannya sebelum VM mati. WAJIB juga: Claude memasang Monitor (terlihat di chat) pada jaga-<sesi>.log + jumlah seg
  selama render (permintaan pemilik 2026-11-20).
  python3 tools/colab/colab_b3d.py tunggu -s gg --ke SEG [--biarkan]  # WAJIB dipakai untuk menunggu (bukan loop buatan sendiri): selesai
        = RENDER_SELESAI + jumlah ULANG_SELESAI = jumlah ULANG; tarik seg (seg shot ulang ditimpa), lalu colab stop + catat_cu selesai
        otomatis. --biarkan hanya bila masih akan ada `ulang` (S007: loop sendiri salah baca → VM menganggur ±25 mnt)
  python3 tools/colab/colab_b3d.py rakit  -s gg                       # sesudah semua ✅ → video.mkv di VM
  python3 tools/colab/colab_b3d.py ambil  -s gg --ke DIR              # unduh video.mkv + shots.json
  colab stop -s gg
Cek saat membangun set (semua render di Colab, termasuk gambar cek kecil — bukan di laptop):
  python3 tools/colab/colab_b3d.py cek -s gg --video V --adegan 3d/adegan_x.py --sets "B C" --label v6 [--args "--tiga --shot 20a"]
  python3 tools/colab/colab_b3d.py cek -s gg ... --label gaya1 --jobs jobs.json --par 4 --res 1920x1080 --samples 64
      → unggah bundel, render `--cek` (640x360, 16 sampel) di VM, tunggu, unduh ke tools/.cache/colab/cek/<label>/<set>/
        + lembar kontak <label>/lembar_<set>.jpg. Blender dipasang otomatis bila VM baru.
V = folder video (channels/<ch>/videos/<id>), --adegan relatif terhadap V. Bundel: tools/b3d/*.py + folder skrip adegan
(semua .py/.json + tekstur) + V/*.json + V/audio/**/*.json + V/storyboard.md (+ --tambah PATH ...). Rahasia tidak pernah dibundel.
"""
import argparse, glob, json, os, subprocess, sys, time, zipfile

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SINI = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), AKAR)
CACHE = os.path.join(AKAR, "tools", ".cache", "colab")


def colab(*args, timeout=None):
    r = subprocess.run(["colab", *args], capture_output=True, text=True, timeout=timeout)
    out = "\n".join(l for l in (r.stdout + r.stderr).splitlines() if not l.startswith("[colab]"))
    if r.returncode:
        raise SystemExit(f"colab {args[0]} gagal:\n{out}")
    return out


def bundel(video, adegan, tambah):
    vd = os.path.join(AKAR, video)
    sk = os.path.join(vd, adegan)
    if not os.path.isfile(sk):
        raise SystemExit(f"skrip adegan tidak ada: {sk}")
    isi = set(glob.glob(os.path.join(AKAR, "tools", "b3d", "*.py")))
    folder = os.path.dirname(sk)
    for p in glob.glob(os.path.join(folder, "**", "*"), recursive=True):
        if os.path.isfile(p) and (p.endswith((".py", ".json")) or os.sep + "tekstur" + os.sep in p) and "__pycache__" not in p:
            isi.add(p)
    isi |= set(glob.glob(os.path.join(vd, "audio", "**", "*.json"), recursive=True))
    isi |= set(glob.glob(os.path.join(vd, "*.json")))                 # shots-rencana.json dll.
    for p in [os.path.join(vd, "storyboard.md")] + [os.path.join(AKAR, t) for t in tambah]:
        if os.path.isdir(p):
            isi |= {q for q in glob.glob(os.path.join(p, "**", "*"), recursive=True) if os.path.isfile(q)}
        elif os.path.isfile(p):
            isi.add(p)
    os.makedirs(CACHE, exist_ok=True)
    z = os.path.join(CACHE, f"bundel-{os.path.basename(video.rstrip('/'))}.zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(isi):
            zf.write(p, os.path.relpath(p, AKAR))
    print(f"bundel: {len(isi)} berkas, {os.path.getsize(z) / 1e6:.1f} MB → {os.path.relpath(z, AKAR)}")
    return z


def env(**kv):
    out = []
    for k, v in kv.items():
        if v is not None:
            out += ["--env", f"{k}={v}"]
    return out


def jalan_vm(o, tahap, **kv):
    skrip = os.path.join(o.video, o.adegan) if getattr(o, "adegan", None) else None
    sb = os.path.join(o.video, "storyboard.md") if getattr(o, "video", None) and os.path.exists(os.path.join(AKAR, o.video, "storyboard.md")) else ""
    # 2026-11-21 (S009): pasang Blender + apt di VM baru pernah >15 mnt → batas lama 900/1000 dtk memutus `mulai` sebelum penjaga hidup.
    print(colab("exec", "-s", o.s, "-f", os.path.join(AKAR, SINI, "render_b3d.py"), "--timeout", "2700",
                *env(TAHAP=tahap, SKRIP=skrip, STORYBOARD=sb, **kv), timeout=2800))


def matikan_darurat(o, sebab):
    """`mulai`/`ulang` gagal sebelum penjaga hidup → VM jangan dibiarkan menyala tanpa pengawas: stop + catat CU."""
    print(f"GAGAL sebelum penjaga hidup ({sebab}) → VM {o.s} dimatikan", flush=True)
    try:
        print(colab("stop", "-s", o.s, timeout=300))
    finally:
        subprocess.run([sys.executable, os.path.join(AKAR, SINI, "catat_cu.py"), "selesai", "-s", o.s, "--video", o.video], cwd=AKAR)


def ambil_qa(o):
    out = colab("exec", "-s", o.s, "-f", os.path.join(AKAR, SINI, "status_b3d.py"), "--timeout", "120", timeout=200)
    print(out)
    if not o.ke:
        return
    tujuan = os.path.join(o.ke, "qa-colab"); os.makedirs(tujuan, exist_ok=True)
    for l in out.splitlines():
        if not l.startswith("QA_ZIP "):
            continue
        remote = l.split(None, 1)[1].strip()
        nama = os.path.basename(remote)[:-4]
        lokal = os.path.join(tujuan, nama)
        if os.path.isdir(lokal) and nama != "qa-pratinjau":
            continue                                       # sudah diunduh (pratinjau selalu disegarkan)
        zp = lokal + ".zip"
        colab("download", "-s", o.s, remote, zp, timeout=600)
        with zipfile.ZipFile(zp) as zf:
            zf.extractall(lokal)
        os.remove(zp)
        print(f"\n== {nama} → {os.path.relpath(lokal, AKAR) if lokal.startswith(AKAR) else lokal}")
        for md in sorted(glob.glob(os.path.join(lokal, "qa*.md"))):
            for b in open(md, encoding="utf-8"):
                if b.startswith("| ") and ("lonjakan" in b or "⏳" in b or "hitam" in b or "beku" in b or "tidak ada" in b):
                    print("  ", b.strip())
                elif b.startswith("**Peringatan"):
                    print("  ", b.strip())
        print("   lembar:", ", ".join(sorted(os.path.basename(p) for p in glob.glob(os.path.join(lokal, "[0-9]*_*.jpg")))))


def tarik(o):
    """Unduh potongan per shot (/content/hasil/seg/*.mp4) yang belum ada di --ke; cetak status job."""
    kode = ("import os,json\nH='/content/hasil'\nst=open(H+'/STATUS').read() if os.path.exists(H+'/STATUS') else ''\n"
            "sg=sorted(f for f in os.listdir(H+'/seg') if f.endswith('.mp4') and '.tmp' not in f) if os.path.isdir(H+'/seg') else []\n"
            "mt={f: os.path.getmtime(H+'/seg/'+f) for f in sg}\n"
            "print('SEGJSON', json.dumps({'seg': sg, 'mtime': mt, 'status': st.splitlines()}))")
    r = subprocess.run(["colab", "exec", "-s", o.s, "--timeout", "60"], input=kode, capture_output=True, text=True, timeout=180)
    baris = [l for l in r.stdout.splitlines() if l.startswith("SEGJSON ")]
    if not baris:
        raise SystemExit("tarik: sesi tidak menjawab\n" + (r.stdout + r.stderr)[-600:])
    d = json.loads(baris[-1][8:]); os.makedirs(o.ke, exist_ok=True)
    # unduh bila belum ada ATAU berkas lokal lebih tua dari hasil di VM (S010 v2 2026-11-22: 13 shot render ulang lewat `mulai`
    # tidak terunduh karena nama sama dengan versi lama → 4,5 CU terbuang). Versi lokal lama dipindah ke lama/ dulu.
    def _perlu(f):
        lp = os.path.join(o.ke, f)
        return not os.path.exists(lp) or os.path.getmtime(lp) < d.get("mtime", {}).get(f, 0) - 5
    baru = [f for f in d["seg"] if _perlu(f)]
    for f in baru:
        lp = os.path.join(o.ke, f)
        if os.path.exists(lp):
            os.makedirs(os.path.join(o.ke, "lama"), exist_ok=True); os.replace(lp, os.path.join(o.ke, "lama", f))
    for f in baru:
        colab("download", "-s", o.s, f"/content/hasil/seg/{f}", os.path.join(o.ke, f + ".part"), timeout=900)
        os.replace(os.path.join(o.ke, f + ".part"), os.path.join(o.ke, f))
    st = d["status"]
    print(f"seg: {len(d['seg'])} di VM, {len(baru)} baru diunduh | job selesai {sum(l.startswith('JOB_SELESAI') for l in st)}/"
          f"{sum(l.startswith('JOB ') for l in st)} | " + ("RENDER_SELESAI" if any(l.startswith("RENDER_SELESAI") for l in st) else "berjalan"))
    for l in st:
        if l.startswith("GAGAL"):
            print("  ", l)


def baca_status(o):
    kode = "import os\np='/content/hasil/STATUS'\nprint('STATUSJSON', repr(open(p).read().splitlines() if os.path.exists(p) else []))"
    r = subprocess.run(["colab", "exec", "-s", o.s, "--timeout", "60"], input=kode, capture_output=True, text=True, timeout=180)
    baris = [l for l in r.stdout.splitlines() if l.startswith("STATUSJSON ")]
    if not baris:
        raise SystemExit("tunggu: sesi tidak menjawab (VM mati/dipangkas?)\n" + (r.stdout + r.stderr)[-600:])
    import ast
    return ast.literal_eval(baris[-1][11:])


def tunggu(o):
    """Tunggu sampai SEMUA pekerjaan di VM selesai (render utama + setiap `ulang`), tarik potongan, lalu (bawaan) matikan VM
    dan catat CU. Pelajaran S007 (2026-11-20): loop pantau buatan sendiri mencari `ULANG_SELESAI <shot>` per shot, padahal
    VM menulis satu baris `ULANG_SELESAI 2b,4b,6b,7a` → loop tidak pernah selesai, VM menganggur ±25 mnt (CU terbuang).
    Selesai = jumlah baris `ULANG_SELESAI` = jumlah baris `ULANG`, dan RENDER_SELESAI ada bila render utama dimulai."""
    t0 = time.time(); t_gagal = None; diam = 0; ul_ok = []; gagal = []
    while True:
        try:
            st = baca_status(o); diam = 0
        except (SystemExit, Exception) as e:               # VM sesekali tidak menjawab / colab exec timeout (S008 2026-11-20): coba lagi, jangan tinggalkan VM menyala
            diam += 1
            print(f"{time.strftime('%H:%M')} VM tidak menjawab ({diam}/5): {str(e)[:120]}", flush=True)
            if diam >= 5:
                print("VM tidak menjawab 5× berturut-turut → matikan VM supaya CU tidak terbuang", flush=True)
                break
            time.sleep(o.jeda); continue
        ul = [l.split()[1] for l in st if l.startswith("ULANG ")]
        ul_ok = [l.split()[1] for l in st if l.startswith("ULANG_SELESAI ")]
        render = any(l.startswith("MULAI") for l in st)
        render_ok = any(l.startswith("RENDER_SELESAI") for l in st)
        gagal = [l for l in st if l.startswith("GAGAL")]
        siap = (not render or render_ok) and len(ul_ok) >= len(ul)
        if siap and not render and not ul and time.time() - t0 < 20 * 60:
            # VM baru: `ulang`/`mulai` baru menulis STATUS sesudah Blender terpasang → jangan anggap selesai (S010: VM dimatikan di cek pertama)
            siap = False
        print(f"{time.strftime('%H:%M')} render {'✔' if render_ok else ('…' if render else '-')} | ulang {len(ul_ok)}/{len(ul)}"
              + (f" | GAGAL: {'; '.join(gagal)}" if gagal else ""), flush=True)
        if siap:
            break
        if o.ke:                                           # unduh potongan yang sudah jadi selagi render berjalan (sisa di akhir sedikit → VM cepat mati)
            try:
                tarik(o)
            except (SystemExit, Exception) as e:
                print(f"{time.strftime('%H:%M')} tarik sela gagal: {str(e)[:120]}", flush=True)
        # ada GAGAL dan tidak ada lagi yang berjalan → beri waktu `--tahan` mnt untuk `ulang`, lalu matikan VM
        jalan_lagi = (render and not render_ok) or len(ul_ok) < len(ul)
        if gagal and not jalan_lagi:
            t_gagal = t_gagal or time.time()
            if time.time() - t_gagal > o.tahan * 60:
                print(f"GAGAL dan tidak ada `ulang` dalam {o.tahan} mnt → matikan VM", flush=True)
                break
        else:
            t_gagal = None
        if time.time() - t0 > o.batas * 60:
            print(f"tunggu: belum selesai sesudah {o.batas} mnt → tarik yang ada lalu matikan VM", flush=True)
            break
        time.sleep(o.jeda)
    if o.ke:
        # potongan shot yang dirender ulang ditimpa (tarik biasa melewati berkas yang sudah ada)
        for grp in ul_ok:
            for s in grp.split(","):
                p = os.path.join(o.ke, f"{s}.mp4")
                if os.path.exists(p):
                    os.makedirs(os.path.join(o.ke, "lama"), exist_ok=True); os.replace(p, os.path.join(o.ke, "lama", f"{s}.mp4"))
        for k in range(3):                                  # unduhan sisa; timeout/galat apa pun tidak boleh menghentikan penjaga sebelum VM mati
            try:
                tarik(o); break
            except (SystemExit, Exception) as e:
                print(f"tarik gagal ({k + 1}/3): {str(e)[:200]}", flush=True); time.sleep(20)
    if o.biarkan:
        print("VM DIBIARKAN MENYALA (--biarkan): CU terus terpakai — matikan secepatnya: colab stop -s", o.s)
        return
    for k in range(3):                                      # pastikan VM benar-benar mati
        try:
            print(colab("stop", "-s", o.s, timeout=300)); break
        except (SystemExit, Exception) as e:
            print(f"colab stop gagal ({k + 1}/3): {str(e)[:200]}", flush=True); time.sleep(30)
    subprocess.run([sys.executable, os.path.join(AKAR, SINI, "catat_cu.py"), "selesai", "-s", o.s])


def jaga(o):
    """Jalankan `tunggu` sebagai proses latar yang lepas (nohup), satu per sesi: unduh + matikan VM + catat CU begitu VM selesai,
    tanpa menunggu Claude/pemilik memeriksa. `ulang` sesudah `mulai` cukup memakai penjaga yang sama (ia menghitung semua ULANG);
    bila penjaga sudah berhenti (VM sudah dimatikan), `ulang` berarti VM baru — penjaga baru dijalankan."""
    pidf = os.path.join(CACHE, f"jaga-{o.s}.pid"); log = os.path.join(CACHE, f"jaga-{o.s}.log")
    if os.path.exists(pidf):
        try:
            os.kill(int(open(pidf).read()), 0)
            print(f"penjaga sesi {o.s} sudah berjalan (log {os.path.relpath(log, AKAR)})"); return
        except (OSError, ValueError):
            pass
    cmd = [sys.executable, os.path.abspath(__file__), "tunggu", "-s", o.s, "--ke", o.seg] + (["--biarkan"] if o.biarkan else [])
    import shutil
    if shutil.which("systemd-inhibit"):                     # laptop tidak boleh tidur selama penjaga berjalan (penjaga mati = VM terus menyala)
        cmd = ["systemd-inhibit", "--what=sleep:idle", "--who=colab_b3d", "--why=Penjaga render Colab: unduh + matikan VM", "--mode=block"] + cmd
    pr = subprocess.Popen(cmd, stdout=open(log, "a"), stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, start_new_session=True, cwd=AKAR)
    open(pidf, "w").write(str(pr.pid))
    print(f"penjaga berjalan (pid {pr.pid}): begitu VM selesai → seg diunduh ke {o.seg}, VM dimatikan, CU dicatat · log {os.path.relpath(log, AKAR)}")


def lembar_kontak(folder, keluar, W=480, cols=4):
    from PIL import Image, ImageDraw
    fs = sorted(glob.glob(os.path.join(folder, "*.png")), key=lambda p: int(p.rsplit("_", 1)[-1][:-4]))
    if not fs:
        return 0
    H = W * 9 // 16; rows = (len(fs) + cols - 1) // cols
    out = Image.new("RGB", (cols * W, rows * (H + 20)), "#222"); d = ImageDraw.Draw(out)
    for i, f in enumerate(fs):
        im = Image.open(f).convert("RGB"); im.thumbnail((W, H)); x = (i % cols) * W; y = (i // cols) * (H + 20)
        out.paste(im, (x, y + 20)); d.text((x + 4, y + 4), os.path.basename(f), fill="#ffe66d")
    out.save(keluar, quality=88)
    return len(fs)


def cek(o):
    z = bundel(o.video, o.adegan, o.tambah)
    colab("upload", "-s", o.s, z, "/content/bundel.zip", timeout=900)
    jobs = None
    if o.jobs:
        import json
        jobs = json.load(open(o.jobs, encoding="utf-8"))
    jalan_vm(o, "cek", SETS=o.sets or "-", RES=o.res, SAMPLES=o.samples, LABEL=o.label, ARGS=o.args,
             JOBS=json.dumps(jobs) if jobs else None, PAR=str(o.par))
    remote = f"/content/hasil/cek-{o.label}.zip"; t0 = time.time()
    while True:
        out = colab("exec", "-s", o.s, "-f", os.path.join(AKAR, SINI, "status_b3d.py"), "--timeout", "60", timeout=120)
        if any(l.strip() == f"CEK_ZIP {remote}" for l in out.splitlines()) and f"CEK_SELESAI {o.label}" in out:
            break
        if time.time() - t0 > o.tunggu:
            raise SystemExit(f"cek {o.label} belum selesai sesudah {o.tunggu} dtk — jalankan lagi `status`")
        time.sleep(20)
    for l in out.splitlines():
        if f"GAGAL cek {o.label}" in l:
            print("  ", l.strip())
    ke = os.path.join(o.ke or os.path.join(CACHE, "cek"), o.label)
    os.makedirs(ke, exist_ok=True)
    zp = ke + ".zip"
    colab("download", "-s", o.s, remote, zp, timeout=900)
    with zipfile.ZipFile(zp) as zf:
        zf.extractall(ke)
    os.remove(zp)
    print(f"cek {o.label} selesai dalam {(time.time() - t0) / 60:.1f} mnt → {ke}")
    for s_ in ([j[0] for j in jobs] if jobs else o.sets.split()):
        lg = os.path.join(ke, f"log_{s_}.txt")
        if os.path.exists(lg):
            err = [l.rstrip() for l in open(lg, errors="ignore") if "Traceback" in l or "Error" in l]
            if err:
                print(f"   {s_}: error di log:", *err[:6], sep="\n     ")
        n = lembar_kontak(os.path.join(ke, s_, "cek"), os.path.join(ke, f"lembar_{s_}.jpg"))
        print(f"   {s_}: {n} gambar → {os.path.join(ke, f'lembar_{s_}.jpg')}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("mulai", "ulang", "bundel", "cek"):
        p = sub.add_parser(n); p.add_argument("-s"); p.add_argument("--video", required=True); p.add_argument("--adegan", required=True)
        p.add_argument("--tambah", nargs="*", default=[])
        if n in ("mulai", "ulang"):
            p.add_argument("--seg", help="folder seg lokal → otomatis jalankan `tunggu` di latar (unduh + matikan VM + catat CU begitu selesai)")
            p.add_argument("--biarkan", action="store_true", help="penjaga tidak mematikan VM")
        p.add_argument("--res", default="1080x1920"); p.add_argument("--samples", default="64")
        if n == "mulai":
            p.add_argument("--sets", required=True); p.add_argument("--pratinjau", default="270x480:8", help="res:sampel, '' = tanpa")
            p.add_argument("--jobs", help='JSON [[nama, set, "--shot a,b"], ...] → render paralel per kelompok shot')
            p.add_argument("--par", type=int, default=4, help="proses Blender paralel untuk --jobs")
        if n == "ulang":
            p.add_argument("--shot", required=True)
        if n == "cek":
            p.add_argument("--sets", default=""); p.add_argument("--label", required=True)
            p.add_argument("--jobs", help='JSON [[nama, set, "argumen"], ...] → render paralel (mis. --f 686 --gaya cel)')
            p.add_argument("--par", type=int, default=4, help="proses Blender paralel untuk --jobs")
            p.add_argument("--args", default="", help='argumen tambahan adegan, mis. "--tiga --shot 20a"')
            p.add_argument("--ke", help="folder unduhan (bawaan tools/.cache/colab/cek)")
            p.add_argument("--tunggu", type=int, default=1800, help="batas tunggu (dtk)")
            p.set_defaults(res="640x360", samples="16")
    p = sub.add_parser("status"); p.add_argument("-s", required=True); p.add_argument("--ke", help="folder lokal untuk zip QA")
    p = sub.add_parser("rakit"); p.add_argument("-s", required=True); p.add_argument("--mutu", default="", help="crf12 = x264 crf 12 (video panjang)")
    p = sub.add_parser("ambil"); p.add_argument("-s", required=True); p.add_argument("--ke", required=True)
    p = sub.add_parser("tarik"); p.add_argument("-s", required=True); p.add_argument("--ke", required=True)
    p = sub.add_parser("tunggu", help="tunggu render + semua ulang selesai, tarik seg, matikan VM + catat CU")
    p.add_argument("-s", required=True); p.add_argument("--ke", help="folder seg lokal (seg shot ulang ditimpa)")
    p.add_argument("--jeda", type=int, default=60, help="detik antar-cek"); p.add_argument("--batas", type=int, default=240, help="menit")
    p.add_argument("--biarkan", action="store_true", help="jangan matikan VM sesudahnya (mis. masih akan ada ulang)")
    p.add_argument("--tahan", type=int, default=20, help="menit menunggu `ulang` sesudah ada GAGAL sebelum VM dimatikan")
    o = ap.parse_args()
    if o.cmd == "tunggu":
        tunggu(o); return

    if o.cmd == "bundel":
        bundel(o.video, o.adegan, o.tambah); return
    if o.cmd == "cek":
        if not o.s:
            raise SystemExit("-s NAMA wajib")
        cek(o); return
    if o.cmd in ("mulai", "ulang"):
        if not o.s:
            raise SystemExit("-s NAMA wajib")
        z = bundel(o.video, o.adegan, o.tambah)
        try:
            colab("upload", "-s", o.s, z, "/content/bundel.zip", timeout=900)
            if o.cmd == "mulai":
                jobs = json.dumps(json.load(open(o.jobs, encoding="utf-8"))) if o.jobs else None
                jalan_vm(o, "render", SETS=o.sets, RES=o.res, SAMPLES=o.samples, PRATINJAU=o.pratinjau, JOBS=jobs, PAR=str(o.par))
            else:
                jalan_vm(o, "ulang", RES=o.res, SAMPLES=o.samples, SHOT=o.shot)
        except BaseException as e:                         # termasuk TimeoutExpired / Ctrl-C
            if o.seg and not o.biarkan:
                matikan_darurat(o, type(e).__name__)
            raise
        if o.seg:
            jaga(o)
    elif o.cmd == "status":
        ambil_qa(o)
    elif o.cmd == "rakit":
        print(colab("exec", "-s", o.s, "-f", os.path.join(AKAR, SINI, "render_b3d.py"), "--timeout", "120", "--env", "TAHAP=rakit",
                    *(["--env", f"MUTU={o.mutu}"] if o.mutu else []), timeout=200))
    elif o.cmd == "tarik":
        tarik(o)
    elif o.cmd == "ambil":
        os.makedirs(o.ke, exist_ok=True)
        for r, l in (("/content/hasil/video.mkv", "video.mkv"), ("/content/hasil/shots.json", "shots.json")):
            colab("download", "-s", o.s, r, os.path.join(o.ke, l), timeout=3600)
            print("unduh", r, "→", os.path.join(o.ke, l))


if __name__ == "__main__":
    sys.exit(main())
