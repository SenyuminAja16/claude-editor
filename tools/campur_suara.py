#!/usr/bin/env python3
"""Cek campuran suara tanpa render (lonjakan: narasi vs efek), plus ducking OPSIONAL. Keduanya BUKAN langkah wajib (pemilik 2026-11-14):
dipakai hanya bila terdengar efek menutupi kata narasi.

KEPUTUSAN PEMILIK 2026-11-14 (dengar A/B menit 4–6 Krakatau): "bagus yang sebelum, efeknya kerasa" → DEFAULT TANPA DUCKING.
Efek & suasana main penuh; lonjakan "karena efek" dari `cek` = daftar titik untuk DIDENGAR, bukan untuk diturunkan otomatis.
Turunkan volume satu klip hanya bila memang menutupi kata narasi. Ducking di bawah hanya dipakai bila pemilik memintanya.

Pelajaran Krakatau v1 (2026-11-14): qa_render menemukan 144 "lonjakan" — 98 dari suku kata Finn sendiri (wajar), 46 karena
efek/suasana bertumpuk di atas narasi yang sedang keras (mis. 287 dtk: narasi −4,8 dBFS + gempa + air deras = −1,0).
Volume tetap per klip tidak bisa memperbaikinya tanpa membuat efek hilang di jeda; yang benar = ducking: efek/suasana turun
saat narasi bicara, kembali penuh di jeda (gaya-visual.md "Suara": narasi paling jelas, efek boleh menonjol sesaat).

Bila diminta, di composition/rakit.py (Krakatau: DUCKING = False):
    from campur_suara import rentang_bicara, atribut_duck
    BICARA = rentang_bicara(timing_json)
    ... f'<audio ... {atribut_duck(mulai, durasi, BICARA, efek=cid.startswith("e_"))} ...>'   # data-automation (HyperFrames)

Hasil pada Krakatau v1: lonjakan karena efek 52 → ±18. Sisanya hampir semua gemuruh/dentum frekuensi rendah yang menumpuk
pada PUNCAK SAMPEL suku kata narasi (+2–3 dB di angka puncak, padahal efeknya 13 dB di bawah narasi) — tidak terdengar sebagai
lonjakan. Dengarkan titik yang tersisa; jangan menurunkan efek terus demi angka.

Cek (tanpa render HyperFrames; campuran offline numpy, selisih dengan render nyata v1: median 0,03 dB, p10–p90 −0,07…+0,21 dB):
    uv run --with numpy python3 tools/campur_suara.py cek <composition/index.html> [--wav keluar.wav]   # numpy tidak ada di python sistem
"""
import argparse, json, html, math, os, re, subprocess, sys

DUCK = 0.6        # suasana: −4,4 dB saat narasi bicara
DUCK_EFEK = 0.5   # efek: −6 dB saat narasi bicara (di jeda tetap penuh: momen besar sebaiknya jatuh di jeda/hening)
SERANG, LEPAS = 0.15, 0.4
GABUNG = 0.5      # celah antar-kata < 0,5 dtk = masih bicara


def rentang_bicara(timing_json, geser=0.0, gabung=GABUNG):
    kata = json.load(open(timing_json, encoding="utf-8"))["kata"]
    sp = []
    for w in kata:
        a, b = w["mulai"] + geser, w["selesai"] + geser
        if sp and a - sp[-1][1] < gabung: sp[-1][1] = max(sp[-1][1], b)
        else: sp.append([a, b])
    return sp


def lajur_duck(mulai, durasi, bicara, duck=DUCK, serang=SERANG, lepas=LEPAS, maks=512):
    """Titik volume lokal-klip [(t, v)] atau None bila klip tidak bertemu narasi."""
    akhir = mulai + durasi
    sp = [(max(a, mulai - lepas), min(b, akhir)) for a, b in bicara if b > mulai - lepas and a < akhir]
    if not sp: return None
    pt = [(0.0, 1.0)]
    def tambah(t, v):
        t = round(min(max(t, 0.0), durasi), 3)
        if t > pt[-1][0]: pt.append((t, v))
        elif t == pt[-1][0]: pt[-1] = (t, v)
    for a, b in sp:
        ta, tb = a - mulai, b - mulai
        if ta <= 0 and pt == [(0.0, 1.0)]: pt[0] = (0.0, duck)   # klip mulai di tengah kalimat
        else: tambah(ta, pt[-1][1]); tambah(ta + serang, duck)
        tambah(tb, duck); tambah(tb + lepas, 1.0)
    if len(pt) > maks:
        return lajur_duck(mulai, durasi, gabung_ulang(bicara), duck, serang, lepas, maks)
    return pt


def gabung_ulang(bicara, celah=1.0):
    out = []
    for a, b in bicara:
        if out and a - out[-1][1] < celah: out[-1][1] = b
        else: out.append([a, b])
    return out


