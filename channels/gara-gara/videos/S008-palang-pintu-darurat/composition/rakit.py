"""Rakit komposisi HyperFrames Short 008 "Cukup Didorong" — menulis index.html, compositions/teks.html,
compositions/label.html (pola Short 007).

Sumber waktu: ../audio/narasi/timing.json (kata), ../shots-rencana.json (batas shot), frame aksi dari ../3d/set_*.py ((f-1)/24).
Bahan: latar = render Blender Colab G4 (assets/video/latar.mp4) · narasi assets/audio/narasi.wav · efek suara CC0 (library/sfx).
Tanpa musik, tanpa ducking (gaya-visual.md). Tes A "peristiwa dulu" (uji-hook.md): judul CHICAGO · 1903 + SFX api di dtk 0.
Teks akhir: pemilik tidak memilih → opsi 1 storyboard "Panik? Cukup dorong." (data-var-text akhir_1 / akhir_2).

Bila pemilik sudah menyunting di HyperFrames, JANGAN jalankan ulang sebelum memeriksa `npx hyperframes history`.
Jalankan: python3 -I rakit.py
"""
import json, os, html, sys, subprocess, shutil, math

HERE = os.path.dirname(os.path.abspath(__file__))
TM = json.load(open(os.path.join(HERE, "..", "audio", "narasi", "timing.json")))
KATA = TM["kata"]
PLAN = json.load(open(os.path.join(HERE, "..", "shots-rencana.json")))
SHOT = {s["id"]: s["mulai"] for s in PLAN["shots"]}
DUR = round(PLAN["durasi"] + 1.0, 2)            # 132,0 + 1,0 dtk frame terakhir ditahan (teks akhir ≥ 2,5 dtk; latar.mp4 diberi tpad)
AKHIR = round(KATA[-1]["selesai"] + 0.08, 2)
W, H = 1080, 1920
r = lambda x: round(x, 3)
S = SHOT


def wk(kata, n=1, dari=0.0):
    """Waktu mulai kata narasi ke-n (ejaan TTS, tanpa tanda baca) sesudah `dari` detik."""
    hit = [k["mulai"] for k in KATA if k["kata"].strip('.,?!…"').lower() == kata.lower() and k["mulai"] >= dari - 0.35]
    return hit[n - 1]


fr = lambda shot, n: r(S[shot] + n / 24)        # n frame sesudah awal shot

# ---------------- frasa teks (2–5 kata). *kata = kata kunci (jingga). Ejaan tampil, bukan ejaan TTS.
# "~" = kata TTS yang digabung ke kata sebelumnya (mis. "tiga puluh" → "30").
FRASA = """Chicago, *1903. | Teater *terbakar, | ratusan orang *terjebak | karena pintunya | *tak *bisa *dibuka. |
Gara-gara itu, | pintu darurat di mal | sekarang *membuka *ke *luar, | dan *cukup *didorong. |
Siang itu, | *30 ~ *Desember, | Teater *Iroquois | memainkan pertunjukan liburan. |
Kursinya *penuh, | lorongnya juga, | dan banyak penontonnya | *anak-anak. |
*Babak *kedua | baru dimulai. | Di panggung, | para pemain bernyanyi | di bawah *lampu *biru, | dibuat seperti | cahaya bulan. |
Tapi *lampu *sorot | di atas mereka | memercikkan api | ke *tirai *kain. |
Petugas panggung | mencoba memadamkannya. | Apinya sudah | *terlalu *tinggi, | dan cepat merambat | ke atas panggung. |
Pintunya sebenarnya | *banyak. | Masalahnya, | sebagian *dikunci. | Sebagian lagi | *membuka *ke *dalam. |
Jadi makin banyak orang | mendorong dari belakang, | pintunya makin | *tertutup *rapat. |
Ada juga yang memakai | *kunci yang belum pernah | dilihat penonton. |
Dari puluhan pintu, | *kurang *dari *enam | yang bisa dipakai. |
Lebih dari | *600 ~ orang *tewas. |
Kebanyakan terjebak | di *depan *pintu | yang tak mau terbuka. |
Karena itu, | aturan baru | *bermunculan. | Pintu teater harus | *membuka *ke *luar, | dan *tidak *boleh *dikunci. |
Di *Indianapolis, | seorang pegawai | *toko *perkakas | bernama *Carl *Prinzler | *hampir *menonton | pertunjukan itu. |
Ia batal karena dapat | *tiket *kereta *pulang, | dan sejak itu terus | *mempelajari *tragedinya. |
Bersama *arsitek | Henry *DuPont, | ia membuat | *palang *melintang | di daun pintu. |
Pintunya terbuka | hanya dengan | *didorong *badan, | *tanpa perlu *memutar | apa pun. |
Patennya diajukan *1908, | dijual *1910, | lalu *diwajibkan | di gedung-gedung umum. |
Aturan itu juga | ada di *Indonesia. | Peraturan Menteri *PU | tahun *2008 menulis, | ruangan untuk | *50 ~ *orang atau lebih | harus punya pintu | yang membuka ke arah | *jalan *keluar. |
Palangnya paling tidak | *separuh *lebar *pintu. | Cukup didorong, | dan *tidak *boleh *dikunci. |
Setiap kali kamu lewat | pintu tangga darurat | di *mal, *kantor, | atau *bioskop, | itulah palangnya. |
Jadi palang itu | bukan sekadar gagang | yang lebih besar. | Pintu darurat dibuat | untuk *orang *yang | *sedang *panik. |
Tak perlu | memutar apa pun. | *Cukup *didorong, | dan pintunya terbuka | *searah *kamu *lari."""

