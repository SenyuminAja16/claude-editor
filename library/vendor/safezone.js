/* Preview-only safe-zone overlay for 9:16 compositions (TikTok / Reels / Shorts UI).
   Include with <script src="../../library/vendor/safezone.js"></script> (or a copy in assets/).
   It does nothing unless the page URL contains "safezones" (e.g. ?safezones), so renders stay clean.
   Same zones as tools/qa_render.py: top 130, bottom 480, left 40, right 150 from y=700. */
(function () {
  if (!/safezones/.test(location.search + location.hash)) return;
  var Z = { top: 130, bottom: 480, left: 40, right: 150, rightFrom: 700 };
  function box(css) {
    var d = document.createElement("div");
    d.style.cssText = "position:absolute;background:rgba(255,40,40,.28);pointer-events:none;z-index:2147483647;" + css;
    return d;
  }
  function mount() {
    var root = document.querySelector("[data-composition-id]") || document.body;
    if (getComputedStyle(root).position === "static") root.style.position = "relative";
    [
      "left:0;top:0;width:1080px;height:" + Z.top + "px",
      "left:0;bottom:0;width:1080px;height:" + Z.bottom + "px",
      "left:0;top:" + Z.top + "px;width:" + Z.left + "px;height:" + (1920 - Z.top - Z.bottom) + "px",
      "right:0;top:" + Z.rightFrom + "px;width:" + Z.right + "px;height:" + (1920 - Z.rightFrom - Z.bottom) + "px",
    ].forEach(function (c) { root.appendChild(box(c)); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount); else mount();
})();
