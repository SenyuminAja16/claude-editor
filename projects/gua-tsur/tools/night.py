"""Generate compositions/s1.html (opening) and s5.html (closing CTA): the same night
landscape around Jabal Tsur, layered for parallax.   Usage: python3 tools/night.py
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
timing = {s["id"]: s for s in json.loads((ROOT / "timing.json").read_text())["scenes"]}
CAVE = (656, 1112)

TOPCSS = (".topfade { position: absolute; left: 0; top: 0; width: 100%; height: 470px; "
          "background: linear-gradient(180deg, rgba(9,12,22,0.96) 0%, rgba(9,12,22,0.82) 52%, rgba(9,12,22,0) 100%); }")


def acacia(x, y, s, fill="#0a0e1c"):
    return f"""<g transform="translate({x} {y}) scale({s})">
              <path d="M-6 0 C-4 -60 -10 -110 -30 -150 M4 0 C6 -70 16 -120 40 -158 M0 -80 C14 -100 30 -112 52 -120"
                    stroke="{fill}" stroke-width="11" fill="none" stroke-linecap="round" />
              <path d="M-120 -150 C-110 -186 -40 -196 0 -188 C50 -200 120 -190 132 -160 C110 -142 40 -150 0 -146 C-50 -142 -100 -136 -120 -150 Z" fill="{fill}" />
              <path d="M-70 -182 C-50 -210 20 -214 70 -196 C40 -186 -20 -186 -70 -182 Z" fill="{fill}" />
            </g>"""


def art(p):
    shrubs = "".join(
        f'<path d="M{x-16} {y} C{x-18} {y-16} {x-4} {y-26} {x+6} {y-18} C{x+18} {y-24} {x+26} {y-8} {x+20} {y} Z" fill="#141a33" stroke="#0a0f1e" stroke-width="3" />'
        for x, y in [(230, 1214), (360, 1120), (470, 1046), (780, 1040), (900, 1150), (1010, 1222), (540, 1240)])
    houses = "".join(
        f'<rect x="{x}" y="{1034 - h}" width="{w}" height="{h}" fill="#141b33" stroke="#0a0f1e" stroke-width="2" />'
        f'<rect x="{x + w / 2 - 3}" y="{1034 - h + 8}" width="6" height="6" fill="#ffcf7a" />'
        for x, w, h in [(28, 34, 22), (66, 26, 30), (96, 40, 18), (140, 30, 26), (174, 24, 16)])
    return f"""
        <svg viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stop-color="#0a1024" /><stop offset="0.32" stop-color="#101a38" />
              <stop offset="0.55" stop-color="#1c2a52" /><stop offset="0.7" stop-color="#2b3866" />
            </linearGradient>
            <radialGradient id="{p}-moonglow">
              <stop offset="0" stop-color="#fff2c4" stop-opacity="0.42" /><stop offset="1" stop-color="#fff2c4" stop-opacity="0" />
            </radialGradient>
            <radialGradient id="{p}-caveglow">
              <stop offset="0" stop-color="#ffd27a" stop-opacity="0.8" />
              <stop offset="0.45" stop-color="#ffb04a" stop-opacity="0.24" />
              <stop offset="1" stop-color="#ffb04a" stop-opacity="0" />
            </radialGradient>
            <radialGradient id="{p}-town">
              <stop offset="0" stop-color="#ffbf66" stop-opacity="0.35" /><stop offset="1" stop-color="#ffbf66" stop-opacity="0" />
            </radialGradient>
            <mask id="{p}-crescent">
              <circle cx="806" cy="610" r="46" fill="#fff" /><circle cx="826" cy="596" r="42" fill="#000" />
            </mask>
          </defs>
          <rect width="1080" height="1920" fill="url(#{p}-sky)" />
          <g id="{p}-stars"></g>
          <g id="{p}-sparkles" fill="#f4f1ff">
            <path d="M200 520 l4 14 l14 4 l-14 4 l-4 14 l-4 -14 l-14 -4 l14 -4 Z" />
            <path d="M940 470 l3 10 l10 3 l-10 3 l-3 10 l-3 -10 l-10 -3 l10 -3 Z" />
            <path d="M560 760 l3 10 l10 3 l-10 3 l-3 10 l-3 -10 l-10 -3 l10 -3 Z" />
          </g>
          <line id="{p}-meteor" x1="300" y1="470" x2="420" y2="530" stroke="#f4f1ff" stroke-width="3" stroke-linecap="round" opacity="0" />
          <g id="{p}-moon">
            <circle cx="800" cy="610" r="150" fill="url(#{p}-moonglow)" />
            <circle cx="806" cy="610" r="46" fill="#f6eed2" mask="url(#{p}-crescent)" />
          </g>
          <g id="{p}-clouds" fill="#1d2850" stroke="#0a0f1e" stroke-width="4" opacity="0.9">
            <path d="M560 690 C580 664 640 660 668 676 C690 652 760 652 784 682 C820 676 860 688 862 704 L560 704 Z" />
            <path d="M80 820 C96 800 150 796 172 810 C196 790 256 794 270 820 C300 816 330 826 330 836 L80 836 Z" />
          </g>

          <g id="{p}-far">
            <circle cx="110" cy="1030" r="150" fill="url(#{p}-town)" />
            <path d="M-40 1060 L110 1000 L220 1022 L340 955 L470 992 L600 938 L730 984 L860 946 L985 992 L1120 962 L1120 1400 L-40 1400 Z"
                  fill="#17203b" stroke="#0a0f1e" stroke-width="5" stroke-linejoin="round" />
            {houses}
          </g>

          <g id="{p}-mtn">
            <path d="M-60 1520 L50 1250 L170 1160 L290 1060 L410 968 L512 892 L585 868 L655 902 L752 982 L876 1076 L1000 1166 L1140 1272 L1140 1520 Z" fill="#232c4e" />
            <path d="M585 868 L655 902 L752 982 L876 1076 L1000 1166 L1140 1272 L1140 1520 L720 1520 L690 1240 L612 1000 Z" fill="#303b66" />
            <path d="M592 874 L655 906 L752 986 L876 1080 L1000 1170 L1130 1268" fill="none" stroke="#4a5788" stroke-width="5" stroke-linejoin="round" opacity="0.8" />
            <path d="M-60 1520 L50 1250 L170 1160 L290 1060 L410 968 L512 892 L585 868 L655 902 L752 982 L876 1076 L1000 1166 L1140 1272 L1140 1520"
                  fill="none" stroke="#0a0f1e" stroke-width="6" stroke-linejoin="round" />
            <g fill="none" stroke="#1a2242" stroke-width="5" stroke-linecap="round">
              <path d="M300 1062 L352 1132 L338 1204" /><path d="M470 930 L500 1010" /><path d="M190 1160 L232 1236" />
              <path d="M150 1300 C230 1290 300 1300 380 1286" />
            </g>
            <g fill="none" stroke="#283364" stroke-width="5" stroke-linecap="round">
              <path d="M836 1046 L812 1120 L846 1190" /><path d="M960 1140 L930 1230" />
              <path d="M760 1270 C840 1262 900 1270 980 1258" />
            </g>
            {shrubs}
            <circle id="{p}-glow" cx="{CAVE[0]}" cy="{CAVE[1] + 20}" r="130" fill="url(#{p}-caveglow)" opacity="0.55" />
            <path d="M584 1158 C586 1096 626 1062 662 1064 C704 1066 732 1100 730 1158 Z" fill="#3a4675" stroke="#0a0f1e" stroke-width="5" />
            <path d="M594 1156 C596 1100 630 1074 662 1076 C700 1078 722 1104 720 1156 C702 1168 612 1170 594 1156 Z" fill="#05070e" />
            <circle cx="640" cy="1142" r="6" fill="#fff6d8" /><circle cx="670" cy="1145" r="4.5" fill="#e2eaff" />
          </g>

          <g id="{p}-fg">
            <path d="M-60 1450 C190 1408 400 1440 560 1424 C760 1402 900 1438 1140 1416 L1140 1920 L-60 1920 Z"
                  fill="#121830" stroke="#0a0f1e" stroke-width="6" />
            <g fill="#1b223f" stroke="#0a0f1e" stroke-width="5">
              <path d="M820 1468 C840 1430 912 1428 930 1462 C936 1482 828 1488 820 1468 Z" />
              <path d="M300 1462 C310 1440 350 1438 360 1458 Z" />
            </g>
            <path d="M832 1446 C852 1434 900 1434 916 1448" stroke="#2c3560" stroke-width="4" fill="none" />
            {acacia(70, 1470, 1.25)}
            {acacia(1010, 1452, 0.8)}
          </g>
        </svg>"""


def scene(p, D, overlay, script, extra_css=""):
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #{p}-stage, #{p}-cam {{ position: absolute; inset: 0; }}
    #{p}-cam svg {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
    #{p}-fade {{ position: absolute; left: 0; top: 1240px; width: 100%; height: 680px;
      background: linear-gradient(180deg, rgba(9,12,22,0) 0%, rgba(9,12,22,0.86) 50%, #090c16 100%); }}
    {TOPCSS}
    {extra_css}
  </style>
  <div id="root" data-composition-id="{p}" data-width="1080" data-height="1920">
    <div id="{p}-stage">
      <div id="{p}-cam">{art(p)}
      </div>
      <div id="{p}-fade"></div>
      <div class="topfade"></div>
      {overlay}
    </div>
  </div>
  <script>
    (function () {{
      const D = {D};
      let seed = {7 if p == 's1' else 31};
      const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
      const NS = "http://www.w3.org/2000/svg";
      const stars = [];
      for (let i = 0; i < 52; i++) {{
        const c = document.createElementNS(NS, "circle");
        c.setAttribute("cx", (rnd() * 1080).toFixed(1));
        c.setAttribute("cy", (380 + rnd() * 600).toFixed(1));
        c.setAttribute("r", (1.4 + rnd() * 2.4).toFixed(1));
        c.setAttribute("fill", "#e9eeff");
        c.setAttribute("opacity", (0.35 + rnd() * 0.5).toFixed(2));
        c.id = "{p}-star" + i;
        document.getElementById("{p}-stars").appendChild(c);
        stars.push(c);
      }}
      const tl = gsap.timeline({{ paused: true }});
      stars.forEach((s, i) => {{
        if (i % 3) return;
        const per = 0.6 + (i % 5) * 0.17;
        tl.to(s, {{ opacity: 0.12, duration: per, ease: "sine.inOut", yoyo: true, repeat: Math.max(0, Math.floor(D / per) - 1) }}, (i % 7) * 0.11);
      }});
      tl.fromTo("#{p}-sparkles path", {{ opacity: 0.9, scale: 1, svgOrigin: "560 700" }},
        {{ opacity: 0.35, duration: 0.9, ease: "sine.inOut", yoyo: true, repeat: Math.max(0, Math.floor(D / 0.9) - 1), stagger: 0.3 }}, 0);
      // parallax: nearer layers drift further
      tl.fromTo("#{p}-clouds", {{ x: 0 }}, {{ x: 46, duration: D, ease: "none" }}, 0);
      tl.fromTo("#{p}-far", {{ x: 0 }}, {{ x: -8, duration: D, ease: "none" }}, 0);
      tl.fromTo("#{p}-mtn", {{ x: 0 }}, {{ x: -18, duration: D, ease: "none" }}, 0);
      tl.fromTo("#{p}-fg", {{ x: 0 }}, {{ x: -48, duration: D, ease: "none" }}, 0);
{script}
      window.__timelines["{p}"] = tl;
    }})();
  </script>
</template>
"""