FR = [[(t.lstrip("*"), t.startswith("*")) for t in g.split()] for g in FRASA.replace("\n", " ").split("|")]
assert sum(len(g) for g in FR) == len(KATA), (sum(len(g) for g in FR), len(KATA))

grup, i = [], 0
for g in FR:
    kata = []
    for teks, kunci in g:
        w = KATA[i]; i += 1
        if teks == "~":                         # digabung: kata tampil sebelumnya bertahan sampai kata ini selesai
            kata[-1]["selesai"] = w["selesai"]
            continue
        kata.append({"teks": teks, "mulai": w["mulai"], "selesai": w["selesai"], "kunci": kunci})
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
STABILO, NAVY = "#FFE66D", "#1D3557"            # gaya teks "stabilo-jakarta" (pemilik 2026-11-12), sama dengan Short 001–006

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
# tag tempat/waktu (storyboard: 2, 3a, 5a, 5b, 5c, 6a, 6b)
SESUDAH = {"2": "3a", "3a": "3b", "5a": "5b", "5b": "5c", "5c": "5d", "6a": "6b", "6b": "6c"}
TAGDATA = [("2", "Sekarang", "Mal, Indonesia"), ("3a", "30 Des 1903", "Teater Iroquois, Chicago"), ("5a", "Jan 1904", "Chicago"),
           ("5b", "Des 1903", "Indianapolis"), ("5c", "Des 1903", "Stasiun, Chicago"), ("6a", "Sekarang", "Indonesia"), ("6b", "2008", "Indonesia")]
TAG = [(f"tag{n + 1}", r(S[s] + 0.3), r(S[SESUDAH[s]] - S[s] - 0.45), tgl, lok) for n, (s, tgl, lok) in enumerate(TAGDATA)]
lbl, ljs = [], []
for tid, a, d, tgl, lok in TAG:
    lbl.append(f'''    <div id="{tid}" class="tag clip" data-start="{a}" data-duration="{d}" data-track-index="2">
      <div id="{tid}a" class="ayun"><div class="tali"></div><div class="kertas"><div class="lubang"></div>
        <div id="{tid}d" class="tgl" data-layout-allow-overlap data-var-text="{tid}_tanggal">{html.escape(tgl)}</div><div class="lok">{PIN}<span id="{tid}l" data-var-text="{tid}_lokasi">{html.escape(lok)}</span></div></div></div>
    </div>''')
    ljs.append(f'tl.fromTo("#{tid}a", {{ y: -560, rotation: 14 }}, {{ y: 0, rotation: -7, duration: 0.55, ease: "power2.out" }}, {a});')
    keluar = r(a + d - 0.47)
    for rot, dur_, t0 in ((4, 0.45, 0.55), (-2, 0.5, 1.0), (0.6, 0.6, 1.5)):   # ayunan yang selesai sebelum tag naik
        if a + t0 + dur_ <= keluar:
            ljs.append(f'tl.to("#{tid}a", {{ rotation: {rot}, duration: {dur_}, ease: "sine.inOut" }}, {r(a + t0)});')
    ljs.append(f'tl.to("#{tid}a", {{ y: -560, rotation: -6, duration: 0.45, ease: "power2.in" }}, {keluar});')

# 4b maket: label kiri (membuka ke dalam) lalu kanan (membuka ke luar) — kamera geser di 45–62 % shot (set_E)
D4B = S["4c"] - S["4b"]
M1A, M1B = r(S["4b"] + 0.25), r(S["4b"] + D4B * 0.47)
M2A, M2B = r(S["4b"] + D4B * 0.6), r(S["4c"] - 0.08)
# 5g kartu kecil PATEN · 1908 → DIJUAL · 1910 (saat narasi menyebut tahunnya)
P08 = r(wk("1908") - 0.05); P10 = r(wk("1910") - 0.05); P_END = r(S["6a"] - 0.1)
# 6b kartu dokumen Permen PU (latar lobi buram)
DOK_A, DOK_B = r(S["6b"] + 0.15), r(S["6c"] - 0.1)
SOROT = r(S["6b"] + 1.3)
# 6d label ukur (garis putih = lebar daun, jingga = palang ≥ ½) saat narasi "separuh"
UKUR_A = r(max(S["6d"] + 0.2, wk("separuh", dari=S["6d"] - 2) - 0.1)); UKUR_B = r(S["6e"] - 0.08)

