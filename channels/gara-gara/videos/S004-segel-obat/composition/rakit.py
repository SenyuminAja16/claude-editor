"""Rakit komposisi HyperFrames Short 004 "Kok Disegel?". Sekali jalan, skrip ini menulis index.html, compositions/teks.html,
dan compositions/label.html.

Sumber waktu:
- ../audio/narasi/timing.json: waktu per kata.
- ../shots-rencana.json: batas shot.
- frame aksi dari ../3d/set_*.py, diubah ke detik dengan (f-1)/24.

Bahan:
- Latar: render Blender Colab G4 (assets/video/latar.mp4).
- Narasi: assets/audio/narasi.wav.
- Efek suara: assets/sfx/ (CC0, library/sfx).
- Tanpa musik dan tanpa ducking (gaya-visual.md).

Kalau pemilik sudah menyunting di HyperFrames, JANGAN jalankan ulang skrip ini sebelum memeriksa `npx hyperframes history`,
karena hasilnya akan menimpa suntingan itu.

Jalankan: python3 -I rakit.py
"""
import json, os, html, sys, subprocess, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
TM = json.load(open(os.path.join(HERE, "..", "audio", "narasi", "timing.json")))
KATA = TM["kata"]
PLAN = json.load(open(os.path.join(HERE, "..", "shots-rencana.json")))
SHOT = {s["id"]: s["mulai"] for s in PLAN["shots"]}
DUR = PLAN["durasi"]                      # 82,7
AKHIR = round(KATA[-1]["selesai"] + 0.08, 2)   # teks akhir muncul sesudah kata terakhir (selesai 80,79)


def wk(kata, n=1, dari=0.0):
    """Waktu mulai kata narasi ke-n (ejaan TTS, tanpa tanda baca) sesudah `dari` detik."""
    hit = [k["mulai"] for k in KATA if k["kata"].strip(".,?!…").lower() == kata.lower() and k["mulai"] >= dari]
    return hit[n - 1]
W, H = 1080, 1920
r = lambda x: round(x, 3)
f = lambda fr: r((fr - 1) / 24)            # frame Blender → detik

