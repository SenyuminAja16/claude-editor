"""Rakit komposisi HyperFrames Short 002 "Cuma Mau Belanja" — sekali jalan, menulis index.html + compositions/{teks,label}.html.

Sumber waktu: ../audio/narasi/timing.json (per kata), ../shots-rencana.json (shot), waktu ledakan di ../3d/set_B/C/D.py
(frame → detik = (f-1)/24). Latar = render Blender Colab G4 (assets/video/latar.mp4; shot 2a = 3 kolom ledakan dari render 3b/4f/6c),
narasi = assets/audio/narasi.wav, efek suara = assets/sfx/ (CC0, library/sfx). Tanpa musik, tanpa ducking (gaya-visual.md).
Setelah pemilik menyunting di HyperFrames, JANGAN jalankan ulang tanpa memeriksa `npx hyperframes history` (akan menimpa suntingan).
Jalankan: python3 -I rakit.py
"""
import json, os, html, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TM = json.load(open(os.path.join(HERE, "..", "audio", "narasi", "timing.json")))
KATA = TM["kata"]
PLAN = json.load(open(os.path.join(HERE, "..", "shots-rencana.json")))
SHOT = {s["id"]: s["mulai"] for s in PLAN["shots"]}
DUR = PLAN["durasi"]                      # 77,5
AKHIR = 75.03                             # teks akhir sesudah kata terakhir
W, H = 1080, 1920

