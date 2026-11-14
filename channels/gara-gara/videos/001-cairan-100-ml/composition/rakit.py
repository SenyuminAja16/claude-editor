"""Rakit komposisi HyperFrames Short 001 "Cuma Air?" — sekali jalan, menulis index.html + compositions/{teks,label}.html.

Sumber waktu: ../audio/narasi/timing.json (per kata) dan waktu kejadian di ../3d/adegan_cuma_air.py (frame → detik = (f-1)/24).
Latar = render Blender (assets/video/latar.mp4), narasi = assets/audio/narasi.wav, efek suara = assets/sfx/ (CC0, library/sfx).
Setelah pemilik menyunting di HyperFrames, JANGAN jalankan ulang tanpa memeriksa `npx hyperframes history` (akan menimpa suntingan).
Jalankan: python3 -I rakit.py
"""
import json, os, html, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TM = json.load(open(os.path.join(HERE, "..", "audio", "narasi", "timing.json")))
KATA = TM["kata"]
DUR = 56.0
W, H = 1080, 1920

# ---------------- frasa teks (2–5 kata; tidak berakhir di kata depan/sambung/angka) ----------------
# (teks tampil, jumlah kata narasi yang diwakili, kata kunci?)
K = True
FRASA = [
    [("Kenapa", 1), ("air", 1, K), ("minum", 1), ("kamu", 1)],
    [("disita", 1, K), ("di", 1), ("bandara,", 1)],
    [("padahal", 1), ("cuma", 1), ("air?", 1, K)],
    [("Gara-gara", 1), ("satu", 1), ("rencana", 1), ("bom", 1, K)],
    [("di", 1), ("London.", 1, K)],
    [("Agustus", 1), ("2006,", 1), ("polisi", 1), ("Inggris", 1)],
    [("menggagalkan", 1), ("rencana", 1), ("meledakkan", 1)],
    [("7", 1, K), ("pesawat", 1, K), ("di", 1), ("udara.", 1)],
    [("Bahannya", 1), ("cairan", 1, K), ("peledak,", 1, K)],
    [("yang", 1), ("disamarkan", 1)],
    [("jadi", 1), ("minuman", 1), ("soda.", 1, K)],
    [("Masalahnya,", 1), ("mesin", 1), ("sinar-X", 1, K), ("di", 1), ("bandara", 1)],
    [("tidak", 1), ("bisa", 1), ("membedakan", 1, K), ("isi", 1), ("botol.", 1)],
    [("Di", 1), ("layarnya,", 1), ("sebotol", 1), ("air", 1, K)],
    [("dan", 1), ("sebotol", 1), ("cairan", 1, K), ("peledak…", 1, K)],
    [("kelihatan", 1), ("hampir", 1), ("sama.", 1, K)],
    [("Karena", 1), ("isinya", 1), ("tidak", 1), ("bisa", 1), ("dicek,", 1)],
    [("yang", 1), ("dibatasi", 1, K), ("jumlahnya.", 1, K)],
    [("100", 1, K), ("mililiter", 1, K), ("per", 1), ("botol.", 1)],
    [("Kalaupun", 1), ("ada", 1), ("yang", 1), ("lolos,", 1)],
    [("jumlahnya", 1), ("terlalu", 1), ("sedikit", 1, K)],
    [("untuk", 1), ("membahayakan", 1), ("pesawat.", 1)],
    [("Maret", 1), ("2007,", 1), ("aturan", 1), ("ini", 1)],
    [("sampai", 1), ("ke", 1), ("Indonesia.", 1, K)],
    [("Makanya,", 1), ("setiap", 1), ("kali", 1), ("kamu", 1)],
    [("menuang", 1), ("sampo", 1, K)],
    [("ke", 1), ("botol", 1), ("kecil", 1, K)],
    [("sebelum", 1), ("terbang…", 1)],
    [("itu", 1), ("gara-gara", 1, K), ("London.", 1, K)],
    [("Buktinya,", 1), ("Bandara", 1), ("Dublin", 1, K)],
    [("yang", 1), ("sudah", 1), ("memakai", 1)],
    [("pemindai", 1), ("3D,", 2, K)],
    [("mirip", 1), ("CT", 2), ("scan", 1)],
    [("di", 1), ("rumah", 1), ("sakit,", 1)],
    [("kini", 1), ("menghapus", 1, K), ("aturan", 1), ("ini.", 1)],
    [("Jadi", 1), ("airmu", 1, K), ("tidak", 1), ("pernah", 1), ("berbahaya.", 1, K)],
    [("Mesinnya", 1, K), ("saja", 1)],
    [("yang", 1), ("tidak", 1), ("bisa", 1), ("membedakan.", 1, K)],
]
assert sum(t[1] for g in FRASA for t in g) == len(KATA), (sum(t[1] for g in FRASA for t in g), len(KATA))

