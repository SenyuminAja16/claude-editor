"""Lembar QA per shot: frame berurutan tiap shot + teks storyboard-nya + daftar periksa, satu gambar per shot.

Pakai (dari akar repo):
  python3 tools/b3d/lembar_qa.py VIDEO STORYBOARD.md OUT_DIR --shots <folder render>/shots.json [--tiap 0.5] [--shot 1a,7c]
  python3 tools/b3d/lembar_qa.py FOLDER_FRAME STORYBOARD.md OUT_DIR --shots shots.json      (render masih berjalan)
VIDEO boleh diganti folder frame Blender (f_0001.png …, bernomor global, boleh bolong): hanya shot yang semua
frame-nya sudah ada yang diperiksa; shot yang belum lengkap dicatat "belum dirender (x/y frame)". Dipakai untuk
memeriksa render Colab per set selagi set berikutnya masih dirender.

Sumber batas shot (pilih satu, urutan prioritas):
  --shots shots.json   ditulis otomatis oleh skrip adegan (kit.simpan_shots) setiap kali dijalankan — paling tepat, berlaku untuk
                       skrip apa pun termasuk yang waktunya dihitung dari kata narasi.
  --adegan ADEGAN.py   hanya bila SHOTS & END_S di skrip berupa angka biasa.
  (tanpa keduanya)     kolom waktu storyboard ("0,0–1,8").
Storyboard: tabel markdown mana pun yang kolom pertamanya "#", "Shot", atau "ID"; nama shot dicocokkan longgar
("S3" = "3" = "s3"). Shot render tanpa baris storyboard dilaporkan.

Video dibaca SEKALI (aman untuk video panjang): setiap frame diukur untuk
  - lonjakan antar-frame di tengah shot (benda muncul/hilang sekejap, kedip, loncat posisi, potongan tak terduga) —
    frame yang ditandai ikut masuk lembar dengan bingkai merah, walau jatuh di antara sampel;
  - frame hitam/datar; shot beku (tidak ada gerak sama sekali); jumlah frame vs shots.json.
Keluar: OUT_DIR/NN_<shot>.jpg, OUT_DIR/frames/f_NNNN.jpg (frame setengah resolusi untuk diperbesar), OUT_DIR/qa.md
(atau qa-<shot>.md dengan --shot). --shot: hanya shot itu, dipakai setelah render ulang sebagian.
Aturan pakai: channels/gara-gara/gaya-visual.md "QA visual sebelum diserahkan".
"""
import argparse, ast, json, math, os, re, statistics, subprocess, textwrap
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageStat

CEK = [
    "1 Semua tokoh & benda di storyboard terlihat dari awal sampai akhir shot (tidak hilang/muncul tiba-tiba)",
    "2 Aksi storyboard benar-benar terjadi & terbaca (benda dipegang/jatuh/masuk tempatnya)",
    "3 Arah jalan & arah hadap benar; kepala/tangan tidak terbalik",
    "4 Tangan menyentuh benda yang dipegang; benda tidak menembus/melayang",
    "5 Tepi bingkai bersih: tanpa potongan benda/wajah raksasa, tanpa bidang kosong besar; potret (kamera +10% lebar): ujung set, lantai/dinding habis, atau latar polos TIDAK boleh terlihat — tepi harus terisi",
    "6 Kamera sesuai storyboard (ukuran shot, sudut, sisi tokoh); subjek utama jelas di ukuran ponsel",
    "7 Potret: wajah, tangan, benda inti & tulisan di dalam garis putus jingga (di luar itu terpotong di HP panjang seperti iPhone)",
]
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
UKUR = (48, 48)            # ukuran kecil untuk mengukur beda antar-frame (rata-rata selisih abu-abu 0–255)


def nomor_frame(folder):
    """{nomor: path} untuk f_NNNN.png di folder frame (nomor global)."""
    hasil = {}
    for nm in os.listdir(folder):
        m = re.fullmatch(r"f_(\d+)\.(png|jpg|exr)", nm)
        if m:
            hasil[int(m.group(1))] = os.path.join(folder, nm)
    return hasil


