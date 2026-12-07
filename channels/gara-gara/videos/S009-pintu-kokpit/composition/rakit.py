"""Rakit komposisi HyperFrames Short 009 "Terkunci di Luar" — menulis index.html, compositions/teks.html,
compositions/label.html (pola Short 008).

Sumber waktu: ../audio/narasi/timing.json (kata), ../shots-rencana.json (batas shot), frame aksi dari ../3d/set_*.py ((f-1)/30).
Bahan: latar = render Blender Colab G4 30 fps (assets/video/latar.mp4, tools/sambung_latar.py) · narasi assets/audio/narasi.wav ·
efek suara CC0 (library/sfx). Tanpa musik, tanpa ducking (gaya-visual.md). Tes A "peristiwa dulu" (uji-hook.md): judul MARET · 2015
+ gedoran pintu di dtk 0. Sensitivitas: tanpa nama kopilot.

Bila pemilik sudah menyunting di HyperFrames, JANGAN jalankan ulang sebelum memeriksa `npx hyperframes history`.
Jalankan: python3 -I rakit.py
"""
import json, os, html, sys, subprocess, shutil, math

HERE = os.path.dirname(os.path.abspath(__file__))
TM = json.load(open(os.path.join(HERE, "..", "audio", "narasi", "timing.json")))
KATA = TM["kata"]
PLAN = json.load(open(os.path.join(HERE, "..", "shots-rencana.json")))
FPS = PLAN.get("fps", 30)
SHOT = {s["id"]: s["mulai"] for s in PLAN["shots"]}
DUR = round(PLAN["durasi"], 2)                  # 112,0 = narasi 109,9 + ±2 dtk frame akhir (sudah di latar.mp4)
AKHIR = round(KATA[-1]["selesai"] + 0.08, 2)
W, H = 1080, 1920
r = lambda x: round(x, 3)
S = SHOT


def wk(kata, n=1, dari=0.0):
    """Waktu mulai kata narasi ke-n (ejaan TTS, tanpa tanda baca) sesudah `dari` detik."""
    hit = [k["mulai"] for k in KATA if k["kata"].strip('.,?!…":').lower() == kata.lower() and k["mulai"] >= dari - 0.35]
    return hit[n - 1]


fr = lambda shot, n: r(S[shot] + n / FPS)       # n frame sesudah awal shot (frame a di set_*.py = awal shot)

# ---------------- frasa teks (2–5 kata). *kata = kata kunci (jingga). Ejaan tampil, bukan ejaan TTS.
# "~" = kata TTS yang digabung ke kata sebelumnya (mis. "dua ribu lima belas" → "2015").
FRASA = """Tahun *2015, ~ ~ ~ | sebuah *pesawat *jatuh | saat kaptennya | *terkunci *di *luar | kokpit. |
Gara-gara itu, | di banyak maskapai, | kokpit tak boleh lagi | berisi *satu *orang. |
Saat pilot | ke toilet, | seorang *pramugari | *masuk menemani. |
Tapi kenapa | pintunya bisa | *mengunci *kapten? |
Ceritanya mulai | dari *2001. |
Waktu itu, | pintu kokpit | masih *tipis. |
Kuncinya dipegang | banyak awak, | dan awak dilatih | *menuruti *pembajak, |
karena pembajak | biasanya ingin | *mendarat dengan selamat. |
Sampai *11 *September, | pembajak mengambil alih | *empat *pesawat | di Amerika, | dan menjadikannya | *senjata. |
Karena itu, | Amerika mewajibkan | *pintu *kokpit *baru. |
*Tahan *dobrakan, | *tahan *peluru, | dan hanya bisa | *dibuka *dari *dalam. |
Lewat badan | penerbangan dunia, | aturan itu menyebar | ke pesawat penumpang besar | di mana-mana, | termasuk | *yang *kamu *naiki. |
Pintunya *terkunci | *sepanjang *terbang. |
Awak di luar | *menekan *kode, | lalu *pilot *di *dalam | yang memutuskan: | dibuka, | atau tetap dikunci. |
Masalahnya, | pintu itu dibuat | untuk *bahaya *dari *luar. |
*24 ~ ~ *Maret *2015, ~ ~ ~ | pesawat *Germanwings | terbang dari Barcelona | ke Düsseldorf. |
Kapten | *keluar *sebentar. |
Kopilot, | yang tinggal *sendirian, | mengunci pintunya, | lalu sengaja | menjatuhkan pesawat. |
Kapten *menekan *kode, | *mengetuk, | lalu *menggedor. |
Pintu itu bekerja | *persis *seperti | *rancangannya. |
*150 ~ ~ *orang *tewas | di Pegunungan Alpen. |
Penyelidik Prancis | menulis: | tak ada pintu | yang bisa menahan | bahaya dari *dua *sisi. |
Karena itu, | *tiga *hari *kemudian, | Eropa menyarankan | aturan yang sudah | dipakai Amerika: | selalu *dua *orang | di kokpit. |
Aturan itu | sempat *dilonggarkan. |
Lalu *Mei *2026, ~ ~ ~ ~ | Eropa | *menyarankannya *lagi. |
Jadi pintu | yang terkunci itu | menjaga kamu | dari *bahaya *di *luar | kokpit. |
Dan *orang *kedua | di dalamnya, | menjaga dari bahaya | yang ada *di *dalam."""