# ---------------- s1: opening ----------------
d1 = timing["s1"]["dur"]
label1 = ""
s1_extra = ""
s1_overlay = f"""<svg id="s1-labelsvg" viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:100%;height:100%" xmlns="http://www.w3.org/2000/svg">
        <path id="s1-leader" d="M492 1012 L640 1096" stroke="#f7d548" stroke-width="4" fill="none" stroke-linecap="round" />
        <circle id="s1-dot" cx="642" cy="1098" r="9" fill="#f7d548" stroke="#151408" stroke-width="3" />
        <g id="s1-pill">
          <rect x="372" y="958" width="236" height="58" rx="29" fill="#f7d548" stroke="#151408" stroke-width="4" />
          <text x="490" y="997" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="27" fill="#151408" letter-spacing="1">GUA TSUR</text>
        </g>
      </svg>"""
s1_script = f"""
      tl.fromTo("#s1-cam", {{ scale: 1, transformOrigin: "{CAVE[0]}px {CAVE[1]}px" }}, {{ scale: 1.09, duration: D, ease: "power1.inOut" }}, 0);
      tl.fromTo("#s1-moon", {{ y: 0 }}, {{ y: 14, duration: D, ease: "none" }}, 0);
      tl.to("#s1-glow", {{ opacity: 1, duration: 0.9, ease: "power2.out" }}, 3.84);
      // the label sits outside the camera so it lands exactly on the cave at the end of the push
      tl.fromTo("#s1-labelsvg", {{ opacity: 1 }}, {{ opacity: 1, duration: 0.01 }}, 0);
      tl.fromTo("#s1-leader", {{ strokeDasharray: 190, strokeDashoffset: 190 }}, {{ strokeDashoffset: 0, duration: 0.3, ease: "power2.out" }}, 4.5);
      tl.fromTo("#s1-dot", {{ scale: 0, svgOrigin: "642 1098" }}, {{ scale: 1, duration: 0.3, ease: "back.out(2)" }}, 4.5);
      tl.fromTo("#s1-pill", {{ opacity: 0, scale: 0.7, svgOrigin: "490 987" }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.7)" }}, 4.58);
      tl.to("#s1-stage", {{ opacity: 0, filter: "blur(14px)", duration: 0.4, ease: "power2.in" }}, D - 0.4);"""