def probe(video):
    if os.path.isdir(video):
        fr = nomor_frame(video)
        if not fr:
            raise SystemExit(f"tidak ada f_NNNN.png di {video}")
        with Image.open(fr[min(fr)]) as im:
            return im.size
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                          "-of", "default=nw=0", video], capture_output=True, text=True, check=True).stdout
    d = dict(l.split("=", 1) for l in out.split() if "=" in l)
    return int(d["width"]), int(d["height"])


# ---------------- batas shot ----------------
def shots_dari_json(path):
    d = json.load(open(path, encoding="utf-8"))
    return [(str(s["id"]), s["mulai"], s["selesai"]) for s in d["shots"]], d.get("akhir"), d.get("fps")


def shots_dari_adegan(path, fps):
    tree = ast.parse(open(path, encoding="utf-8").read())
    val = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            if node.targets[0].id in ("SHOTS", "END_S"):
                try:
                    val[node.targets[0].id] = ast.literal_eval(node.value)
                except ValueError:
                    raise SystemExit(f"SHOTS/END_S di {path} bukan angka biasa (mis. dihitung dari kata narasi). Jalankan skrip "
                                     "adegannya sekali (menulis shots.json di folder --out) lalu pakai --shots.")
    if set(val) != {"SHOTS", "END_S"}:
        raise SystemExit(f"SHOTS/END_S tidak ditemukan di {path}; pakai --shots.")
    F = lambda s: round(s * fps) + 1
    shots, end_s = val["SHOTS"], val["END_S"]
    out = [(str(n), F(s), F(shots[i + 1][1] if i + 1 < len(shots) else end_s) - 1) for i, (n, s, *_) in enumerate(shots)]
    return out, F(end_s) - 1


def norm(x):
    x = re.sub(r"[^0-9a-z]", "", str(x).lower())
    return re.sub(r"^(shot|s)(?=\d)", "", x)


def baca_storyboard(path):
    """{id_norm: (id_asli, {kolom: teks})} dari semua tabel yang kolom pertamanya #/Shot/ID/No."""
    rows, kepala = {}, None
    for line in open(path, encoding="utf-8"):
        if not line.startswith("|"):
            kepala = None; continue
        sel = [c.strip() for c in line.strip().strip("|").split("|")]
        if kepala is None:
            kepala = sel if sel[0].lower() in ("#", "shot", "id", "no") else False
            continue
        if kepala is False or set("".join(sel)) <= set("-: "):
            continue
        d = {k: re.sub(r"\*\*|\*", "", v) for k, v in zip(kepala, sel)}
        sid = d[kepala[0]].strip()
        if sid and any(v.strip() for k, v in d.items() if k != kepala[0]):
            rows[norm(sid)] = (sid, d)
    return rows


def shots_dari_storyboard(sb, fps):
    out = []
    for sid, d in sb.values():
        w = next((v for k, v in d.items() if k.lower().startswith("waktu")), "")
        m = re.match(r"([\d,\.]+)\s*[–-]\s*([\d,\.]+)", w)
        if m:
            a, b = (float(x.replace(",", ".")) for x in m.groups())
            out.append((sid, round(a * fps) + 1, round(b * fps)))
    if not out:
        raise SystemExit("storyboard tidak punya kolom Waktu berisi rentang detik; pakai --shots.")
    return out


# ---------------- baca video sekali ----------------
def sampel(a, b, fps, tiap):
    n = max(4, min(12, math.ceil((b - a + 1) / fps / tiap) + 1))
    return sorted({round(a + (b - a) * i / (n - 1)) for i in range(n)})


def tandai(d, a, b, fps):
    """Frame (di a+1..b) yang beda-nya melonjak dibanding gerak wajar shot itu. Kembali: (frame, beda maks shot)."""
    isi = [d[f] for f in range(a + 1, b + 1) if f in d]
    if not isi:
        return [], 0.0
    med = statistics.median(isi)
    batas = max(3.0 * med, med + 6.0, 4.0)
    calon = sorted((f for f in range(a + 1, b + 1) if d.get(f, 0) > batas), key=lambda f: -d[f])
    pilih = []
    for f in calon:                                   # satu wakil per kelompok frame berdekatan, maks 6 per shot
        if all(abs(f - g) > fps // 4 for g in pilih):
            pilih.append(f)
        if len(pilih) == 6:
            break
    return sorted(pilih), max(isi)


def sumber_video(video, tw, th):
    proc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-vf", f"scale={tw}:{th}:flags=area",
                             "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"], stdout=subprocess.PIPE)
    ukuran, n = tw * th * 3, 0
    while True:
        raw = proc.stdout.read(ukuran)
        if len(raw) < ukuran:
            break
        n += 1
        yield n, Image.frombytes("RGB", (tw, th), raw)
    if proc.wait() != 0:
        raise SystemExit("ffmpeg gagal membaca video")