FR = [[(t.lstrip("*"), t.startswith("*")) for t in g.split() if t not in (",",)] for g in FRASA.replace("\n", " ").split("|")]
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
# tag tempat/waktu (storyboard: 2a, 3a, 3d, 4a, 4c, 5b, 6a, 6b, 6d) — tag hidup selama shot itu saja
SESUDAH = {"2a": "2b", "3a": "3b", "3d": "4a", "4a": "4b", "4c": "4d", "5b": "5c", "6a": "6b", "6b": "6c", "6d": "7a"}
TAGDATA = [("2a", "Sekarang", "Kabin pesawat", 0.3), ("3a", "Sebelum 2001", "Amerika", 0.3), ("3d", "11 Sep 2001", "Amerika", 0.3),
           ("4a", "2002", "Amerika", 0.3), ("4c", "Sekarang", "Seluruh dunia", 0.3), ("5b", "24 Mar 2015", "Barcelona", 0.3),
           ("6a", "2016", "Paris", 0.3), ("6b", "27 Mar 2015", "Eropa", 0.3), ("6d", "Mei 2026", "Eropa", 60 / FPS + 0.05)]
TAG = [(f"tag{n + 1}", r(S[s] + t0), r(S[SESUDAH[s]] - S[s] - t0 - 0.15), tgl, lok) for n, (s, tgl, lok, t0) in enumerate(TAGDATA)]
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

# 6a kartu kutipan penyelidik (BEA) saat narasi "tak ada pintu …", disorot stabilo pada "dari dua sisi"
KUT_A = r(wk("tak", dari=S["6a"]) - 0.15); KUT_B = r(S["6b"] - 0.1)
SOROT = r(wk("dua", dari=KUT_A) - 0.1)

# pil judul DIHAPUS (pemilik 2026-11-21: "hapus semua pil" — dobel dengan label tanggal); daftar lama disimpan. Pil judul per bagian (gaya acuan: frasa inti di atas layar; merah = momen berat). Bagian hook memakai judul MARET 2015.
PIL = [] and [("2a", "3a", "Kini: tak boleh sendirian", False), ("3a", "3c", "Dulu: pintu kokpit tipis", False),
       ("3c", "3d", "Awak dilatih menurut", False), ("3d", "4a", "11 September 2001", True),
       ("4a", "4d", "Pintu baru: dibuka dari dalam", False), ("4d", "5a", "Kode di luar, keputusan di dalam", False),
       ("5a", "5c", "Dibuat untuk bahaya dari luar", False), ("5c", "5g", "Kapten terkunci di luar", True),
       ("5g", "6a", "150 orang tewas", True), ("6a", "6c", "Bahaya dari dua sisi", False),
       ("6c", "7a", "Aturan dua orang", False), ("7a", None, "Pintu jaga luar, orang jaga dalam", False)]
pil_html, pil_js = [], []
for n, (s0, s1, teks_, merah) in enumerate(PIL, 1):
    a_ = r(S[s0] + 0.05); b_ = r((S[s1] if s1 else AKHIR) - 0.06)
    pil_html.append(f'    <div id="pil{n}" class="pilw clip" data-start="{a_}" data-duration="{r(b_ - a_)}" data-track-index="5"><div id="pil{n}i" class="pil{' merah' if merah else ''}" data-var-text="pil{n}">{html.escape(teks_)}</div></div>')
    pil_js.append(f'tl.fromTo("#pil{n}i", {{ opacity: 0, y: -14, scale: 0.92 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.25, ease: "back.out(2)" }}, {a_});')
    pil_js.append(f'tl.to("#pil{n}i", {{ opacity: 0, duration: 0.1 }}, {r(b_ - 0.11)});')

# kartu penjelas 5a: pintu menahan bahaya dari LUAR (panah merah membentur pintu)
DIA_A = r(S["5a"] + 0.25); DIA_B = r(S["5b"] - 0.1); DIA_HIT = r(wk("luar", dari=S["5a"] - 1) - 0.1)
# kartu penjelas 6c: satu orang → dua orang di kokpit
DUA_A = r(S["6c"] + 0.05); DUA_B = r(S["6d"] - 0.08); DUA_2 = r(max(DUA_A + 0.35, wk("dua", dari=S["6c"] - 1.2) + 0.05))
ORANG = ('<svg viewBox="0 0 60 90" width="{w}" height="{h}"><circle cx="30" cy="20" r="17" fill="{c}"/>'
         '<path d="M4 88 C4 52 14 42 30 42 C46 42 56 52 56 88 Z" fill="{c}"/></svg>')

