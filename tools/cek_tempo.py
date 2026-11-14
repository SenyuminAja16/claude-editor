#!/usr/bin/env python3
"""Ukur TEMPO & PERPINDAHAN video panjang per menit (dibuat dari ulasan pemilik 2026-11-13: narasi terlalu cepat,
"loh dah ganti waktu lagi", pindah tempat tanpa transisi). Batas dibaca dari <channel>/suara.json → patokan_panjang
(TITIK AWAL dari satu video; evaluasi ulang setelah 3 video panjang). Nilai di bawah hanya cadangan.

  python3 -I tools/cek_tempo.py <folder-video>            # sesudah storyboard: narasi + shot
  python3 -I tools/cek_tempo.py <folder-video> --narasi   # sesudah TTS saja (dipanggil otomatis oleh narasi.py)

Membaca audio/narasi/timing.json + narasi.wav (+ shots-rencana.json). Per menit: kata/mnt, detik jeda (hening ≥0,25 dtk
di narasi.wav), jumlah shot & rata-rata panjang, ganti tempat, ganti tempat tanpa transisi (tempat = kolom shot "tempat" bila ada, selain itu set). Patokan (gaya-tutur.md, gaya-visual.md):
  keseluruhan 112–122 kata/mnt · tiap menit ≤135 kata/mnt dan ≥12 dtk jeda · ganti tempat ≤2,5/mnt rata-rata ·
  tidak bolak-balik A→B→A dalam 30 dtk · tiap ganti tempat & tiap adegan `pindah` punya transisi (shot.transisi) ·
  rata-rata shot ≥4,5 dtk per menit. Acuan pas: menit 7 Krakatau v1 = 118 kata/mnt, ±17 dtk jeda, shot 6,7 dtk.
  Batas per menit ikut `Tempo:` bagian naskah (timing.json adegan.tempo) — suara.json patokan_panjang.per_menit.
Hasil peringatan saja (exit 0), kecuali file tidak ada.

SHORT (meta.json series "short", atau naskah tabel beat): patokan video panjang TIDAK dipakai. Dinilai dengan suara.json →
short.patokan (kata/mnt keseluruhan, durasi narasi, jeda terpanjang di tengah) dan tabel per 10 dtk. Short memang rapat.
"""
import argparse, json, pathlib, re, subprocess, sys


def tempat(s):
    return s.get("tempat") or s["set"]     # sama dengan tools/rencana_shot.tempat


# tempo bagian → (maks kata/mnt, min jeda dtk/mnt, min rata-rata shot dtk). Rapat = ketegangan, lega = sesudah puncak / penutup.
CADANGAN = {"kata_per_menit": [108, 125], "pindah_per_menit": 2.5, "bolak_balik_shot_dtk": 30,
            "per_menit": {"rapat": [135, 10, 3.5], "sedang": [135, 12, 4.5], "lega": [122, 15, 5.5]}}


def patokan(v):
    for d in [v.resolve(), *v.resolve().parents]:
        if (d / "suara.json").exists():
            return {**CADANGAN, **json.loads((d / "suara.json").read_text()).get("patokan_panjang", {})}
    return CADANGAN


def is_short(v):
    try:
        if json.loads((v / "meta.json").read_text()).get("series") in ("short", "shorts"): return True
    except (OSError, ValueError): pass
    sc = v / "script.id.md"
    return sc.exists() and re.search(r"^\|\s*#\s*\|.*\|\s*Narasi\s*\|", sc.read_text(), re.M) is not None


CADANGAN_SHORT = {"kata_per_menit": [125, 165], "durasi_narasi_dtk": [40, 55], "batas_video_dtk": 60, "jeda_terpanjang_dtk": 1.2}


def patokan_short(v):
    for d in [v.resolve(), *v.resolve().parents]:
        if (d / "suara.json").exists():
            return {**CADANGAN_SHORT, **json.loads((d / "suara.json").read_text()).get("short", {}).get("patokan", {})}
    return CADANGAN_SHORT