grup, i = [], 0
for g in FRASA:
    kata = []
    for t in g:
        ws = KATA[i:i + t[1]]; i += t[1]
        kata.append({"teks": t[0], "mulai": ws[0]["mulai"], "selesai": ws[-1]["selesai"], "kunci": len(t) > 2})
    grup.append(kata)
r = lambda x: round(x, 3)
for n, g in enumerate(grup):
    g0 = max(0.1, g[0]["mulai"] - 0.06)
    if n: g0 = max(g0, grup[n - 1][0]["_akhir"])
    nxt = grup[n + 1][0]["mulai"] - 0.06 if n + 1 < len(grup) else 53.6   # teks akhir mulai 53,62
    g[0]["_awal"], g[0]["_akhir"] = r(g0), r(min(g[-1]["selesai"] + 0.45, nxt))

FONT = """
@font-face { font-family: "Plus Jakarta Sans"; font-weight: 800; src: url("assets/fonts/plus-jakarta-sans-latin-800-normal.woff2") format("woff2"); }
@font-face { font-family: "Plus Jakarta Sans"; font-weight: 800; src: url("assets/fonts/plus-jakarta-sans-latin-ext-800-normal.woff2") format("woff2"); unicode-range: U+0100-024F, U+1E00-1EFF; }
@font-face { font-family: "Fraunces"; font-weight: 900; src: url("assets/fonts/fraunces-latin-900-normal.woff2") format("woff2"); }
@font-face { font-family: "Courier Prime"; font-weight: 700; src: url("assets/fonts/courier-prime-latin-700-normal.woff2") format("woff2"); }"""

KUNING, JINGGA = "#ffd43b", "#ff8a2a"
# gaya teks frasa: "frasa" (kata aktif kuning membesar) · "stabilo-kalam" / "stabilo-jakarta" (kata aktif di stabilo kuning, ala format lama)
GAYA = os.environ.get("GAYA_TEKS", "stabilo-jakarta")   # dipilih pemilik 2026-11-12
STABILO, NAVY = "#FFE66D", "#1D3557"

# ---------------- compositions/teks.html ----------------
blok, js = [], []
for n, g in enumerate(grup, 1):
    gid = f"f{n:02d}"
    a, b = g[0]["_awal"], g[0]["_akhir"]
    spans = []
    for m, w in enumerate(g, 1):
        wid = f"{gid}k{m}"
        kls = "k kunci" if w["kunci"] else "k"
        if GAYA == "frasa":
            spans.append(f'<span id="{wid}" class="{kls}">{html.escape(w["teks"])}</span>')
        else:
            spans.append(f'<span id="{wid}" class="cw"><b id="{wid}b"></b><i id="{wid}s" class="{kls}">{html.escape(w["teks"])}</i></span>')
        akhir = g[m]["mulai"] if m < len(g) else min(w["selesai"] + 0.12, b - 0.02)
        dasar = JINGGA if w["kunci"] else "#ffffff"
        if GAYA == "frasa":
            js.append(f'tl.to("#{wid}", {{ color: "{KUNING}", scale: 1.1, duration: 0.08, ease: "power2.out" }}, {r(w["mulai"])});')
            js.append(f'tl.to("#{wid}", {{ color: "{dasar}", scale: 1, duration: 0.1, ease: "power1.out" }}, {r(akhir)});')
        else:
            if GAYA == "stabilo-kalam": dasar = "#ffffff"
            js.append(f'tl.set("#{wid}b", {{ opacity: 1 }}, {r(w["mulai"])}); tl.set("#{wid}s", {{ color: "{NAVY}", webkitTextStroke: "0px {NAVY}" }}, {r(w["mulai"])});')
            js.append(f'tl.set("#{wid}b", {{ opacity: 0 }}, {r(akhir)}); tl.set("#{wid}s", {{ color: "{dasar}", webkitTextStroke: "9px {NAVY}" }}, {r(akhir)});')
    blok.append(f'    <div id="{gid}" class="grup clip" data-start="{a}" data-duration="{r(b - a)}" data-track-index="1">'
                f'<div id="{gid}t" class="isi">{" ".join(spans)}</div></div>')
    js.append(f'tl.fromTo("#{gid}t", {{ opacity: 0, y: 16, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.14, ease: "power3.out" }}, {a});')
    js.append(f'tl.to("#{gid}t", {{ opacity: 0, duration: 0.08, ease: "power2.in" }}, {r(b - 0.09)});')