# ---------------- frasa teks (2–5 kata; tidak berakhir di kata depan/sambung) ----------------
# (teks tampil, jumlah kata narasi yang diwakili, kata kunci?) — ejaan tampil, bukan ejaan TTS (Syikago → Chicago, Tailenol → Tylenol)
K = True
FRASA = [
    [("Kenapa", 1), ("botol", 1), ("obatmu", 1), ("disegel,", 1, K)],
    [("padahal", 1), ("isinya", 1), ("cuma", 1)],
    [("obat", 1), ("sakit", 1, K), ("kepala?", 1, K)],
    [("Gara-gara", 1, K), ("tujuh", 1, K), ("orang", 1, K)],
    [("di", 1), ("Chicago,", 1), ("tahun", 1), ("1982.", 1)],
    [("Mereka", 1), ("minum", 1), ("obat", 1)],
    [("pereda", 1), ("sakit,", 1)],
    [("yang", 1), ("dibeli", 1), ("dari", 1), ("rak", 1, K), ("toko…", 1, K)],
    [("dan", 1), ("sudah", 1), ("diberi", 1, K), ("racun.", 1, K)],
    [("Korban", 1), ("pertamanya", 1)],
    [("anak", 1), ("dua", 1, K), ("belas", 1, K), ("tahun,", 1, K)],
    [("Mary", 1), ("Kellerman.", 1)],
    [("Dia", 1), ("cuma", 1), ("sakit", 1), ("tenggorokan.", 1)],
    [("Hari", 1), ("yang", 1), ("sama,", 1)],
    [("seorang", 1), ("pegawai", 1, K), ("pos", 1, K), ("meninggal.", 1)],
    [("Lalu", 1), ("saudara", 1), ("dan", 1), ("iparnya", 1)],
    [("ikut", 1), ("meninggal,", 1)],
    [("dari", 1), ("botol", 1, K), ("yang", 1, K), ("sama.", 1, K)],
    [("Semuanya", 1), ("minum", 1), ("Tylenol.", 1)],
    [("Tapi", 1), ("racunnya", 1)],
    [("bukan", 1, K), ("dari", 1, K), ("pabrik.", 1, K)],
    [("Kapsulnya", 1), ("dari", 1), ("pabrik", 1)],
    [("yang", 1), ("berjauhan,", 1)],
    [("botolnya", 1), ("dibeli", 1), ("di", 1), ("toko", 1)],
    [("yang", 1), ("berbeda-beda.", 1, K)],
    [("Polisi", 1), ("menduga,", 1)],
    [("botolnya", 1), ("dibuka", 1, K), ("di", 1, K), ("luar,", 1, K)],
    [("lalu", 1), ("ditaruh", 1, K), ("lagi", 1, K), ("di", 1), ("rak.", 1)],
    [("Dan", 1), ("tak", 1), ("ada", 1), ("yang", 1), ("bisa", 1)],
    [("melihat", 1, K), ("bedanya.", 1, K)],
    [("Karena", 1), ("botol", 1), ("obat", 1), ("waktu", 1), ("itu,", 1)],
    [("tak", 1, K), ("punya", 1, K), ("tanda", 1, K), ("apa", 1), ("pun", 1)],
    [("kalau", 1), ("pernah", 1), ("dibuka.", 1)],
    [("Karena", 1), ("itu,", 1), ("November", 1), ("1982,", 1)],
    [("pemerintah", 1), ("Amerika", 1), ("mewajibkan", 1)],
    [("kemasan", 1), ("obat", 1), ("bebas", 1)],
    [("yang", 1), ("memperlihatkan", 1)],
    [("bekas", 1, K), ("dibuka.", 1, K)],
    [("Pabrik", 1), ("Tylenol", 1), ("memakai", 1)],
    [("tiga", 1, K), ("lapis.", 1, K)],
    [("Kotak", 1), ("yang", 1), ("dilem,", 1)],
    [("plastik", 1), ("di", 1), ("leher", 1), ("botol,", 1)],
    [("dan", 1), ("foil", 1), ("di", 1), ("mulutnya.", 1)],
    [("Tahun", 1), ("berikutnya,", 1)],
    [("merusak", 1), ("produk", 1), ("di", 1), ("toko", 1)],
    [("jadi", 1), ("kejahatan", 1, K), ("berat.", 1, K)],
    [("Makanya,", 1), ("setiap", 1), ("kali", 1)],
    [("kamu", 1), ("merobek", 1), ("foil", 1), ("itu,", 1)],
    [("kamu", 1), ("sedang", 1), ("memeriksa,", 1, K)],
    [("ada", 1), ("yang", 1), ("membukanya", 1, K), ("duluan", 1, K)],
    [("atau", 1), ("tidak.", 1)],
    [("Jadi", 1), ("segel", 1), ("itu", 1)],
    [("bukan", 1, K), ("untuk", 1, K), ("mengunci", 1, K), ("obatmu.", 1)],
    [("Segel", 1), ("itu", 1), ("memberitahumu,", 1, K)],
    [("botolnya", 1), ("pernah", 1, K), ("dibuka", 1, K)],
    [("atau", 1), ("belum.", 1)],
    [("Kalau", 1), ("sudah", 1), ("robek", 1, K), ("di", 1), ("toko,", 1)],
    [("jangan", 1, K), ("dibawa", 1, K), ("pulang.", 1, K)],
]
assert sum(t[1] for g in FRASA for t in g) == len(KATA), (sum(t[1] for g in FRASA for t in g), len(KATA))

grup, i = [], 0
for g in FRASA:
    kata = []
    for t in g:
        ws = KATA[i:i + t[1]]; i += t[1]
        kata.append({"teks": t[0], "mulai": ws[0]["mulai"], "selesai": ws[-1]["selesai"], "kunci": len(t) > 2})
    grup.append(kata)
for n, g in enumerate(grup):
    g0 = max(0.1, g[0]["mulai"] - 0.06)
    if n: g0 = max(g0, grup[n - 1][0]["_akhir"])
    nxt = grup[n + 1][0]["mulai"] - 0.06 if n + 1 < len(grup) else AKHIR - 0.02
    g[0]["_awal"], g[0]["_akhir"] = r(g0), r(min(g[-1]["selesai"] + 0.45, nxt))

FONT = """
@font-face { font-family: "Plus Jakarta Sans"; font-weight: 800; src: url("assets/fonts/plus-jakarta-sans-latin-800-normal.woff2") format("woff2"); }
@font-face { font-family: "Plus Jakarta Sans"; font-weight: 800; src: url("assets/fonts/plus-jakarta-sans-latin-ext-800-normal.woff2") format("woff2"); unicode-range: U+0100-024F, U+1E00-1EFF; }
@font-face { font-family: "Fraunces"; font-weight: 900; src: url("assets/fonts/fraunces-latin-900-normal.woff2") format("woff2"); }
@font-face { font-family: "Courier Prime"; font-weight: 700; src: url("assets/fonts/courier-prime-latin-700-normal.woff2") format("woff2"); }"""