label = f"""<template>
  <style>{FONT}
    #root {{ position: absolute; inset: 0; }}
    #root .hook {{ position: absolute; left: 0; top: 200px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800;
      font-size: 128px; line-height: 1.0; color: #ffffff; -webkit-text-stroke: 16px #17181c; paint-order: stroke fill; text-shadow: 0 10px 0 rgba(0, 0, 0, 0.35); }}
    #root .hook b {{ display: block; color: {KUNING}; font-size: 150px; margin-top: 10px; }}
    #root .tag {{ position: absolute; left: 124px; top: 0; width: 940px; height: 520px; overflow: visible; }}
    #root .ayun {{ position: absolute; left: 0; top: 0; width: 940px; height: 520px; transform-origin: 70px 0px; }}
    #root .tali {{ position: absolute; left: 68px; top: 0; width: 5px; height: 236px; background: #c8322a; border-radius: 3px; }}
    #root .kertas {{ position: absolute; left: 22px; top: 222px; padding: 30px 40px 26px 44px; background: #f4e7c9; border-radius: 14px 14px 18px 18px;
      box-shadow: 0 10px 0 rgba(60, 40, 20, 0.25), 0 18px 30px rgba(0, 0, 0, 0.3); border: 3px solid #d9c49a; white-space: nowrap; }}
    #root .lubang {{ position: absolute; left: 36px; top: 12px; width: 22px; height: 22px; border-radius: 50%; background: #3b2d22; border: 4px solid #c8322a; }}
    #root .tgl {{ font-family: "Fraunces"; font-weight: 900; font-size: 62px; line-height: 1.05; color: #2a2019; margin-top: 18px; }}
    #root .lok {{ display: flex; align-items: center; gap: 12px; margin-top: 8px; font-family: "Courier Prime"; font-weight: 700; font-size: 36px; color: #4a3a2c; }}
    #root .maket {{ position: absolute; left: 140px; top: 330px; width: 800px; text-align: center; overflow: visible; }}
    #root .maket div {{ display: inline-block; padding: 18px 34px; background: #f4e7c9; border: 4px solid #d9c49a; border-radius: 18px; font-family: "Plus Jakarta Sans";
      font-weight: 800; font-size: 54px; line-height: 1.15; color: #2a2019; box-shadow: 0 10px 0 rgba(60, 40, 20, 0.3); }}
    #root .maket b {{ color: #c8322a; }}
    #root .maket .hijau b {{ color: #2a7a3a; }}
    #root .paten {{ position: absolute; left: 120px; top: 440px; width: 840px; height: 200px; overflow: visible; }}
    #root .paten div {{ position: absolute; inset: 0; background: #f4e7c9; border: 6px solid #2a2019; border-radius: 16px; text-align: center;
      font-family: "Fraunces"; font-weight: 900; font-size: 80px; line-height: 188px; white-space: nowrap; color: #2a2019; box-shadow: 0 12px 0 rgba(0, 0, 0, 0.3); }}
    #root .paten span {{ color: #c8322a; }}
    #root .dok {{ position: absolute; left: 110px; top: 470px; width: 860px; height: 450px; overflow: visible; }}
    #root .dok .lembar {{ position: absolute; inset: 0; background: #fbf8f0; border-radius: 10px; box-shadow: 0 16px 0 rgba(0, 0, 0, 0.18), 0 26px 50px rgba(0, 0, 0, 0.35);
      padding: 46px 56px; box-sizing: border-box; }}
    #root .dok .kop {{ font-family: "Courier Prime"; font-weight: 700; font-size: 34px; color: #5a4a3a; letter-spacing: 2px; }}
    #root .dok .judul {{ font-family: "Fraunces"; font-weight: 900; font-size: 58px; line-height: 1.05; color: #1D3557; margin: 10px 0 18px; }}
    #root .dok .garis {{ height: 4px; background: #1D3557; margin-bottom: 30px; }}
    #root .dok .isi {{ font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 46px; line-height: 1.3; color: #2a2a2a; }}
    #root .dok .kutip {{ background-image: linear-gradient({STABILO}, {STABILO}); background-repeat: no-repeat; background-position: 0 85%;
      background-size: 0% 70%; -webkit-box-decoration-break: clone; box-decoration-break: clone; padding: 0 4px; }}
    #root .ukur {{ position: absolute; left: 0; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 60px;
      -webkit-text-stroke: 10px #17181c; paint-order: stroke fill; }}
    #root .akhir {{ position: absolute; left: 0; top: 560px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 100px;
      line-height: 1.1; -webkit-text-stroke: 13px #17181c; paint-order: stroke fill; text-shadow: 0 8px 0 rgba(0, 0, 0, 0.35); }}
    #root .akhir div {{ color: #ffffff; }}
    #root .akhir .dua {{ color: {KUNING}; margin-top: 26px; }}
  </style>
  <div id="root" data-composition-id="label" data-width="{W}" data-height="{H}">
    <div id="hook" class="hook clip" data-start="0" data-duration="{r(S["2"] - 0.05)}" data-track-index="1"><div id="hooki"><span data-var-text="hook_kota">CHICAGO</span><b data-var-text="hook_tahun">1903</b></div></div>
{chr(10).join(lbl)}
    <div id="maket1" class="maket clip" data-start="{M1A}" data-duration="{r(M1B - M1A)}" data-track-index="3"><div id="maket1i">Membuka <b>ke dalam</b><br>= makin rapat</div></div>
    <div id="maket2" class="maket clip" data-start="{M2A}" data-duration="{r(M2B - M2A)}" data-track-index="3"><div id="maket2i" class="hijau">Membuka <b>ke luar</b><br>= bisa lewat</div></div>
    <div id="paten1" class="paten clip" data-start="{P08}" data-duration="{r(P10 - P08)}" data-track-index="3"><div id="paten1i">PATEN · <span>1908</span></div></div>
    <div id="paten2" class="paten clip" data-start="{P10}" data-duration="{r(P_END - P10)}" data-track-index="3"><div id="paten2i">DIJUAL · <span>1910</span></div></div>
    <div id="dok" class="dok clip" data-start="{DOK_A}" data-duration="{r(DOK_B - DOK_A)}" data-track-index="3"><div id="doki" class="lembar">
      <div class="kop">PERATURAN MENTERI PU</div><div class="judul" data-var-text="dok_judul">No. 26/PRT/M/2008</div><div class="garis"></div>
      <div class="isi">Ruangan untuk <b style="color:#c8322a">50 orang atau lebih</b>: pintunya <span id="dokst" class="kutip">“harus membuka ke arah jalur jalan ke luar.”</span></div>
    </div></div>
    <div id="ukur1" class="ukur clip" data-start="{UKUR_A}" data-duration="{r(UKUR_B - UKUR_A)}" data-track-index="4" style="top: 520px; color: {JINGGA};"><div id="ukur1i">palang ≥ ½ lebar pintu</div></div>
    <div id="akhir" class="akhir clip" data-start="{AKHIR}" data-duration="{r(DUR - AKHIR)}" data-track-index="6">
      <div id="akhir1" data-var-text="akhir_1">Panik?</div><div id="akhir2" class="dua" data-var-text="akhir_2">Cukup dorong.</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hooki", {{ scale: 1.25, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "power3.out" }}, 0);
    tl.to("#hooki", {{ scale: 1.06, duration: 4.2, ease: "sine.inOut" }}, 0.25);
    tl.to("#hooki", {{ opacity: 0, y: -30, duration: 0.2, ease: "power2.in" }}, {r(S["2"] - 0.27)});
    {(chr(10) + '    ').join(ljs)}
    tl.fromTo("#maket1i", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, {M1A});
    tl.to("#maket1i", {{ opacity: 0, duration: 0.15 }}, {r(M1B - 0.17)});
    tl.fromTo("#maket2i", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, {M2A});
    tl.to("#maket2i", {{ opacity: 0, duration: 0.12 }}, {r(M2B - 0.14)});
    tl.fromTo("#paten1i", {{ opacity: 0, scale: 0.5, rotation: -8 }}, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.35, ease: "back.out(2.2)" }}, {P08});
    tl.fromTo("#paten2i", {{ opacity: 0, scale: 0.5, rotation: 8 }}, {{ opacity: 1, scale: 1, rotation: 2, duration: 0.35, ease: "back.out(2.2)" }}, {P10});
    tl.to("#paten2i", {{ opacity: 0, scale: 0.9, duration: 0.15, ease: "power2.in" }}, {r(P_END - 0.17)});
    tl.fromTo("#doki", {{ opacity: 0, y: 80, rotation: 4 }}, {{ opacity: 1, y: 0, rotation: -1.5, duration: 0.45, ease: "power3.out" }}, {DOK_A});
    tl.fromTo("#dokst", {{ backgroundSize: "0% 70%" }}, {{ backgroundSize: "100% 70%", duration: 0.7, ease: "power2.inOut" }}, {SOROT});
    tl.to("#doki", {{ opacity: 0, y: -40, duration: 0.2, ease: "power2.in" }}, {r(DOK_B - 0.22)});
    tl.fromTo("#ukur1i", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, {UKUR_A});
    tl.fromTo("#akhir1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {AKHIR});
    tl.fromTo("#akhir2", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }}, {r(AKHIR + 0.4)});
    window.__timelines["label"] = tl;
  </script>
</template>
"""