def sumber_folder(peta, nomor, tw, th):
    for f in nomor:
        with Image.open(peta[f]) as im:
            yield f, im.convert("RGB").resize((tw, th), Image.BOX)


def baca_video(video, w, h, shots, fps, tiap, folder, nomor=None):
    tw, th = (540, round(540 * h / w)) if h > w else (960, round(960 * h / w))
    tw -= tw % 2; th -= th % 2
    os.makedirs(folder, exist_ok=True)
    rentang = {sid: (a, b) for sid, a, b in shots}
    milik = {}
    for sid, a, b in shots:
        for f in range(a, b + 1):
            milik.setdefault(f, sid)
    smp = {f for sid, a, b in shots for f in sampel(a, b, fps, tiap)}
    sumber = sumber_folder(nomor_frame(video), nomor, tw, th) if nomor is not None else sumber_video(video, tw, th)
    d, datar, buf, hasil = {}, [], {}, {}
    prev, prev_n, n, aktif = None, None, 0, None

    def tutup_shot(sid):                              # simpan sampel + frame bertanda shot ini, lalu buang buffer
        a, b = rentang[sid]
        flag, mx = tandai(d, a, b, fps)
        for f in sorted(smp & set(range(a, b + 1))) + flag + [f - 1 for f in flag if f - 1 >= a]:   # pasangan sebelum/sesudah
            p = os.path.join(folder, f"f_{f:04d}.jpg")
            if f in buf:
                buf[f].save(p, quality=88)
        hasil[sid] = (flag, mx)
        buf.clear()

    for n, img in sumber:
        kecil = img.convert("L").resize(UKUR, Image.BILINEAR)
        if prev is not None and prev_n == n - 1:          # folder bolong: beda hanya antar-frame yang bersebelahan
            d[n] = ImageStat.Stat(ImageChops.difference(kecil, prev)).mean[0]
        if ImageStat.Stat(kecil).stddev[0] < 3:
            datar.append(n)
        prev, prev_n = kecil, n
        sid = milik.get(n)
        if sid != aktif and aktif is not None:
            tutup_shot(aktif)
        aktif = sid
        if sid is not None:
            buf[n] = img
    if aktif is not None:
        tutup_shot(aktif)
    return n, hasil, datar


