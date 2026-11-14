# Uji mesin 16:9 (lab, bukan produksi): empat mode visual video panjang. python3 src_gen.py src
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[3]
sys.path[:0] = [str(R / "tools" / "hf"), str(R / "tools")]
from turis import Turis, NAVY, YEL, RED
from latar import L

k = Turis(pathlib.Path(__file__).parent, look=dict(baju="kaos", warna="#5DBB63", kaos="I ♥ HARARE", props=("kosong", "kosong")))
assert (k.W, k.H) == (1920, 1080), (k.W, k.H)
CSS = L.PILL_CSS


def scene(sid, art, pill, js, hook=False):
    js = [re.sub(r'"(D \* [\d.]+(?: \+ [\d.]+)?)"', r"\1", j) for j in js]
    return k.scene(sid, f'<g id="{sid}-cam">{art}</g>', divs=pill, js=js, css=CSS, hook=hook, head=False)


# (A) adegan Om Apes: jalan Harare, Om di sepertiga kiri
om = k.om("h00-om", 180, 210, 820, [(0, dict(eye="lebar", mth="o")), ("D * 0.5", dict(eye="lebar", brow="naik", mth="o", sweat=True))], blinks=[1.0])
art = L.sky("h00", "#9FD3F5", "#FDE8C8") + L.clouds(3) + L.skyline(4, 820, hmin=260, hmax=560) + L.street(820) + om.svg
k.add("h00", scene("h00", art, L.pill("h00-p", "MISI: <b>BELI ROTI</b>", "🍞", top=60), [L.cam("h00-cam", 1.0, 1.06), om.js, L.pill_in("h00-p")], hook=True))

# (B) peta: Zimbabwe dengan pin Harare, Om kecil di kanan
om = k.om("s01-om", 1400, 300, 640, [(0, dict(eye="buka", brow="naik", mth="tutup"))], blinks=[0.8])
art = L.grid_bg("#2F6FD6") + k.peta("s01-m", "zw", 140, 150, 1120, 760, pins=[(31.05, -17.83, "Harare")]) + om.svg
k.add("s01", scene("s01", art, "", [k.peta_in("s01-m", 1), om.js]))

# (C) papan ikon: tiga penyebab
items = [("fluent:printer", "Cetak uang", "terus"), ("fluent:bread", "Roti", "×2 / hari"), ("fluent:money-with-wings", "Tabungan", "habis")]
art = '<rect x="-60" y="-60" width="2040" height="1200" fill="#FFFDF5"/>' + k.papan("s02-b", items, 160, 200, 1600, 600)
k.add("s02", scene("s02", art, L.pill("s02-p", "<b>3</b> PENYEBAB", "🧠", top=60), [k.papan_in("s02-b", 3, 0.4, 0.8), L.pill_in("s02-p")]))

# (A) penutup: Om di kanan, dompet kosong
om = k.om("x01-om", 1160, 200, 820, [(0, dict(eye="buka", brow="sedih", mth="sedih"))], blinks=[0.6])
art = L.room("#F6D9A8", "#C98B58", fy=820) + L.window(260, 220, 420, 300) + om.svg
k.add("x01", scene("x01", art, "", [L.cam("x01-cam", 1.04, 1.0), om.js]))
k.write(sys.argv[1])