# ---------------- efek suara (CC0, library/sfx + hf-base) ----------------
# (id, file, mulai, durasi, potong-awal-berkas, volume, fade-in, fade-out) — tanpa musik, tanpa ducking (pemilik 2026-11-14)
# id berawalan "a_" = suasana tempat (masuk J-cut sebelum gambarnya). Waktu aksi = frame di ../3d/set_*.py.
API, APIK, GEMURUH, WHOOSH = "fire-crackling-fs181563.mp3", "fire-small-fs448361.mp3", "low-rumble-fs638914.mp3", "whoosh3.mp3"
RAMAI, RAMAI2, MAL, AC = "crowd-square-fs640625.mp3", "airport-crowd-light-fs453712.mp3", "airport-terminal-fs680664.mp3", "vending-hum-fs261136.mp3"
THUNK, KLIK, ENGSEL, STUDIO = "thunk.mp3", "light-switch-fs390327.mp3", "metal-creak-fs552026.mp3", "room-tone-office-fs135097.mp3"
ANGIN, KUDA, JAM, DESIS = "wind-night-fs450372.mp3", "horse-cart-fs538438.mp3", "clock-tick-fs154906.mp3", "steam-hiss-fs269667.mp3"
LANGKAH = "footsteps-tile-fs170506.mp3"
KLAK = lambda nama, t, v=0.4: [(nama, THUNK, r(t - 0.02), 0.45, 0.0, v, 0, 0.1), (nama + "_k", KLIK, r(t - 0.02), 0.3, 0.0, r(v * 0.7), 0, 0.08)]
KLAK_2 = r(wk("membuka", dari=S["2"]) - 4 / 24)          # set_A: f_dorong = K("2", "membuka") − 4
PERCIK = r(wk("memercikkan", dari=S["3d"]))                # set_N: f_p = K("3d", "memercikkan")
GEDOR_1B = [r(S["1b"] + 0.15 + 0.42 * k) for k in range(11)]