KUNING, JINGGA = "#ffd43b", "#ff8a2a"
STABILO, NAVY = "#FFE66D", "#1D3557"      # gaya teks "stabilo-jakarta" (pemilik 2026-11-12), sama dengan Short 001–002

# ---------------- compositions/teks.html ----------------
blok, js = [], []
for n, g in enumerate(grup, 1):
    gid = f"f{n:02d}"
    a, b = g[0]["_awal"], g[0]["_akhir"]
    spans = []
    for m, w in enumerate(g, 1):
        wid = f"{gid}k{m}"
        kls = "k kunci" if w["kunci"] else "k"
        spans.append(f'<span id="{wid}" class="cw"><b id="{wid}b"></b><i id="{wid}s" class="{kls}">{html.escape(w["teks"])}</i></span>')
        akhir = g[m]["mulai"] if m < len(g) else min(w["selesai"] + 0.12, b - 0.02)
        dasar = JINGGA if w["kunci"] else "#ffffff"
        js.append(f'tl.set("#{wid}b", {{ opacity: 1 }}, {r(w["mulai"])}); tl.set("#{wid}s", {{ color: "{NAVY}", webkitTextStroke: "0px {NAVY}" }}, {r(w["mulai"])});')
        js.append(f'tl.set("#{wid}b", {{ opacity: 0 }}, {r(akhir)}); tl.set("#{wid}s", {{ color: "{dasar}", webkitTextStroke: "9px {NAVY}" }}, {r(akhir)});')
    blok.append(f'    <div id="{gid}" class="grup clip" data-start="{a}" data-duration="{r(b - a)}" data-track-index="1">'
                f'<div id="{gid}t" class="isi">{" ".join(spans)}</div></div>')
    js.append(f'tl.fromTo("#{gid}t", {{ opacity: 0, y: 16, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.14, ease: "power3.out" }}, {a});')
    js.append(f'tl.to("#{gid}t", {{ opacity: 0, duration: 0.08, ease: "power2.in" }}, {r(b - 0.09)});')

