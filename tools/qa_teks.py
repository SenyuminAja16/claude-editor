"""QA teks & label di video akhir: satu gambar setiap kali teks/label di layar berganti, dengan peringatan otomatis.

  python3 tools/qa_teks.py AKHIR.mp4 LATAR.mp4 OUT_DIR

AKHIR = hasil render HyperFrames; LATAR = video latar yang dipakai komposisi (mis. composition/assets/video/latar.mp4).
Lapisan teks dicari dari selisih AKHIR − LATAR (tanpa membaca kode komposisi, jadi berlaku untuk komposisi apa pun).
Setiap pergantian susunan teks/label → satu frame (diambil setelah animasi masuknya tenang), digambar dengan:
  garis merah = zona yang tertutup UI platform (Shorts/Reels/TikTok; YouTube 16:9), kotak cyan = bagian yang terdeteksi teks.
Peringatan otomatis: teks mepet/terpotong di tepi, teks masuk zona UI, latar tidak cocok (selisih besar di seluruh layar =
video latar salah versi/tidak sinkron). Keluar: OUT_DIR/teks_NN.jpg (8 kejadian per lembar) dan OUT_DIR/qa-teks.md.
Yang tetap dinilai mata (isi qa-teks.md): teks tidak menutupi wajah/benda inti, terbaca, ejaan, label cocok dengan adegan.
"""
import argparse, os, subprocess, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qa_render                                       # zona aman platform (SAFE / SAFE_WIDE) — satu sumber

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
AMBANG = 40          # selisih kecerahan 0–255 yang dianggap teks/label (sisa kompresi < ±12)
CEK = ["Teks/label tidak menutupi wajah atau benda inti adegan", "Terbaca jelas di layar ponsel (kontras, ukuran)",
       "Ejaan & isi benar; tanggal/lokasi label cocok dengan adegan", "Muncul pas dengan narasi, tidak tertinggal/terlalu cepat"]


def probe(video):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate",
                          "-of", "default=nw=0", video], capture_output=True, text=True, check=True).stdout
    d = dict(l.split("=", 1) for l in out.split() if "=" in l)
    a, b = d["r_frame_rate"].split("/")
    return int(d["width"]), int(d["height"]), float(a) / float(b)


def pipa(video, w, h):
    return subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-vf", f"scale={w}:{h}:flags=area",
                             "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"], stdout=subprocess.PIPE)


