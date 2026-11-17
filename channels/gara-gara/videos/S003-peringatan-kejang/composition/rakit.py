"""Rakit komposisi HyperFrames Short 003 "Pernah Baca Ini?". Sekali jalan, skrip ini menulis index.html, compositions/teks.html,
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

Aturan kedip video ini: tidak ada kilat, strobo, atau animasi teks yang berkedip. Semua teks muncul dan hilang lewat transisi
halus ≥ 0,08 dtk.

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
DUR = PLAN["durasi"]                      # 79,5
AKHIR = SHOT["akhir"]                     # 77,6: teks akhir muncul sesudah kata terakhir (selesai 77,62)
W, H = 1080, 1920
r = lambda x: round(x, 3)
f = lambda fr: r((fr - 1) / 24)            # frame Blender → detik

# ---------------- frasa teks (2–5 kata; tidak berakhir di kata depan/sambung) ----------------
# (teks tampil, jumlah kata narasi yang diwakili, kata kunci?) — ejaan tampil, bukan ejaan TTS (Pokemon → Pokémon)
K = True
FRASA = [
    [("Kenapa", 1), ("ada", 1), ("peringatan", 1, K), ("kejang", 1, K)],
    [("sebelum", 1), ("tontonanmu,", 1)],
    [("padahal", 1), ("tak", 1), ("pernah", 1), ("kamu", 1), ("baca?", 1, K)],
    [("Gara-gara", 1, K), ("satu", 1, K), ("episode", 1, K), ("kartun", 1, K)],
    [("Jepang,", 1), ("yang", 1), ("membuat", 1)],
    [("ratusan", 1), ("anak", 1), ("masuk", 1), ("rumah", 1), ("sakit", 1)],
    [("dalam", 1), ("satu", 1), ("malam.", 1)],
    [("Jepang,", 1), ("Desember", 1), ("1997.", 1)],
    [("Petang", 1), ("itu,", 1), ("jutaan", 1), ("rumah", 1)],
    [("sedang", 1), ("menonton", 1), ("Pokémon.", 1, K)],
    [("Menjelang", 1), ("akhir", 1), ("episode,", 1)],
    [("ada", 1), ("ledakan", 1), ("besar.", 1)],
    [("Layar", 1), ("berkedip", 1), ("merah", 1, K), ("dan", 1, K), ("biru,", 1, K)],
    [("cepat", 1), ("sekali.", 1)],
    [("Malam", 1), ("itu", 1), ("juga,", 1)],
    [("ratusan", 1, K), ("anak", 1, K), ("dibawa", 1), ("ambulans.", 1)],
    [("Pusing,", 1), ("mual,", 1), ("sebagian", 1), ("kejang.", 1)],
    [("Tapi", 1), ("masalahnya", 1)],
    [("bukan", 1, K), ("kartunnya.", 1, K)],
    [("Masalahnya", 1), ("cahaya", 1), ("merah", 1)],
    [("yang", 1), ("berkedip", 1), ("belasan", 1, K), ("kali", 1, K)],
    [("per", 1), ("detik.", 1)],
    [("Sebagian", 1), ("kecil", 1), ("orang", 1), ("peka", 1)],
    [("terhadap", 1), ("kedipan", 1), ("seperti", 1), ("itu…", 1)],
    [("dan", 1), ("kebanyakan", 1), ("tidak", 1, K), ("tahu,", 1, K)],
    [("sampai", 1), ("malam", 1), ("itu.", 1)],
    [("Karena", 1), ("itu,", 1), ("televisi", 1), ("Jepang", 1)],
    [("menulis", 1), ("aturan", 1, K), ("baru,", 1, K)],
    [("April", 1), ("1998.", 1)],
    [("Cahaya", 1), ("tidak", 1), ("boleh", 1), ("berkedip", 1)],
    [("lebih", 1), ("dari", 1), ("tiga", 1, K), ("kali", 1, K)],
    [("per", 1), ("detik.", 1)],
    [("Warna", 1), ("merah", 1), ("harus", 1)],
    [("sangat", 1), ("hati-hati.", 1, K)],
    [("Dan", 1), ("penonton", 1), ("diingatkan,", 1)],
    [("tonton", 1), ("di", 1), ("ruangan", 1, K), ("terang,", 1, K)],
    [("jauh", 1), ("dari", 1), ("layar.", 1)],
    [("Makanya,", 1), ("kalau", 1), ("ledakan", 1)],
    [("di", 1), ("anime", 1), ("tiba-tiba", 1)],
    [("jadi", 1), ("redup,", 1)],
    [("itu", 1), ("bukan", 1), ("rusak.", 1)],
    [("Memang", 1), ("sengaja", 1, K), ("diredupkan.", 1, K)],
    [("Peringatan", 1), ("di", 1), ("game", 1)],
    [("sebenarnya", 1), ("sudah", 1), ("ada", 1)],
    [("sejak", 1), ("1993.", 1)],
    [("Tapi", 1), ("malam", 1), ("itu", 1)],
    [("yang", 1), ("membuat", 1), ("televisi", 1, K), ("Jepang", 1, K)],
    [("punya", 1, K), ("aturan.", 1, K)],
    [("Jadi", 1), ("lain", 1), ("kali", 1)],
    [("tulisan", 1), ("itu", 1), ("muncul,", 1)],
    [("baca", 1, K), ("sebentar.", 1, K)],
    [("Tulisan", 1), ("itu", 1), ("dibuat", 1)],
    [("untuk", 1), ("orang", 1), ("yang", 1)],
    [("belum", 1, K), ("tahu,", 1, K)],
    [("kalau", 1), ("dirinya", 1)],
    [("peka", 1), ("cahaya.", 1)],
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
# tag tanggal/tempat (storyboard: 3a, 5a, 6b; tag 1997 di 6c sudah berupa kartu di meja diorama)
TAG = [("tag1", r(S["3a"] + 0.3), r(S["3b"] - S["3a"] - 0.45), "16 Des 1997", "Jepang"),
       ("tag2", r(S["5a"] + 0.3), r(S["5b"] - S["5a"] - 0.45), "8 Apr 1998", "Tokyo"),
       ("tag3", r(S["6b"] + 0.2), r(S["6c"] - S["6b"] - 0.35), "1993", "game")]
# label angka (storyboard 4b, 5b): kartu angka besar di atas, masuk geser halus (tanpa kedip)
ANGKA = [("angka1", r(S["4b"] + 0.35), r(S["4c"] - S["4b"] - 0.55), "±12×", "per detik"),
         ("angka2", r(S["5b"] + 1.6), r(S["5c"] - S["5b"] - 1.8), "maks. 3×", "per detik")]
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
for aid, a, d, angka, sat in ANGKA:
    lbl.append(f'''    <div id="{aid}" class="angka clip" data-start="{a}" data-duration="{d}" data-track-index="3">
      <div id="{aid}k" class="kartu"><div id="{aid}n" class="nilai" data-var-text="{aid}_nilai">{html.escape(angka)}</div><div id="{aid}s" class="sat" data-var-text="{aid}_satuan">{sat}</div></div>
    </div>''')
    ljs.append(f'tl.fromTo("#{aid}k", {{ opacity: 0, y: -40, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.8)" }}, {a});')
    ljs.append(f'tl.to("#{aid}k", {{ opacity: 0, y: -30, duration: 0.25, ease: "power2.in" }}, {r(a + d - 0.27)});')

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
    #root .angka {{ position: absolute; left: 0; top: 230px; width: {W}px; height: 360px; overflow: visible; }}
    #root .kartu {{ position: absolute; left: 50%; top: 0; transform: translateX(-50%); padding: 26px 56px 30px; background: #fff7e2; border-radius: 26px;
      border: 4px solid #17181c; box-shadow: 0 12px 0 rgba(0, 0, 0, 0.3); text-align: center; white-space: nowrap; }}
    #root .nilai {{ font-family: "Fraunces"; font-weight: 900; font-size: 128px; line-height: 1.0; color: #c8322a; }}
    #root .sat {{ font-family: "Courier Prime"; font-weight: 700; font-size: 44px; color: #2a2019; margin-top: 6px; }}
    #root .akhir {{ position: absolute; left: 0; top: 430px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 104px;
      line-height: 1.12; -webkit-text-stroke: 15px #17181c; paint-order: stroke fill; text-shadow: 0 9px 0 rgba(0, 0, 0, 0.35); }}
    #root .akhir div {{ color: #ffffff; }}
    #root .akhir .dua {{ color: {KUNING}; }}
  </style>
  <div id="root" data-composition-id="label" data-width="{W}" data-height="{H}">
    <div id="hook" class="hook clip" data-start="0" data-duration="{r(S["2a"] - 0.05)}" data-track-index="1"><div id="hooki">Pernah<br><b data-var-text="hook_kunci">baca ini?</b></div></div>
{chr(10).join(lbl)}
    <div id="akhir" class="akhir clip" data-start="{AKHIR}" data-duration="{r(DUR - AKHIR)}" data-track-index="5">
      <div id="akhir1" data-var-text="akhir_1">Bukan basa-basi.</div><div id="akhir2" class="dua" data-var-text="akhir_2">Ada ceritanya.</div>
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
TEKAN_1A = f(13)          # set_A: ketuk(a+9) → tekan a+12
LAMPU_4A = f(696)         # set_E: lampu meja a4+4
PINTU_3C = f(542)         # set_C: pintu ambulans mulai terbuka a+6
CAP_5A = f(1036)          # set_D: f_cap−2 (cap menyentuh map)
TARIK_5C = f(1265)        # set_C: f_tarik
LEDAK_6A = f(1376)        # set_A: K("6a","ledakan")
TAP_6A = (f(1438), f(1450))
TALI_7B = f(1782)         # set_A: f_on (tali lampu berdiri)
TEKAN_7B = f(1825)        # set_A: ketuk(b−40) → tekan
HENING = (27.7, 28.8)     # 3c: hening satu detik
SFX = [
    # 1a kamar malam: kipas + ketukan layar
    ("s_kipas1", "electric-fan-fs170870.mp3", 0.0, S["1b"], 5.0, 0.26, 0, 0.03),
    ("s_tap1", "tablet-tap-fs496456.mp3", r(TEKAN_1A - 0.1), 0.4, 0.75, 0.55, 0, 0.1),
    # 1b lobi bioskop
    ("s_popcorn", "popcorn-popper-fs414215.mp3", S["1b"], r(S["1c"] - S["1b"]), 8.0, 0.32, 0.05, 0.03),
    ("s_lobi", "airport-crowd-light-fs453712.mp3", S["1b"], r(S["1c"] - S["1b"]), 20.0, 0.2, 0.05, 0.03),
    # 1c ruang keluarga 1998: dengung TV tabung
    ("s_tv1", "crt-tv-hum-fs824864.mp3", S["1c"], r(S["2a"] - S["1c"]), 4.0, 0.3, 0.05, 0.03),
    # 2a luar apartemen malam: kota sepi, kereta jauh, dengung mesin minuman
    ("s_malam1", "room-tone-apartment-night-fs635732.mp3", S["2a"], r(S["3a"] - S["2a"]), 10.0, 0.4, 0.05, 0.05),
    ("s_kereta", "train-distant-fs380671.mp3", r(S["2a"] + 0.6), r(S["3a"] - S["2a"] - 0.6), 6.0, 0.3, 0.6, 0.4),
    ("s_vending1", "vending-hum-fs261136.mp3", S["2a"], r(S["3a"] - S["2a"]), 2.0, 0.18, 0.3, 0.05),
    # 3a makan malam: ruang tenang, dengung TV, denting mangkuk
    ("s_ruang1", "room-tone-apartment-night-fs635732.mp3", S["3a"], r(S["3c"] - S["3a"]), 40.0, 0.3, 0.05, 0.05),
    ("s_tv2", "crt-tv-hum-fs824864.mp3", S["3a"], r(S["3b"] - S["3a"]), 4.0, 0.22, 0.05, 0.05),
    ("s_mangkuk", "teacup-taps-fs764773.mp3", r(S["3a"] + 0.8), 1.3, 0.0, 0.35, 0, 0.2),
    ("s_mangkuk2", "teacup-taps-fs764773.mp3", r(S["3a"] + 3.1), 1.3, 0.0, 0.25, 0, 0.2),
    # 3b dari balik TV: dengung makin keras + ledakan kartun teredam (bukan dentum)
    ("s_tv3", "crt-tv-buzz-fs637870.mp3", S["3b"], r(S["3c"] - S["3b"]), 6.0, 0.3, 0.1, 0.05),
    ("s_tv3b", "crt-tv-hum-fs824864.mp3", S["3b"], r(S["3c"] - S["3b"]), 4.0, 0.28, 0.05, 0.05),
    ("s_boom_tv", "distant-boom-fs142598.mp3", r(f(481) - 0.6), 3.0, 0.0, 0.22, 0.2, 1.2),
    # 3c jalan depan apartemen: mesin ambulans, pintu, langkah, sirene jauh pelan; hening 27,7–28,8
    ("s_ambulans", "car-idle-fs349171.mp3", S["3c"], r(HENING[0] - S["3c"]), 2.0, 0.36, 0.1, 0.6),
    ("s_malam2", "room-tone-apartment-night-fs635732.mp3", S["3c"], r(HENING[0] - S["3c"]), 70.0, 0.3, 0.1, 0.6),
    ("s_pintu_amb", "car-door-close-fs500194.mp3", r(PINTU_3C + 0.6), 1.0, 0.85, 0.4, 0, 0.3),
    ("s_langkah1", "footsteps-tile-fs170506.mp3", r(S["3c"] + 0.4), 3.6, 1.6, 0.34, 0.1, 0.5),
    ("s_sirene", "siren-distant-fs635740.mp3", S["3c"], r(S["4a"] - S["3c"]), 18.0, 0.1, 0.4, 0.8),
    # 4a–4c meja diorama (studio sunyi): klik lampu meja, desis pita film + metronom 12/dtk, dengung lembut
    ("s_studio", "room-tone-office-fs135097.mp3", S["4a"], r(S["5a"] - S["4a"]), 3.0, 0.3, 0.05, 0.05),
    ("s_lampu_meja", "desk-lamp-switch-fs395125.mp3", r(LAMPU_4A - 0.02), 0.6, 0.0, 0.5, 0, 0.1),
    ("s_proyektor", "film-projector-fs569167.mp3", S["4b"], r(S["4c"] - S["4b"] + 0.4), 2.0, 0.28, 0.3, 0.4),
    ("s_metronom", "metronome-12hz-studio.mp3", r(S["4b"] + 0.3), r(S["4c"] - S["4b"] - 0.3), 0.0, 0.16, 0.2, 0.15),
    ("s_tv4", "crt-tv-hum-fs824864.mp3", S["4c"], r(S["5a"] - S["4c"]), 20.0, 0.16, 0.4, 0.05),
    # 5a–5b ruang rapat: kertas dibalik, cap, spidol
    ("s_rapat", "room-tone-office2-fs203305.mp3", S["5a"], r(S["5c"] - S["5a"]), 10.0, 0.32, 0.05, 0.05),
    ("s_kertas", "page-turn-fs136778.mp3", r(S["5a"] + 0.4), 1.5, 0.0, 0.35, 0, 0.2),
    ("s_cap", "rubber-stamp-fs448474.mp3", r(CAP_5A - 0.03), 0.5, 0.0, 0.55, 0, 0.1),
    ("s_spidol", "marker-writing-fs153143.mp3", r(S["5b"] + 0.5), 4.6, 0.1, 0.32, 0.1, 0.3),
    ("s_decit", "marker-squeak-fs335956.mp3", r(S["5b"] + 4.3), 1.2, 0.1, 0.3, 0.05, 0.3),
    # 5c ruang keluarga 1998: tali lampu ditarik, dengung TV tenang
    ("s_ruang2", "room-tone-apartment-night-fs635732.mp3", S["5c"], r(S["6a"] - S["5c"]), 55.0, 0.28, 0.05, 0.05),
    ("s_tv5", "crt-tv-hum-fs824864.mp3", S["5c"], r(S["6a"] - S["5c"]), 30.0, 0.16, 0.05, 0.05),
    ("s_tali1", "cord-switch-fs456029.mp3", r(TARIK_5C - 0.15), 0.5, 2.9, 0.5, 0, 0.1),
    # 6a kamar malam: kipas, suara anime teredam dari HP, ketukan layar
    ("s_kipas2", "electric-fan-fs170870.mp3", S["6a"], r(S["6b"] - S["6a"]), 20.0, 0.24, 0.05, 0.05),
    ("s_boom_hp", "distant-boom-fs142598.mp3", r(LEDAK_6A - 0.5), 2.4, 0.0, 0.14, 0.2, 1.0),
    ("s_tap2", "tablet-tap-fs496456.mp3", r(TAP_6A[0] - 0.1), 0.4, 0.75, 0.45, 0, 0.1),
    ("s_tap3", "tablet-tap-fs496456.mp3", r(TAP_6A[1] - 0.1), 0.4, 0.75, 0.45, 0, 0.1),
    # 6b–6c meja diorama: dengung konsol lama, bip menu, dengung TV
    ("s_studio2", "room-tone-office-fs135097.mp3", S["6b"], r(S["7a"] - S["6b"]), 30.0, 0.28, 0.05, 0.05),
    ("s_konsol", "crt-tv-buzz-fs637870.mp3", S["6b"], r(S["6c"] - S["6b"]), 12.0, 0.2, 0.05, 0.3),
    ("s_bip", "radio-beep-fs369867.mp3", r(S["6b"] + 0.6), 0.25, 0.0, 0.3, 0, 0.05),
    ("s_tv6", "crt-tv-hum-fs824864.mp3", S["6c"], r(S["7a"] - S["6c"]), 40.0, 0.2, 0.3, 0.05),
    # 7a–akhir kamar: kipas, tali lampu berdiri, ketukan layar; memudar ke hening di akhir
    ("s_kipas3", "electric-fan-fs170870.mp3", S["7a"], r(DUR - S["7a"]), 35.0, 0.24, 0.05, 1.6),
    ("s_tali2", "cord-switch-fs456029.mp3", r(TALI_7B - 0.15), 0.5, 2.9, 0.5, 0, 0.1),
    ("s_tap4", "tablet-tap-fs496456.mp3", r(TEKAN_7B - 0.1), 0.4, 0.75, 0.45, 0, 0.1),
]

# J-cut di potongan keras ganti tempat: suasana tempat baru masuk POTONG_KERAS dtk sebelum gambarnya dengan fade-in pendek,
# sedangkan suasana lama tetap terpotong di potongan. Hanya suasana utama tiap tempat, bukan efek momen. 1a→1b→1c potong keras
# cepat (contoh-contoh tampilan), juga diberi J-cut.
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "..", "tools"))
from j_cut import j_cut, POTONG_KERAS
J_CUT = True
MASUK_SET = {"s_popcorn", "s_lobi", "s_tv1", "s_malam1", "s_ruang1", "s_ambulans", "s_malam2", "s_studio", "s_rapat", "s_ruang2",
             "s_kipas2", "s_studio2", "s_kipas3"}
if J_CUT:
    maju, _ = j_cut(None, potong_keras=POTONG_KERAS)
    SFX = [(sid, fl, r(a - maju), r(d + maju), r(max(0.0, ms - maju)), vol, max(fi, 0.25), fo) if sid in MASUK_SET and a > 0 else
           (sid, fl, a, d, ms, vol, fi, fo) for sid, fl, a, d, ms, vol, fi, fo in SFX]

audio = [f'    <audio id="narasi" class="clip" data-start="0" data-duration="{TM["durasi"]}" data-track-index="10" data-volume="1" src="assets/audio/narasi.wav"></audio>']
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
    <title>Pernah Baca Ini? — Jarum Sejarah S003</title>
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