label = f"""<template>
  <style>{FONT}
    #root {{ position: absolute; inset: 0; }}
    #root .hook {{ position: absolute; left: 0; top: 200px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800;
      font-size: 120px; line-height: 1.0; color: #ffffff; -webkit-text-stroke: 16px #17181c; paint-order: stroke fill; text-shadow: 0 10px 0 rgba(0, 0, 0, 0.35); }}
    #root .hook b {{ display: block; color: {KUNING}; font-size: 190px; margin-top: 10px; }}
    #root .tag {{ position: absolute; left: 124px; top: 0; width: 840px; height: 520px; overflow: visible; }}
    #root .ayun {{ position: absolute; left: 0; top: 0; width: 840px; height: 520px; transform-origin: 70px 0px; }}
    #root .tali {{ position: absolute; left: 68px; top: 0; width: 5px; height: 236px; background: #c8322a; border-radius: 3px; }}
    #root .kertas {{ position: absolute; left: 22px; top: 222px; padding: 30px 40px 26px 44px; background: #f4e7c9; border-radius: 14px 14px 18px 18px;
      box-shadow: 0 10px 0 rgba(60, 40, 20, 0.25), 0 18px 30px rgba(0, 0, 0, 0.3); border: 3px solid #d9c49a; white-space: nowrap; }}
    #root .lubang {{ position: absolute; left: 36px; top: 12px; width: 22px; height: 22px; border-radius: 50%; background: #3b2d22; border: 4px solid #c8322a; }}
    #root .tgl {{ font-family: "Fraunces"; font-weight: 900; font-size: 62px; line-height: 1.05; color: #2a2019; margin-top: 18px; }}
    #root .lok {{ display: flex; align-items: center; gap: 12px; margin-top: 8px; font-family: "Courier Prime"; font-weight: 700; font-size: 36px; color: #4a3a2c; }}
    #root .dok {{ position: absolute; left: 130px; top: 520px; width: 820px; height: 470px; overflow: visible; }}
    #root .dok .lembar {{ position: absolute; inset: 0; background: #fbf8f0; border-radius: 10px; box-shadow: 0 16px 0 rgba(0, 0, 0, 0.18), 0 26px 50px rgba(0, 0, 0, 0.35);
      padding: 44px 54px; box-sizing: border-box; }}
    #root .dok .kop {{ font-family: "Courier Prime"; font-weight: 700; font-size: 32px; color: #5a4a3a; letter-spacing: 2px; }}
    #root .dok .garis {{ height: 4px; background: #1D3557; margin: 14px 0 28px; }}
    #root .dok .isi {{ font-family: "Fraunces"; font-weight: 900; font-size: 60px; line-height: 1.22; color: #1D3557; }}
    #root .dok .kutip {{ background-image: linear-gradient({STABILO}, {STABILO}); background-repeat: no-repeat; background-position: 0 85%;
      background-size: 0% 70%; -webkit-box-decoration-break: clone; box-decoration-break: clone; padding: 0 4px; }}
    #root .pilw {{ position: absolute; left: 0; top: 150px; width: {W}px; height: 90px; text-align: center; overflow: visible; }}
    #root .pil {{ display: inline-block; padding: 12px 30px; border-radius: 40px; background: rgba(18, 22, 30, 0.86); color: {KUNING};
      font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 42px; line-height: 1.1; box-shadow: 0 6px 18px rgba(0, 0, 0, 0.35); white-space: nowrap; }}
    #root .pil.merah {{ background: #d23a2e; color: #ffffff; }}
    #root .kartu {{ position: absolute; left: 140px; top: 470px; width: 800px; height: 520px; overflow: visible; }}
    #root .kartu .papan {{ position: absolute; inset: 0; background: rgba(14, 18, 26, 0.9); border-radius: 30px; box-shadow: 0 20px 50px rgba(0, 0, 0, 0.45); }}
    #root .kartu .lab {{ position: absolute; top: 34px; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 40px; color: #cfd6e2; letter-spacing: 3px; }}
    #root .kartu .pintu {{ position: absolute; left: 375px; top: 110px; width: 50px; height: 330px; background: #9aa3ad; border-radius: 8px;
      box-shadow: inset -10px 0 0 #7a838d, 0 0 0 6px #d9dee4; }}
    #root .kartu .panah {{ position: absolute; left: 70px; top: 240px; width: 270px; height: 70px; }}
    #root .kartu .tahan {{ position: absolute; left: 300px; top: 205px; width: 140px; height: 140px; }}
    #root .kartu .orang {{ position: absolute; top: 200px; }}
    #root .akhir {{ position: absolute; left: 0; top: 150px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 100px;
      line-height: 1.1; -webkit-text-stroke: 13px #17181c; paint-order: stroke fill; text-shadow: 0 8px 0 rgba(0, 0, 0, 0.35); }}
    #root .akhir div {{ color: #ffffff; }}
    #root .akhir .dua {{ color: {KUNING}; margin-top: 26px; }}
  </style>
  <div id="root" data-composition-id="label" data-width="{W}" data-height="{H}">
    <div id="hook" class="hook clip" data-start="0" data-duration="{r(S["2a"] - 0.05)}" data-track-index="1"><div id="hooki"><span data-var-text="hook_bulan">MARET</span><b data-var-text="hook_tahun">2015</b></div></div>
{chr(10).join(lbl)}
    <div id="dok" class="dok clip" data-start="{KUT_A}" data-duration="{r(KUT_B - KUT_A)}" data-track-index="3"><div id="doki" class="lembar">
      <div class="kop" data-var-text="kutip_kop">LAPORAN PENYELIDIK · BEA</div><div class="garis"></div>
      <div class="isi">“Tak ada pintu yang bisa menahan bahaya <span id="dokst" class="kutip">dari dua sisi.</span>”</div>
    </div></div>
{chr(10).join(pil_html)}
    <div id="dia" class="kartu clip" data-start="{DIA_A}" data-duration="{r(DIA_B - DIA_A)}" data-track-index="4"><div id="diai" class="papan">
      <div class="lab" style="left: 70px;">LUAR</div><div class="lab" style="right: 70px; color: {KUNING};">KOKPIT</div>
      <div class="pintu"></div>
      <svg id="diap" class="panah" viewBox="0 0 270 70"><rect x="0" y="25" width="200" height="20" rx="10" fill="#e5483a"/><path d="M190 0 L270 35 L190 70 Z" fill="#e5483a"/></svg>
      <svg id="diat" class="tahan" viewBox="0 0 140 140"><circle cx="70" cy="70" r="60" fill="#2fb36b"/><path d="M40 72 L62 94 L102 48" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
    </div></div>
    <div id="dua" class="kartu clip" data-start="{DUA_A}" data-duration="{r(DUA_B - DUA_A)}" data-track-index="4"><div id="duai" class="papan">
      <div class="lab" style="left: 0; width: 800px; text-align: center; color: {KUNING};">DI KOKPIT</div>
      <div id="dua1" class="orang" style="left: 230px;">{ORANG.format(w=120, h=180, c="#cfd6e2")}</div>
      <div id="dua2" class="orang" style="left: 450px;">{ORANG.format(w=120, h=180, c=KUNING)}</div>
    </div></div>
    <div id="akhir" class="akhir clip" data-start="{AKHIR}" data-duration="{r(DUR - AKHIR)}" data-track-index="6">
      <div id="akhir1" data-var-text="akhir_1">Satu pintu,</div><div id="akhir2" class="dua" data-var-text="akhir_2">dua orang.</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hooki", {{ scale: 1.25, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "power3.out" }}, 0);
    tl.to("#hooki", {{ scale: 1.06, duration: 4.6, ease: "sine.inOut" }}, 0.25);
    tl.to("#hooki", {{ opacity: 0, y: -30, duration: 0.2, ease: "power2.in" }}, {r(S["2a"] - 0.27)});
    {(chr(10) + '    ').join(ljs)}
    tl.fromTo("#doki", {{ opacity: 0, y: 80, rotation: 4 }}, {{ opacity: 1, y: 0, rotation: -1.5, duration: 0.45, ease: "power3.out" }}, {KUT_A});
    tl.fromTo("#dokst", {{ backgroundSize: "0% 70%" }}, {{ backgroundSize: "100% 70%", duration: 0.6, ease: "power2.inOut" }}, {SOROT});
    tl.to("#doki", {{ opacity: 0, y: -40, duration: 0.2, ease: "power2.in" }}, {r(KUT_B - 0.22)});
    {(chr(10) + '    ').join(pil_js)}
    tl.fromTo("#diai", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "power3.out" }}, {DIA_A});
    tl.fromTo("#diap", {{ x: -160, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.45, ease: "power2.in" }}, {r(DIA_HIT - 0.45)});
    tl.to("#diap", {{ x: -40, duration: 0.25, ease: "power2.out" }}, {DIA_HIT});
    tl.fromTo("#diat", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.5)" }}, {r(DIA_HIT + 0.05)});
    tl.to("#diai", {{ opacity: 0, duration: 0.15 }}, {r(DIA_B - 0.17)});
    tl.fromTo("#duai", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "power3.out" }}, {DUA_A});
    tl.fromTo("#dua1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, {r(DUA_A + 0.1)});
    tl.fromTo("#dua2", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.6)" }}, {DUA_2});
    tl.to("#duai", {{ opacity: 0, duration: 0.12 }}, {r(DUA_B - 0.14)});
    tl.fromTo("#akhir1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {AKHIR});
    tl.fromTo("#akhir2", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }}, {r(AKHIR + 0.4)});
    window.__timelines["label"] = tl;
  </script>
</template>
"""

