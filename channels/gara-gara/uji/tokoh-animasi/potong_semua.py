import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from potong import komponen, baris, simpan, D
NAMA = {
 "depan": [["kepala", "leher", "badan", "panggul", "lenA-ka"],
           ["lenA-ki", "lenB-ka", "lenB-ki", "paha-ka", "paha-ki"],
           ["betis-ka", "betis-ki", "sepatu-ka", "sepatu-ki"]],
 "samping": [["kepala-pro", "kepala-34", "kepala-bel", "badan-pro", "badan-34"],
             ["badan-bel", "panggul-pro", "lenA-pro", "lenB-pro", "paha-pro"],
             ["betis-pro", "sepatu-pro", "leher-pro"]],
 "tangan": [["t-buka", "t-miring", "t-kepal", "t-tunjuk"], ["t-jempol", "t-genggam", "t-lambai"],
            ["tk-buka", "tk-kepal", "tk-tunjuk", "tk-genggam"]],
 "wajah": [["mata-buka", "mata-buka", "mata-pejam", "mata-pejam", "mata-kaget", "mata-kaget", "mata-sayu", "mata-sayu"],
           ["mata-curiga", "mata-curiga", "mata-senang", "mata-senang", "mata-sedih", "mata-sedih", "alis-netral", "alis-netral"],
           ["alis-naik", "alis-naik", "alis-marah", "alis-marah", "alis-sedih", "alis-sedih", "alis-heran", "alis-heran"],
           ["mulut-netral", "mulut-senyum", "mulut-A", "mulut-E"], ["mulut-I", "mulut-O", "mulut-U", "mulut-M"],
           ["mulut-kaget", "mulut-cemberut", "mulut-tawa", "mulut-gertak"],
           ["mata34-buka", "mata34-buka", "mata34-pejam", "mata34-pejam", "matapro-buka", "matapro-pejam"]],
}
out = D / "bagian"; out.mkdir(exist_ok=True)
info = {}
for src, rows_n in NAMA.items():
    a, lab, obj, hij, objs = komponen(D / "codex" / f"{src}.png")
    rows = baris(objs, 60)
    assert [len(r) for r in rows] == [len(r) for r in rows_n], (src, [len(r) for r in rows])
    for row, names in zip(rows, rows_n):
        i = 0
        while i < len(row):
            n = names[i]
            if i + 1 < len(row) and names[i + 1] == n:  # pasangan → gabung
                o1, o2 = row[i], row[i + 1]
                x0, y0 = min(o1["x"], o2["x"]), min(o1["y"], o2["y"])
                x1, y1 = max(o1["x"] + o1["w"], o2["x"] + o2["w"]), max(o1["y"] + o1["h"], o2["y"] + o2["h"])
                import numpy as np
                lab2 = lab.copy(); lab2[lab == o2["id"]] = o1["id"]
                info[n] = simpan(a, lab2, obj, hij, dict(x=x0, y=y0, w=x1 - x0, h=y1 - y0, id=o1["id"]), n, out)
                i += 2
            else:
                info[n] = simpan(a, lab, obj, hij, row[i], n, out); i += 1
json.dump(info, open(out / "info.json", "w"), indent=2)
print(len(info), "bagian")