def cek_short(v, t, sil):
    P = patokan_short(v); lo, hi = P["kata_per_menit"]; d0, d1 = P["durasi_narasi_dtk"]
    dur = t["durasi"]; kata = [w["mulai"] for w in t["kata"]]; per = []
    print(f"SHORT — patokan suara.json short.patokan: {lo}–{hi} kata/mnt, narasi {d0}–{d1} dtk, jeda tengah ≤{P['jeda_terpanjang_dtk']} dtk")
    print(f"{'dtk':>7} {'kata/mnt':>8} {'jeda dtk':>8}")
    for a in range(0, int(dur) + 1, 10):
        b = min(a + 10, dur)
        if b - a < 3: continue
        n = sum(a <= k < b for k in kata); j = sum(max(0, min(y, b) - max(x, a)) for x, y in sil)
        print(f"{a:>3}–{b:<3.0f} {n / (b - a) * 60:>8.0f} {j:>8.1f}")
    w = len(kata) / dur * 60; bicara = dur - sum(min(y, dur) - x for x, y in sil)
    print(f"\nKESELURUHAN narasi {dur:.1f} dtk: {w:.0f} kata/mnt, saat bicara {len(kata) / max(bicara, 1) * 60:.0f} kata/mnt, "
          f"jeda {sum(min(y, dur) - x for x, y in sil):.1f} dtk")
    if w > hi: per.append(f"{w:.0f} kata/mnt > {hi} (terlalu cepat untuk dicerna)")
    if w < lo: per.append(f"{w:.0f} kata/mnt < {lo} (Short kendor)")
    if dur < d0: per.append(f"narasi {dur:.1f} dtk < {d0}")
    if dur > d1: per.append(f"narasi {dur:.1f} dtk > {d1} (batas video {P['batas_video_dtk']} dtk)")
    awal = kata[0] if kata else 0; akhir = t["kata"][-1]["selesai"] if kata else dur
    for x, y in sil:
        if x > awal + 0.1 and y < akhir - 0.1 and y - x > P["jeda_terpanjang_dtk"]:
            per.append(f"jeda {y - x:.1f} dtk di {x:.1f} dtk (> {P['jeda_terpanjang_dtk']}; sengaja? bila tidak, Short terasa kendor)")
    print("\nPERINGATAN:" if per else "\nTidak ada peringatan.")
    for p in per: print("  ⚠", p)