# ---------------- s5: closing question + call to action ----------------
d5 = timing["s5"]["dur"]
s5_css = """
    .cta { position: absolute; left: 60px; right: 60px; }
    #s5-ask { top: 392px; display: flex; align-items: center; gap: 20px; background: rgba(14,15,22,0.97);
      border: 2px solid rgba(255,255,255,0.1); border-radius: 22px; padding: 22px 26px; box-shadow: 0 18px 50px rgba(0,0,0,0.45); }
    #s5-ask svg { flex: none; }
    #s5-ask-text { font: 600 32px/1.25 var(--sans); color: #c9ccd6; }
    #s5-caret { display: inline-block; width: 3px; height: 34px; background: var(--yellow); margin-left: 4px; vertical-align: -6px; }
    #s5-follow { top: 528px; display: flex; gap: 16px; }
    .pill { font: 700 30px/1 var(--sans); padding: 18px 28px; border-radius: 999px; border: 3px solid #151408; }
    #s5-fbtn { background: var(--red-deep); color: #fff; border-color: #5a0d12; }
    #s5-next { background: var(--yellow); color: #151408; }"""
s5_overlay = """<div class="cta" id="s5-ask">
        <svg width="52" height="52" viewBox="0 0 52 52"><path d="M8 8 H44 A6 6 0 0 1 50 14 V34 A6 6 0 0 1 44 40 H22 L12 48 V40 H8 A6 6 0 0 1 2 34 V14 A6 6 0 0 1 8 8 Z" fill="#f7d548" stroke="#151408" stroke-width="3"/><circle cx="16" cy="24" r="3" fill="#151408"/><circle cx="26" cy="24" r="3" fill="#151408"/><circle cx="36" cy="24" r="3" fill="#151408"/></svg>
        <div id="s5-ask-text">Tulis pendapatmu di komentar<span id="s5-caret"></span></div>
      </div>
      <div class="cta" id="s5-follow">
        <div class="pill" id="s5-fbtn">+ Follow</div>
        <div class="pill" id="s5-next">Lanjut Part 2 <svg width="26" height="22" viewBox="0 0 26 22" style="vertical-align:-2px;margin-left:4px"><path d="M2 11 H22 M14 3 L22 11 L14 19" fill="none" stroke="#151408" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
      </div>"""