def atribut_duck(mulai, durasi, bicara, efek=False, **kw):
    kw.setdefault("duck", DUCK_EFEK if efek else DUCK)
    pt = lajur_duck(mulai, durasi, bicara, **kw)
    if not pt: return ""
    j = json.dumps({"version": 1, "lanes": [{"target": "volume", "points": [{"t": t, "v": v} for t, v in pt]}]}, separators=(",", ":"))
    return f'data-automation="{html.escape(j, quote=True)}"'


# ------------------------------------------------------------------ cek: campuran offline
def _baca(path, ms=0.0, dur=None, sr=48000):
    import numpy as np
    # mono diduplikasi ke dua kanal TANPA −3 dB (seperti Web Audio/HyperFrames; "-ac 2" ffmpeg menurunkan mono 3 dB)
    ch = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", path],
                            capture_output=True, text=True).stdout.strip().strip(",").split(",")[0] or 2)
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{ms:.3f}"] + (["-t", f"{dur:.3f}"] if dur else []) + [
        "-i", path, "-vn", "-ac", "1" if ch == 1 else "2", "-ar", str(sr), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, dtype=np.float32)
    return np.repeat(x[:, None], 2, axis=1) if ch == 1 else x.reshape(-1, 2)


def campur(index_html, sr=48000):
    import numpy as np
    d = os.path.dirname(os.path.abspath(index_html)); s = open(index_html, encoding="utf-8").read()
    klip = []
    for m in re.finditer(r"<audio\b([^>]*)>", s):
        at = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
        if "src" not in at or "data-start" not in at: continue
        klip.append(at)
    total = max(float(k["data-start"]) + float(k["data-duration"]) for k in klip)
    mix = np.zeros((int(total * sr) + sr, 2), dtype=np.float32); narasi = None
    for k in klip:
        a, du = float(k["data-start"]), float(k["data-duration"]); ms = float(k.get("data-media-start", 0))
        x = _baca(os.path.join(d, k["src"]), ms, du, sr).copy()
        n = len(x); t = np.arange(n) / sr
        g = np.full(n, float(k.get("data-volume", 1)), dtype=np.float32)
        fi, fo = float(k.get("data-fade-in", 0)), float(k.get("data-fade-out", 0))
        if fi > 0: g *= np.clip(t / fi, 0, 1)
        if fo > 0: g *= np.clip((du - t) / fo, 0, 1)
        if k.get("data-automation"):
            for lane in json.loads(html.unescape(k["data-automation"]))["lanes"]:
                if lane["target"] == "volume":
                    p = lane["points"]; g *= np.interp(t, [q["t"] for q in p], [q["v"] for q in p]).astype(np.float32)
        i = int(round(a * sr)); x *= g[:, None]
        mix[i:i + n] += x[: len(mix) - i]
        if k.get("id") == "narasi":
            narasi = np.zeros_like(mix); narasi[i:i + n] += x[: len(mix) - i]
    return mix, narasi, sr


def puncak(x, sr):
    import numpy as np
    w = int(sr * 0.1); n = len(x) // w
    p = np.abs(x[: n * w]).reshape(n, w * 2).max(axis=1)
    return 20 * np.log10(np.maximum(p, 1e-6))


def lonjakan(mix, narasi, sr, over=5.0):
    """Sama dengan qa_render.spikes (puncak 100 ms ≥ median + 5 dB), plus sebab: narasi sendiri atau efek/suasana."""
    import numpy as np
    pm = puncak(mix, sr); pn = puncak(narasi, sr) if narasi is not None else np.full_like(pm, -120)
    med = float(np.median(pm)); hits, last = [], None
    for i, p in enumerate(pm):
        if p - med >= over:
            t = i * 0.1
            if last is not None and t - last <= 0.3:
                if p > hits[-1][1]: hits[-1] = (hits[-1][0], p, p - med, pn[i])
            else: hits.append((t, p, p - med, pn[i]))
            last = t
    return med, [(t, p, o, "narasi" if n >= p - 1.0 else "efek") for t, p, o, n in hits]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("perintah", choices=["cek"]); ap.add_argument("index")
    ap.add_argument("--wav", help="simpan campuran offline (untuk didengar)")
    o = ap.parse_args()
    try: import numpy  # noqa: F401
    except ImportError: sys.exit("butuh numpy: uv run --with numpy python3 tools/campur_suara.py cek …")
    mix, nar, sr = campur(o.index)
    med, h = lonjakan(mix, nar, sr)
    ef = [x for x in h if x[3] == "efek"]
    print(f"median puncak {med:.1f} dBFS · {len(h)} lonjakan ≥5 dB: {len(h) - len(ef)} dari suku kata narasi (wajar), {len(ef)} karena efek/suasana")
    for t, p, ov, _ in sorted(ef, key=lambda x: -x[2])[:15]:
        print(f"  ⚠ {int(t // 60)}:{t % 60:04.1f}  +{ov:.1f} dB")
    if o.wav:
        import numpy as np, wave
        with wave.open(o.wav, "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
            w.writeframes((np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes())
        print("campuran:", o.wav)


if __name__ == "__main__":
    main()
