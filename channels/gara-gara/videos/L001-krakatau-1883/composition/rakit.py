"""Rakit komposisi HyperFrames video panjang 002 "Krakatau 1883" — sekali jalan, menulis index.html + compositions/{teks,label}.html.

Sumber waktu: ../audio/narasi/timing.json (per kata), ../shots-rencana.json (batas shot), ../storyboard.md (teks khusus & suara).
Latar = render Blender (assets/video/latar.mp4, 1920x1080 24 fps), narasi = assets/audio/narasi.wav, efek suara = assets/sfx/ (CC0 / buatan
studio, sumber di library/sfx/README.md). Tanpa musik latar (gaya-visual.md).
v2 (2026-11-14): narasi v5 + storyboard v2 (shot v1 yang dibuang tidak dipakai lagi; label & efek ikut kata narasi bila shot-nya bergeser).
Teks khusus yang SUDAH tergambar di adegan 3D tidak ditumpuk lagi: 3a, 3b, 16b (Perth, Rodrigues), 18b, 22b, 22c, 38a (label kertas di diorama),
17a/17c (catatan "310 desibel?"), 17f (surat berbahasa Inggris — terjemahannya muncul sebagai kutipan).
Setelah pemilik menyunting di HyperFrames, JANGAN jalankan ulang tanpa memeriksa `npx hyperframes history` (akan menimpa suntingan).
Jalankan: python3 -I rakit.py
"""
import html, json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(HERE)
TM = json.load(open(os.path.join(V, "audio", "narasi", "timing.json")))
KATA = TM["kata"]
PLAN = json.load(open(os.path.join(V, "shots-rencana.json")))
FPS = PLAN["fps"]
F = lambda s: int(round(s * FPS)) + 1
SHOT = {}
for i, s in enumerate(PLAN["shots"]):
    e = PLAN["shots"][i + 1]["mulai"] if i + 1 < len(PLAN["shots"]) else PLAN["durasi"]
    SHOT[s["id"]] = ((F(s["mulai"]) - 1) / FPS, (F(e) - 1) / FPS)          # detik video, tepat di batas frame
DUR = round((F(PLAN["durasi"]) - 1) / FPS, 4)                                # 13658 frame
NARASI_DUR = TM["durasi"]
W, H = 1920, 1080
r = lambda x: round(x, 3)
A = lambda n: SHOT[n][0]
B = lambda n: SHOT[n][1]


def kata_di(teks, n, ke=0):
    """Waktu mulai kata `teks` (tanpa tanda baca, huruf kecil) di dalam shot n (ke-0, ke-1, …)."""
    a, b = SHOT[n]; bersih = lambda w: re.sub(r"[^\w.]", "", w.lower()).strip(".")
    c = [w for w in KATA if a - 0.3 <= w["mulai"] < b and bersih(w["kata"]) == teks.lower()]
    if len(c) <= ke:
        raise SystemExit(f"kata '{teks}' tidak ada di shot {n}")
    return c[ke]["mulai"]


# ---------------- token layar: ejaan nama asli & angka digit (satu token boleh mewakili beberapa kata ucapan) ----------------
TULIS = [  # (urutan kata ucapan, huruf kecil tanpa tanda baca) → tulisan di layar
    ("pukul sepuluh lewat dua menit", "pukul 10.02"), ("pukul sepuluh lewat dua", "pukul 10.02"), ("pukul enam lewat empat puluh empat", "pukul 06.44"),
    ("pukul sepuluh lewat empat puluh satu", "pukul 10.41"), ("pukul tiga kurang seperempat", "pukul 14.45"),
    ("pukul setengah empat", "pukul 15.30"), ("pukul empat lewat seperempat", "pukul 16.15"),
    ("pukul setengah enam", "pukul 05.30"), ("pukul setengah delapan", "pukul 07.30"), ("pukul tujuh", "pukul 07.00"), ("pukul satu", "pukul 01.00"),
    ("pukul empat sore", "pukul 16.00"), ("pukul dua siang", "pukul 14.00"), ("pukul sepuluh", "pukul 10.00"),
    ("dua puluh mei", "20 Mei"), ("tiga bulan", "3 bulan"), ("dua puluh tujuh kilometer", "27 kilometer"), ("tiga kali", "3 kali"),
    ("tujuh kali", "7 kali"), ("lima hari", "5 hari"), ("tiga puluh meter", "30 meter"),
    ("sepuluh lantai", "10 lantai"), ("sepuluh menit", "10 menit"), ("enam tujuh kali", "6, 7 kali"), ("dua puluh delapan", "28"),
    ("tiga puluh enam ribu empat ratus tujuh belas", "36.417"), ("dua setengah hari", "2,5 hari"), ("seratus empat puluh", "140"), ("empat puluh", "40"),
    ("laudon", "Loudon"), ("lindeman", "Lindemann"), ("teluk betung", "Telukbetung"), ("perbuwatan", "Perboewatan"), ("carls bal", "Charles Bal"),
    ("bayerink", "Beyerinck"), ("loids", "Lloyd's"), ("noram kasel", "Norham Castle"),
    ("caibasa", "Chyebassa"), ("wilem", "Willem"),
]
TULIS = sorted(((t.split(), d) for t, d in TULIS), key=lambda x: -len(x[0]))
bersih = lambda w: re.sub(r"[^\w-]", "", w.lower())
TOKEN, i, dipakai = [], 0, set()
while i < len(KATA):
    for seq, d in TULIS:
        if [bersih(w["kata"]) for w in KATA[i:i + len(seq)]] == seq:
            ws = KATA[i:i + len(seq)]; tanda = re.search(r"[^\w]*$", ws[-1]["kata"]).group(0)
            if ws[0]["kata"][:1].isupper(): d = d[:1].upper() + d[1:]
            TOKEN.append(dict(teks=d + tanda, mulai=ws[0]["mulai"], selesai=ws[-1]["selesai"], asli=" ".join(w["kata"] for w in ws)))
            dipakai.add(" ".join(seq)); i += len(seq); break
    else:
        w = KATA[i]; TOKEN.append(dict(teks=w["kata"], mulai=w["mulai"], selesai=w["selesai"], asli=w["kata"])); i += 1
belum = [" ".join(q) for q, _ in TULIS if " ".join(q) not in dipakai and not " ".join(q).startswith("pukul sepuluh lewat dua")]
if belum:
    print("PERINGATAN: aturan tulis tidak terpakai:", belum)

# ---------------- frasa (2–5 token; potongan seimbang per anak kalimat, tidak berakhir di kata depan/sambung/angka/awal nama) ----------------
JANGAN_AKHIR = set("di ke dari yang dan atau untuk dengan pada dalam sebagai oleh tapi tetapi karena seperti sampai hingga ini itu si sang para "
                   "lebih paling sangat agak bukan tidak belum sudah akan masih juga pun lalu kemudian saat ketika setelah sebelum tanpa antara "
                   "sekitar hampir per bagi tentang menuju menjadi adalah ialah yaitu bahwa jika kalau agar supaya maka satu dua tiga empat lima "
                   "enam tujuh delapan sembilan sepuluh pukul kapal gunung pulau teluk selat kapten nyonya agen sedang waktu".split())
KUNCI_NAMA = {"krakatau", "krakatowa", "loudon", "lindemann", "watson", "anyer", "batavia", "rodrigues", "perth", "telukbetung", "morris",
              "beyerinck", "ketimbang", "rakata", "berouw", "chyebassa", "norham", "castle", "everest", "perboewatan", "charles", "bal"}
