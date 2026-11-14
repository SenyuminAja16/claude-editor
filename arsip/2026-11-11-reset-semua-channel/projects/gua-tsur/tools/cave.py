"""Generate compositions/s3.html and s4.html: one continuous cave interior shot.
s3 ends in exactly the state s4 starts in, so the cut between them is invisible
(only the quote card changes).   Usage: python3 tools/cave.py
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
timing = {s["id"]: s for s in json.loads((ROOT / "timing.json").read_text())["scenes"]}

CAM_S3 = (1.0, 1.05)      # camera scale over s3
CAM_S4 = (1.05, 1.1)      # s4 continues from s3's end
STEP = 26                 # middle pursuer's step toward the edge (s3), held in s4
ABU = (640, 1128)         # Abu Bakar's light
NABI = (420, 1104)        # the Prophet's light (never drawn as a person)


def art(p):
    feet = []
    for i, (x, sc) in enumerate([(300, 0.95), (560, 1.0), (800, 0.92)]):
        feet.append(f"""
            <g transform="translate({x} 812) scale({sc})"><g id="{p}-ft{i}">
              <ellipse cx="0" cy="2" rx="92" ry="10" fill="#0a0d1c" opacity="0.8" />
              <path d="M-64 -140 L64 -140 L72 -52 C52 -40 36 -56 18 -46 C0 -38 -18 -56 -36 -44 C-52 -36 -64 -50 -72 -48 Z" fill="#05060b" stroke="#ff9a3c" stroke-opacity="0.3" stroke-width="2.5" />
              <rect x="-36" y="-50" width="18" height="42" fill="#05060b" />
              <rect x="18" y="-50" width="18" height="42" fill="#05060b" />
              <ellipse cx="-27" cy="-7" rx="31" ry="9" fill="#05060b" />
              <ellipse cx="27" cy="-7" rx="31" ry="9" fill="#05060b" />
              <path d="M-48 -14 L-27 -30 L-8 -14 M8 -14 L27 -30 L48 -14" stroke="#2d2f42" stroke-width="3" fill="none" />
            </g></g>""")
    return f"""
        <svg viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stop-color="#0e1734" /><stop offset="1" stop-color="#2a355f" />
            </linearGradient>
            <radialGradient id="{p}-torch">
              <stop offset="0" stop-color="#ffb457" stop-opacity="0.55" /><stop offset="1" stop-color="#ff9a3c" stop-opacity="0" />
            </radialGradient>
            <radialGradient id="{p}-nabi">
              <stop offset="0" stop-color="#fff1c8" stop-opacity="0.75" />
              <stop offset="0.3" stop-color="#ffd98a" stop-opacity="0.28" />
              <stop offset="1" stop-color="#ffd98a" stop-opacity="0" />
            </radialGradient>
            <radialGradient id="{p}-abu">
              <stop offset="0" stop-color="#dfe8ff" stop-opacity="0.55" />
              <stop offset="1" stop-color="#dfe8ff" stop-opacity="0" />
            </radialGradient>
            <radialGradient id="{p}-bloom">
              <stop offset="0" stop-color="#ffe2a0" stop-opacity="0.55" />
              <stop offset="0.5" stop-color="#ffc870" stop-opacity="0.16" />
              <stop offset="1" stop-color="#ffc870" stop-opacity="0" />
            </radialGradient>
            <filter id="{p}-soft" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="5" /></filter>
          </defs>
          <rect width="1080" height="1920" fill="#0d0e16" />

          <!-- outside, past the lip of the cave -->
          <rect x="0" y="600" width="1080" height="240" fill="url(#{p}-sky)" />
          <g fill="#e9eeff" opacity="0.7"><circle cx="120" cy="726" r="2" /><circle cx="460" cy="712" r="1.6" /><circle cx="930" cy="730" r="2.2" /><circle cx="560" cy="740" r="1.4" /></g>
          <circle id="{p}-torchg" cx="700" cy="720" r="260" fill="url(#{p}-torch)" />
          <path d="M0 812 C300 800 700 822 1080 806 L1080 860 L0 860 Z" fill="#2a3150" stroke="#0a0f1e" stroke-width="5" />
          <g id="{p}-feet">{''.join(feet)}
          </g>

          <!-- ceiling overhang hides everything above the knees -->
          <path d="M0 0 H1080 V696 C990 708 930 662 846 690 C764 716 700 668 612 694 C522 722 462 670 382 692 C300 714 222 668 140 696 C82 714 30 690 0 702 Z"
                fill="#13141e" stroke="#07080d" stroke-width="6" stroke-linejoin="round" />
          <path id="{p}-ceilrim" d="M0 706 C30 694 82 718 140 700 C222 672 300 718 382 696 C462 674 522 726 612 698 C700 672 764 720 846 694 C930 666 990 712 1080 700"
                fill="none" stroke="#ff9a3c" stroke-opacity="0.32" stroke-width="5" />
          <!-- lip under the ledge -->
          <path d="M0 846 C260 836 520 858 760 842 C900 834 1000 846 1080 840 L1080 940 C860 960 600 930 380 950 C220 964 100 944 0 952 Z"
                fill="#181926" stroke="#07080d" stroke-width="6" />
          <g id="{p}-dust" fill="#c9cbd6"></g>

          <!-- back wall -->
          <path d="M0 960 C140 990 260 970 380 1000 C520 1030 640 990 780 1010 C900 1026 1000 1000 1080 1012 L1080 1180 L0 1180 Z"
                fill="#151621" stroke="#08090e" stroke-width="5" />
          <path d="M0 1060 C120 1050 220 1080 340 1068 C460 1058 560 1090 700 1074 C820 1062 960 1086 1080 1072 L1080 1180 L0 1180 Z"
                fill="#181926" stroke="#08090e" stroke-width="5" />
          <g fill="none" stroke="#0b0c12" stroke-width="4" stroke-linecap="round">
            <path d="M180 990 L200 1040 L188 1066" /><path d="M520 1022 L548 1060" /><path d="M860 1018 L840 1060 L856 1090" /><path d="M1000 1080 L1024 1120" />
          </g>
          <path id="{p}-shaft" d="M330 940 L760 940 L900 1180 L180 1180 Z" fill="#8fa6ff" opacity="0.05" />
          <!-- floor -->
          <path d="M0 1172 C240 1146 520 1186 780 1160 C900 1150 1000 1156 1080 1150 L1080 1920 L0 1920 Z"
                fill="#12131b" stroke="#07080d" stroke-width="6" />

          <g fill="#191a26" stroke="#07080d" stroke-width="3">
            <path d="M80 1230 C92 1214 128 1214 136 1230 Z" /><path d="M900 1250 C914 1232 952 1232 960 1250 Z" /><path d="M260 1290 C268 1280 288 1280 292 1290 Z" />
          </g>
          <ellipse id="{p}-npool" cx="{NABI[0]}" cy="1184" rx="190" ry="26" fill="#ffd98a" opacity="0.16" />
          <ellipse class="{p}-apool" cx="{ABU[0]}" cy="1190" rx="120" ry="18" fill="#cfdcff" opacity="0.1" />
          <g id="{p}-rays" opacity="0" fill="#ffe2a0"></g>
          <!-- the two lights -->
          <circle id="{p}-bloom" cx="{NABI[0]}" cy="{NABI[1]}" r="760" fill="url(#{p}-bloom)" opacity="0" />
          <circle id="{p}-nglow" cx="{NABI[0]}" cy="{NABI[1]}" r="250" fill="url(#{p}-nabi)" />
          <circle cx="{NABI[0]}" cy="{NABI[1]}" r="34" fill="#fff6dc" filter="url(#{p}-soft)" />
          <circle cx="{NABI[0]}" cy="{NABI[1]}" r="24" fill="#fffdf6" />
          <g id="{p}-abu">
            <circle class="{p}-abuc" cx="{ABU[0]}" cy="{ABU[1]}" r="150" fill="url(#{p}-abu)" />
            <circle class="{p}-abuc" cx="{ABU[0]}" cy="{ABU[1]}" r="24" fill="#e8eeff" filter="url(#{p}-soft)" />
            <circle class="{p}-abuc" cx="{ABU[0]}" cy="{ABU[1]}" r="16" fill="#f6f8ff" />
          </g>
          <g id="{p}-motes" fill="#ffe7b0"></g>
        </svg>"""


CARD_CSS = """
    .qcard { position: absolute; left: 52px; right: 52px; top: 352px; background: rgba(14,15,22,0.92);
      border: 2px solid rgba(255,255,255,0.09); border-radius: 22px; padding: 24px 34px 22px;
      box-shadow: 0 18px 50px rgba(0,0,0,0.45); }
    .qhead { font: 700 24px/1 var(--mono); letter-spacing: 0.16em; color: var(--yellow); }
    .qbody { margin-top: 18px; font: 700 37px/1.34 var(--sans); color: #f4f4f6; }
    .qbody em { font-style: normal; color: var(--hl); }
    .qar { margin-top: 16px; font: 400 58px/1.25 var(--arabic); color: #f7e6ae; direction: rtl; text-align: center; }
    .qar + .qbody { margin-top: 6px; }
    .qfoot { margin-top: 14px; font: 500 24px/1 var(--sans); color: #8f95a6; }"""


def scene(p, D, card, script):
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #{p}-stage, #{p}-cam {{ position: absolute; inset: 0; }}
    #{p}-cam svg {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
    #{p}-fade {{ position: absolute; left: 0; top: 1330px; width: 100%; height: 590px;
      background: linear-gradient(180deg, rgba(9,12,22,0) 0%, rgba(9,12,22,0.88) 48%, #090c16 100%); }}
    {CARD_CSS}
    .topfade {{ position: absolute; left: 0; top: 0; width: 100%; height: 470px; background: linear-gradient(180deg, rgba(9,12,22,0.96) 0%, rgba(9,12,22,0.82) 52%, rgba(9,12,22,0) 100%); }}
  </style>
  <div id="root" data-composition-id="{p}" data-width="1080" data-height="1920">
    <div id="{p}-stage">
      <div id="{p}-cam">{art(p)}
      </div>
      <div id="{p}-fade"></div>
      <div class="topfade"></div>
      {card}
    </div>
  </div>
  <script>
    (function () {{
      const D = {D};
      let seed = {11 if p == 's3' else 23};
      const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
      const NS = "http://www.w3.org/2000/svg";
      const tl = gsap.timeline({{ paused: true }});
      // torch light beyond the lip breathes (finite)
      tl.fromTo("#{p}-ceilrim", {{ opacity: 1 }}, {{ opacity: 0.55, duration: 0.27, ease: "sine.inOut", yoyo: true, repeat: Math.max(0, Math.floor(D / 0.27) - 1) }}, 0);
      tl.fromTo("#{p}-torchg", {{ opacity: 1 }}, {{ opacity: 0.7, duration: 0.23, ease: "sine.inOut", yoyo: true, repeat: Math.max(0, Math.floor(D / 0.23) - 1) }}, 0);
{script}
      window.__timelines["{p}"] = tl;
    }})();
  </script>
</template>
"""


s3 = timing["s3"]["dur"]
s4 = timing["s4"]["dur"]

card3 = """<div class="qcard" id="s3-card" style="--hl: var(--red)">
        <div class="qhead">ABU BAKAR · HR. BUKHARI NO. 3653 · SAHIH</div>
        <div class="qbody">“Seandainya salah seorang dari mereka melihat ke bawah kakinya, niscaya ia <em>melihat kita</em>.”</div>
        <div class="qfoot">sunnah.com/bukhari:3653 · terjemahan bebas</div>
      </div>"""
script3 = f"""
      tl.fromTo("#s3-stage", {{ opacity: 0.25, filter: "blur(14px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.45, ease: "power2.out" }}, 0);
      tl.fromTo("#s3-cam", {{ scale: {CAM_S3[0]}, transformOrigin: "540px 1150px" }}, {{ scale: {CAM_S3[1]}, duration: D, ease: "power1.inOut" }}, 0);
      tl.fromTo("#s3-card", {{ opacity: 0, y: 18, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out" }}, 0.4);
      // Abu Bakar's light trembles while he whispers
      tl.fromTo(".s3-abuc", {{ attr: {{ cx: {ABU[0]} }} }}, {{ attr: {{ cx: {ABU[0] + 3} }}, duration: 0.05, ease: "none", yoyo: true, repeat: 69 }}, 0.9);
      // on "melihat ke bawah": the middle pursuer steps to the edge, dust falls
      tl.fromTo("#s3-ft1", {{ x: 0 }}, {{ x: {STEP}, duration: 0.45, ease: "power2.out" }}, 2.75);
      for (let i = 0; i < 9; i++) {{
        const c = document.createElementNS(NS, "circle");
        const x = 520 + rnd() * 120, r = 2 + rnd() * 2.5;
        c.setAttribute("cx", x.toFixed(1)); c.setAttribute("cy", "850"); c.setAttribute("r", r.toFixed(1));
        c.id = "s3-d" + i; document.getElementById("s3-dust").appendChild(c);
        tl.fromTo(c, {{ y: 0, opacity: 0 }}, {{ y: 160 + rnd() * 120, opacity: 0.8, duration: 0.25, ease: "power1.in" }}, 3.0 + i * 0.07);
        tl.to(c, {{ opacity: 0, duration: 0.6, ease: "power1.out" }}, 3.25 + i * 0.07);
      }}
      // on "kita pasti terlihat": the Prophet's light holds steady and warms a touch
      tl.fromTo("#s3-nglow", {{ scale: 1, svgOrigin: "{NABI[0]} {NABI[1]}" }}, {{ scale: 1.08, duration: 1.2, ease: "power2.out" }}, 4.4);
      // only the card leaves: the picture continues into s4
      tl.to("#s3-card", {{ opacity: 0, filter: "blur(8px)", duration: 0.25, ease: "power2.in" }}, D - 0.27);"""

card4 = """<div class="qcard" id="s4-card" style="--hl: var(--yellow)">
        <div class="qhead">QS AT-TAUBAH 9:40</div>
        <div class="qar">لَا تَحْزَنْ إِنَّ ٱللَّهَ مَعَنَا</div>
        <div class="qbody">“Janganlah engkau bersedih, sesungguhnya <em>Allah bersama kita</em>.”</div>
        <div class="qfoot">Terjemahan Kemenag</div>
      </div>"""
script4 = f"""
      tl.fromTo("#s4-cam", {{ scale: {CAM_S4[0]}, transformOrigin: "540px 1150px" }}, {{ scale: {CAM_S4[1]}, duration: D, ease: "power1.inOut" }}, 0);
      tl.set("#s4-ft1", {{ x: {STEP} }}, 0);
      tl.set("#s4-nglow", {{ scale: 1.08, svgOrigin: "{NABI[0]} {NABI[1]}" }}, 0);
      tl.fromTo("#s4-card", {{ opacity: 0, y: 18, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out" }}, 0.3);
      // "jangan bersedih": Abu Bakar's light calms and draws close
      tl.fromTo(".s4-abuc", {{ attr: {{ cx: {ABU[0]}, cy: {ABU[1]} }} }}, {{ attr: {{ cx: {ABU[0] - 54}, cy: {ABU[1] - 6} }}, duration: 1.6, ease: "power2.inOut" }}, 2.1);
      // "Allah": the warm light fills the cave
      tl.fromTo("#s4-bloom", {{ opacity: 0, scale: 0.35, svgOrigin: "{NABI[0]} {NABI[1]}" }}, {{ opacity: 1, scale: 1, duration: 1.8, ease: "power2.out" }}, 5.0);
      tl.to("#s4-nglow", {{ scale: 1.35, duration: 1.8, ease: "power2.out" }}, 5.0);
      tl.fromTo(".s4-apool", {{ attr: {{ cx: {ABU[0]} }} }}, {{ attr: {{ cx: {ABU[0] - 54} }}, duration: 1.6, ease: "power2.inOut" }}, 2.1);
      tl.fromTo("#s4-npool", {{ opacity: 0.16 }}, {{ opacity: 0.4, duration: 1.8, ease: "power2.out" }}, 5.0);
      const rays = document.getElementById("s4-rays");
      for (let i = 0; i < 10; i++) {{
        const a0 = (i / 10) * Math.PI * 2 + 0.2, a1 = a0 + 0.09, R = 620;
        const pth = document.createElementNS(NS, "path");
        pth.setAttribute("d", `M{NABI[0]} {NABI[1]} L${{({NABI[0]} + R * Math.cos(a0)).toFixed(1)}} ${{({NABI[1]} + R * Math.sin(a0)).toFixed(1)}} L${{({NABI[0]} + R * Math.cos(a1)).toFixed(1)}} ${{({NABI[1]} + R * Math.sin(a1)).toFixed(1)}} Z`);
        rays.appendChild(pth);
      }}
      tl.fromTo("#s4-rays", {{ opacity: 0, rotation: 0, svgOrigin: "{NABI[0]} {NABI[1]}" }}, {{ opacity: 0.12, rotation: 8, duration: 3.2, ease: "power1.out" }}, 5.2);
      tl.to("#s4-stage", {{ opacity: 0, filter: "blur(14px)", duration: 0.4, ease: "power2.in" }}, D - 0.4);
      for (let i = 0; i < 18; i++) {{
        const c = document.createElementNS(NS, "circle");
        const x = {NABI[0]} - 160 + rnd() * 420, y = {NABI[1]} + 40 - rnd() * 80;
        c.setAttribute("cx", x.toFixed(1)); c.setAttribute("cy", y.toFixed(1)); c.setAttribute("r", (2 + rnd() * 3).toFixed(1));
        c.id = "s4-m" + i; document.getElementById("s4-motes").appendChild(c);
        const t0 = 5.1 + rnd() * 1.6;
        tl.fromTo(c, {{ y: 0, opacity: 0 }}, {{ y: -(180 + rnd() * 220), opacity: 0.9, duration: 1.0, ease: "power1.out" }}, t0);
        tl.to(c, {{ opacity: 0, duration: 0.9, ease: "power1.in" }}, t0 + 1.0);
      }}
      // the pursuers turn away after the verse lands
      ["#s4-ft0", "#s4-ft1", "#s4-ft2"].forEach((f, i) => {{
        tl.to(f, {{ x: "+=" + (380 + i * 60), opacity: 0, duration: 1.4, ease: "power2.in" }}, 6.3 + i * 0.15);
      }});"""

(ROOT / "compositions/s3.html").write_text(scene("s3", s3, card3, script3))
(ROOT / "compositions/s4.html").write_text(scene("s4", s4, card4, script4))
print("wrote s3", s3, "s4", s4)