def hening(wav, db=-35, d=0.25):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(wav), "-af", f"silencedetect=n={db}dB:d={d}", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    a = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r)]
    b = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    return list(zip(a, b + [None] * (len(a) - len(b))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--narasi", action="store_true", help="tanpa shot (sesudah TTS)")
    ap.add_argument("--geser", type=float, default=0.0, help="detik narasi mulai di video (default 0)")
    o = ap.parse_args()
    v = pathlib.Path(o.video)
    tj = v / "audio/narasi/timing.json"; wav = v / "audio/narasi/narasi.wav"
    if not tj.exists(): sys.exit(f"tidak ada {tj}")
    t = json.loads(tj.read_text()); dur = t["durasi"]; g = o.geser
    P = patokan(v); BATAS = P["per_menit"]; lo, hi = P["kata_per_menit"]; pm = P["pindah_per_menit"]; bb = P["bolak_balik_shot_dtk"]
    kata = [w["mulai"] + g for w in t["kata"]]
    sil = [(max(0, a + g), (b if b is not None else dur) + g) for a, b in hening(wav)] if wav.exists() else []
    if is_short(v):
        return cek_short(v, t, sil)
    shots = None
    if not o.narasi and (v / "shots-rencana.json").exists():
        shots = json.loads((v / "shots-rencana.json").read_text())["shots"]
    akhir = max(dur + g, shots[-1]["selesai"] if shots else 0)
    nm = int(akhir // 60) + (1 if akhir % 60 > 5 else 0)
    peringatan = []
    adg = [(s["mulai"] + g, s.get("tempo", "sedang")) for s in t["adegan"]]
    def tempo_menit(a, b):
        hit = {}
        for k, (m0, tp) in enumerate(adg):
            m1 = adg[k + 1][0] if k + 1 < len(adg) else dur + g
            hit[tp] = hit.get(tp, 0) + max(0, min(m1, b) - max(m0, a))
        return max(hit, key=hit.get) if hit else "sedang"
    print(f"{'menit':>5} {'tempo':>6} {'kata/mnt':>8} {'jeda dtk':>8}" + (f" {'shot':>4} {'rata dtk':>8} {'ganti tmp':>9} {'tanpa trans':>11}" if shots else ""))
    for m in range(nm):
        a, b = m * 60, min((m + 1) * 60, akhir); lebar = b - a
        if lebar <= 0: continue
        n = sum(a <= k < b for k in kata)
        nar_b = min(b, dur + g)
        j = sum(max(0, min(y, nar_b) - max(x, a)) for x, y in sil)
        wpm = n / lebar * 60; jpm = j / lebar * 60 if lebar else 0
        tp = tempo_menit(a, b); mx, mj, ms = BATAS.get(tp, BATAS["sedang"])
        baris = f"{m:>5} {tp:>6} {wpm:>8.0f} {jpm:>8.1f}"
        if lebar >= 30 and nar_b - a >= 30:
            if wpm > mx: peringatan.append(f"menit {m} ({tp}): {wpm:.0f} kata/mnt > {mx}")
            if jpm < mj: peringatan.append(f"menit {m} ({tp}): jeda {jpm:.1f} dtk/mnt < {mj} (terasa terburu-buru)")
        if shots:
            di = [s for s in shots if a <= s["mulai"] < b]
            gs = [s for k, s in enumerate(shots) if k and a <= s["mulai"] < b and tempat(s) != tempat(shots[k - 1])]
            tt = [s for s in gs if not s.get("transisi")]
            rata = sum(min(s["selesai"], b) - s["mulai"] for s in di) / len(di) if di else 0
            baris += f" {len(di):>4} {rata:>8.1f} {len(gs):>9} {len(tt):>11}"
            if di and rata < ms and lebar >= 30: peringatan.append(f"menit {m} ({tp}): rata-rata shot {rata:.1f} dtk < {ms} (terlalu cepat)")
        print(baris)
    n_all = len(kata); bicara = dur - sum(min(y, dur + g) - x for x, y in sil)
    print(f"\nKESELURUHAN narasi {dur / 60:.1f} mnt: {n_all / dur * 60:.0f} kata/mnt (target 112–122), "
          f"jeda {sum(y - x for x, y in sil) / dur * 60:.1f} dtk/mnt, saat bicara {n_all / max(bicara, 1) * 60:.0f} kata/mnt")
    w = n_all / dur * 60
    if w > hi: peringatan.insert(0, f"keseluruhan {w:.0f} kata/mnt > {hi} (terburu-buru)")
    if w < lo: peringatan.insert(0, f"keseluruhan {w:.0f} kata/mnt < {lo} (mulai lambat)")
    pindah = [s for s in t["adegan"] if s.get("pindah")]
    if shots:
        gs = [(k, s) for k, s in enumerate(shots) if k and tempat(s) != tempat(shots[k - 1])]
        print(f"ganti tempat: {len(gs)} ({len(gs) / (akhir / 60):.1f}/mnt, batas {pm}) · {sum(1 for _, s in gs if not s.get('transisi'))} tanpa transisi")
        if len(gs) / (akhir / 60) > pm: peringatan.append(f"ganti tempat {len(gs) / (akhir / 60):.1f}/mnt > {pm}: kelompokkan adegan per tempat")
        for k in range(2, len(shots)):
            x, y, z = tempat(shots[k - 2]), tempat(shots[k - 1]), tempat(shots[k])
            if x == z != y and shots[k]["mulai"] - shots[k - 1]["mulai"] < bb:
                peringatan.append(f"{shots[k]['mulai'] // 60:.0f}:{shots[k]['mulai'] % 60:04.1f} bolak-balik set {x}→{y}→{z} "
                                  f"({shots[k - 1]['id']} hanya {shots[k]['mulai'] - shots[k - 1]['mulai']:.1f} dtk)")
        tanpa = [s for _, s in gs if not s.get("transisi")]
        if tanpa:
            peringatan.append(f"{len(tanpa)} ganti tempat tanpa transisi: " + ", ".join(
                f"{s['id']}@{s['mulai'] // 60:.0f}:{s['mulai'] % 60:02.0f}" for s in tanpa[:12]) + (" …" if len(tanpa) > 12 else ""))
        for p in pindah:
            mulai = p["mulai"] + g
            dekat = [s for s in shots if abs(s["mulai"] - mulai) <= 2.5 and s.get("transisi")]
            if not dekat:
                peringatan.append(f"adegan pindah \"{p['pindah']}\" @{mulai // 60:.0f}:{mulai % 60:02.0f} tanpa shot bertransisi (±2,5 dtk)")
    print(f"adegan pindah (naskah): {len(pindah)}")
    print("\nPERINGATAN:" if peringatan else "\nTidak ada peringatan.")
    for p in peringatan: print("  ⚠", p)


if __name__ == "__main__":
    main()