akhir_kalimat = lambda w: bool(re.search(r"[.!?…:;][\"”’)]?$", w))
adalah_angka = lambda w: bool(re.search(r"\d", w))

klausa, cur = [], []
for i, t in enumerate(TOKEN):
    cur.append(t)
    nx = TOKEN[i + 1] if i + 1 < len(TOKEN) else None
    if nx is None or nx["mulai"] - t["selesai"] > 0.55 or akhir_kalimat(t["teks"]) or t["teks"].endswith(","):
        klausa.append(cur); cur = []

def potong(ts):
    """Bagi satu anak kalimat jadi frasa ≤5 token dengan biaya terkecil (panjang seimbang, titik potong di jeda, bukan kata gantung)."""
    n = len(ts)
    if n <= 5:
        return [ts]
    def biaya_akhir(j):                       # potong sesudah token j
        w = ts[j]["teks"]; b = 0.0
        if bersih(w) in JANGAN_AKHIR: b += 8
        if adalah_angka(w): b += 4
        if w[:1].isupper() and ts[j + 1]["teks"][:1].isupper(): b += 6
        b -= min(3.0, (ts[j + 1]["mulai"] - ts[j]["selesai"]) * 12)
        return b
    terbaik = None
    for k in (-(-n // 5), -(-n // 5) + 1):          # jumlah potongan minimum, atau satu lebih bila titik potongnya lebih wajar
        if 2 * k > n: continue
        ideal = n / k; INF = 1e9
        dp = [[INF] * (n + 1) for _ in range(k + 1)]; ke = [[0] * (n + 1) for _ in range(k + 1)]; dp[0][0] = 0
        for c in range(1, k + 1):
            for e in range(1, n + 1):
                for s_ in range(max(0, e - 5), e):
                    if dp[c - 1][s_] >= INF or e - s_ < 2: continue
                    v = dp[c - 1][s_] + (e - s_ - ideal) ** 2 + (biaya_akhir(e - 1) if e < n else 0)
                    if v < dp[c][e]: dp[c][e], ke[c][e] = v, s_
        v = dp[k][n] + 2.5 * (k - 1)                  # tiap potongan tambahan sedikit dihukum
        if v < INF and (terbaik is None or v < terbaik[0]):
            out, e = [], n
            for c in range(k, 0, -1):
                s_ = ke[c][e]; out.append(ts[s_:e]); e = s_
            terbaik = (v, out[::-1])
    return terbaik[1]

grup = []
for kl in klausa:
    for g in potong(kl):
        # frasa satu token (mis. "Siang itu," sudah 2) digabung ke frasa sesudahnya bila tidak di ujung kalimat dan muat
        if grup and len(grup[-1]) == 1 and not akhir_kalimat(grup[-1][0]["teks"]) and len(grup[-1]) + len(g) <= 5 \
                and g[0]["mulai"] - grup[-1][-1]["selesai"] < 0.55:
            grup[-1] = grup[-1] + g
        else:
            grup.append(g)

grup = [g for g in grup if not any("36.417" in t["teks"] for t in g)]     # angka korban tampil besar di tengah (label a31a), tidak dobel
# frasa yang isinya sama dengan kartu kutipan / pita telegram yang sedang tampil disembunyikan (teks tidak dobel di layar)
KARTU_TEKS = [(A("8c"), B("8c"), "seperti api besar yang berderak"), (A("28c"), B("28c"), "anyer dan mercusuarnya tersapu sama sekali"),
              (A("30c"), B("30c"), "saya tidak tahu bahwa saya terbakar"), (A("9c"), B("9c"), "letusan gunung berapi yang kuat pulau krakatowa"),
              (A("17f"), B("17f"), "kami mendengar meriam")]
def dobel(g):
    for a_, b_, t_ in KARTU_TEKS:
        kata_g = [bersih(t["teks"]) for t in g]
        if g[0]["mulai"] < b_ and g[-1]["selesai"] > a_ - 0.5 and sum(k in t_.split() for k in kata_g) >= 0.6 * len(kata_g):
            return True
    return False
grup = [g for g in grup if not dobel(g)]
frasa = []
for n, g in enumerate(grup):
    a0 = max(0.05, g[0]["mulai"] - 0.06)
    if frasa:
        a0 = max(a0, frasa[-1]["b"])
    nxt = grup[n + 1][0]["mulai"] - 0.06 if n + 1 < len(grup) else NARASI_DUR
    b0 = min(g[-1]["selesai"] + 0.45, nxt)
    frasa.append(dict(a=r(a0), b=r(b0), kata=[dict(teks=t["teks"], mulai=t["mulai"], selesai=t["selesai"],
                                                    kunci=adalah_angka(t["teks"]) or any(bersih(x) in KUNCI_NAMA for x in t["teks"].split())) for t in g]))

FONT = """
@font-face { font-family: "Plus Jakarta Sans"; font-weight: 800; src: url("assets/fonts/plus-jakarta-sans-latin-800-normal.woff2") format("woff2"); }
@font-face { font-family: "Plus Jakarta Sans"; font-weight: 800; src: url("assets/fonts/plus-jakarta-sans-latin-ext-800-normal.woff2") format("woff2"); unicode-range: U+0100-024F, U+1E00-1EFF, U+2190-21FF; }
@font-face { font-family: "Fraunces"; font-weight: 900; src: url("assets/fonts/fraunces-latin-900-normal.woff2") format("woff2"); }
@font-face { font-family: "Fraunces"; font-weight: 900; src: url("assets/fonts/fraunces-latin-ext-900-normal.woff2") format("woff2"); unicode-range: U+0100-024F, U+1E00-1EFF; }
@font-face { font-family: "Courier Prime"; font-weight: 700; src: url("assets/fonts/courier-prime-latin-700-normal.woff2") format("woff2"); }
@font-face { font-family: "Courier Prime"; font-weight: 700; src: url("assets/fonts/courier-prime-latin-ext-700-normal.woff2") format("woff2"); unicode-range: U+0100-024F, U+2190-21FF; }"""
KUNING, JINGGA, GELAP = "#FFD43B", "#FF8A2A", "#17181c"

# ---------------- compositions/teks.html (GAYA video panjang: kata aktif kuning ×1,1) ----------------
blok, js = [], []
for n, f in enumerate(frasa, 1):
    gid = f"f{n:03d}"; a, b = f["a"], f["b"]
    spans = []
    for m, w in enumerate(f["kata"], 1):
        wid = f"{gid}k{m}"
        spans.append(f'<span id="{wid}" class="{"k kunci" if w["kunci"] else "k"}">{html.escape(w["teks"])}</span>')
        akhir = f["kata"][m]["mulai"] if m < len(f["kata"]) else min(w["selesai"] + 0.12, b - 0.02)
        dasar = JINGGA if w["kunci"] else "#ffffff"
        js.append(f'tl.to("#{wid}", {{ color: "{KUNING}", scale: 1.1, duration: {r(max(0.02, min(0.08, akhir - w["mulai"] - 0.01)))}, ease: "power2.out" }}, {r(w["mulai"])});')
        js.append(f'tl.to("#{wid}", {{ color: "{dasar}", scale: 1, duration: 0.1, ease: "power1.out" }}, {r(akhir)});')
    blok.append(f'    <div id="{gid}" class="grup clip" data-start="{a}" data-duration="{r(b - a)}" data-track-index="1">'
                f'<div id="{gid}t" class="isi">{" ".join(spans)}</div></div>')
    js.append(f'tl.fromTo("#{gid}t", {{ opacity: 0, y: 12, scale: 0.97 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.14, ease: "power3.out" }}, {a});')
    js.append(f'tl.to("#{gid}t", {{ opacity: 0, duration: 0.08, ease: "power2.in" }}, {r(b - 0.09)});')

teks = f"""<template>
  <style>{FONT}
    #root {{ position: absolute; inset: 0; }}
    #root .grup {{ position: absolute; left: 0; top: 705px; width: {W}px; height: 210px; overflow: visible; }}
    #root .isi {{ position: absolute; left: 300px; right: 300px; bottom: 0; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800;
      font-size: 66px; line-height: 1.14; color: #ffffff; -webkit-text-stroke: 10px {GELAP}; paint-order: stroke fill;
      text-shadow: 0 6px 0 rgba(0, 0, 0, 0.35); }}
    #root .k {{ display: inline-block; transform-origin: 50% 85%; margin: 0 0.15em; }}
    #root .kunci {{ color: {JINGGA}; }}
  </style>
  <div id="root" data-composition-id="teks" data-width="{W}" data-height="{H}">
{chr(10).join(blok)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {(chr(10) + '    ').join(js)}
    window.__timelines["teks"] = tl;
  </script>
</template>
"""

# ---------------- compositions/label.html ----------------
PIN = ('<svg class="pin" viewBox="0 0 24 32" width="26" height="35"><path d="M12 0C5.4 0 0 5.2 0 11.7 0 20.4 12 32 12 32s12-11.6 12-20.3C24 5.2 '
       '18.6 0 12 0z" fill="#d63a2a"/><circle cx="12" cy="11.5" r="4.6" fill="#f6ead0"/></svg>')
# tag tanggal-lokasi: (id, mulai, durasi, teks besar, baris kecil, pin?)
TAG = [("tag1a", A("1a") + 0.6, 4.4, "27 Agustus 1883", "Senin", False),
       ("tag2a", A("2a") + 0.3, 4.6, "Rodrigues", "dekat Mauritius", True),
       ("tag3c", A("3c") + 0.1, 3.4, "Krakatau", "Selat Sunda", True),
       ("tag5a", A("5a") + 0.4, 5.0, "20 Mei 1883", "Selat Sunda", True),
       ("tag6a", A("6a") + 0.4, 5.0, "Minggu, 26 Agustus", "14.00 · Anyer", True),
       ("tag8a", A("8a") + 0.4, 4.6, "Minggu sore", "Selat Sunda", True),
       ("tag9a", A("9a") + 0.2, 4.6, "16.00", "Batavia", True),
       ("tag10a", A("10a") + 0.4, 4.4, "Minggu malam", "Teluk Lampung", True),
       ("tag13b", A("13b") + 0.4, 4.6, "Senin, 27 Agustus", "05.30 · Teluk Lampung", True),
       ("tag23a", A("23a") + 0.4, 5.0, "10.00", "Teluk Lampung", True),
       ("tag27a", A("27a") + 0.3, 4.4, "Telukbetung", "di darat", True),
       ("tag28b", A("28b") + 0.3, 4.8, "2 September 1883", "Kabin Chyebassa", False),
       ("tag29a", A("29a") + 0.4, 5.0, "Ketimbang", "Sumatra", True),
       ("tag34m", A("34m") + 0.4, 5.0, "New York", "akhir November 1883", True),
       ("tag36a", A("36a") + 0.5, 5.0, "Hari ini", "Selat Sunda", True)]
# label kecil (jam, angka, nama tempat/kapal): (id, mulai, durasi, teks)
LBL = [("l7f", A("7f") + 0.3, 4.4, "14.45"), ("l10c", kata_di("dua", "10c") - 0.1, 5.0, "27 km · 3× Everest"),
       ("l13c", A("13c") + 0.3, 4.0, "06.44"), ("l14a", A("14a") + 0.3, 4.6, "07.00"),
       ("l14d", A("14d") + 0.4, 4.6, "07.30"), ("l15a", A("15a") + 0.2, 2.5, "10.02"), ("l16b", kata_di("noram", "16b") - 0.2, 4.4, "Norham Castle · di selat"),
       ("l17d", kata_di("batavia", "17d") - 0.1, 4.4, "Batavia · pabrik gas kota"), ("l20a", A("20a") + 0.3, 4.6, "10.41"),
       ("l27b", A("27b") + 0.4, 4.0, "Berouw"), ("l32a", A("32a") + 0.4, 5.0, "2,5 hari"), ("l34b", A("34b") + 0.6, 3.6, "Batavia → London"),
       ("l36b", A("36b") + 0.3, 4.6, "Desember 2018"), ("l37a", A("37a") + 0.3, 4.6, "September 2026")]
# kartu nama: (id, mulai, durasi, nama, peran)
KARTU = [("k7a", A("7a") + 0.3, 3.3, "Kapten Lindemann", "nakhoda kapal pos Loudon"),
         ("k8b", A("8b") + 0.3, 4.6, "Kapten Watson", "kapal layar Charles Bal"),
         ("k30b", A("30b") + 0.4, 4.7, "Nyonya Beyerinck", "istri kontrolir Ketimbang")]
# kutipan: (id, mulai, durasi, teks, sumber)
KUTIP = [("q8c", A("8c") + 0.2, B("8c") - A("8c") - 0.3, "“…seperti api besar yang berderak.”", "Kapten Watson"),
         ("q17f", A("17f") + 0.4, 5.6, "“Kami mendengar meriam.”", "surat-surat dari banyak tempat, 27 Agustus 1883"),
         ("q28c", kata_di("anyer", "28c", 1) - 0.3, B("28c") - kata_di("anyer", "28c", 1) - 0.2, "“Anyer dan mercusuarnya tersapu sama sekali.”", "catatan Kapten Morris"),
         ("q30c", A("30c") + 0.4, B("30c") - A("30c") - 0.6, "“Saya tidak tahu bahwa saya terbakar.”", "Nyonya Beyerinck")]
TELEGRAM = ("tg9c", A("9c") + 0.3, B("9c") - A("9c") - 0.5, "LETUSAN GUNUNG BERAPI YANG KUAT, PULAU KRAKATOWA")
JUDUL = ("j4c", kata_di("ini", "4c") - 0.1, B("4c") - kata_di("ini", "4c") - 0.5, "Krakatau", "1883")
ANGKA = ("a31a", A("31a") + 0.8, B("31a") - A("31a") - 1.2, "36.417", "jiwa")

lbl, ljs = [], []
for tid, a, d, besar, kecil, pin in TAG:
    lbl.append(f'''    <div id="{tid}" class="tag clip" data-start="{r(a)}" data-duration="{r(d)}" data-track-index="1">
      <div id="{tid}a" class="ayun"><div class="tali"></div><div class="kertas"><div class="lubang"></div>
        <div id="{tid}d" class="tgl" data-layout-allow-overlap data-var-text="{tid}_besar">{html.escape(besar)}</div><div class="lok">{PIN if pin else ""}<span id="{tid}l" data-var-text="{tid}_kecil">{html.escape(kecil)}</span></div></div></div>
    </div>''')
    ljs += [f'tl.fromTo("#{tid}a", {{ y: -470, rotation: 12 }}, {{ y: 0, rotation: -6, duration: 0.55, ease: "power2.out" }}, {r(a)});',
            f'tl.to("#{tid}a", {{ rotation: 3.5, duration: 0.45, ease: "sine.inOut" }}, {r(a + 0.55)});',
            f'tl.to("#{tid}a", {{ rotation: -1.6, duration: 0.5, ease: "sine.inOut" }}, {r(a + 1.0)});',
            f'tl.to("#{tid}a", {{ rotation: 0.5, duration: 0.6, ease: "sine.inOut" }}, {r(a + 1.5)});',
            f'tl.to("#{tid}a", {{ y: -470, rotation: -5, duration: 0.45, ease: "power2.in" }}, {r(a + d - 0.47)});']
for lid, a, d, t in LBL:
    lbl.append(f'    <div id="{lid}" class="chip clip" data-start="{r(a)}" data-duration="{r(d)}" data-track-index="2">'
               f'<div id="{lid}i" class="chip-isi"><span class="paku"></span><span data-var-text="{lid}">{html.escape(t)}</span></div></div>')
    ljs += [f'tl.fromTo("#{lid}i", {{ x: -60, opacity: 0, rotation: -4 }}, {{ x: 0, opacity: 1, rotation: -1.5, duration: 0.35, ease: "back.out(1.8)" }}, {r(a)});',
            f'tl.to("#{lid}i", {{ x: -40, opacity: 0, duration: 0.25, ease: "power2.in" }}, {r(a + d - 0.27)});']
for kid, a, d, nama, peran in KARTU:
    lbl.append(f'    <div id="{kid}" class="nama clip" data-start="{r(a)}" data-duration="{r(d)}" data-track-index="3">'
               f'<div id="{kid}i" class="nama-isi"><div class="nm" data-var-text="{kid}_nama">{html.escape(nama)}</div>'
               f'<div class="pr" data-var-text="{kid}_peran">{html.escape(peran)}</div></div></div>')
    ljs += [f'tl.fromTo("#{kid}i", {{ x: -520 }}, {{ x: 0, duration: 0.5, ease: "power3.out" }}, {r(a)});',
            f'tl.to("#{kid}i", {{ x: -520, duration: 0.4, ease: "power2.in" }}, {r(a + d - 0.42)});']
for qid, a, d, t, src in KUTIP:
    lbl.append(f'    <div id="{qid}" class="kutip clip" data-start="{r(a)}" data-duration="{r(d)}" data-track-index="4">'
               f'<div id="{qid}i" class="kutip-isi"><div class="qt" data-var-text="{qid}_teks">{html.escape(t)}</div>'
               f'<div class="qs" data-var-text="{qid}_sumber">— {html.escape(src)}</div></div></div>')
    ljs += [f'tl.fromTo("#{qid}i", {{ opacity: 0, y: -24, rotation: -1 }}, {{ opacity: 1, y: 0, rotation: -0.6, duration: 0.45, ease: "power3.out" }}, {r(a)});',
            f'tl.to("#{qid}i", {{ opacity: 0, y: -14, duration: 0.3, ease: "power2.in" }}, {r(a + d - 0.32)});']
tg, a, d, t = TELEGRAM
lbl.append(f'    <div id="{tg}" class="telegram clip" data-start="{r(a)}" data-duration="{r(d)}" data-track-index="5">'
           f'<div id="{tg}i" class="pita"><div id="{tg}m" class="pita-mask"><span data-var-text="{tg}">{html.escape(t)}</span></div></div></div>')
ljs += [f'tl.fromTo("#{tg}i", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }}, {r(a)});',
        f'tl.fromTo("#{tg}m", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: {r(d * 0.62)}, ease: "steps({len(t)})" }}, {r(a + 0.25)});',
        f'tl.to("#{tg}i", {{ opacity: 0, duration: 0.25 }}, {r(a + d - 0.27)});']
jid, a, d, j1, j2 = JUDUL
lbl.append(f'    <div id="{jid}" class="judul clip" data-start="{r(a)}" data-duration="{r(d)}" data-track-index="6">'
           f'<div id="{jid}1" class="j1" data-var-text="judul_1">{j1}</div><div id="{jid}2" class="j2" data-var-text="judul_2">{j2}</div></div>')
ljs += [f'tl.fromTo("#{jid}1", {{ opacity: 0, y: 40, scale: 0.92 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.6, ease: "power3.out" }}, {r(a)});',
        f'tl.fromTo("#{jid}2", {{ opacity: 0, scale: 1.25 }}, {{ opacity: 1, scale: 1, duration: 0.8, ease: "power2.out" }}, {r(a + 0.35)});',
        f'tl.to(["#{jid}1", "#{jid}2"], {{ opacity: 0, duration: 0.4, ease: "power2.in" }}, {r(a + d - 0.42)});']
aid, a, d, n1, n2 = ANGKA
lbl.append(f'    <div id="{aid}" class="angka clip" data-start="{r(a)}" data-duration="{r(d)}" data-track-index="7">'
           f'<div id="{aid}1" class="n1" data-var-text="angka">{n1}</div><div id="{aid}2" class="n2" data-var-text="angka_sub">{n2}</div></div>')
ljs += [f'tl.fromTo("#{aid}1", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.2, ease: "sine.inOut" }}, {r(a)});',
        f'tl.fromTo("#{aid}2", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.0, ease: "sine.inOut" }}, {r(a + 0.9)});',
        f'tl.to(["#{aid}1", "#{aid}2"], {{ opacity: 0, duration: 1.0, ease: "sine.inOut" }}, {r(a + d - 1.02)});']

label = f"""<template>
  <style>{FONT}
    #root {{ position: absolute; inset: 0; }}
    #root .tag {{ position: absolute; left: 110px; top: 0; width: 820px; height: 440px; overflow: visible; }}
    #root .ayun {{ position: absolute; left: 0; top: 0; width: 820px; height: 440px; transform-origin: 62px 0px; }}
    #root .tali {{ position: absolute; left: 60px; top: 0; width: 4px; height: 128px; background: #c8322a; border-radius: 3px; }}
    #root .kertas {{ position: absolute; left: 18px; top: 116px; padding: 24px 34px 20px 38px; background: #f4e7c9; border-radius: 12px 12px 16px 16px;
      box-shadow: 0 8px 0 rgba(60, 40, 20, 0.25), 0 16px 26px rgba(0, 0, 0, 0.3); border: 3px solid #d9c49a; white-space: nowrap; }}
    #root .lubang {{ position: absolute; left: 30px; top: 10px; width: 18px; height: 18px; border-radius: 50%; background: #3b2d22; border: 3px solid #c8322a; }}
    #root .tgl {{ font-family: "Fraunces"; font-weight: 900; font-size: 50px; line-height: 1.05; color: #2a2019; margin-top: 14px; }}
    #root .lok {{ display: flex; align-items: center; gap: 10px; margin-top: 6px; font-family: "Courier Prime"; font-weight: 700; font-size: 29px; color: #4a3a2c; }}
    #root .chip {{ position: absolute; left: 110px; top: 96px; width: 700px; height: 110px; overflow: visible; }}
    #root .chip-isi {{ position: absolute; left: 0; top: 0; display: inline-flex; align-items: center; gap: 16px; padding: 14px 30px 14px 22px; background: #f4e7c9;
      border: 3px solid #d9c49a; border-radius: 10px; box-shadow: 0 7px 0 rgba(60, 40, 20, 0.25), 0 12px 20px rgba(0, 0, 0, 0.28); white-space: nowrap;
      font-family: "Fraunces"; font-weight: 900; font-size: 50px; line-height: 1.05; color: #2a2019; transform-origin: 0 50%; }}
    #root .paku {{ width: 16px; height: 16px; border-radius: 50%; background: #c8322a; box-shadow: inset 0 -3px 0 rgba(0, 0, 0, 0.3); }}
    #root .nama {{ position: absolute; left: 0; top: 600px; width: 1000px; height: 150px; overflow: visible; }}
    #root .nama-isi {{ position: absolute; left: 110px; top: 0; padding: 18px 40px 18px 30px; background: #f4e7c9; border-left: 12px solid #c8322a;
      border-radius: 0 12px 12px 0; box-shadow: 0 8px 0 rgba(60, 40, 20, 0.25), 0 14px 24px rgba(0, 0, 0, 0.3); white-space: nowrap; }}
    #root .nm {{ font-family: "Fraunces"; font-weight: 900; font-size: 48px; line-height: 1.08; color: #2a2019; }}
    #root .pr {{ font-family: "Courier Prime"; font-weight: 700; font-size: 28px; color: #5a4630; margin-top: 4px; }}
    #root .kutip {{ position: absolute; left: 0; top: 90px; width: {W}px; height: 260px; overflow: visible; }}
    #root .kutip-isi {{ position: absolute; left: 50%; top: 0; transform: translateX(-50%); max-width: 1240px; padding: 28px 46px 24px; background: #f4e7c9;
      border: 3px solid #d9c49a; border-radius: 14px; box-shadow: 0 10px 0 rgba(60, 40, 20, 0.25), 0 18px 30px rgba(0, 0, 0, 0.32); text-align: center; }}
    #root .qt {{ font-family: "Fraunces"; font-weight: 900; font-size: 52px; line-height: 1.16; color: #2a2019; }}
    #root .qs {{ font-family: "Courier Prime"; font-weight: 700; font-size: 27px; color: #6a4a30; margin-top: 12px; }}
    #root .telegram {{ position: absolute; left: 0; top: 100px; width: {W}px; height: 120px; overflow: visible; }}
    #root .pita {{ position: absolute; left: 50%; top: 0; transform: translateX(-50%); padding: 16px 34px; background: #efe4c4; border: 2px solid #c9b48a;
      box-shadow: 0 8px 18px rgba(0, 0, 0, 0.35); white-space: nowrap; }}
    #root .pita-mask {{ font-family: "Courier Prime"; font-weight: 700; font-size: 40px; letter-spacing: 0.06em; color: #1e2a44; }}
    #root .judul {{ position: absolute; left: 0; top: 300px; width: {W}px; height: 400px; text-align: center; overflow: visible; }}
    #root .j1 {{ font-family: "Fraunces"; font-weight: 900; font-size: 190px; line-height: 1; color: #ffffff; -webkit-text-stroke: 14px {GELAP}; paint-order: stroke fill;
      text-shadow: 0 10px 0 rgba(0, 0, 0, 0.35); }}
    #root .j2 {{ font-family: "Courier Prime"; font-weight: 700; font-size: 70px; letter-spacing: 0.32em; color: {KUNING}; -webkit-text-stroke: 8px {GELAP};
      paint-order: stroke fill; margin-top: 18px; }}
    #root .angka {{ position: absolute; left: 0; top: 330px; width: {W}px; height: 360px; text-align: center; overflow: visible; }}
    #root .n1 {{ font-family: "Fraunces"; font-weight: 900; font-size: 210px; line-height: 1; color: #f4e7c9; text-shadow: 0 6px 30px rgba(0, 0, 0, 0.7); }}
    #root .n2 {{ font-family: "Courier Prime"; font-weight: 700; font-size: 64px; letter-spacing: 0.2em; color: #f4e7c9; margin-top: 10px; text-shadow: 0 4px 20px rgba(0, 0, 0, 0.7); }}
  </style>
  <div id="root" data-composition-id="label" data-width="{W}" data-height="{H}">
{chr(10).join(lbl)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {(chr(10) + '    ').join(ljs)}
    window.__timelines["label"] = tl;
  </script>
</template>
"""

# ---------------- suara: suasana per shot (menyambung bila sama) + efek di momen cerita ----------------
SF = {  # kunci → (berkas, jenis)
    "jam": "clock-tick-fs154906.mp3", "ombak": "ocean-waves-fs164767.mp3", "camar": "seagull-fs263786.mp3", "pelabuhan": "harbour-gulls-fs208074.mp3",
    "angin": "wind-night-fs450372.mp3", "angin_kencang": "wind-gusty-fs454369.mp3", "angin_lolong": "wind-howl-fs331527.mp3",
    "gemuruh": "low-rumble-fs638914.mp3", "dentum": "distant-boom-fs142598.mp3", "dentum2": "distant-explosion-fs275196.mp3",
    "ledakan": "huge-explosion-fs476225.mp3", "ledakan_besar": "big-explosions-fs483295.mp3", "gempa": "earthquake-fs529244.mp3",
    "kertas": "paper-rustle-fs171325.mp3", "pena": "pencil-writing-fs461702.mp3", "lampu": "fire-small-fs448361.mp3", "api": "fire-crackling-fs181563.mp3",
    "lentera": "lantern-rattle-fs516739.mp3", "kayu": "ship-creak-fs483355.mp3", "ramai": "crowd-square-fs640625.mp3", "kuda": "horse-whinny-fs437110.mp3",
    "delman": "horse-cart-fs538438.mp3", "lonceng": "church-bell-fs153580.mp3", "garpu": "tuning-fork-fs370201.mp3", "air_deras": "waterfall-large-fs530169.mp3",
    "air": "water-rapid-fs530168.mp3", "kayu_patah": "wood-break-fs569689.mp3", "layar": "fabric-flap-fs57278.mp3", "dayung": "kayak-rough-fs509322.mp3",
    "kerikil": "gravel-falls-fs179341.mp3", "pasir": "sandfall-fs326304.mp3", "uap": "steam-hiss-fs269667.mp3", "gas": "gas-hiss-fs575261.mp3",
    "kota": "city-rain-traffic-fs337156.mp3", "motor": "motorcycle-pass-fs251965.mp3", "langkah": "footsteps-wood-fs557199.mp3", "karung": "sack-drop-fs382642.mp3",
    "halaman": "page-turn-fs136778.mp3", "rantai": "chain-rattle-fs401621.mp3", "logam": "metal-creak-fs552026.mp3", "kaca": "window-rattle-fs104347.mp3",
    "mesin_perahu": "boat-engine-fs453770.mp3", "meriam": "cannon-shots-fs415293.mp3", "telegraf": "telegraph-clicks-studio.mp3", "dengung": "tinnitus-ring-studio.mp3",
    "pop": "cork-pop-studio.mp3", "mesin_uap": "steam-engine-fs594215.mp3", "guruh": "thunder-storm-fs238563.mp3", "hujan": "rain-fs188655.mp3",
    "percik": "splash-fs391943.mp3", "tetes": "water-drips-fs155457.mp3", "burung": "birds-morning-fs117660.mp3", "bandara": "airport-crowd-light-fs453712.mp3",
    "peluit": "ship-horn-distant-fs541608.mp3",
}
# SUASANA: shot → [(kunci, volume)] — berjalan sepanjang shot, menyambung ke shot berikut bila kunci sama (volume shot pertama)
SUASANA = {
    "1a": [("jam", 0.32), ("lampu", 0.10)], "2a": [("ombak", 0.30), ("pelabuhan", 0.16), ("ramai", 0.07)], "2b": [("ombak", 0.30)],
    "2c": [("ombak", 0.30)], "2d": [("ombak", 0.26), ("angin", 0.18)], "3a": [("lampu", 0.14)], "3b": [("lampu", 0.14)],
    "3c": [("ombak", 0.24), ("gemuruh", 0.20)], "3d": [("ombak", 0.20), ("gemuruh", 0.20)], "4a": [("lampu", 0.12)], "4b": [("lampu", 0.12)],
    "4c": [("mesin_uap", 0.22), ("ombak", 0.24)], "5a": [("angin", 0.24), ("ombak", 0.20)], "5b": [("kayu", 0.20), ("ombak", 0.18)],
    "5c": [("ombak", 0.26), ("ramai", 0.08)], "6a": [("pelabuhan", 0.20), ("ramai", 0.14), ("ombak", 0.18)], "6b": [("pelabuhan", 0.20), ("ramai", 0.14), ("ombak", 0.18)],
    "7a": [("mesin_uap", 0.12), ("burung", 0.12), ("ombak", 0.16)], "7b": [("mesin_uap", 0.12), ("ramai", 0.12), ("ombak", 0.16)],
    "7c": [("mesin_uap", 0.08), ("jam", 0.18)], "7d": [("ombak", 0.18), ("angin", 0.14), ("gemuruh", 0.10)], "7e": [("ombak", 0.30)],
    "7f": [("mesin_uap", 0.24), ("ombak", 0.20)], "8a": [("angin_kencang", 0.16), ("kayu", 0.16), ("ombak", 0.18)], "8b": [("angin", 0.14), ("kayu", 0.14)],
    "8c": [("lampu", 0.12), ("kayu", 0.14)], "8d": [("gemuruh", 0.28), ("ombak", 0.14)], "9a": [("ramai", 0.14), ("angin", 0.08)],
    "9b": [("ramai", 0.06)], "9c": [("lampu", 0.08)], "9d": [("lampu", 0.10)], "10a": [("ombak", 0.24), ("angin", 0.12)],
    "10b": [("ombak", 0.24), ("angin", 0.12)], "10c": [("ombak", 0.22), ("angin", 0.14)], "10d": [("lampu", 0.10)], "11a": [("ombak", 0.26), ("angin", 0.16)],
    "11b": [("angin_kencang", 0.18), ("ombak", 0.30)], "11c": [("angin", 0.18), ("ombak", 0.18)], "11d": [("ombak", 0.30), ("angin_kencang", 0.16)],
    "12a": [("ombak", 0.16)], "13a": [("jam", 0.30)], "13b": [("ombak", 0.18), ("angin", 0.12)], "13c": [("ombak", 0.18), ("angin", 0.12)],
    "14a": [("air_deras", 0.20), ("angin", 0.14)], "14b": [("air_deras", 0.30)], "14c": [("angin_kencang", 0.18), ("air_deras", 0.10)],
    "14d": [("mesin_uap", 0.26), ("angin", 0.14)], "15a": [("jam", 0.30)], "16b": [("lampu", 0.06)], "16c": [("angin", 0.06)],
    "17a": [("lampu", 0.16)], "17b": [("lampu", 0.12)], "17c": [("lampu", 0.10)], "17d": [("lampu", 0.10)], "17e": [("gas", 0.20)],
    "17f": [("lampu", 0.10)], "18a": [("angin_lolong", 0.14)], "18b": [("jam", 0.18), ("lampu", 0.08)], "19a": [("lampu", 0.10)],
    "19b": [("gemuruh", 0.20)], "19c": [("gemuruh", 0.14)], "19d": [("lampu", 0.10)], "19e": [("gemuruh", 0.30), ("ombak", 0.12)],
    "20a": [("gemuruh", 0.26)], "21a": [("angin", 0.20), ("kayu", 0.14)], "21b": [("angin", 0.18), ("gemuruh", 0.14)], "21c": [("angin", 0.06)],
    "22a": [("air", 0.22)], "22b": [("lampu", 0.10)], "22c": [("air", 0.14)], "23a": [("angin_lolong", 0.12), ("pasir", 0.0)],
    "23b": [("angin_lolong", 0.05)], "23c": [("angin", 0.10), ("lentera", 0.10)], "24a": [("angin_kencang", 0.26), ("hujan", 0.18), ("air_deras", 0.16)],
    "24b": [("angin_kencang", 0.26), ("hujan", 0.18), ("air_deras", 0.16)], "25a": [("air_deras", 0.28), ("angin_kencang", 0.20)],
    "25b": [("angin_kencang", 0.14), ("kayu", 0.14)], "26a": [("angin", 0.14)], "26b": [("hujan", 0.24), ("angin", 0.12)],
    "26c": [("hujan", 0.20), ("angin", 0.12)], "26d": [("hujan", 0.20), ("angin", 0.12)], "27a": [("angin", 0.16)], "27b": [("angin", 0.05)],
    "28a": [("pelabuhan", 0.14), ("ramai", 0.10)], "28b": [("lampu", 0.10), ("kayu", 0.10)], "28c": [("lampu", 0.10), ("kayu", 0.10)],
    "29a": [("angin_lolong", 0.24), ("gemuruh", 0.16)], "30a": [("angin_kencang", 0.18)], "30b": [("angin", 0.14)], "30c": [("angin", 0.04)],
    "31a": [("angin", 0.10)], "32a": [("angin", 0.16), ("ombak", 0.12)], "33a": [("ombak", 0.20), ("kerikil", 0.0)], "33b": [("ombak", 0.20), ("pelabuhan", 0.10)],
    "34a": [("burung", 0.14), ("ombak", 0.16)], "34b": [("ombak", 0.10)], "34c": [("lampu", 0.10)], "35a": [("ramai", 0.16), ("pelabuhan", 0.12)],
    "34m": [("kota", 0.10), ("ramai", 0.08)], "35b": [("kota", 0.10)], "36a": [("mesin_perahu", 0.18), ("ombak", 0.22), ("pelabuhan", 0.12)], "36b": [("gemuruh", 0.24), ("ombak", 0.16)],
    "37a": [("gemuruh", 0.24)], "37b": [("kota", 0.22)], "37c": [("bandara", 0.22)], "38a": [("lampu", 0.10)], "39a": [("lampu", 0.10)],
    "39b": [("jam", 0.30)], "39c": [("jam", 0.26)], "akhir": [("lampu", 0.07)],
}
# EFEK: (kunci, waktu mulai detik video, durasi, potong-awal berkas, volume, fade-in, fade-out)
EF = [
    ("dentum", A("2b") + 0.05, 4.5, 0.5, 0.40, 0, 1.5),
    ("dentum", A("2c") + 0.3, 4.5, 0.5, 0.46, 0, 1.5),
    ("kertas", A("3a") + 0.2, 2.5, 13.6, 0.55, 0.1, 0.4), ("kertas", A("3b") + 0.1, 2.2, 18.2, 0.45, 0.1, 0.4),
    ("gempa", A("3d") + 0.1, 4.0, 2.2, 0.32, 0.4, 1.2),
    ("peluit", A("4c") + 0.4, 3.0, 0.0, 0.20, 0.2, 1.0),
    ("layar", A("5a") + 0.3, 6.5, 0.2, 0.30, 0.4, 1.0),
    ("peluit", A("6a") + 0.8, 3.2, 0.0, 0.32, 0.1, 1.0),
    ("langkah", A("6b") + 0.2, 5.0, 6.5, 0.45, 0.2, 0.6), ("karung", A("6b") + 1.8, 1.2, 0.1, 0.45, 0, 0.3),
    ("langkah", A("7b") + 0.3, 4.5, 16.4, 0.35, 0.2, 0.6),
    ("pena", A("7c") + 0.5, 6.0, 13.4, 0.50, 0.2, 0.6),
    ("gemuruh", A("7d") + 0.2, 2.4, 20.0, 0.18, 0.4, 0.6),
    ("percik", A("7e") + 0.4, 2.2, 0.0, 0.30, 0.1, 0.6),
    ("peluit", A("7f") + 0.3, 4.0, 0.0, 0.40, 0.05, 1.4),
    ("layar", A("8a") + 0.4, 8.0, 7.8, 0.32, 0.4, 1.0),
    ("api", kata_di("setengah", "8b") + 0.1, 2.6, 8.2, 0.22, 0.4, 0.2), ("api", A("8c"), 2.7, 10.8, 0.30, 0, 0.6),
    ("lentera", A("8c") + 0.2, 2.4, 0.6, 0.30, 0.1, 0.4),
    ("guruh", kata_di("empat", "8c") + 0.2, 3.0, 1.0, 0.30, 0.1, 0.8),        # "Pukul empat lewat seperempat, bunyinya makin hebat"
    ("dentum2", A("9a") + 0.1, 2.3, 0.0, 0.42, 0, 0.6), ("kuda", A("9a") + 0.7, 1.6, 0.1, 0.34, 0, 0.4),
    ("kaca", A("9b") + 0.4, 2.0, 0.6, 0.55, 0, 0.4), ("dentum", A("9b") + 0.3, 3.0, 0.5, 0.30, 0, 1.0),
    ("telegraf", A("9c") + 0.4, 5.0, 0.2, 0.55, 0, 0.4),
    ("dentum", A("9d") + 0.2, 2.0, 0.5, 0.50, 0, 0.6), ("kaca", A("9d") + 0.35, 1.6, 0.6, 0.45, 0, 0.3),
    ("dentum", A("9d") + 2.2, 1.9, 0.5, 0.50, 0, 0.6), ("kaca", A("9d") + 2.35, 1.6, 0.6, 0.40, 0, 0.3),
    ("rantai", A("10a") + 0.4, 4.0, 0.7, 0.40, 0, 0.8),
    ("guruh", A("10c") + 0.3, 3.2, 1.0, 0.26, 0.2, 1.0),
    ("dayung", A("11a"), 3.5, 12.0, 0.28, 0.3, 0.4), ("lentera", A("11a") + 0.3, 3.0, 4.2, 0.20, 0.2, 0.4),
    ("percik", A("11b") + 0.3, 2.0, 0.0, 0.42, 0, 0.6),
    ("tetes", A("11c"), 5.6, 2.0, 0.30, 0.2, 0.4),
    ("kayu_patah", A("11d") + 0.8, 1.8, 0.3, 0.35, 0, 0.5), ("logam", A("11d") + 2.6, 2.2, 0.1, 0.20, 0.1, 0.5),
    ("dentum", A("13b") + 0.3, 2.4, 0.5, 0.36, 0, 0.8), ("dentum2", A("13c") + 0.3, 4.2, 0.0, 0.48, 0, 1.4),
    ("kayu_patah", A("14b") + 1.0, 1.8, 0.3, 0.40, 0, 0.5), ("kayu_patah", A("14b") + 2.1, 1.2, 1.3, 0.30, 0, 0.4),
    ("rantai", A("14d") + 0.2, 3.5, 4.0, 0.40, 0, 0.8),
    ("ledakan", A("16a") + 0.05, 2.0, 0.1, 0.42, 0, 0.9),
    ("dengung", A("16a") + 0.9, 5.5, 0.0, 0.22, 0.2, 2.0),
    ("dengung", kata_di("noram", "16b") + 0.4, 4.8, 0.0, 0.26, 0.1, 1.6),     # gendang telinga awak Norham Castle
    ("garpu", A("17b") + 0.6, 4.2, 1.2, 0.30, 0, 1.6),
    ("pena", A("17c") + 0.2, 2.8, 21.2, 0.60, 0, 0.4),
    ("kertas", A("17d") + 0.2, 4.0, 31.5, 0.55, 0.1, 0.5),
    ("logam", kata_di("jarum", "17d") + 0.3, 1.0, 2.1, 0.30, 0, 0.3),           # jarum pengukur pabrik gas melonjak
    ("kertas", A("17f") + 0.2, 3.0, 34.0, 0.45, 0.1, 0.4), ("dentum", A("17f") + 3.0, 3.0, 0.5, 0.22, 0, 1.2),
    ("pena", A("18b") + 0.4, 5.0, 26.4, 0.45, 0.2, 0.4),
    ("gas", A("19a") + 0.6, 5.0, 4.0, 0.30, 0.3, 1.0),
    ("uap", A("19c") + 0.8, 4.0, 0.0, 0.40, 0.1, 1.2),
    ("pop", A("19d") + 1.0, 0.4, 0.0, 0.55, 0, 0.05),
    ("gempa", A("20a") + 0.2, 4.2, 2.2, 0.36, 0.2, 1.2), ("air_deras", A("20a") + 1.8, 4.2, 4.0, 0.30, 0.4, 1.2),
    ("air", A("22c") + 0.2, 4.0, 6.0, 0.18, 0.4, 1.0),
    ("kertas", A("22b") + 0.3, 2.4, 19.2, 0.45, 0.1, 0.4),
    ("pasir", A("23a") + 0.5, 3.8, 0.4, 0.22, 0.6, 1.0),
    ("pena", A("23c") + 0.4, 4.0, 14.8, 0.45, 0.2, 0.5),
    ("guruh", A("24a") + 0.4, 3.0, 1.0, 0.22, 0, 1.0),
    ("logam", A("25a") + 0.6, 2.5, 2.1, 0.32, 0.1, 0.5), ("kayu", A("25a"), 3.4, 26.8, 0.26, 0.2, 0.5),
    ("langkah", A("25b") + 0.2, 2.6, 22.4, 0.40, 0.1, 0.5),
    ("kerikil", A("26a") + 0.2, 4.0, 0.3, 0.42, 0, 0.6),
    ("percik", A("26b") + 0.6, 2.4, 0.0, 0.28, 0.2, 0.6),
    ("guruh", A("26c") + 0.2, 3.6, 1.0, 0.46, 0, 1.0),
    ("guruh", A("26d") + 0.3, 2.2, 1.0, 0.40, 0, 0.6), ("guruh", A("26d") + 2.3, 2.1, 19.9, 0.36, 0, 0.6),
    ("pena", A("28b") + 0.4, 4.6, 28.5, 0.50, 0.2, 0.4), ("lentera", A("28b") + 0.2, 4.0, 7.2, 0.14, 0.2, 0.6),
    ("pena", A("28c") + 0.2, 2.6, 33.0, 0.40, 0.1, 0.9),
    ("gemuruh", A("29a"), 6.6, 30.0, 0.16, 0.6, 1.0),
    ("kerikil", A("30b") + 1.2, 3.0, 9.8, 0.16, 0.6, 1.0),
    ("kerikil", A("33a") + 0.4, 7.4, 0.3, 0.18, 1.0, 1.0),
    ("burung", A("33b") + 2.0, 5.0, 10.0, 0.18, 0.6, 1.0),
    ("kertas", A("34a") + 1.0, 1.4, 20.2, 0.20, 0.1, 0.3),
    ("kertas", A("34b") + 0.6, 2.6, 37.2, 0.50, 0.1, 0.4),
    ("halaman", A("34c") + 0.8, 1.2, 0.5, 0.70, 0, 0.3), ("halaman", A("34c") + 3.8, 1.2, 0.5, 0.60, 0, 0.3),
    ("lonceng", A("35b") + 0.2, 5.4, 0.2, 0.30, 0, 1.4), ("delman", A("35b"), 5.7, 6.8, 0.40, 0.3, 0.8),
    ("air_deras", A("36b") + 1.0, 5.0, 2.0, 0.22, 0.6, 1.4),
    ("gempa", A("37a") + 0.4, 4.6, 2.2, 0.24, 0.6, 1.4),
    ("motor", A("37b"), 1.8, 0.1, 0.36, 0.1, 0.5),
    ("pasir", A("38a") + 1.0, 3.5, 0.4, 0.28, 0.2, 0.8),
]

dur_berkas = {}
def panjang(fl):
    if fl not in dur_berkas:
        dur_berkas[fl] = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                               os.path.join(HERE, "assets", "sfx", fl)], capture_output=True, text=True).stdout)
    return dur_berkas[fl]