s5_script = f"""
      tl.fromTo("#s5-stage", {{ opacity: 0.25, filter: "blur(14px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.5, ease: "power2.out" }}, 0);
      // pull back from the cave: the story zooms out to the question
      tl.fromTo("#s5-cam", {{ scale: 1.14, transformOrigin: "{CAVE[0]}px {CAVE[1]}px" }}, {{ scale: 1.0, duration: 6.5, ease: "power2.inOut" }}, 0);
      tl.set("#s5-glow", {{ opacity: 1 }}, 0);
      tl.fromTo("#s5-glow", {{ scale: 1, svgOrigin: "{CAVE[0]} {CAVE[1] + 20}" }}, {{ scale: 1.25, duration: 1.6, ease: "sine.inOut", yoyo: true, repeat: Math.max(0, Math.floor(D / 1.6) - 1) }}, 0.5);
      // a shooting star while the question hangs
      tl.fromTo("#s5-meteor", {{ opacity: 0, x: 0, y: 0 }}, {{ opacity: 1, x: 160, y: 80, duration: 0.45, ease: "power2.in" }}, 3.4);
      tl.to("#s5-meteor", {{ opacity: 0, duration: 0.2 }}, 3.85);
      // "Tulis di komentar"
      tl.fromTo("#s5-ask", {{ opacity: 0, y: 24, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.6)" }}, 5.62);
      tl.fromTo("#s5-caret", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.4, ease: "steps(1)", yoyo: true, repeat: Math.max(0, Math.floor((D - 6) / 0.4) - 1) }}, 6.1);
      // "Follow"
      tl.fromTo("#s5-fbtn", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }}, 7.75);
      tl.fromTo("#s5-next", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "expo.out" }}, 8.7);"""

(ROOT / "compositions/s1.html").write_text(scene("s1", d1, s1_overlay, s1_script))
(ROOT / "compositions/s5.html").write_text(scene("s5", d5, s5_overlay, s5_script, s5_css))
print("wrote s1", d1, "s5", d5)