# ---------------- frasa teks (2–5 kata; tidak berakhir di kata depan/sambung) ----------------
# (teks tampil, jumlah kata narasi yang diwakili, kata kunci?) — ejaan tampil, bukan ejaan TTS (Jei Dabelyu Meriot → JW Marriott)
K = True
FRASA = [
    [("Kenapa", 1), ("satpam", 1), ("mal", 1)],
    [("memeriksa", 1), ("tasmu,", 1)],
    [("padahal", 1), ("kamu", 1)],
    [("cuma", 1, K), ("mau", 1, K), ("belanja?", 1, K)],
    [("Gara-gara", 1, K), ("bom.", 1, K)],
    [("Tiap", 1), ("lapis", 1), ("pemeriksaan", 1), ("itu", 1)],
    [("lahir", 1), ("dari", 1), ("bom", 1)],
    [("yang", 1), ("berhasil", 1), ("lolos.", 1, K)],
    [("Bali,", 1, K), ("Oktober", 1), ("2002.", 1)],
    [("Malam", 1), ("itu,", 1)],
    [("bom", 1), ("meledak", 1, K)],
    [("di", 1), ("jalan", 1), ("Kuta", 1, K)],
    [("yang", 1), ("penuh", 1), ("turis.", 1)],
    [("200", 2, K), ("lebih", 1)],
    [("orang", 1), ("tewas.", 1)],
    [("Sejak", 1), ("itu,", 1)],
    [("hotel-hotel", 1), ("mewah", 1), ("memasang", 1)],
    [("metal", 1, K), ("detector.", 1, K)],
    [("Salah", 1), ("satunya", 1)],
    [("JW Marriott", 3, K), ("Jakarta,", 1)],
    [("hotel", 1), ("yang", 1), ("dijaga", 1)],
    [("paling", 1), ("ketat", 1), ("di", 1), ("kota.", 1)],
    [("Setiap", 1), ("pintunya", 1)],
    [("ada", 1), ("metal", 1), ("detector.", 1)],
    [("Mobil", 1, K), ("pun", 1, K), ("diperiksa.", 1, K)],
    [("Tapi", 1), ("mobil", 1), ("masih", 1)],
    [("boleh", 1), ("melaju", 1)],
    [("sampai", 1), ("depan", 1, K), ("lobi.", 1, K)],
    [("Agustus", 1), ("2003,", 1)],
    [("siang", 1), ("hari,", 1)],
    [("sebuah", 1), ("mobil", 1), ("masuk", 1)],
    [("lewat", 1), ("jalur", 1), ("taksi…", 1)],
    [("dan", 1), ("meledak", 1, K)],
    [("di", 1), ("depan", 1), ("lobi.", 1)],
    [("Karena", 1), ("itu,", 1), ("mobil", 1)],
    [("tidak", 1, K), ("boleh", 1, K), ("lagi", 1), ("berhenti", 1, K)],
    [("di", 1), ("depan", 1), ("lobi.", 1)],
    [("Tamu", 1), ("turun", 1), ("di", 1), ("jalan,", 1)],
    [("lalu", 1), ("berjalan", 1)],
    [("lewat", 1), ("detector.", 1)],
    [("Mal", 1), ("dan", 1), ("kantor", 1)],
    [("ikut", 1), ("memeriksa", 1)],
    [("setiap", 1, K), ("mobil.", 1, K)],
    [("Tapi", 1), ("Juli", 1), ("2009,", 1)],
    [("pelakunya", 1), ("mengganti", 1, K), ("cara.", 1, K)],
    [("Mereka", 1), ("datang", 1)],
    [("sebagai", 1, K), ("tamu,", 1, K), ("menginap,", 1)],
    [("dan", 1), ("bahan", 1), ("bomnya", 1), ("diselundupkan", 1)],
    [("lewat", 1), ("pintu", 1, K), ("karyawan.", 1, K)],
    [("Makanya", 1), ("sejak", 1), ("itu,", 1)],
    [("tasmu", 1, K), ("ikut", 1, K), ("diperiksa.", 1, K)],
    [("Masuk", 1), ("X-ray", 1, K)],
    [("seperti", 1), ("di", 1), ("bandara,", 1)],
    [("atau", 1), ("dibuka", 1)],
    [("satu", 1), ("per", 1), ("satu.", 1)],
    [("Jadi", 1), ("satpam", 1), ("itu", 1)],
    [("tidak", 1, K), ("sedang", 1, K), ("mencurigaimu.", 1, K)],
    [("Setiap", 1), ("kali", 1), ("tasmu", 1)],
    [("dibuka", 1), ("di", 1), ("pintu", 1), ("mal,", 1)],
    [("dia", 1), ("memastikan", 1), ("bom", 1)],
    [("tidak", 1, K), ("lolos", 1, K), ("lagi", 1, K)],
    [("lewat", 1), ("pintu", 1), ("itu.", 1)],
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
    nxt = grup[n + 1][0]["mulai"] - 0.06 if n + 1 < len(grup) else AKHIR - 0.02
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
# tag tanggal/tempat (storyboard: 3a, 4a, 4e, 6a); turun sesudah potongan shot, naik lagi sebelum shot berikutnya
TAG = [("tag1", r(SHOT["3a"] + 0.15), r(SHOT["3b"] - SHOT["3a"] - 0.25), "12 Okt 2002", "Kuta, Bali"),
       ("tag2", r(SHOT["4a"] + 0.3), 3.6, "2003", "Jakarta"),
       ("tag3", r(SHOT["4e"] + 0.15), 3.55, "5 Agu 2003", "Jakarta · 12.45 WIB"),
       ("tag4", r(SHOT["6a"] + 0.3), r(SHOT["6b"] - SHOT["6a"] - 0.4), "17 Jul 2009", "Jakarta")]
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

# 2a: tiga ledakan berdampingan dalam satu bingkai (3 kolom: Kuta · Marriott · restoran; latar dirakit dari render 3b/4f/6c),
# tanpa kilat putih dan tanpa efek suara — hanya narasi (pemilik 2026-11-15: "dijadikan satu frame (3kolom aja) tanpa efek sound")
label = f"""<template>
  <style>{FONT}
    #root {{ position: absolute; inset: 0; }}
    #root .hook {{ position: absolute; left: 0; top: 270px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800;
      font-size: 132px; line-height: 1.02; color: #ffffff; -webkit-text-stroke: 16px #17181c; paint-order: stroke fill; text-shadow: 0 10px 0 rgba(0, 0, 0, 0.35); }}
    #root .hook b {{ color: {JINGGA}; font-weight: 800; }}
    #root .tag {{ position: absolute; left: 64px; top: 0; width: 940px; height: 520px; overflow: visible; }}
    #root .ayun {{ position: absolute; left: 0; top: 0; width: 940px; height: 520px; transform-origin: 70px 0px; }}
    #root .tali {{ position: absolute; left: 68px; top: 0; width: 5px; height: 236px; background: #c8322a; border-radius: 3px; }}
    #root .kertas {{ position: absolute; left: 22px; top: 222px; padding: 30px 40px 26px 44px; background: #f4e7c9; border-radius: 14px 14px 18px 18px;
      box-shadow: 0 10px 0 rgba(60, 40, 20, 0.25), 0 18px 30px rgba(0, 0, 0, 0.3); border: 3px solid #d9c49a; white-space: nowrap; }}
    #root .lubang {{ position: absolute; left: 36px; top: 12px; width: 22px; height: 22px; border-radius: 50%; background: #3b2d22; border: 4px solid #c8322a; }}
    #root .tgl {{ font-family: "Fraunces"; font-weight: 900; font-size: 62px; line-height: 1.05; color: #2a2019; margin-top: 18px; }}
    #root .lok {{ display: flex; align-items: center; gap: 12px; margin-top: 8px; font-family: "Courier Prime"; font-weight: 700; font-size: 36px; color: #4a3a2c; }}
    #root .akhir {{ position: absolute; left: 0; top: 430px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 112px;
      line-height: 1.12; -webkit-text-stroke: 15px #17181c; paint-order: stroke fill; text-shadow: 0 9px 0 rgba(0, 0, 0, 0.35); }}
    #root .akhir div {{ color: #ffffff; }}
    #root .akhir .dua {{ color: {KUNING}; }}
  </style>
  <div id="root" data-composition-id="label" data-width="{W}" data-height="{H}">
    <div id="hook" class="hook clip" data-start="0" data-duration="3.9" data-track-index="1"><div id="hooki">Cuma mau<br><b data-var-text="hook_kunci">belanja?</b></div></div>
{chr(10).join(lbl)}
    <div id="akhir" class="akhir clip" data-start="{AKHIR}" data-duration="{r(DUR - AKHIR)}" data-track-index="5">
      <div id="akhir1" data-var-text="akhir_1">Bukan curiga.</div><div id="akhir2" class="dua" data-var-text="akhir_2">Berjaga.</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hooki", {{ scale: 1, rotation: -2 }}, {{ scale: 1.05, rotation: 1, duration: 1.6, ease: "sine.inOut" }}, 0);
    tl.to("#hooki", {{ scale: 1.0, rotation: 0, duration: 1.6, ease: "sine.inOut" }}, 1.6);
    tl.to("#hooki", {{ opacity: 0, y: -30, duration: 0.2, ease: "power2.in" }}, 3.68);
    {(chr(10) + '    ').join(ljs)}
    tl.fromTo("#akhir1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {AKHIR});
    tl.fromTo("#akhir2", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }}, {r(AKHIR + 0.4)});
    window.__timelines["label"] = tl;
  </script>
</template>
"""

# ---------------- efek suara (CC0, library/sfx) ----------------
# (id, file, mulai, durasi, potong-awal-berkas, volume, fade-in, fade-out) — tanpa musik, tanpa ducking (pemilik 2026-11-14)
f = lambda fr: r((fr - 1) / 24)
L1, L2, L3 = f(324), f(949), f(1427)          # ledakan Kuta (set_B), Marriott (K("4f","meledak")), restoran 2009 (set_D F_LEDAK)
S = SHOT
SFX = [
    # 1 pintu mal (siang)
    ("s_mal1", "airport-crowd-light-fs453712.mp3", 0.0, S["2a"], 10.0, 0.32, 0, 0.03),
    ("s_pintu1", "auto-door-fs153423.mp3", 0.2, 2.2, 0.0, 0.28, 0, 0.3),
    ("s_tongkat1", "scanner-beep-fs331358.mp3", 0.75, 0.45, 0.45, 0.28, 0, 0.1),
    ("s_tongkat2", "scanner-beep-fs331358.mp3", 1.45, 0.45, 0.45, 0.24, 0, 0.1),
    ("s_srett", "zip-bag-fs326466.mp3", 2.35, 0.9, 0.05, 0.5, 0, 0.1),
    # 2a: tanpa efek suara (3 kolom ledakan, hanya narasi)
    # 2b pintu mal lebar: keramaian + mobil antre di luar
    ("s_mal2", "airport-crowd-light-fs453712.mp3", S["2b"], r(S["3a"] - S["2b"]), 30.0, 0.3, 0.2, 0.05),
    ("s_antre", "car-idle-fs349171.mp3", S["2b"], r(S["3a"] - S["2b"]), 0.0, 0.14, 0.3, 0.1),
    ("s_klakson1", "car-horn-distant-fs553149.mp3", 7.6, 1.0, 4.3, 0.18, 0, 0.3),
    # 3 Kuta malam → ledakan → api, sirene, hening
    ("s_malam", "night-street-crowd-fs76377.mp3", S["3a"], r(L1 - S["3a"]), 40.0, 0.42, 0.25, 0.05),
    ("s_motor", "motorcycle-pass-fs251965.mp3", r(S["3a"] + 0.3), 3.0, 0.0, 0.42, 0.05, 0.3),
    ("s_ledak1", "big-explosions-fs483295.mp3", r(L1 - 0.03), 3.6, 4.15, 1.0, 0, 0.8),
    ("s_ledak1b", "huge-explosion-fs476225.mp3", r(L1 - 0.03), 2.6, 0.0, 0.7, 0, 0.8),
    ("s_kaca1", "glass-shatter-window-fs452666.mp3", r(L1 + 0.08), 2.0, 0.2, 0.7, 0, 0.4),
    ("s_puing1", "gravel-falls-fs179341.mp3", r(L1 + 0.7), 1.8, 2.4, 0.35, 0, 0.4),
    ("s_alarm_motor", "car-alarm-distant-fs588245.mp3", r(L1 + 1.1), r(18.0 - L1 - 1.1), 0.0, 0.22, 0.3, 0.3),
    ("s_api1", "fire-crackling-fs181563.mp3", r(S["3c"] - 0.5), r(18.0 - S["3c"] + 0.5), 0.0, 0.45, 0.3, 0.3),
    ("s_sirene1", "siren-distant-fs635740.mp3", S["3c"], r(18.0 - S["3c"]), 18.0, 0.3, 0.3, 0.3),
    # 3d hotel 2003: lalu lintas siang, bor memasang gerbang detektor
    ("s_kota1", "busy-street-fs538952.mp3", S["3d"], r(S["4a"] - S["3d"]), 5.0, 0.3, 0.25, 0.05),
    ("s_bor1", "drill-screw-fs244242.mp3", r(S["3d"] + 0.5), 1.6, 0.0, 0.32, 0.05, 0.2),
    ("s_bor2", "drill-fs595069.mp3", r(S["3d"] + 2.1), 0.9, 0.0, 0.22, 0.05, 0.2),
    # 4a–4e hotel: lalu lintas terus sampai ledakan
    ("s_kota2", "busy-street-fs538952.mp3", S["4a"], r(L2 - S["4a"]), 40.0, 0.28, 0, 0.05),
    ("s_taksi1", "car-arrive-leave-fs429405.mp3", r(S["4a"] + 0.2), 5.0, 14.0, 0.28, 0.3, 0.5),
    ("s_klakson2", "car-horn-beeps-fs254678.mp3", r(S["4a"] + 1.6), 0.9, 0.0, 0.2, 0, 0.2),
    ("s_langkah1", "footsteps-tile-fs170506.mp3", S["4b"], r(S["4c"] - S["4b"]), 1.6, 0.4, 0, 0.2),
    ("s_gerbang1", "scanner-beep-fs331358.mp3", r(S["4b"] + 0.9), 0.5, 0.45, 0.34, 0, 0.1),
    ("s_idle1", "car-idle-fs349171.mp3", S["4c"], r(S["4d"] - S["4c"]), 1.0, 0.4, 0.05, 0.1),
    ("s_bagasi1", "metal-creak-fs552026.mp3", r(S["4c"] + 0.5), 0.9, 7.7, 0.22, 0.05, 0.2),
    ("s_jam1", "clock-tick-fs154906.mp3", S["4d"], r(L2 - S["4d"]), 0.0, 0.3, 0.2, 0.03),
    ("s_jam2", "clock-tick-fs154906.mp3", S["4e"], r(L2 - S["4e"]), 0.5, 0.26, 0.3, 0.03),   # ketukan ganda: detak makin cepat
    ("s_roda", "car-arrive-leave-fs429405.mp3", S["4e"], r(L2 - S["4e"]), 2.0, 0.42, 0.1, 0.03),
    # 4f ledakan lobi → hening 0,7 dtk (41,05–41,7)
    ("s_ledak2", "huge-explosion-fs476225.mp3", r(L2 - 0.03), r(41.05 - L2), 0.0, 1.0, 0, 0.3),
    ("s_ledak2b", "big-explosions-fs483295.mp3", r(L2 - 0.03), r(41.05 - L2), 4.15, 0.85, 0, 0.3),
    ("s_kaca2", "glass-shatter-window-fs452666.mp3", r(L2 + 0.06), r(41.05 - L2 - 0.06), 0.2, 0.8, 0, 0.3),
    ("s_kaca2b", "glass-shatter-fall-fs336425.mp3", r(L2 + 0.4), r(41.05 - L2 - 0.4), 0.0, 0.55, 0, 0.3),
    ("s_alarm", "car-alarm-fs383219.mp3", r(L2 + 0.5), r(41.05 - L2 - 0.5), 2.0, 0.32, 0.1, 0.3),
    # 5a–5b hotel sesudah 2003: lalu lintas lebih tenang, taksi berbelok pergi, tamu berjalan lewat detektor
    ("s_kota3", "busy-street-fs538952.mp3", S["5a"], r(S["5c"] - S["5a"]), 90.0, 0.2, 0.25, 0.05),
    ("s_taksi2", "car-arrive-leave-fs429405.mp3", r(S["5a"] + 0.2), 3.2, 8.0, 0.3, 0.3, 0.5),
    ("s_koper1", "rolling-suitcase-fs423705.mp3", r(S["5b"] + 0.5), 2.4, 1.0, 0.4, 0.1, 0.3),
    ("s_gerbang2", "scanner-beep-fs331358.mp3", r(S["5b"] + 2.3), 0.5, 0.45, 0.3, 0, 0.1),
    # 5c parkir mal: mesin antre, klakson pendek, bagasi
    ("s_parkir", "car-idle-fs349171.mp3", S["5c"], r(S["6a"] - S["5c"]), 2.0, 0.36, 0.25, 0.05),
    ("s_klakson3", "car-horn-beeps-fs254678.mp3", r(S["5c"] + 0.5), 0.8, 0.0, 0.18, 0, 0.2),
    ("s_bagasi2", "metal-creak-fs552026.mp3", r(S["5c"] + 1.2), 1.0, 7.7, 0.24, 0.05, 0.2),
    # 6a lobi pagi 2009: tenang, dentang lift, roda koper
    ("s_lobi", "airport-terminal-fs680664.mp3", S["6a"], r(S["6b"] - S["6a"]), 60.0, 0.16, 0.25, 0.05),
    ("s_lift", "elevator-ding-fs119448.mp3", r(S["6a"] + 0.7), 1.2, 0.0, 0.3, 0, 0.3),
    ("s_koper2", "rolling-suitcase-fs423705.mp3", S["6a"], 1.6, 0.0, 0.34, 0.1, 0.3),
    # 6b dok karyawan: mobil bak menyala, troli, pintu besi berdecit
    ("s_dok", "car-idle-fs349171.mp3", S["6b"], r(S["6c"] - S["6b"]), 3.0, 0.2, 0.2, 0.05),
    ("s_troli", "rolling-suitcase-fs423705.mp3", r(S["6b"] + 0.7), 2.1, 2.0, 0.36, 0.1, 0.3),
    ("s_pintu_besi", "metal-creak-fs552026.mp3", r(S["6b"] + 1.9), 1.1, 7.6, 0.34, 0.05, 0.2),
    # 6c restoran sarapan → ledakan (ekor ledakan terbawa 0,7 dtk ke 7a lalu memudar)
    ("s_resto", "airport-terminal-fs680664.mp3", S["6c"], r(L3 - S["6c"]), 80.0, 0.14, 0.2, 0.03),
    ("s_sendok", "teacup-taps-fs764773.mp3", r(S["6c"] + 0.35), 1.0, 0.0, 0.45, 0, 0.1),
    ("s_sendok2", "cutlery-fs497068.mp3", r(S["6c"] + 1.0), 0.75, 1.0, 0.32, 0, 0.2),
    ("s_ledak3", "big-explosions-fs483295.mp3", r(L3 - 0.03), r(S["7a"] - L3 + 0.7), 4.15, 1.0, 0, 0.6),
    ("s_kaca3", "glass-shatter-fall-fs336425.mp3", r(L3 + 0.06), r(S["7a"] - L3 + 0.3), 0.0, 0.7, 0, 0.3),
    # 7–8 kembali ke pintu mal hari ini: keramaian sampai akhir, memudar ke hening
    ("s_mal3", "airport-crowd-light-fs453712.mp3", S["7a"], r(DUR - S["7a"]), 50.0, 0.3, 0.3, 2.4),
    ("s_ban", "metal-rollers-fs454082.mp3", S["7a"], r(S["7b"] - S["7a"]), 2.0, 0.26, 0.2, 0.4),
    ("s_xray", "scanner-beep-fs331358.mp3", r(S["7b"] + 0.4), 0.5, 0.45, 0.34, 0, 0.1),
    ("s_kresek", "plastic-bag-fs365520.mp3", r(S["7c"] + 0.3), 1.3, 0.1, 0.3, 0.1, 0.3),
    ("s_zip", "zip-bag-fs326466.mp3", r(S["7c"] + 0.9), 0.9, 0.05, 0.38, 0, 0.1),
    ("s_langkah2", "footsteps-tile-fs170506.mp3", r(S["8b"] + 0.1), 2.6, 1.6, 0.36, 0.1, 0.4),
    ("s_pintu2", "auto-door-fs153423.mp3", r(S["8b"] + 0.8), 2.2, 0.0, 0.26, 0, 0.3),
    ("s_gerbang3", "scanner-beep-fs331358.mp3", r(S["8b"] + 2.8), 0.5, 0.45, 0.26, 0, 0.1),
]

# J-cut di potongan keras ganti tempat: suasana tempat baru masuk POTONG_KERAS dtk sebelum gambarnya, fade-in pendek;
# suasana lama tetap terpotong di potongan. Hanya suasana utama tiap tempat, bukan efek momen. 2a (3 kolom ledakan) = potong keras, tanpa suara efek.
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "..", "tools"))
from j_cut import j_cut, POTONG_KERAS
J_CUT = True
MASUK_SET = {"s_malam", "s_kota1", "s_kota3", "s_parkir", "s_lobi", "s_dok", "s_mal3"}
if J_CUT:
    maju, _ = j_cut(None, potong_keras=POTONG_KERAS)
    SFX = [(sid, fl, r(a - maju), r(d + maju), r(max(0.0, ms - maju)), vol, max(fi, 0.25), fo) if sid in MASUK_SET else
           (sid, fl, a, d, ms, vol, fi, fo) for sid, fl, a, d, ms, vol, fi, fo in SFX]


audio = [f'    <audio id="narasi" class="clip" data-start="0" data-duration="{TM["durasi"]}" data-track-index="10" data-volume="1" src="assets/audio/narasi.wav"></audio>']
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
    <title>Cuma Mau Belanja? — Jarum Sejarah S002</title>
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
import subprocess, shutil
if shutil.which("node"):
    cek = ("const fs=require('fs');let n=0;for(const f of process.argv.slice(1)){for(const m of fs.readFileSync(f,'utf8').matchAll(/<script>([\\s\\S]*?)<\\/script>/g))"
           "{try{new Function(m[1])}catch(e){console.log('GALAT JS',f,e.message);n++}}};process.exit(n?1:0)")
    fs_ = [os.path.join(HERE, x) for x in ("index.html", "compositions/teks.html", "compositions/label.html")]
    if subprocess.run(["node", "-e", cek] + fs_).returncode: raise SystemExit("rakit: ada galat sintaks JS")
    print("JS: sintaks OK")