# ---------------- efek suara (CC0, library/sfx + hf-base) ----------------
# (id, file, mulai, durasi, potong-awal-berkas, volume, fade-in, fade-out) — tanpa musik, tanpa ducking (pemilik 2026-11-14)
# id berawalan "a_" = suasana tempat (masuk J-cut sebelum gambarnya). Waktu aksi = frame di ../3d/set_*.py (frame a = awal shot).
URUT = [s["id"] for s in PLAN["shots"]]
UJUNG = lambda sh: S[URUT[URUT.index(sh) + 1]] if URUT.index(sh) + 1 < len(URUT) else DUR
NF = lambda sh: int(round((UJUNG(sh) - S[sh]) * FPS))           # jumlah frame shot
SPAN = lambda sh: r(UJUNG(sh) - S[sh])
MESIN, AC, KULKAS, THUNK, KLIK = "low-rumble-fs638914.mp3", "vending-hum-fs261136.mp3", "fridge-hum-fs426885.mp3", "thunk.mp3", "light-switch-fs390327.mp3"
DESIS, KETIK, DING, RADIO = "gas-hiss-fs575261.mp3", "tablet-tap-fs496456.mp3", "elevator-ding-fs119448.mp3", "radio-beep-fs369867.mp3"
GUMAM, TROLI, PINTU_M = "airport-crowd-light-fs453712.mp3", "rolling-suitcase-fs423705.mp3", "car-door-close-fs500194.mp3"
JET, ANGIN, HUJAN, KERTAS = "plane-landing-fs383068.mp3", "wind-gusty-fs454369.mp3", "rain-window-fs342901.mp3", "page-turn-fs136778.mp3"