URUT = [s["id"] for s in PLAN["shots"]]
klip = []          # (id, berkas, mulai, durasi, potong, vol, fi, fo)
# suasana: gabungkan shot berurutan dengan kunci yang sama; berkas yang terlalu pendek dirangkai (silang 0,6 dtk)
aktif = {}
# J-cut (gaya-visual.md "Transisi"): di shot bertransisi, suasana tempat baru masuk SEBELUM gambarnya (penonton mendengar dulu,
# baru melihat) dan suasana lama memudar sepanjang celup. Shot tanpa transisi = potong biasa (fade 0,5).
import sys
sys.path.insert(0, os.path.join(V, "..", "..", "..", "..", "tools"))
from j_cut import j_cut                                   # alat bersama (tools/j_cut.py)
TRANS = {s["id"]: s.get("transisi") for s in PLAN["shots"]}
def tutup(k, fo_akhir=0.5):
    a, b, vol, fi0 = aktif.pop(k)
    fl = SF[k]; L = panjang(fl); t = a; pos = 0.0; n = 0
    while t < b - 0.05:
        d = min(b - t, L - pos - 0.05)
        akhir = t + d >= b - 0.05
        klip.append((f"a_{k}_{len(klip)}", fl, t, d, pos, vol, fi0 if n == 0 else 0.6, fo_akhir if akhir else 0.6))
        if akhir:
            break
        t, n = t + d - 0.6, n + 1                        # potongan berikut tumpang 0,6 dtk (silang)
        pos = (n * 7.3) % max(1.0, L * 0.5)              # mulai di titik lain berkas agar tidak terdengar berulang