GAYA_CSS = "" if GAYA == "frasa" else f"""
    @font-face {{ font-family: "Kalam"; font-weight: 700; src: url("assets/fonts/kalam-latin-700-normal.woff2") format("woff2"); }}
    #root .isi {{ font-family: {'"Kalam"; font-weight: 700; font-size: 74px' if GAYA == "stabilo-kalam" else '"Plus Jakarta Sans"; font-weight: 800; font-size: 72px'};
      line-height: 1.18; -webkit-text-stroke: 0; text-shadow: none; }}
    #root .cw {{ position: relative; display: inline-block; padding: 0 4px 4px; }}
    #root .cw b {{ position: absolute; inset: 4px -8px 0; background: {STABILO}; border-radius: 4px 14px 6px 16px; opacity: 0; }}
    #root .cw i {{ position: relative; margin: 0; font-style: normal; color: #ffffff; -webkit-text-stroke: 9px {NAVY}; paint-order: stroke fill; }}
    #root .cw i.kunci {{ color: {'#ffffff' if GAYA == "stabilo-kalam" else JINGGA}; }}"""
teks = f"""<template>
  <style>{FONT}
    #root {{ position: absolute; inset: 0; }}
    #root .grup {{ position: absolute; left: 0; top: 1150px; width: {W}px; height: 220px; overflow: visible; }}
    #root .isi {{ position: absolute; left: 190px; right: 190px; bottom: 0; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800;
      font-size: 80px; line-height: 1.12; color: #ffffff; -webkit-text-stroke: 11px #17181c; paint-order: stroke fill;
      text-shadow: 0 7px 0 rgba(0, 0, 0, 0.35); }}
    #root .k {{ display: inline-block; transform-origin: 50% 85%; margin: 0 0.07em; }}
    #root .kunci {{ color: {JINGGA}; }}{GAYA_CSS}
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
TAG = [("tag1", 3.9, 5.4, "Agustus 2006", "London, Inggris"),
       ("tag2", 33.5, 3.25, "Maret 2007", "Indonesia"),
       ("tag3", 42.35, 4.9, "2025", "Bandara Dublin, Irlandia")]
# 4c: titik panah = ujung leher botol di layar, diukur dari frame render (kamera mendorong: posisi awal → akhir shot 24,44 dtk)
LAYAR = [("lbl_air", 20.69, 3.75, "air", (348, 740), (320, 712)), ("lbl_ledak", 21.96, 2.48, "cairan peledak", (740, 730), (756, 712))]
lbl, ljs = [], []
for tid, a, d, tgl, lok in TAG:
    lbl.append(f'''    <div id="{tid}" class="tag clip" data-start="{a}" data-duration="{d}" data-track-index="2">
      <div id="{tid}a" class="ayun"><div class="tali"></div><div class="kertas"><div class="lubang"></div>
        <div id="{tid}d" class="tgl" data-layout-allow-overlap data-var-text="{tid}_tanggal">{tgl}</div><div class="lok">{PIN}<span id="{tid}l" data-var-text="{tid}_lokasi">{lok}</span></div></div></div>
    </div>''')
    ljs.append(f'tl.fromTo("#{tid}a", {{ y: -560, rotation: 14 }}, {{ y: 0, rotation: -7, duration: 0.55, ease: "power2.out" }}, {a});')
    ljs.append(f'tl.to("#{tid}a", {{ rotation: 4, duration: 0.45, ease: "sine.inOut" }}, {r(a + 0.55)});')
    ljs.append(f'tl.to("#{tid}a", {{ rotation: -2, duration: 0.5, ease: "sine.inOut" }}, {r(a + 1.0)});')
    ljs.append(f'tl.to("#{tid}a", {{ rotation: 0.6, duration: 0.6, ease: "sine.inOut" }}, {r(a + 1.5)});')
    ljs.append(f'tl.to("#{tid}a", {{ y: -560, rotation: -6, duration: 0.45, ease: "power2.in" }}, {r(a + d - 0.47)});')
for lid, a, d, t, (x, y), (x2, y2) in LAYAR:
    lbl.append(f'''    <div id="{lid}" class="lbl clip" data-start="{a}" data-duration="{d}" data-track-index="3" style="left: {x}px; top: {y}px;">
      <div id="{lid}g" class="lbl-gerak"><div id="{lid}i" class="lbl-isi"><div class="panah"></div><span data-var-text="{lid}">{t}</span></div></div>
    </div>''')
    ljs.append(f'tl.fromTo("#{lid}g", {{ x: 0, y: 0 }}, {{ x: {x2 - x}, y: {y2 - y}, duration: {r(d)}, ease: "none" }}, {a});')
    ljs.append(f'tl.fromTo("#{lid}i", {{ opacity: 0, y: -20, scale: 0.7 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.25, ease: "back.out(2)" }}, {a});')
    ljs.append(f'tl.to("#{lid}i", {{ opacity: 0, duration: 0.1 }}, {r(a + d - 0.11)});')

label = f"""<template>
  <style>{FONT}
    #root {{ position: absolute; inset: 0; }}
    #root .hook {{ position: absolute; left: 0; top: 270px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800;
      font-size: 150px; line-height: 1; color: #ffffff; -webkit-text-stroke: 16px #17181c; paint-order: stroke fill; text-shadow: 0 10px 0 rgba(0, 0, 0, 0.35); }}
    #root .hook b {{ color: {JINGGA}; font-weight: 800; }}
    #root .tag {{ position: absolute; left: 64px; top: 0; width: 940px; height: 520px; overflow: visible; }}
    #root .ayun {{ position: absolute; left: 0; top: 0; width: 940px; height: 520px; transform-origin: 70px 0px; }}
    #root .tali {{ position: absolute; left: 68px; top: 0; width: 5px; height: 236px; background: #c8322a; border-radius: 3px; }}
    #root .kertas {{ position: absolute; left: 22px; top: 222px; padding: 30px 40px 26px 44px; background: #f4e7c9; border-radius: 14px 14px 18px 18px;
      box-shadow: 0 10px 0 rgba(60, 40, 20, 0.25), 0 18px 30px rgba(0, 0, 0, 0.3); border: 3px solid #d9c49a; white-space: nowrap; }}
    #root .lubang {{ position: absolute; left: 36px; top: 12px; width: 22px; height: 22px; border-radius: 50%; background: #3b2d22; border: 4px solid #c8322a; }}
    #root .tgl {{ font-family: "Fraunces"; font-weight: 900; font-size: 62px; line-height: 1.05; color: #2a2019; margin-top: 18px; }}
    #root .lok {{ display: flex; align-items: center; gap: 12px; margin-top: 8px; font-family: "Courier Prime"; font-weight: 700; font-size: 36px; color: #4a3a2c; }}
    #root .lbl {{ position: absolute; width: 0; height: 0; overflow: visible; }}
    #root .lbl-gerak {{ position: absolute; left: 0; top: 0; width: 0; height: 0; overflow: visible; }}
    #root .lbl-isi {{ position: absolute; left: -200px; top: -150px; width: 400px; text-align: center; transform-origin: 50% 100%; }}
    #root .lbl-isi span {{ display: inline-block; padding: 14px 26px; background: #f4e7c9; border: 3px solid #d9c49a; border-radius: 14px; font-family: "Courier Prime";
      font-weight: 700; font-size: 44px; color: #2a2019; box-shadow: 0 8px 0 rgba(60, 40, 20, 0.25); white-space: nowrap; }}
    #root .panah {{ position: absolute; left: 196px; top: 86px; width: 8px; height: 62px; background: #f4e7c9; border-radius: 4px; }}
    #root .kartu {{ position: absolute; left: 0; top: 190px; width: {W}px; height: 300px; overflow: visible; }}
    #root .kartu-isi {{ position: absolute; left: 650px; top: 0; width: 370px; height: 270px; border-radius: 50%; background: #f4e7c9; display: flex; flex-direction: column; justify-content: center; align-items: center;
      border: 12px solid {JINGGA}; box-shadow: 0 12px 0 rgba(0, 0, 0, 0.25); text-align: center; }}
    #root .angka {{ font-family: "Fraunces"; font-weight: 900; font-size: 82px; line-height: 1; color: #2a2019; white-space: nowrap; }}
    #root .per {{ font-family: "Courier Prime"; font-weight: 700; font-size: 36px; color: #8a3612; margin-top: 6px; white-space: nowrap; }}
    #root .akhir {{ position: absolute; left: 0; top: 430px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 112px;
      line-height: 1.12; -webkit-text-stroke: 15px #17181c; paint-order: stroke fill; text-shadow: 0 9px 0 rgba(0, 0, 0, 0.35); }}
    #root .akhir div {{ color: #ffffff; }}
    #root .akhir .dua {{ color: {KUNING}; }}
  </style>
  <div id="root" data-composition-id="label" data-width="{W}" data-height="{H}">
    <div id="hook" class="hook clip" data-start="0" data-duration="2.3" data-track-index="1"><div id="hooki">Cuma <b>air?</b></div></div>
{chr(10).join(lbl)}
    <div id="kartu" class="kartu clip" data-start="27.55" data-duration="3.75" data-track-index="4">
      <div id="kartui" class="kartu-isi"><div class="angka" data-var-text="kartu_angka">100 ml</div><div class="per" data-var-text="kartu_sub">per botol</div></div>
    </div>
    <div id="akhir" class="akhir clip" data-start="53.62" data-duration="2.38" data-track-index="5">
      <div id="akhir1" data-var-text="akhir_1">Bukan airnya.</div><div id="akhir2" class="dua" data-var-text="akhir_2">Mesinnya.</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hooki", {{ scale: 1, rotation: -2 }}, {{ scale: 1.06, rotation: 1, duration: 1.0, ease: "sine.inOut" }}, 0);
    tl.to("#hooki", {{ scale: 1.0, rotation: 0, duration: 0.9, ease: "sine.inOut" }}, 1.0);
    tl.to("#hooki", {{ opacity: 0, y: -30, duration: 0.2, ease: "power2.in" }}, 2.08);
    {(chr(10) + '    ').join(ljs)}
    tl.fromTo("#kartui", {{ scale: 0.4, rotation: -14, opacity: 0 }}, {{ scale: 1, rotation: -5, opacity: 1, duration: 0.35, ease: "back.out(2.2)" }}, 27.55);
    tl.to("#kartui", {{ rotation: -3, y: -6, duration: 2.8, ease: "sine.inOut" }}, 27.9);
    tl.to("#kartui", {{ scale: 0.6, opacity: 0, duration: 0.18, ease: "power2.in" }}, 31.1);
    tl.fromTo("#akhir1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, 53.62);
    tl.fromTo("#akhir2", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }}, 53.92);
    window.__timelines["label"] = tl;
  </script>