def pukulan(t0, t1, tiap, rel0=0):
    """Waktu benturan kepalan (set_A.gedor: pose maju f, dur 3 → benturan ±f+3; jarak tiap + (k % 2))."""
    out, f, k = [], rel0, 0
    while f + tiap < t1:
        out.append(r(t0 + (f + 3) / FPS)); f += tiap + (k % 2); k += 1
    return out


def kabin(sh, ms=0.0, v=1.0, dari=None):
    """Suasana kabin pesawat: dengung mesin + AC + gumam penumpang."""
    a = S[sh] if dari is None else dari; d = r(UJUNG(sh) - a)
    return [(f"a_mesin{sh}", MESIN, a, d, ms, r(0.22 * v), 0.05, 0.05), (f"a_ac{sh}", AC, a, d, ms + 2.0, r(0.07 * v), 0.05, 0.05),
            (f"a_gumam{sh}", GUMAM, a, d, ms + 4.0, r(0.07 * v), 0.05, 0.05)]


def kokpit(sh, v=1.0):
    return [(f"a_mesin{sh}", MESIN, S[sh], SPAN(sh), 3.0, r(0.2 * v), 0.05, 0.05), (f"a_kokpit{sh}", KULKAS, S[sh], SPAN(sh), 2.0, r(0.06 * v), 0.05, 0.05)]


G1A = pukulan(S["1a"], NF("1a") + 1, 8, rel0=1)
T_KETUK, T_GEDOR = wk("mengetuk", dari=S["5e"]), wk("menggedor", dari=S["5e"])
K5E = pukulan(T_KETUK, (T_GEDOR - T_KETUK) * FPS, 10) ; G5E = pukulan(T_GEDOR, (UJUNG("5e") - T_GEDOR) * FPS + 2, 7)
T_TEKAN4E = r(wk("menekan", dari=S["4e"])); T_SAKELAR4F = r(wk("dibuka", dari=S["4f"])); T_KUNCI5D = r(wk("mengunci", dari=S["5d"]))
T_TUTUP7A = fr("7a", min(NF("7a") - 1 - 18, 112) + 16)