teks = f"""<template>
  <style>{FONT}
    #root {{ position: absolute; inset: 0; }}
    #root .grup {{ position: absolute; left: 0; top: 1150px; width: {W}px; height: 220px; overflow: visible; }}
    #root .isi {{ position: absolute; left: 150px; right: 150px; bottom: 0; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800;
      font-size: 72px; line-height: 1.18; color: #ffffff; -webkit-text-stroke: 0; text-shadow: none; }}
    #root .cw {{ position: relative; display: inline-block; padding: 0 4px 4px; }}
    #root .cw b {{ position: absolute; inset: 4px -8px 0; background: {STABILO}; border-radius: 4px 14px 6px 16px; opacity: 0; }}
    #root .cw i {{ position: relative; margin: 0; font-style: normal; color: #ffffff; -webkit-text-stroke: 9px {NAVY}; paint-order: stroke fill; }}
    #root .cw i.kunci {{ color: {JINGGA}; }}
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
PIN = ('<svg class="pin" viewBox="0 0 24 32" width="30" height="40"><path d="M12 0C5.4 0 0 5.2 0 11.7 0 20.4 12 32 12 32s12-11.6 12-20.3C24 5.2 '
       '18.6 0 12 0z" fill="#d63a2a"/><circle cx="12" cy="11.5" r="4.6" fill="#f6ead0"/></svg>')
S = SHOT
# tag tempat/waktu (storyboard: 2a, 3a, 3b, 5a, 5c). 3a/3b tanpa tanggal (sumber berbeda 28/29 Sep).
TAG = [("tag1", r(S["2a"] + 0.3), r(S["2b"] - S["2a"] - 0.45), "1982", "Chicago"),
       ("tag2", r(S["3a"] + 0.3), r(S["3b"] - S["3a"] - 0.45), "Sep 1982", "Elk Grove Village"),
       ("tag3", r(S["3b"] + 0.2), r(S["3c"] - S["3b"] - 0.3), "Sep 1982", "Arlington Heights"),
       ("tag4", r(S["5a"] + 0.3), r(wk("mewajibkan") - S["5a"] - 0.4), "Nov 1982", "Washington"),
       ("tag5", r(S["5c"] + 0.2), r(S["6a"] - S["5c"] - 0.35), "1983", "Amerika Serikat")]
# label angka 5b: tiga keping bernomor, muncul bersama lapisnya (kotak, plastik, foil) dan bertahan sampai shot habis
LAPIS = [("lapis1", r(wk("Kotak")), "1", "kotak dilem"), ("lapis2", r(wk("plastik")), "2", "plastik di leher"), ("lapis3", r(wk("foil")), "3", "foil di mulut")]
lbl, ljs = [], []
for tid, a, d, tgl, lok in TAG:
    lbl.append(f'''    <div id="{tid}" class="tag clip" data-start="{a}" data-duration="{d}" data-track-index="2">
      <div id="{tid}a" class="ayun"><div class="tali"></div><div class="kertas"><div class="lubang"></div>
        <div id="{tid}d" class="tgl" data-layout-allow-overlap data-var-text="{tid}_tanggal">{tgl}</div><div class="lok">{PIN}<span id="{tid}l" data-var-text="{tid}_lokasi">{lok}</span></div></div></div>
    </div>''')
    ljs.append(f'tl.fromTo("#{tid}a", {{ y: -560, rotation: 14 }}, {{ y: 0, rotation: -7, duration: 0.55, ease: "power2.out" }}, {a});')
    keluar = r(a + d - 0.47)
    for rot, dur_, t0 in ((4, 0.45, 0.55), (-2, 0.5, 1.0), (0.6, 0.6, 1.5)):   # ayunan yang selesai sebelum tag naik
        if a + t0 + dur_ <= keluar:
            ljs.append(f'tl.to("#{tid}a", {{ rotation: {rot}, duration: {dur_}, ease: "sine.inOut" }}, {r(a + t0)});')
    ljs.append(f'tl.to("#{tid}a", {{ y: -560, rotation: -6, duration: 0.45, ease: "power2.in" }}, {keluar});')
for n, (lid, a, no, isi) in enumerate(LAPIS):
    d = r(S["5c"] - 0.1 - a)
    lbl.append(f'''    <div id="{lid}" class="lapis clip" style="top: {250 + n * 118}px" data-start="{a}" data-duration="{d}" data-track-index="3">
      <div id="{lid}k" class="keping"><b id="{lid}n">{no}</b><span id="{lid}s" data-var-text="{lid}_isi">{isi}</span></div>
    </div>''')
    ljs.append(f'tl.fromTo("#{lid}k", {{ opacity: 0, x: -50, scale: 0.9 }}, {{ opacity: 1, x: 0, scale: 1, duration: 0.3, ease: "back.out(1.8)" }}, {a});')
    ljs.append(f'tl.to("#{lid}k", {{ opacity: 0, x: -30, duration: 0.22, ease: "power2.in" }}, {r(a + d - 0.24)});')

label = f"""<template>
  <style>{FONT}
    #root {{ position: absolute; inset: 0; }}
    #root .hook {{ position: absolute; left: 0; top: 250px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800;
      font-size: 128px; line-height: 1.02; color: #ffffff; -webkit-text-stroke: 16px #17181c; paint-order: stroke fill; text-shadow: 0 10px 0 rgba(0, 0, 0, 0.35); }}
    #root .hook b {{ color: {JINGGA}; font-weight: 800; }}
    #root .tag {{ position: absolute; left: 64px; top: 0; width: 940px; height: 520px; overflow: visible; }}
    #root .ayun {{ position: absolute; left: 0; top: 0; width: 940px; height: 520px; transform-origin: 70px 0px; }}
    #root .tali {{ position: absolute; left: 68px; top: 0; width: 5px; height: 236px; background: #c8322a; border-radius: 3px; }}
    #root .kertas {{ position: absolute; left: 22px; top: 222px; padding: 30px 40px 26px 44px; background: #f4e7c9; border-radius: 14px 14px 18px 18px;
      box-shadow: 0 10px 0 rgba(60, 40, 20, 0.25), 0 18px 30px rgba(0, 0, 0, 0.3); border: 3px solid #d9c49a; white-space: nowrap; }}
    #root .lubang {{ position: absolute; left: 36px; top: 12px; width: 22px; height: 22px; border-radius: 50%; background: #3b2d22; border: 4px solid #c8322a; }}
    #root .tgl {{ font-family: "Fraunces"; font-weight: 900; font-size: 62px; line-height: 1.05; color: #2a2019; margin-top: 18px; }}
    #root .lok {{ display: flex; align-items: center; gap: 12px; margin-top: 8px; font-family: "Courier Prime"; font-weight: 700; font-size: 36px; color: #4a3a2c; }}
    #root .lapis {{ position: absolute; left: 64px; width: 800px; height: 100px; overflow: visible; }}
    #root .keping {{ position: absolute; left: 0; top: 0; display: flex; align-items: center; gap: 18px; padding: 12px 34px 12px 14px; background: #fff7e2;
      border-radius: 60px; border: 4px solid #17181c; box-shadow: 0 8px 0 rgba(0, 0, 0, 0.3); white-space: nowrap; }}
    #root .keping b {{ display: block; width: 68px; height: 68px; line-height: 68px; border-radius: 50%; background: #c8322a; color: #fff7e2; text-align: center;
      font-family: "Fraunces"; font-weight: 900; font-size: 46px; }}
    #root .keping span {{ font-family: "Courier Prime"; font-weight: 700; font-size: 42px; color: #2a2019; }}
    #root .akhir {{ position: absolute; left: 0; top: 430px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 104px;
      line-height: 1.12; -webkit-text-stroke: 15px #17181c; paint-order: stroke fill; text-shadow: 0 9px 0 rgba(0, 0, 0, 0.35); }}
    #root .akhir div {{ color: #ffffff; }}
    #root .akhir .dua {{ color: {KUNING}; }}
  </style>
  <div id="root" data-composition-id="label" data-width="{W}" data-height="{H}">
    <div id="hook" class="hook clip" data-start="0" data-duration="{r(S["2a"] - 0.05)}" data-track-index="1"><div id="hooki">Kok<br><b data-var-text="hook_kunci">disegel?</b></div></div>
{chr(10).join(lbl)}
    <div id="akhir" class="akhir clip" data-start="{AKHIR}" data-duration="{r(DUR - AKHIR)}" data-track-index="5">
      <div id="akhir1" data-var-text="akhir_1">Bukan pengunci.</div><div id="akhir2" class="dua" data-var-text="akhir_2">Pemberi tahu.</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hooki", {{ scale: 1, rotation: -2 }}, {{ scale: 1.05, rotation: 1, duration: 2.2, ease: "sine.inOut" }}, 0);
    tl.to("#hooki", {{ scale: 1.0, rotation: 0, duration: 2.0, ease: "sine.inOut" }}, 2.2);
    tl.to("#hooki", {{ opacity: 0, y: -30, duration: 0.2, ease: "power2.in" }}, {r(S["2a"] - 0.27)});
    {(chr(10) + '    ').join(ljs)}
    tl.fromTo("#akhir1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {AKHIR});
    tl.fromTo("#akhir2", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }}, {r(AKHIR + 0.4)});
    window.__timelines["label"] = tl;
  </script>