# ---------------- lembar ----------------
def lembar(sid, a, b, fr, flag, sb_row, folder, out, fps, w, h):
    potret = h > w
    tw, th = (300, round(300 * h / w)) if potret else (480, round(480 * h / w))
    pasangan = {f - 1 for f in flag if f - 1 >= a}
    semua = sorted(set(fr) | set(flag) | pasangan)
    baris = math.ceil(len(semua) / 6); kol = math.ceil(len(semua) / baris)
    lebar = max(kol * tw + (kol + 1) * 12, 1100)
    f_b, f_r, f_s = ImageFont.truetype(FONT_B, 30), ImageFont.truetype(FONT, 21), ImageFont.truetype(FONT, 18)
    kar = max(40, int(lebar / 11.5))
    teks = []
    if sb_row:
        for k, v in sb_row[1].items():
            if k.strip().lower() in ("#", "shot", "id", "no") or not v.strip() or v.strip() == "—":
                continue
            teks += textwrap.wrap(f"{k}: {v}", kar)
    else:
        teks = ["(TIDAK ADA baris storyboard untuk shot ini — cocokkan nama shot di storyboard & skrip adegan)"]
    if flag:
        teks += textwrap.wrap("⚠ lonjakan antar-frame (bingkai merah, pasangan frame sebelum & sesudah): lihat apakah ada benda muncul/hilang sekejap, kedip, "
                              "atau loncat posisi. Boleh bila memang disengaja (mis. ikon muncul).", kar)
    cek = [l for c in CEK for l in textwrap.wrap(c, kar)]
    kepala = 50 + 27 * len(teks) + 12
    kaki = 16 + 24 * len(cek) + 10
    img = Image.new("RGB", (lebar, kepala + baris * (th + 34) + kaki), "#16181d")
    dr = ImageDraw.Draw(img)
    dr.text((12, 10), f"Shot {sid}   ·   {(a - 1) / fps:.2f}–{b / fps:.2f} dtk   ·   frame {a}–{b} ({b - a + 1})", font=f_b, fill="#ffe66d")
    y = 52
    for l in teks:
        dr.text((12, y), l, font=f_r, fill="#ff6b6b" if l.startswith(("⚠", "(TIDAK")) else "#e8e8e8"); y += 27
    for i, f in enumerate(semua):
        x = 12 + (i % kol) * (tw + 12); y = kepala + (i // kol) * (th + 34)
        im = Image.open(os.path.join(folder, f"f_{f:04d}.jpg")).convert("RGB").resize((tw, th), Image.LANCZOS)
        img.paste(im, (x, y))
        if potret:                                    # pinggir yang terpotong di HP panjang (±100 px dari 1080 tiap sisi)
            gx = round(100 * tw / w)
            for xx in (x + gx, x + tw - gx):
                for yy in range(y, y + th, 14):
                    dr.line([(xx, yy), (xx, min(yy + 8, y + th))], fill="#ffa028", width=2)
        merah = f in flag or f in pasangan
        if merah:
            dr.rectangle((x - 3, y - 3, x + tw + 2, y + th + 2), outline="#ff4d4d", width=4)
        dr.text((x, y + th + 4), f"{'⚠ ' if merah else ''}f {f} · {(f - 1) / fps:.2f} s", font=f_s, fill="#ff6b6b" if merah else "#9fb3c8")
    y = kepala + baris * (th + 34) + 8
    for l in cek:
        dr.text((12, y), l, font=f_s, fill="#ff8a2a"); y += 24
    img.save(out, quality=90)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("storyboard"); ap.add_argument("out")
    ap.add_argument("--shots"); ap.add_argument("--adegan")
    ap.add_argument("--tiap", type=float, default=0.5); ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--shot", help="hanya shot ini, dipisah koma (setelah render ulang sebagian)")
    ap.add_argument("--set", help="hanya shot milik set ini (kolom 'set' di shots.json), dipisah koma — QA per set di Colab")
    o = ap.parse_args()
    w, h = probe(o.video)
    sb = baca_storyboard(o.storyboard)
    umum, akhir = [], None
    if o.shots:
        shots, akhir, fps_j = shots_dari_json(o.shots)
        o.fps = fps_j or o.fps
    elif o.adegan:
        shots, akhir = shots_dari_adegan(o.adegan, o.fps)
    else:
        shots = shots_dari_storyboard(sb, o.fps)
    urut = {s[0]: i for i, s in enumerate(shots)}
    ada = {norm(s[0]) for s in shots}
    sb_lebih = [v[0] for k, v in sb.items() if k not in ada]
    if sb_lebih:
        umum.append(f"baris storyboard tanpa shot di render: {', '.join(sb_lebih)}")
    if not sb:
        umum.append("storyboard tidak punya tabel shot (kolom pertama #/Shot/ID) yang berisi")
    if o.set:
        if not o.shots:
            raise SystemExit("--set butuh --shots")
        milik_set = {str(x["id"]): x.get("set") for x in json.load(open(o.shots, encoding="utf-8"))["shots"]}
        mau_set = set(o.set.split(","))
        shots = [s for s in shots if milik_set.get(s[0]) in mau_set]
        if not shots:
            raise SystemExit(f"tidak ada shot untuk set {o.set} (shots.json tanpa kolom 'set'?)")
    if o.shot:
        mau = {norm(x) for x in o.shot.split(",")}
        shots = [s for s in shots if norm(s[0]) in mau]
        if not shots:
            raise SystemExit(f"shot {o.shot} tidak ada")
    folder = os.path.join(o.out, "frames")
    belum, nomor = [], None
    if os.path.isdir(o.video):                            # folder frame: periksa hanya shot yang lengkap
        ada_f = set(nomor_frame(o.video))
        lengkap = []
        for sid, a, b in shots:
            k = sum(1 for f in range(a, b + 1) if f in ada_f)
            (lengkap.append((sid, a, b)) if k == b - a + 1 else belum.append((sid, a, b, k)))
        shots = lengkap
        nomor = [f for _, a, b in shots for f in range(a, b + 1)]
    n, hasil, datar = baca_video(o.video, w, h, shots, o.fps, o.tiap, folder, nomor)
    if nomor is not None:
        n = max(nomor) if nomor else 0
    if akhir and n != akhir and not o.shot and nomor is None:
        umum.append(f"jumlah frame video {n} ≠ akhir shots {akhir} (video terpotong/kelebihan, atau shots.json dari versi lain)")
    baris_md = []
    for sid, a, b in shots:
        b2 = min(b, n)
        if b2 < a:
            baris_md.append(f"| {sid} | – | {a}–{b} | – | ❌ | frame shot ini tidak ada di video |"); continue
        fr = sampel(a, b2, o.fps, o.tiap)
        flag, mx = hasil.get(sid, ([], 0))
        n_gambar = len(set(fr) | set(flag) | {f - 1 for f in flag if f - 1 >= a})
        nama = f"{urut[sid]:02d}_{sid}.jpg"
        lembar(sid, a, b2, fr, flag, sb.get(norm(sid)), folder, os.path.join(o.out, nama), o.fps, w, h)
        p = []
        if norm(sid) not in sb:
            p.append("tidak ada di storyboard")
        if flag:
            p.append("lonjakan di frame " + ", ".join(map(str, flag)))
        dt = [f for f in datar if a <= f <= b2]
        if dt:
            p.append(f"{len(dt)} frame hitam/datar mulai f{dt[0]}")
        if mx < 0.05 and b2 > a:
            p.append("shot beku (tidak ada gerak sama sekali)")
        baris_md.append(f"| {sid} | {(a - 1) / o.fps:.2f}–{b2 / o.fps:.2f} | {a}–{b2} | `{nama}` | ☐ | {'; '.join(p)} |")
        print(f"{nama}  {n_gambar} frame" + (f"  ⚠ {'; '.join(p)}" if p else ""))
    md = [f"# QA visual — {os.path.basename(o.video)}", "",
          "Isi Status per shot: ✅ sesuai · ❌ salah (tulis apa & di frame berapa). Serahkan ke pemilik hanya bila semua ✅",
          "atau sisa ❌ sudah disebut terang-terangan. Daftar periksa:", ""] + [f"- {c}" for c in CEK] + [""]
    if umum:
        md += ["**Peringatan umum:** " + "; ".join(umum), ""]
    for sid, a, b, k in belum:
        baris_md.append(f"| {sid} | {(a - 1) / o.fps:.2f}–{b / o.fps:.2f} | {a}–{b} | – | ⏳ | belum dirender ({k}/{b - a + 1} frame) |")
    baris_md.sort(key=lambda l: urut.get(l.split("|")[1].strip(), 0))
    md += ["| Shot | Detik | Frame | Lembar | Status | Catatan (otomatis + manual) |", "|---|---|---|---|---|---|"] + baris_md
    nama_md = f"qa-{o.shot.replace(',', '-')}.md" if o.shot else f"qa-set-{o.set.replace(',', '-')}.md" if o.set else "qa.md"
    with open(os.path.join(o.out, nama_md), "w", encoding="utf-8") as fh:
        fh.write("\n".join(md) + "\n")
    for u in umum:
        print("⚠", u)
    if belum:
        print(f"⏳ belum lengkap: {', '.join(f'{s}({k}/{b - a + 1})' for s, a, b, k in belum)}")
    print(f"selesai: {len(shots)} shot diperiksa → {o.out}/  (isi {o.out}/{nama_md})")


if __name__ == "__main__":
    main()