SFX = [
    # 1a api di panggung SEJAK DTK 0 (Tes A): woosh menyambar, derak api, gemuruh, kerumunan teredam
    ("s_woosh1", WHOOSH, 0.0, 1.2, 0.0, 0.55, 0, 0.3),
    ("a_api1", API, 0.0, r(S["1b"] + 0.4), 1.0, 0.45, 0, 0.3),
    ("a_gemuruh1", GEMURUH, 0.0, r(S["2"]), 0.0, 0.3, 0, 0.1),
    ("a_ramai1", RAMAI, 0.0, r(S["2"]), 8.0, 0.16, 0, 0.1),
    # 1b pintu digedor & ditarik: gedoran kayu, engsel berderak, api kecil, desis asap
    ("a_api1b", APIK, S["1b"], r(S["2"] - S["1b"]), 3.0, 0.22, 0.05, 0.05),
    ("s_derak1b", ENGSEL, r(S["1b"] + 0.3), 2.5, 0.0, 0.14, 0.1, 0.4),
    ("s_desis1b", "gas-hiss-fs575261.mp3", S["1b"], r(S["2"] - S["1b"]), 1.0, 0.05, 0.2, 0.2),
] + [(f"s_gedor{k + 1}", THUNK, t, 0.4, 0.0, r(0.26 + 0.04 * (k % 3)), 0, 0.1) for k, t in enumerate(GEDOR_1B)] + [
    # 2 koridor mal sekarang: dengung AC, keramaian jauh, langkah, KLAK palang, engsel berat
    ("a_mal2", MAL, S["2"], r(S["3a"] - S["2"]), 5.0, 0.12, 0.05, 0.05),
    ("a_ac2", AC, S["2"], r(S["3a"] - S["2"]), 2.0, 0.06, 0.05, 0.05),
    ("s_langkah2", LANGKAH, r(S["2"] + 0.1), r(KLAK_2 - S["2"] - 0.2), 1.0, 0.22, 0.05, 0.2),
] + KLAK("s_klak2", KLAK_2) + [
    ("s_engsel2", ENGSEL, r(KLAK_2 + 0.15), 1.6, 0.0, 0.14, 0.05, 0.4),
    # 3a jalan Chicago musim dingin: angin, kereta kuda, lonceng trem jauh, keramaian
    ("a_angin3a", ANGIN, S["3a"], r(S["3b"] - S["3a"]), 3.0, 0.2, 0.05, 0.05),
    ("a_kuda3a", KUDA, S["3a"], r(S["3b"] - S["3a"]), 2.0, 0.18, 0.05, 0.05),
    ("s_lonceng3a", "hand-bell-fs323239.mp3", r(S["3a"] + 1.8), 1.6, 0.1, 0.06, 0.1, 0.4),
    ("a_ramai3a", "night-street-crowd-fs76377.mp3", S["3a"], r(S["3b"] - S["3a"]), 4.0, 0.12, 0.05, 0.05),
    # 3b dalam teater dari balkon: gumam penonton ramai, kipas tangan
    ("a_gumam3b", RAMAI2, S["3b"], r(S["3c"] - S["3b"]), 6.0, 0.24, 0.05, 0.05),
    ("s_kipas3b", "paper-rustle-fs171325.mp3", r(S["3b"] + 0.6), 2.4, 1.0, 0.07, 0.2, 0.5),
    # 3c panggung damai: penonton tenang, batuk kecil (paduan suara tidak tersedia CC0 di library → ruang tenang)
    ("a_tenang3c", RAMAI2, S["3c"], r(S["3d"] - S["3c"]), 20.0, 0.07, 0.05, 0.05),
    ("a_ruang3c", STUDIO, S["3c"], r(S["3d"] - S["3c"]), 3.0, 0.18, 0.05, 0.05),
    # 3d lampu busur berdesis, pssst percikan, api kecil mulai
    ("a_desis3d", "crt-tv-buzz-fs637870.mp3", S["3d"], r(S["3e"] - S["3d"]), 2.0, 0.1, 0.05, 0.05),
    ("a_busur3d", "gas-hiss-fs575261.mp3", S["3d"], r(S["3e"] - S["3d"]), 4.0, 0.08, 0.05, 0.05),
    ("s_percik3d", KLIK, r(PERCIK - 0.05), 0.3, 0.0, 0.35, 0, 0.08),
    ("s_pssst3d", DESIS, r(PERCIK + 0.05), 0.8, 0.0, 0.16, 0, 0.4),
    ("s_api3d", APIK, r(PERCIK + 0.7), r(S["3e"] - PERCIK - 0.7), 0.0, 0.14, 0.3, 0.05),
    # 3e api membesar: woomph, derak, kain dipukul, gemuruh, teriakan pertama (kerumunan)
    ("s_woomph3e", WHOOSH, fr("3e", 6), 1.2, 0.0, 0.45, 0, 0.3),
    ("a_api3e", API, S["3e"], r(S["4a"] - S["3e"]), 6.0, 0.4, 0.05, 0.05),
    ("s_kain3e", "fabric-flap-fs57278.mp3", r(S["3e"] + 0.3), 3.0, 0.0, 0.14, 0.05, 0.4),
    ("s_ramai3e", RAMAI, r(S["3e"] + 3.0), r(S["4a"] - S["3e"] - 3.0), 12.0, 0.14, 0.6, 0.05),
    ("a_gemuruh3e", GEMURUH, S["3e"], r(S["4a"] - S["3e"]), 4.0, 0.22, 0.05, 0.05),
    # 4a lorong berasap: api teredam di balik dinding, gembok bergetar
    ("a_gemuruh4a", GEMURUH, S["4a"], r(S["4b"] - S["4a"]), 8.0, 0.22, 0.05, 0.05),
    ("a_api4a", API, S["4a"], r(S["4b"] - S["4a"]), 14.0, 0.12, 0.05, 0.05),
    ("s_gembok4a", "chain-rattle-fs401621.mp3", r(S["4a"] + 1.5), 2.2, 0.0, 0.18, 0.1, 0.4),
    # 4b meja maket: studio sunyi, tuk pion, klik pintu kecil menutup (set_E a+34)
    ("a_studio4b", STUDIO, S["4b"], r(S["4c"] - S["4b"]), 10.0, 0.26, 0.05, 0.05),
    ("s_tuk4b", "pop_bubble.mp3", fr("4b", 6), 0.3, 0.0, 0.16, 0, 0.05),
    ("s_tutup4b", KLIK, fr("4b", 33), 0.3, 0.0, 0.4, 0, 0.08),
    ("s_buka4b", ENGSEL, r(S["4b"] + (S["4c"] - S["4b"]) * 0.55 + 4 / 24), 0.8, 2.0, 0.06, 0.05, 0.3),
    # 4c kunci asing: logam berderak, api kecil, gemuruh
    ("s_logam4c", "lantern-rattle-fs516739.mp3", S["4c"], r(S["4d"] - S["4c"]), 0.0, 0.26, 0.05, 0.1),
    ("a_api4c", APIK, S["4c"], r(S["4d"] - S["4c"]), 8.0, 0.12, 0.05, 0.05),
    ("a_gemuruh4c", GEMURUH, S["4c"], r(S["4d"] - S["4c"]), 14.0, 0.14, 0.05, 0.05),
    # 4d lorong kosong: gemuruh api, langkah tergesa jauh
    ("a_api4d", API, S["4d"], r(S["4e"] - S["4d"]), 20.0, 0.22, 0.05, 0.05),
    ("a_gemuruh4d", GEMURUH, S["4d"], r(S["4e"] - S["4d"]), 20.0, 0.2, 0.05, 0.05),
    ("s_langkah4d", "footsteps-wood-fs557199.mp3", r(S["4d"] + 0.4), 2.0, 2.0, 0.1, 0.1, 0.5),
    # 4e sesudahnya: api padam mendesis, air menetes → hening ±1 dtk di ujung shot
    ("s_desis4e", DESIS, S["4e"], 1.6, 0.0, 0.14, 0.05, 0.8),
    ("a_tetes4e", "water-drips-fs155457.mp3", S["4e"], r(S["5a"] - S["4e"] - 1.0), 2.0, 0.24, 0.05, 0.8),
    # 5a Chicago 1904: angin dingin, palu memaku papan, pena di kertas
    ("a_angin5a", ANGIN, S["5a"], r(S["5b"] - S["5a"]), 9.0, 0.2, 0.05, 0.05),
    ("s_tulis5a", "pencil-writing-fs461702.mp3", r(S["5a"] + 2.5), 3.0, 2.0, 0.12, 0.2, 0.5),
] + [(f"s_palu5a_{k + 1}", "gavel-fs618138.mp3", r(S["5a"] + 0.5 + 0.55 * k), 0.5, 0.0, 0.12, 0, 0.1) for k in range(3)] + [
    # 5b toko perkakas: lonceng pintu toko, gemerincing logam, kereta kuda di luar
    ("s_lonceng5b", "shop-door-bell-fs494565.mp3", r(S["5b"] + 0.1), 1.5, 0.0, 0.2, 0, 0.4),
    ("a_toko5b", STUDIO, S["5b"], r(S["5c"] - S["5b"]), 15.0, 0.22, 0.05, 0.05),
    ("a_kuda5b", KUDA, S["5b"], r(S["5c"] - S["5b"]), 10.0, 0.06, 0.05, 0.05),
    ("s_logam5b", "chain-rattle-fs401621.mp3", fr("5b", 10), 0.9, 2.5, 0.08, 0.05, 0.3),
    # 5c peron: desis uap, kereta uap, peluit jauh
    ("a_uap5c", DESIS, S["5c"], r(S["5d"] - S["5c"]), 0.5, 0.16, 0.05, 0.05),
    ("a_kereta5c", "steam-engine-fs594215.mp3", S["5c"], r(S["5d"] - S["5c"]), 2.0, 0.24, 0.05, 0.05),
    ("s_kereta5c", "train-distant-fs380671.mp3", r(S["5c"] + 0.4), 2.4, 1.0, 0.1, 0.2, 0.4),
    # 5d ruang depan pagi: jam dinding, koran
    ("a_jam5d", JAM, S["5d"], r(S["5e"] - S["5d"]), 1.0, 0.22, 0.05, 0.05),
    ("s_koran5d", "paper-rustle-fs171325.mp3", fr("5d", 16), 1.4, 3.0, 0.24, 0.05, 0.3),
    # 5e meja gambar malam: pensil menggores, jam, dengung lampu
    ("a_jam5e", JAM, S["5e"], r(S["5f"] - S["5e"]), 6.0, 0.12, 0.05, 0.05),
    ("s_pensil5e", "pencil-writing-fs461702.mp3", r(S["5e"] + 0.3), r(S["5f"] - S["5e"] - 0.4), 0.0, 0.2, 0.1, 0.3),
    ("a_lampu5e", "fridge-hum-fs426885.mp3", S["5e"], r(S["5f"] - S["5e"]), 3.0, 0.04, 0.05, 0.05),
    # 5f maket pintu bening: studio, klak mekanisme ×2 (set_E: tekan a+13, ulang a+57), engsel kecil
    ("a_studio5f", STUDIO, S["5f"], r(S["5g"] - S["5f"]), 20.0, 0.26, 0.05, 0.05),
    ("s_klak5f1", THUNK, fr("5f", 12), 0.45, 0.0, 0.28, 0, 0.1),
    ("s_klak5f2", THUNK, fr("5f", 56), 0.45, 0.0, 0.28, 0, 0.1),
    ("s_engsel5f", ENGSEL, fr("5f", 20), 0.7, 2.0, 0.05, 0.05, 0.3),
    # 5g sekolah 1908: bel sekolah, tawa anak, burung, klak palang (set_J fp = a+24)
    ("s_bel5g", "hand-bell-fs323239.mp3", r(S["5g"] + 0.05), 1.8, 0.1, 0.22, 0, 0.5),
    ("a_anak5g", "beach-children-fs182800.mp3", S["5g"], r(S["6a"] - S["5g"]), 3.0, 0.18, 0.05, 0.05),
    ("a_burung5g", "birds-morning-fs117660.mp3", S["5g"], r(S["6a"] - S["5g"]), 2.0, 0.14, 0.05, 0.05),
] + KLAK("s_klak5g", fr("5g", 25), 0.32) + [
    # 6a pintu masuk mal: keramaian, motor di luar, pintu otomatis
    ("a_mal6a", MAL, S["6a"], r(S["6b"] - S["6a"]), 20.0, 0.2, 0.05, 0.05),
    ("s_motor6a", "motorcycle-pass-fs251965.mp3", r(S["6a"] + 0.2), 2.0, 2.0, 0.08, 0.3, 0.6),
    # 6b lobi buram + kartu: dengung lobi, kertas dibalik
    ("a_lobi6b", "room-tone-office2-fs203305.mp3", S["6b"], r(S["6c"] - S["6b"]), 5.0, 0.24, 0.05, 0.05),
    ("s_kertas6b", "page-turn-fs136778.mp3", r(DOK_A + 0.05), 0.9, 0.0, 0.26, 0, 0.3),
    ("s_sorot6b", "marker-squeak-fs335956.mp3", SOROT, 0.7, 0.0, 0.1, 0.05, 0.2),
    # 6c bioskop: suara film teredam, proyektor
    ("a_film6c", GEMURUH, S["6c"], r(S["6d"] - S["6c"]), 30.0, 0.1, 0.05, 0.05),
    ("a_proyektor6c", "film-projector-fs569167.mp3", S["6c"], r(S["6d"] - S["6c"]), 2.0, 0.08, 0.05, 0.05),
    # 6d dekat palang: dengung neon
    ("a_neon6d", AC, S["6d"], r(S["6e"] - S["6d"]), 8.0, 0.1, 0.05, 0.05),
    # 6e lobi: langkah sepatu, klak palang (set_M fp = a+26), angin luar sesudah pintu terbuka
    ("a_lobi6e", "room-tone-office2-fs203305.mp3", S["6e"], r(S["6f"] - S["6e"]), 15.0, 0.2, 0.05, 0.05),
    ("s_langkah6e", LANGKAH, r(S["6e"] + 0.1), 1.0, 3.0, 0.24, 0.05, 0.2),
] + KLAK("s_klak6e", fr("6e", 27)) + [
    ("s_angin6e", "wind-gusty-fs454369.mp3", fr("6e", 32), r(S["6f"] - S["6e"] - 32 / 24), 1.0, 0.08, 0.3, 0.2),
    # 6f tangga darurat: gema langkah di beton, klak pintu bawah (set_A f_dorong2 = a+108)
    ("a_tangga6f", AC, S["6f"], r(S["7a"] - S["6f"]), 14.0, 0.06, 0.05, 0.05),
    ("s_langkah6f", LANGKAH, r(S["6f"] + 0.1), 4.2, 6.0, 0.22, 0.05, 0.3),
] + KLAK("s_klak6f", fr("6f", 108), 0.34) + [
    # 7a koridor mal: AC, keramaian jauh, klak (set_A f_d7 = a+26), engsel berat
    ("a_mal7a", MAL, S["7a"], r(S["7b"] - S["7a"]), 30.0, 0.1, 0.05, 0.05),
    ("a_ac7a", AC, S["7a"], r(DUR - S["7a"]), 20.0, 0.06, 0.05, 1.6),
] + KLAK("s_klak7a", fr("7a", 26), 0.42) + [
    ("s_engsel7a", ENGSEL, fr("7a", 30), 1.6, 0.0, 0.16, 0.05, 0.4),
    # 7b pintu menutup sendiri (pengatup): engsel pelan, klak menutup di a+84
    ("s_engsel7b", ENGSEL, r(S["7b"] + 0.4), 2.6, 3.0, 0.08, 0.3, 0.5),
] + KLAK("s_tutup7b", fr("7b", 84), 0.3)