SFX = [
    # 1a kapten menggedor SEJAK DTK 0 (Tes A): benturan logam tumpul, dengung mesin, desis udara kabin
    ("a_mesin1a", MESIN, 0.0, SPAN("1a") + SPAN("1b"), 0.0, 0.3, 0, 0.05),
    ("a_desis1a", DESIS, 0.0, SPAN("1a") + SPAN("1b"), 2.0, 0.04, 0, 0.1),
    ("a_ac1a", AC, 0.0, SPAN("1a") + SPAN("1b"), 0.0, 0.06, 0, 0.05),
] + [(f"s_gedor1a_{k + 1}", THUNK, t, 0.45, 0.0, r(0.5 - 0.05 * (k % 2)), 0, 0.1) for k, t in enumerate(G1A)] + [
    (f"s_getar1a_{k + 1}", "window-rattle-fs104347.mp3", r(t + 0.02), 0.35, 0.5, 0.08, 0, 0.15) for k, t in enumerate(G1A[::2])] + [
    # 1b papan tombol: ketik kode 2× (set_A raih a+4+6, a+30+5), lampu tetap merah; ketukan teredam di balik pintu
    ("s_ketik1b_1", KETIK, fr("1b", 10), 0.3, 0.0, 0.3, 0, 0.05), ("s_ketik1b_2", KETIK, fr("1b", 35), 0.3, 0.0, 0.3, 0, 0.05),
    ("s_tolak1b", "beep-warning-fs467882.mp3", fr("1b", 40), 0.5, 0.0, 0.06, 0, 0.15),
] + [(f"s_ketuk1b_{k + 1}", THUNK, r(S["1b"] + 0.9 + 0.55 * k), 0.35, 0.0, 0.14, 0, 0.1) for k in range(3)] + [
    # 2a kabin masa kini siang: mesin, AC, gumam, ding sabuk, troli
] + kabin("2a") + [
    ("s_ding2a", DING, r(S["2a"] + 0.4), 1.5, 0.0, 0.14, 0, 0.4),
    ("s_troli2a", TROLI, r(S["2a"] + 1.2), 2.6, 1.0, 0.05, 0.3, 0.5),
    # 2b kokpit: dengung, radio samar, kursi lipat dibuka (a+48), pintu menutup (a+40→a+58) thunk
] + kokpit("2b") + [
    ("s_radio2b", RADIO, r(S["2b"] + 0.3), 0.8, 0.0, 0.06, 0, 0.2),
    ("s_kursi2b", KLIK, fr("2b", 48), 0.3, 0.0, 0.25, 0, 0.08),
    ("s_pintu2b", PINTU_M, r(fr("2b", 58) - 0.08), 0.8, 0.0, 0.22, 0, 0.3),
    # 3a kokpit 1990-an sore: mesin tua, radio berderak, cangkir
    ("a_mesin3a", MESIN, S["3a"], SPAN("3a") + SPAN("3b"), 6.0, 0.24, 0.05, 0.05),
    ("a_radio3a", "crt-tv-buzz-fs637870.mp3", S["3a"], SPAN("3a"), 1.0, 0.035, 0.05, 0.05),
    ("s_cangkir3a", "teacup-taps-fs764773.mp3", r(S["3a"] + 0.5), 2.0, 0.0, 0.16, 0.05, 0.4),
    # 3b pintu tipis: kunci bergemerincing, ketukan kayu ringan ×3 (set_D a+10+k·9), daun bergoyang
    ("s_kunci3b", "chain-rattle-fs401621.mp3", r(S["3b"] + 0.05), 0.9, 0.5, 0.1, 0, 0.3),
] + [(f"s_ketuk3b_{k + 1}", "footsteps-wood-fs557199.mp3", fr("3b", 10 + k * 9 + 3), 0.22, 1.0, 0.22, 0, 0.06) for k in range(3)] + [
    # 3c ruang pelatihan: proyektor, ruang, kapur
    ("a_proyektor3c", "film-projector-fs569167.mp3", S["3c"], SPAN("3c"), 2.0, 0.1, 0.05, 0.05),
    ("a_ruang3c", "room-tone-office-fs135097.mp3", S["3c"], SPAN("3c"), 3.0, 0.2, 0.05, 0.05),
    ("s_kapur3c", "marker-writing-fs153143.mp3", r(S["3c"] + 0.8), 2.2, 0.0, 0.08, 0.2, 0.5),
    # 3d ruang tamu pagi: dengung TV tabung, jam; hening ±0,7 dtk di ujung shot
    ("a_tv3d", "crt-tv-hum-fs824864.mp3", S["3d"], r(SPAN("3d") - 0.7), 1.0, 0.1, 0.05, 0.6),
    ("a_jam3d", "clock-tick-fs154906.mp3", S["3d"], r(SPAN("3d") - 0.7), 1.0, 0.08, 0.05, 0.6),
    ("a_rumah3d", "room-tone-apartment-night-fs635732.mp3", S["3d"], r(SPAN("3d") - 0.7), 2.0, 0.14, 0.05, 0.6),
    # 4a hanggar malam: gemuruh ruang besar, las mendesis, bor, dentang logam
    ("a_hanggar4a", MESIN, S["4a"], SPAN("4a"), 12.0, 0.18, 0.05, 0.05),
    ("a_las4a", DESIS, S["4a"], SPAN("4a"), 6.0, 0.12, 0.05, 0.05),
    ("s_bor4a", "drill-screw-fs244242.mp3", r(S["4a"] + 0.6), 1.4, 0.0, 0.12, 0.05, 0.3),
    ("s_dentang4a", "bottle-hit-fs693091.mp3", r(S["4a"] + 2.3), 0.5, 0.0, 0.1, 0, 0.2),
    # 4b maket di meja: studio sunyi, baut klak ×3 (set_H a+15+k·4), figur memukul ×3 (a+50+k·18) — pintu tak bergerak
    ("a_studio4b", "room-tone-office-fs135097.mp3", S["4b"], SPAN("4b"), 12.0, 0.2, 0.05, 0.05),
] + [(f"s_baut4b_{k + 1}", KLIK, fr("4b", 15 + k * 4 + 3), 0.25, 0.0, 0.3, 0, 0.06) for k in range(3)] + [
    (f"s_pukul4b_{k + 1}", THUNK, fr("4b", 50 + k * 18 + 3), 0.3, 0.0, 0.16, 0, 0.08) for k in range(3)] + [
    # 4c apron senja: angin, deru jet jauh
    ("a_angin4c", ANGIN, S["4c"], SPAN("4c"), 2.0, 0.14, 0.05, 0.05),
    ("a_jet4c", JET, S["4c"], SPAN("4c"), 4.0, 0.1, 0.05, 0.05),
    ("s_mobil4c", "beep-warning-fs467882.mp3", r(S["4c"] + 3.0), 0.6, 0.0, 0.03, 0.05, 0.2),
] + kabin("4d", v=0.9) + kabin("4e", ms=6.0, v=0.7) + [
    # 4e pramugari menekan kode: ketik, bel kecil di kokpit
    ("s_ketik4e", KETIK, r(T_TEKAN4E + 0.05), 0.3, 0.0, 0.3, 0, 0.05),
    ("s_bel4e", DING, r(T_TEKAN4E + 4 / FPS + 0.1), 1.2, 0.0, 0.1, 0, 0.4),
] + kokpit("4f") + [
    ("s_sakelar4f", KLIK, r(T_SAKELAR4F + 0.08), 0.3, 0.0, 0.4, 0, 0.06),
    ("s_desis4f", DESIS, r(T_SAKELAR4F + 0.2), 0.8, 0.0, 0.08, 0.05, 0.4),
] + kabin("5a") + [
    ("s_troli5a", TROLI, r(S["5a"] + 0.4), 3.0, 4.0, 0.06, 0.3, 0.5),
    # 5b Barcelona pagi: deru jet lepas landas, burung, angin
    ("a_jet5b", JET, S["5b"], SPAN("5b"), 0.0, 0.34, 0.05, 0.3),
    ("a_burung5b", "birds-morning-fs117660.mp3", S["5b"], SPAN("5b"), 2.0, 0.12, 0.05, 0.05),
    ("a_angin5b", ANGIN, S["5b"], SPAN("5b"), 8.0, 0.08, 0.05, 0.05),
] + kabin("5c", ms=8.0) + [
    # 5c kapten keluar, pintu menutup (set_A a+42..+54) thunk + kunci klik
    ("s_pintu5c", PINTU_M, r(fr("5c", 54) - 0.08), 0.8, 0.0, 0.22, 0, 0.3),
    ("s_kunci5c", KLIK, r(fr("5c", 54) + 0.15), 0.25, 0.0, 0.2, 0, 0.06),
    # 5d kokpit redup: hanya mesin + klik sakelar LOCK, TANPA suara manusia
    ("a_mesin5d", MESIN, S["5d"], SPAN("5d"), 9.0, 0.24, 0.05, 0.05),
    ("s_sakelar5d", KLIK, r(T_KUNCI5D + 0.1), 0.3, 0.0, 0.45, 0, 0.06),
] + kabin("5e", ms=10.0) + [
    (f"s_ketuk5e_{k + 1}", THUNK, t, 0.3, 0.0, 0.18, 0, 0.08) for k, t in enumerate(K5E)] + [
    (f"s_gedor5e_{k + 1}", THUNK, t, 0.45, 0.0, r(0.5 - 0.05 * (k % 2)), 0, 0.1) for k, t in enumerate(G5E)] + [
    ("s_ketik5e", KETIK, r(wk("menekan", dari=S["5e"] - 1.5) + 0.05), 0.3, 0.0, 0.26, 0, 0.05),
] + kabin("5f", ms=14.0, v=0.8) + [
    # 5g Alpen: angin gunung, gema jet menjauh → hening ±0,6 dtk di ujung
    ("a_angin5g", "wind-howl-fs331527.mp3", S["5g"], r(SPAN("5g") - 0.6), 2.0, 0.16, 0.05, 0.6),
    ("a_jet5g", JET, S["5g"], r(fr("5g", 40) - S["5g"]), 10.0, 0.16, 0.05, 0.15),     # pesawat menukik (set_K: hilang a+40)
    ("s_dentum5g", "distant-explosion-fs275196.mp3", fr("5g", 41), r(SPAN("5g") - 41 / FPS - 0.3), 0.0, 0.4, 0, 0.6),
    ("s_api5g", "fire-crackling-fs181563.mp3", fr("5g", 44), r(SPAN("5g") - 44 / FPS - 0.6), 2.0, 0.08, 0.2, 0.4),
    # 6a meja penyelidik malam: hujan tipis di jendela, pena, kertas
    ("a_hujan6a", HUJAN, S["6a"], SPAN("6a"), 2.0, 0.12, 0.05, 0.05),
    ("s_pena6a", "pencil-writing-fs461702.mp3", fr("6a", 15), 2.6, 0.0, 0.16, 0.1, 0.4),
    ("s_kertas6a", KERTAS, r(KUT_A + 0.05), 0.9, 0.0, 0.2, 0, 0.3),
    # 6b kantor badan penerbangan: hujan, ketikan, ruang kantor
    ("a_hujan6b", HUJAN, S["6b"], SPAN("6b"), 8.0, 0.1, 0.05, 0.05),
    ("a_kantor6b", "room-tone-office2-fs203305.mp3", S["6b"], SPAN("6b"), 5.0, 0.2, 0.05, 0.05),
    ("s_ketik6b", "keyboard-typing-fs361639.mp3", r(S["6b"] + 0.3), 3.6, 1.0, 0.12, 0.1, 0.4),
] + kokpit("6c") + [
    ("s_radio6c", RADIO, r(S["6c"] + 0.6), 0.8, 0.0, 0.05, 0, 0.2),
    # 6d kalender berganti (set_M a+30, a+60), dokumen diletakkan (a+79), jam berdetak
    ("a_jam6d", "clock-tick-fs154906.mp3", S["6d"], SPAN("6d"), 4.0, 0.14, 0.05, 0.05),
    ("a_kantor6d", "room-tone-office2-fs203305.mp3", S["6d"], SPAN("6d"), 15.0, 0.14, 0.05, 0.05),
    ("s_kal6d_1", KERTAS, r(fr("6d", 30) - 0.1), 0.7, 0.0, 0.24, 0, 0.2),
    ("s_kal6d_2", KERTAS, r(fr("6d", 60) - 0.1), 0.7, 0.0, 0.24, 0, 0.2),
    ("s_dok6d", "paper-rustle-fs171325.mp3", fr("6d", 77), 1.0, 1.0, 0.18, 0.05, 0.3),
] + kabin("7a", ms=20.0) + [
    ("s_ding7a", DING, r(S["7a"] + 0.3), 1.5, 0.0, 0.12, 0, 0.4),
    ("s_pintu7a", PINTU_M, r(T_TUTUP7A - 0.08), 0.8, 0.0, 0.22, 0, 0.3),
    # 7b papan tombol hijau → merah (a + 1,4 dtk): klik kunci; dengung memudar sampai akhir
    ("a_mesin7b", MESIN, S["7b"], r(DUR - S["7b"]), 30.0, 0.2, 0.05, 1.6),
    ("a_ac7b", AC, S["7b"], r(DUR - S["7b"]), 20.0, 0.06, 0.05, 1.6),
    ("s_kunci7b", KLIK, r(fr("7b", int(1.4 * FPS)) + 0.02), 0.25, 0.0, 0.35, 0, 0.06),
]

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
    <title>Terkunci di Luar — Jarum Sejarah S009</title>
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
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-fps="{FPS}" data-width="{W}" data-height="{H}">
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
print("frasa:", len(grup), "| efek suara:", len(SFX), "| durasi:", DUR, "| teks akhir:", AKHIR, "| kutipan:", KUT_A, KUT_B)
for g in grup:
    print(f'  {g[0]["_awal"]:6.2f}–{g[0]["_akhir"]:6.2f}  ' + " ".join(w["teks"] for w in g))

# cek sintaks JS (2026-11-15: komentar Python "#" bocor ke label.html mematikan seluruh timeline; `hyperframes check` tidak menangkapnya)
if shutil.which("node"):
    cek = ("const fs=require('fs');let n=0;for(const f of process.argv.slice(1)){for(const m of fs.readFileSync(f,'utf8').matchAll(/<script>([\\s\\S]*?)<\\/script>/g))"
           "{try{new Function(m[1])}catch(e){console.log('GALAT JS',f,e.message);n++}}};process.exit(n?1:0)")
    fs_ = [os.path.join(HERE, x) for x in ("index.html", "compositions/teks.html", "compositions/label.html")]
    if subprocess.run(["node", "-e", cek] + fs_).returncode: raise SystemExit("rakit: ada galat sintaks JS")
    print("JS: sintaks OK")