for n in URUT:
    a, b = SHOT[n]
    mau = {k: v for k, v in SUASANA.get(n, []) if v > 0}
    lebih_awal, fo = j_cut(TRANS.get(n))
    for k in list(aktif):
        if k not in mau:
            tutup(k, fo)
    for k, v in mau.items():
        if k in aktif:
            aktif[k] = (aktif[k][0], b, aktif[k][2], aktif[k][3])
        else:
            aktif[k] = (max(0.0, a - lebih_awal), b, v, 0.5 + lebih_awal)
for k in list(aktif):
    tutup(k)
for i, (k, a, d, ms, vol, fi, fo) in enumerate(EF):
    fl = SF[k]; d = min(d, panjang(fl) - ms - 0.02)
    klip.append((f"e_{k}_{i}", fl, a, d, ms, vol, fi, fo))
klip.sort(key=lambda c: c[2])
DUCKING = False   # pemilik 2026-11-14: tanpa ducking, efek harus terasa penuh. True = efek/suasana mengalah saat narator bicara (tools/campur_suara.py)
if DUCKING:
    from campur_suara import rentang_bicara, atribut_duck
    BICARA = rentang_bicara(os.path.join(V, "audio", "narasi", "timing.json"))

audio = [f'    <audio id="narasi" class="clip" data-start="0" data-duration="{r(NARASI_DUR)}" data-track-index="10" data-volume="1" src="assets/audio/narasi.wav"></audio>']
lajur = []
for cid, fl, a, d, ms, vol, fi, fo in klip:
    ln = next((i for i, e in enumerate(lajur) if e + 0.01 <= a), None)
    if ln is None:
        lajur.append(0); ln = len(lajur) - 1
    lajur[ln] = a + d
    audio.append(f'    <audio id="{cid}" class="clip" data-start="{r(a)}" data-duration="{r(d)}" data-media-start="{r(ms)}" data-track-index="{11 + ln}" '
                 f'data-volume="{vol}" data-fade-in="{fi}" data-fade-out="{fo}" {atribut_duck(a, d, BICARA, efek=cid.startswith("e_")) + " " if DUCKING else ""}src="assets/sfx/{fl}"></audio>')