</template>
"""

# ---------------- efek suara (CC0, library/sfx) ----------------
# (id, file, mulai, durasi, potong-awal-berkas, volume, fade-in, fade-out) — tanpa musik, tanpa ducking (pemilik 2026-11-14)
# waktu aksi = kata narasi yang dipakai K() di ../3d/set_*.py
TUSUK_1B = wk("sakit")                     # set_A f_tusuk
AMBIL_2B, MASUK_2B = wk("dari", dari=11), wk("racun")
TUANG_3A, PERGI_3A = wk("pertamanya"), wk("Dia")
PABRIK_4A, TOKO_4A = wk("pabrik", 2, dari=29), wk("toko", dari=34)
TARUH_4B = wk("lalu", dari=38)
BUKA_4C = wk("dibuka", dari=45)
CAP_5A = wk("mewajibkan")
KOTAK_5B, PLASTIK_5B, FOIL_5B = wk("Kotak"), wk("plastik"), wk("foil", dari=59)
TOK_5C = wk("kejahatan")
PERIKSA_6A, TUSUK_6A = wk("memeriksa"), f(1698)
BALIK_7A = wk("memberitahumu")
TARUH_7B, AMBIL_7B, MASUK_7B = f(1883), f(1900), f(1926)
HENING = (r(KATA[62]["selesai"] + 0.15), S["4a"])   # 3c: hening sesudah "Tylenol." — detak jam berhenti, tinggal dengung ruang
assert KATA[62]["kata"].startswith("Tailenol")
SFX = [
    # 1a–1b dapur Indonesia malam: kulkas, jangkrik, tutup diputar, foil ditusuk
    ("s_kulkas1", "fridge-hum-fs426885.mp3", 0.0, S["2a"], 10.0, 0.22, 0, 0.03),
    ("s_jangkrik1", "crickets-night-fs451946.mp3", 0.0, S["2a"], 5.0, 0.3, 0, 0.03),
    ("s_tutup", "bottle-open-fs334020.mp3", 0.25, 1.9, 0.35, 0.5, 0, 0.2),
    ("s_foil1", "tinfoil-fs337524.mp3", r(TUSUK_1B - 0.05), 1.1, 0.18, 0.6, 0, 0.2),
    # 2a–2b toko obat Chicago 1982: ruang toko, mesin kasir, langkah, botol diambil lalu masuk keranjang
    ("s_toko1", "room-tone-office2-fs203305.mp3", S["2a"], r(S["3a"] - S["2a"]), 10.0, 0.34, 0.05, 0.05),
    ("s_kasir", "cash-register-fs584168.mp3", r(S["2a"] + 0.5), 2.4, 1.45, 0.24, 0, 0.5),
    ("s_langkah1", "footsteps-tile-fs170506.mp3", r(S["2a"] + 1.4), 3.0, 0.9, 0.4, 0.1, 0.5),
    ("s_botol1", "bottle-hit-fs693091.mp3", r(AMBIL_2B + 0.2), 0.5, 0.3, 0.3, 0, 0.15),
    ("s_botol2", "plastic-bottle-drop-fs442261.mp3", r(MASUK_2B + 0.1), 0.7, 2.33, 0.26, 0, 0.2),
    # 3a dapur Kellerman pagi: burung, kulkas, jam; air dituang; langkah pergi
    ("s_pagi", "birds-morning-fs117660.mp3", S["3a"], r(S["3b"] - S["3a"]), 6.0, 0.26, 0.05, 0.05),
    ("s_kulkas2", "fridge-hum-fs426885.mp3", S["3a"], r(S["3b"] - S["3a"]), 40.0, 0.2, 0.05, 0.05),
    ("s_jam1", "clock-tick-fs154906.mp3", S["3a"], r(S["3b"] - S["3a"]), 0.9, 0.3, 0.05, 0.05),
    ("s_tuang", "pour-liquid-fs610390.mp3", r(TUANG_3A + 0.3), 1.5, 0.12, 0.4, 0.05, 0.3),
    ("s_langkah2", "footsteps-wood-fs557199.mp3", r(PERGI_3A + 0.3), 1.5, 1.4, 0.4, 0.05, 0.4),
    # 3b luar rumah Janus: angin, anjing jauh
    ("s_angin", "wind-gusty-fs454369.mp3", S["3b"], r(S["3c"] - S["3b"]), 12.0, 0.32, 0.05, 0.05),
    ("s_anjing", "dog-bark-far-fs440865.mp3", r(S["3b"] + 0.5), 2.3, 4.9, 0.2, 0.1, 0.5),
    # 3c dapur Janus: jam berdetak, lalu hening (jam berhenti, tinggal dengung ruang)
    ("s_ruang1", "room-tone-apartment-night-fs635732.mp3", S["3c"], r(S["4a"] - S["3c"]), 20.0, 0.3, 0.05, 0.05),
    ("s_jam2", "clock-tick-fs154906.mp3", S["3c"], r(HENING[0] - S["3c"]), 0.9, 0.36, 0.05, 0.3),
    # 4a meja diorama: studio sunyi, klik lampu meja, klik pabrik menyala, tik tiap pin toko
    ("s_studio1", "room-tone-office-fs135097.mp3", S["4a"], r(S["4b"] - S["4a"]), 3.0, 0.3, 0.05, 0.05),
    ("s_lampu_meja", "desk-lamp-switch-fs395125.mp3", r(S["4a"] + 0.1), 0.6, 1.27, 0.5, 0, 0.1),
    ("s_pabrik", "light-switch-fs390327.mp3", r(PABRIK_4A - 0.02), 0.5, 0.35, 0.4, 0, 0.1),
] + [(f"s_pin{i + 1}", "thumbtack-fs119798.mp3", r(TOKO_4A + (4 + i * 9) / 24 - 0.03), 0.35, 0.25, 0.42, 0, 0.1) for i in range(5)] + [
    # 4b toko menjelang tutup: neon/pendingin berdengung, botol ditaruh, langkah menjauh, bel pintu
    ("s_toko2", "room-tone-apartment-night-fs635732.mp3", S["4b"], r(S["4c"] - S["4b"]), 40.0, 0.3, 0.05, 0.05),
    ("s_neon", "vending-hum-fs261136.mp3", S["4b"], r(S["4c"] - S["4b"]), 2.0, 0.22, 0.05, 0.05),
    ("s_botol3", "bottle-hit-fs693091.mp3", r(TARUH_4B - 0.03), 0.5, 0.3, 0.3, 0, 0.15),
    ("s_langkah3", "footsteps-tile-fs170506.mp3", r(TARUH_4B + 1.0), r(S["4c"] - TARUH_4B - 1.0), 3.5, 0.42, 0.1, 0.5),
    ("s_bel", "shop-door-bell-fs494565.mp3", r(S["4c"] - 0.75), 1.6, 0.28, 0.2, 0, 0.8),
    # 4c botol di tatakan putar: studio, derit halus, tutup terangkat
    ("s_studio2", "room-tone-office-fs135097.mp3", S["4c"], r(S["5a"] - S["4c"]), 30.0, 0.3, 0.05, 0.05),
    ("s_derit1", "metal-creak-fs552026.mp3", r(S["4c"] + 0.2), 2.6, 1.0, 0.14, 0.2, 0.5),
    ("s_tutup2", "bottle-open-fs334020.mp3", r(BUKA_4C - 0.2), 0.7, 1.1, 0.4, 0, 0.2),
    # 5a kantor Washington: ruang kantor, mesin tik, telepon jauh, kertas ditaruh, cap
    ("s_kantor", "room-tone-office2-fs203305.mp3", S["5a"], r(S["5b"] - S["5a"]), 40.0, 0.32, 0.05, 0.05),
    ("s_mesin_tik", "typewriter-fs164807.mp3", S["5a"], r(CAP_5A - S["5a"] - 0.5), 8.5, 0.34, 0.1, 0.5),
    ("s_telepon", "phone-ring-old-fs275163.mp3", r(S["5a"] + 4.6), 2.5, 0.6, 0.035, 0.1, 0.4),
    ("s_kertas", "page-turn-fs136778.mp3", r(S["5a"] + 0.6), 1.0, 1.9, 0.4, 0, 0.2),
    ("s_cap", "rubber-stamp-fs448474.mp3", r(CAP_5A - 0.03), 0.5, 0.3, 0.6, 0, 0.1),
    # 5b tiga lapis: klik tiap lapis + kardus, plastik menyusut, foil
    ("s_studio3", "room-tone-office-fs135097.mp3", S["5b"], r(S["6a"] - S["5b"]), 50.0, 0.3, 0.05, 0.05),
    ("s_derit2", "metal-creak-fs552026.mp3", r(S["5b"] + 0.2), 2.4, 3.9, 0.12, 0.2, 0.5),
    ("s_klik1", "light-switch-fs390327.mp3", r(KOTAK_5B - 0.02), 0.4, 0.35, 0.4, 0, 0.1),
    ("s_kardus1", "cardboard-rustle-fs334211.mp3", r(KOTAK_5B + 0.1), 0.9, 0.05, 0.4, 0, 0.2),
    ("s_klik2", "light-switch-fs390327.mp3", r(PLASTIK_5B - 0.02), 0.4, 1.66, 0.4, 0, 0.1),
    ("s_plastik", "plastic-bag-fs365520.mp3", r(PLASTIK_5B + 0.05), 0.7, 1.0, 0.2, 0.05, 0.3),
    ("s_klik3", "light-switch-fs390327.mp3", r(FOIL_5B - 0.02), 0.4, 2.3, 0.4, 0, 0.1),
    ("s_foil2", "tinfoil-fs337524.mp3", r(FOIL_5B + 0.1), 0.6, 1.04, 0.4, 0, 0.2),
    # 5c palu sidang
    ("s_palu", "gavel-fs618138.mp3", r(TOK_5C - 0.03), 1.3, 1.11, 0.5, 0, 0.4),
    # 6a dapur Indonesia malam: kulkas, jangkrik, foil ditusuk
    ("s_kulkas3", "fridge-hum-fs426885.mp3", S["6a"], r(S["7a"] - S["6a"]), 70.0, 0.22, 0.05, 0.05),
    ("s_jangkrik2", "crickets-night-fs451946.mp3", S["6a"], r(S["7a"] - S["6a"]), 30.0, 0.3, 0.05, 0.05),
    ("s_foil3", "tinfoil-fs337524.mp3", r(TUSUK_6A - 0.05), 1.1, 0.18, 0.6, 0, 0.2),
    # 7a–akhir minimarket siang: orang lalu-lalang, pendingin, bip kasir jauh, kotak dibalik/ditaruh/masuk keranjang; memudar di akhir
    ("s_toko3", "airport-crowd-light-fs453712.mp3", S["7a"], r(DUR - S["7a"]), 20.0, 0.2, 0.05, 1.6),
    ("s_pendingin", "vending-hum-fs261136.mp3", S["7a"], r(DUR - S["7a"]), 30.0, 0.2, 0.05, 1.6),
    ("s_bip1", "scanner-beep-fs331358.mp3", r(S["7a"] + 1.2), 0.5, 0.45, 0.07, 0, 0.1),
    ("s_bip2", "scanner-beep-fs331358.mp3", r(S["7a"] + 5.4), 0.5, 3.45, 0.07, 0, 0.1),
    ("s_kardus2", "cardboard-rustle-fs334211.mp3", r(BALIK_7A), 0.9, 0.05, 0.36, 0, 0.2),
    ("s_kardus3", "cardboard-rustle-fs334211.mp3", r(TARUH_7B - 0.05), 0.9, 0.05, 0.36, 0, 0.2),
    ("s_kardus4", "cardboard-rustle-fs334211.mp3", r(MASUK_7B - 0.05), 0.9, 0.05, 0.4, 0, 0.2),
]

# J-cut di potongan keras ganti tempat: suasana tempat baru masuk POTONG_KERAS dtk sebelum gambarnya dengan fade-in pendek,
# sedangkan suasana lama tetap terpotong di potongan. Hanya suasana utama tiap tempat, bukan efek momen. 
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "..", "tools"))
from j_cut import j_cut, POTONG_KERAS
J_CUT = True
MASUK_SET = {"s_toko1", "s_pagi", "s_kulkas2", "s_jam1", "s_angin", "s_ruang1", "s_jam2", "s_studio1", "s_toko2", "s_neon", "s_studio2", "s_kantor",
             "s_studio3", "s_kulkas3", "s_jangkrik2", "s_toko3", "s_pendingin"}
if J_CUT:
    maju, _ = j_cut(None, potong_keras=POTONG_KERAS)
    SFX = [(sid, fl, r(a - maju), r(d + maju), r(max(0.0, ms - maju)), vol, max(fi, 0.25), fo) if sid in MASUK_SET and a > 0 else
           (sid, fl, a, d, ms, vol, fi, fo) for sid, fl, a, d, ms, vol, fi, fo in SFX]

audio = [f'    <audio id="narasi" class="clip" data-start="0" data-duration="{min(TM["durasi"], 80.7)}" data-track-index="10" data-volume="1" src="assets/audio/narasi.wav"></audio>']
lajur = []                                   # lajur Studio: efek yang tumpang tindih tidak berbagi lajur
for k, (sid, fl, a, d, ms, vol, fi, fo) in enumerate(SFX):
    pj = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(HERE, "assets", "sfx", fl)],
                              capture_output=True, text=True).stdout)
    d = min(d, pj - ms - 0.01)
    ln = next((i for i, e in enumerate(lajur) if e <= a), None)
    if ln is None: lajur.append(0); ln = len(lajur) - 1
    lajur[ln] = a + d
    audio.append(f'    <audio id="{sid}" class="clip" data-start="{r(a)}" data-duration="{r(d)}" data-media-start="{ms}" data-track-index="{11 + ln}" '
                 f'data-volume="{vol}" data-fade-in="{fi}" data-fade-out="{fo}" src="assets/sfx/{fl}"></audio>')

index = f"""<!doctype html>
<html lang="id">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>Kok Disegel? — Jarum Sejarah S004</title>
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
print("frasa:", len(grup), "| efek suara:", len(SFX))
for g in grup:
    print(f'  {g[0]["_awal"]:6.2f}–{g[0]["_akhir"]:6.2f}  ' + " ".join(w["teks"] for w in g))

# cek sintaks JS (2026-11-15: komentar Python "#" bocor ke label.html mematikan seluruh timeline; `hyperframes check` tidak menangkapnya)
if shutil.which("node"):
    cek = ("const fs=require('fs');let n=0;for(const f of process.argv.slice(1)){for(const m of fs.readFileSync(f,'utf8').matchAll(/<script>([\\s\\S]*?)<\\/script>/g))"
           "{try{new Function(m[1])}catch(e){console.log('GALAT JS',f,e.message);n++}}};process.exit(n?1:0)")
    fs_ = [os.path.join(HERE, x) for x in ("index.html", "compositions/teks.html", "compositions/label.html")]
    if subprocess.run(["node", "-e", cek] + fs_).returncode: raise SystemExit("rakit: ada galat sintaks JS")
    print("JS: sintaks OK")