# J-cut di potongan keras ganti tempat: suasana tempat baru masuk POTONG_KERAS dtk sebelum gambarnya.
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "..", "tools"))
from j_cut import j_cut, POTONG_KERAS
J_CUT = True
MASUK_SET = {s[0] for s in SFX if s[0].startswith("a_")}
if J_CUT:
    maju, _ = j_cut(None, potong_keras=POTONG_KERAS)
    SFX = [(sid, fl, r(a - maju), r(d + maju), r(max(0.0, ms - maju)), vol, max(fi, 0.25), fo) if sid in MASUK_SET and a > 0 else
           (sid, fl, a, d, ms, vol, fi, fo) for sid, fl, a, d, ms, vol, fi, fo in SFX]

# salin berkas efek ke assets/sfx (library/sfx, lalu hf-base)
LIB = [os.path.join(HERE, "..", "..", "..", "..", "..", "library", p) for p in ("sfx", "hf-base/assets/sfx")]
os.makedirs(os.path.join(HERE, "assets", "sfx"), exist_ok=True)
for fl in sorted({s[1] for s in SFX}):
    tuju = os.path.join(HERE, "assets", "sfx", fl)
    if not os.path.exists(tuju):
        asal = next((os.path.join(d, fl) for d in LIB if os.path.exists(os.path.join(d, fl))), None)
        if not asal: raise SystemExit(f"efek tidak ada di library: {fl}")
        shutil.copy2(asal, tuju)