def kisi(mask, gw, gh):
    g = mask.resize((gw, gh), Image.BOX).tobytes()
    return tuple(v > 20 for v in g)                    # sel menyala bila > ±8 % pikselnya teks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("akhir"); ap.add_argument("latar"); ap.add_argument("out")
    o = ap.parse_args()
    W, H, fps = probe(o.akhir)
    wl, hl, _ = probe(o.latar)
    if (wl, hl) != (W, H):
        raise SystemExit(f"ukuran latar {wl}x{hl} ≠ akhir {W}x{H}")
    potret = H > W
    if not potret:
        qa_render.use_landscape()
    safe = dict(qa_render.SAFE)
    tw, th = (540, 960) if potret else (960, 540)
    sk = tw / W                                           # skala piksel asli → gambar kerja
    gw, gh = (9, 16) if potret else (16, 9)
    os.makedirs(os.path.join(o.out, "frames"), exist_ok=True)
    pa, pl = pipa(o.akhir, tw, th), pipa(o.latar, tw, th)
    uk = tw * th * 3
    kejadian, beda_besar = [], []
    state, kandidat, tenang, prev_g, n = None, None, 0, None, 0
    tepi = int(0.015 * tw)
    while True:
        ra, rl = pa.stdout.read(uk), pl.stdout.read(uk)
        if len(ra) < uk or len(rl) < uk:
            break
        n += 1
        ia = Image.frombytes("RGB", (tw, th), ra)
        il = Image.frombytes("RGB", (tw, th), rl)
        mask = ImageChops.difference(ia, il).convert("L").point(lambda v: 255 if v > AMBANG else 0)
        mask = mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))   # buang garis tipis (tali label, sisa tepi)
        g = kisi(mask, gw, gh)
        frac = sum(g) / len(g)
        if frac > 0.6:
            beda_besar.append(n)
        berubah = state is None or sum(x != y for x, y in zip(g, state)) >= 2
        if berubah and kandidat is None and any(g):
            kandidat, tenang = n, 0
        if kandidat is not None:
            tenang = tenang + 1 if prev_g is not None and sum(x != y for x, y in zip(g, prev_g)) <= 1 else 0
            if tenang >= 4 or n - kandidat > fps:          # animasi masuk sudah tenang (atau 1 dtk lewat)
                bbox = mask.getbbox()
                if bbox and (not kejadian or n - kejadian[-1]["n"] >= 0.3 * fps):
                    p = []
                    x0, y0, x1, y1 = bbox
                    pita = [(0, 0, tw, tepi), (0, th - tepi, tw, th), (0, 0, tepi, th), (tw - tepi, 0, tw, th)]
                    if any(mask.crop(z).histogram()[255] > 0.02 * (z[2] - z[0]) * (z[3] - z[1]) for z in pita):
                        p.append("mepet/terpotong di tepi")
                    s = {k: v * sk for k, v in safe.items()}
                    zona = [(0, 0, tw, s["top"]), (0, th - s["bottom"], tw, th), (tw - s["right"], s["right_from"], tw, th),
                            (0, 0, s["left"], th)]
                    isi = sum(mask.crop(tuple(int(v) for v in z)).histogram()[255] for z in zona)
                    total = mask.histogram()[255]
                    if total and isi / total > 0.03:
                        p.append(f"{isi / total:.0%} teks di zona UI")
                    if s.get("sisi") and (x0 < s["sisi"] or x1 > tw - s["sisi"]):
                        p.append("terpotong di HP panjang (≤100 px dari sisi)")
                    jalur = os.path.join(o.out, "frames", f"t_{n:05d}.jpg")       # ke disk, bukan RAM (video panjang)
                    ia.save(jalur, quality=88)
                    kejadian.append({"n": n, "t": (n - 1) / fps, "img": jalur, "bbox": bbox, "pesan": p})
                state, kandidat = g, None
        if not any(g):
            state = g
        prev_g = g
    pa.kill(); pl.kill()
    if not n:
        raise SystemExit("video tidak terbaca")

    # ---- lembar: 8 kejadian per gambar ----
    pw, ph = (300, 533) if potret else (480, 270)
    f_s, f_b = ImageFont.truetype(FONT, 17), ImageFont.truetype(FONT_B, 26)
    s = {k: v * sk for k, v in safe.items()}
    lembar = []
    for i in range(0, len(kejadian), 8):
        grup = kejadian[i:i + 8]
        kol = 4
        bar = (len(grup) + kol - 1) // kol
        kan = Image.new("RGB", (kol * (pw + 12) + 12, 50 + bar * (ph + 60)), "#16181d")
        d = ImageDraw.Draw(kan)
        d.text((12, 10), f"Teks & label — kejadian {i + 1}–{i + len(grup)} dari {len(kejadian)}", font=f_b, fill="#ffe66d")
        for j, k in enumerate(grup):
            im = Image.open(k["img"]).convert("RGB")
            dd = ImageDraw.Draw(im)
            garis = [(s["left"], s["top"]), (tw, s["top"]), (tw, s["right_from"]), (tw - s["right"], s["right_from"]),
                     (tw - s["right"], th - s["bottom"]), (s["left"], th - s["bottom"]), (s["left"], s["top"])]
            dd.line(garis, fill="#ff4d4d", width=3)
            if s.get("sisi"):
                for gx in (s["sisi"], tw - s["sisi"]):
                    dd.line([(gx, 0), (gx, th)], fill="#ffa028", width=2)
            dd.rectangle(k["bbox"], outline="#38e1ff", width=3)
            x = 12 + (j % kol) * (pw + 12); y = 50 + (j // kol) * (ph + 60)
            kan.paste(im.resize((pw, ph), Image.LANCZOS), (x, y))
            warna = "#ff6b6b" if k["pesan"] else "#9fb3c8"
            d.text((x, y + ph + 4), f"#{i + j + 1} · {k['t']:.2f} s (f {k['n']})", font=f_s, fill=warna)
            if k["pesan"]:
                d.text((x, y + ph + 26), "⚠ " + "; ".join(k["pesan"]), font=f_s, fill="#ff6b6b")
        nama = f"teks_{i // 8:02d}.jpg"
        kan.save(os.path.join(o.out, nama), quality=88)
        lembar.append(nama)

    umum = []
    if len(beda_besar) > 0.2 * n:
        umum.append(f"{len(beda_besar)} frame berbeda besar di seluruh layar (mulai f{beda_besar[0]}): latar salah versi / tidak sinkron?")
    md = [f"# QA teks & label — {os.path.basename(o.akhir)}", "",
          "Lihat setiap lembar; isi Status ✅/❌ per kejadian. Garis merah = zona UI platform, kotak cyan = teks terdeteksi.", ""]
    md += [f"- {c}" for c in CEK] + [""]
    if umum:
        md += ["**Peringatan umum:** " + "; ".join(umum), ""]
    md += ["| # | Detik | Frame | Lembar | Status | Catatan (otomatis + manual) |", "|---|---|---|---|---|---|"]
    for i, k in enumerate(kejadian):
        md.append(f"| {i + 1} | {k['t']:.2f} | {k['n']} | `{lembar[i // 8]}` | ☐ | {'; '.join(k['pesan'])} |")
    with open(os.path.join(o.out, "qa-teks.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(md) + "\n")
    for u in umum:
        print("⚠", u)
    bermasalah = [k for k in kejadian if k["pesan"]]
    print(f"{len(kejadian)} kejadian teks/label, {len(bermasalah)} dengan peringatan, {len(lembar)} lembar → {o.out}/qa-teks.md")
    for k in bermasalah:
        print(f"  ⚠ {k['t']:.2f} s: {'; '.join(k['pesan'])}")


if __name__ == "__main__":
    main()
