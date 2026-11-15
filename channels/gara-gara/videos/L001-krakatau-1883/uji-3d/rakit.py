"""Rakit uji 3D v2: frame Blender + overlay (label & teks layar) + narasi Finn + suasana & efek (tanpa musik) → uji-loudon.mp4

  python3 -I rakit.py <folder_frame>

Suara (gaya-visual.md): ombak terus, hujan lumpur mulai di kata "Hujan", jangkar mencebur, guntur jauh (teredam) di
setiap kilat jauh, guntur keras tepat di setiap sambaran ke tiang. Waktu dari timing-bagian3.json (+0,5 dtk di depan).
"""
import json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
SX = pathlib.Path("/home/ahmad-mafaza-afnani/Documents/claude-editor/library/sfx")
NAR = HERE.parent / "audio/narasi/bagian-3.wav"
FR = pathlib.Path(sys.argv[1])
FPS, LEAD = 24, 0.5
TM = json.loads((HERE / "timing-bagian3.json").read_text())
DUR = round(TM["durasi"] + LEAD + 1.5, 3)


def W(kata, n=1, akhir=False):
    hit = [w for w in TM["kata"] if w["kata"].strip(".,…").lower() == kata.lower()]
    w = hit[n - 1]; return (w["selesai"] if akhir else w["mulai"]) + LEAD


F = lambda t: int(round(t * FPS)) + 1
STRIKE_T = [W("kena"), W("lagi"), W("Sampai") + 0.1, W("enam"), W("tujuh", 2), W("kali", 2), W("kali", 2, akhir=True) + 0.15]
JAUH_T = [W("selatan") + 0.4, W("naik") + 0.2, W("Gunung"), W("menyambar"), W("itu") + 0.3, W("Sunda"), W("semua"), W("baru")]
SPLASH_T = (F(W("jangkar")) + 9 - 1) / FPS
HUJAN_T = W("Hujan") - 0.4
LUAR_T = W("Malam", 2) - 0.3           # shot luar (S9–S10): hujan & ombak diredam
PEAKS = [2.9, 9.5, 14.6, 20.3]         # puncak guntur di thunder-storm-fs238563.mp3

inputs = ["-framerate", str(FPS), "-start_number", "1", "-i", str(FR / "f_%04d.png"),
          "-i", str(HERE / "ov/overlay.mov"),
          "-i", str(NAR), "-i", str(SX / "ocean-waves-fs164767.mp3"), "-i", str(SX / "rain-fs188655.mp3"),
          "-i", str(SX / "thunder-storm-fs238563.mp3"), "-i", str(SX / "splash-fs391943.mp3")]
v = (f"[0:v]fade=t=in:st=0:d=0.5,fade=t=out:st={DUR - 0.9:.2f}:d=0.9[bg];"
     f"[1:v]fade=t=out:st={DUR - 0.9:.2f}:d=0.9:alpha=1[ov];[bg][ov]overlay=format=auto[v]")
a = [f"[2:a]adelay={int(LEAD * 1000)}|{int(LEAD * 1000)},volume=1.0[n]",
     f"[3:a]atrim=start=20:duration={DUR},asetpts=PTS-STARTPTS,volume='if(lt(t,4.5),0.55,if(gt(t,{LUAR_T:.2f}),0.5,0.28))':eval=frame[wv]",
     f"[4:a]atrim=duration={DUR - HUJAN_T:.2f},asetpts=PTS-STARTPTS,afade=t=in:d=1.4,"
     f"volume='if(gt(t,{LUAR_T - HUJAN_T:.2f}),0.3,0.6)':eval=frame,adelay={int(HUJAN_T * 1000)}|{int(HUJAN_T * 1000)}[rn]",
     f"[6:a]volume=0.8,adelay={int(SPLASH_T * 1000)}|{int(SPLASH_T * 1000)}[sp]"]
ev = [(t, PEAKS[i % 4], 1.0 if i < 2 else 0.8, False) for i, t in enumerate(STRIKE_T)] + \
     [(t, PEAKS[(i + 1) % 4], 0.35, True) for i, t in enumerate(JAUH_T)]
a.append(f"[5:a]asplit={len(ev)}" + "".join(f"[t{i}]" for i in range(len(ev))))
mix = ["[n]", "[wv]", "[rn]", "[sp]"]
for i, (t, pk, vol, jauh) in enumerate(ev):
    d = int(max(0, t - (0.05 if not jauh else -0.6)) * 1000)   # guntur jauh terdengar sedikit setelah kilatnya
    flt = "lowpass=f=500," if jauh else ""
    a.append(f"[t{i}]atrim=start={max(0, pk - 0.35):.2f}:duration=3.6,asetpts=PTS-STARTPTS,{flt}afade=t=out:st=2.2:d=1.4,volume={vol},adelay={d}|{d}[th{i}]")
    mix.append(f"[th{i}]")
a.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,apad=whole_dur={DUR},atrim=duration={DUR},"
         f"afade=t=out:st={DUR - 1.2:.2f}:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
out = HERE / "uji-loudon.mp4"
cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", v + ";" + ";".join(a), "-map", "[v]", "-map", "[a]",
       "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
       "-t", str(DUR), str(out)]
subprocess.run(cmd, check=True)
print("selesai:", out, DUR, "dtk")