os.makedirs(os.path.join(HERE, "assets", "audio"), exist_ok=True)
if not os.path.exists(os.path.join(HERE, "assets", "audio", "narasi.wav")):
    shutil.copy2(os.path.join(HERE, "..", "audio", "narasi", "narasi.wav"), os.path.join(HERE, "assets", "audio", "narasi.wav"))

audio = [f'    <audio id="narasi" class="clip" data-start="0" data-duration="{min(TM["durasi"], DUR)}" data-track-index="10" data-volume="1" src="assets/audio/narasi.wav"></audio>']
lajur = []                                      # lajur Studio: efek yang tumpang tindih tidak berbagi lajur
for k, (sid, fl, a, d, ms, vol, fi, fo) in enumerate(SFX):
    pj = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(HERE, "assets", "sfx", fl)],
                              capture_output=True, text=True).stdout)
    if ms >= pj - 0.05: ms = 0.0                # potong-awal melewati panjang berkas → mulai dari awal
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
    <title>Cukup Didorong — Jarum Sejarah S008</title>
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
print("frasa:", len(grup), "| efek suara:", len(SFX), "| durasi:", DUR, "| teks akhir:", AKHIR, "| paten:", P08, P10, "| ukur:", UKUR_A)
for g in grup:
    print(f'  {g[0]["_awal"]:6.2f}–{g[0]["_akhir"]:6.2f}  ' + " ".join(w["teks"] for w in g))

# cek sintaks JS (2026-11-15: komentar Python "#" bocor ke label.html mematikan seluruh timeline; `hyperframes check` tidak menangkapnya)
if shutil.which("node"):
    cek = ("const fs=require('fs');let n=0;for(const f of process.argv.slice(1)){for(const m of fs.readFileSync(f,'utf8').matchAll(/<script>([\\s\\S]*?)<\\/script>/g))"
           "{try{new Function(m[1])}catch(e){console.log('GALAT JS',f,e.message);n++}}};process.exit(n?1:0)")
    fs_ = [os.path.join(HERE, x) for x in ("index.html", "compositions/teks.html", "compositions/label.html")]
    if subprocess.run(["node", "-e", cek] + fs_).returncode: raise SystemExit("rakit: ada galat sintaks JS")
    print("JS: sintaks OK")