index = f"""<!doctype html>
<html lang="id">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>Krakatau 1883 — Gara-Gara 002</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      html, body {{ margin: 0; background: #000; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #latar {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; z-index: 1; }}
      #label {{ z-index: 3; }}
      #teks {{ z-index: 4; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-fps="24" data-width="{W}" data-height="{H}">
      <video id="latar" class="clip" data-start="0" data-duration="{DUR}" data-track-index="0" src="assets/video/latar.mp4" muted playsinline></video>
      <div id="label" data-composition-id="label" data-composition-src="compositions/label.html" data-start="0" data-duration="{DUR}"
        data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>
      <div id="teks" data-composition-id="teks" data-composition-src="compositions/teks.html" data-start="0" data-duration="{DUR}"
        data-track-index="2" data-track-kind="captions" data-width="{W}" data-height="{H}"></div>
{chr(10).join(audio)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
os.makedirs(os.path.join(HERE, "compositions"), exist_ok=True)
open(os.path.join(HERE, "index.html"), "w").write(index)
open(os.path.join(HERE, "compositions", "teks.html"), "w").write(teks)
open(os.path.join(HERE, "compositions", "label.html"), "w").write(label)
print(f"durasi {DUR} dtk | frasa {len(frasa)} | label {len(TAG) + len(LBL) + len(KARTU) + len(KUTIP) + 3} | klip suara {len(klip)} di {len(lajur)} lajur")
if os.environ.get("DAFTAR"):
    for f in frasa:
        print(f'  {f["a"]:7.2f}–{f["b"]:7.2f}  ' + " ".join(w["teks"] for w in f["kata"]))