</template>
"""

# ---------------- efek suara (CC0, library/sfx) ----------------
# (id, file, mulai, durasi, potong-awal-berkas, volume, fade-in, fade-out)
f = lambda fr: r((fr - 1) / 24)
SFX = [
    # set A bandara (pembuka)
    ("s_bandara1", "airport-terminal-fs680664.mp3", 0.0, 3.85, 6.0, 0.30, 0, 0.05),
    ("s_botol_jatuh", "plastic-bottle-drop-fs442261.mp3", 3.1, 0.75, 0.0, 0.55, 0, 0.1),
    ("s_botol_tong", "bottles-bin-fs238987.mp3", 3.15, 0.7, 2.95, 0.35, 0, 0.1),
    # London: luar hujan deras, dalam hujan di kaca
    ("s_hujan_luar", "rain-fs188655.mp3", 3.85, 2.75, 10.0, 0.55, 0, 0.3),
    ("s_guruh", "thunder-storm-fs238563.mp3", 4.0, 2.4, 1.2, 0.45, 0, 0.6),
    ("s_sirene", "siren-distant-fs635740.mp3", 3.85, 2.6, 18.0, 0.22, 0.3, 0.4),
    ("s_hujan_dalam", "rain-window-fs342901.mp3", 6.3, 9.35, 20.0, 0.38, 0.2, 0.15),
    ("s_paku", "thumbtack-fs119798.mp3", r(f(246) - 0.12), 0.6, 1.45, 0.48, 0, 0.1),
    ("s_kresek", "plastic-bag-fs365520.mp3", 10.9, 1.6, 0.1, 0.22, 0.1, 0.4),
    ("s_jam", "clock-tick-fs154906.mp3", 10.9, 4.7, 0.0, 0.3, 0.2, 0.3),
    ("s_guruh2", "thunder-storm-fs238563.mp3", r(f(346) - 0.35), 1.6, 19.9, 0.3, 0, 0.6),
    # bandara: sinar-X, aturan
    ("s_bandara2", "airport-terminal-fs680664.mp3", 15.6, 17.8, 20.0, 0.24, 0.05, 0.1),
    ("s_ban", "metal-rollers-fs454082.mp3", 15.6, 5.2, 2.0, 0.28, 0.05, 0.6),
    ("s_tirai", "plastic-bag-fs365520.mp3", r(f(436) - 0.1), 0.7, 2.0, 0.3, 0, 0.2),
    ("s_pop100", "pop-pixabay.mp3", 27.6, 0.6, 0.0, 0.35, 0, 0.1),
]
for n, fr in enumerate((697, 710, 723, 736)):
    SFX.append((f"s_kecil{n}", "bottle-hit-fs693091.mp3", r(f(fr) - 0.4), 0.7, 0.53, 0.3, 0, 0.1))
SFX += [
    ("s_zip", "zip-bag-fs326466.mp3", r(f(745) - 0.05), 0.9, 0.05, 0.5, 0, 0.1),
    # globe di ruang baca: detak jam, pin muncul
    ("s_jam2", "clock-tick-fs154906.mp3", 33.4, 2.1, 4.0, 0.25, 0.1, 0.05),
    ("s_pin", "pop-pixabay.mp3", r(f(846) - 0.02), 0.6, 0.0, 0.4, 0, 0.1),
    # 5c antrean ramai
    ("s_ramai", "airport-crowd-light-fs453712.mp3", 35.5, 1.35, 30.0, 0.32, 0.05, 0.05),
    # kamar mandi pagi
    ("s_burung", "birds-morning-fs117660.mp3", 36.85, 5.4, 0.0, 0.28, 0.05, 0.05),
    ("s_tuang", "pour-liquid-fs610390.mp3", r(f(907)), 1.45, 0.1, 0.45, 0.05, 0.3),
    ("s_tetes", "water-drips-fs155457.mp3", 39.6, 2.65, 2.0, 0.35, 0, 0.05),
    ("s_zip2", "zip-bag-fs326466.mp3", r(f(955)), 0.9, 0.05, 0.45, 0, 0.1),
    # Dublin
    ("s_dublin", "airport-crowd-light-fs453712.mp3", 42.25, 3.25, 60.0, 0.2, 0.05, 0.05),
    ("s_ban2", "metal-rollers-fs454082.mp3", 42.25, 3.25, 9.0, 0.15, 0.05, 0.1),
    ("s_tirai2", "plastic-bag-fs365520.mp3", r(f(1082) - 0.1), 0.7, 3.0, 0.25, 0, 0.2),
    ("s_bip", "scanner-beep-fs331358.mp3", r(W_ := next(w["mulai"] for w in KATA if w["kata"] == "kini")) , 0.5, 0.45, 0.32, 0, 0.1),
    ("s_dublin2", "airport-crowd-light-fs453712.mp3", 48.6, 2.8, 64.0, 0.2, 0.05, 0.05),
    ("s_koper", "rolling-suitcase-fs423705.mp3", 48.75, 2.6, 1.0, 0.4, 0.1, 0.3),
    ("s_langkah", "footsteps-tile-fs170506.mp3", 48.6, 2.8, 1.6, 0.55, 0, 0.2),
    # kembali ke tong botol, memudar ke hening
    ("s_bandara3", "airport-terminal-fs680664.mp3", 51.4, 4.6, 40.0, 0.24, 0.05, 2.6),
]

# J-cut di potongan keras ganti tempat (2026-11-14): suasana tempat baru masuk POTONG_KERAS dtk sebelum gambarnya,
# fade-in pendek; suasana lama tetap terpotong di potongan. Hanya suasana utama tiap set, bukan efek momen.
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "..", "tools"))
from j_cut import j_cut, POTONG_KERAS
J_CUT = True
MASUK_SET = {"s_hujan_luar", "s_sirene", "s_bandara2", "s_jam2", "s_ramai", "s_burung", "s_dublin", "s_bandara3"}
if J_CUT:
    maju, _ = j_cut(None, potong_keras=POTONG_KERAS)
    SFX = [(sid, fl, r(a - maju), r(d + maju), r(max(0.0, ms - maju)), vol, max(fi, 0.25), fo) if sid in MASUK_SET else
           (sid, fl, a, d, ms, vol, fi, fo) for sid, fl, a, d, ms, vol, fi, fo in SFX]

audio = ['    <audio id="narasi" class="clip" data-start="0" data-duration="53.62" data-track-index="10" data-volume="1" src="assets/audio/narasi.wav"></audio>']
import subprocess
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
    <title>Cuma Air? — Gara-Gara 001</title>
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
