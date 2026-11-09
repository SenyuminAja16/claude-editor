/* Penyusun aset brand channel: ilustrasi (tanpa teks, mis. dari Codex) + nama channel & slogan dengan font channel.
 * Dipakai oleh channels/<pilar>/<channel>/brand/artifacts/brand.html, yang mendefinisikan window.CFG lalu memuat file ini.
 * Aset dipilih lewat hash: #logo #watermark #banner #fbcover. Render: python3 tools/render_brand.py <channel-dir>
 *
 * CFG = { avatar, banner,                 // path gambar relatif ke brand.html
 *         title, slogan,                  // teks umum (jangan nama seri)
 *         font: {family, weight, url}, sloganFont: {family, weight, url},
 *         ink, accent, accentInk,          // warna teks, warna pill/tape slogan, teks di atasnya
 *         ring,                            // warna cincin di sekitar logo pada banner
 *         titleHighlight,                  // warna stabilo di belakang judul (null = tanpa)
 *         sloganStyle: 'pill' | 'tape' | 'plain',
 *         pillBorder,                      // warna garis pill (default ink; 'none' = tanpa garis)
 *         titleShadow, sloganSpacing,      // opsional: CSS text-shadow judul, letter-spacing slogan
 *         bannerFocus: [fx, fy] }          // titik fokus crop ilustrasi banner (0..1), default tengah
 */
(() => {
  const SIZES = { logo: [800, 800], watermark: [300, 300], banner: [2560, 1440], fbcover: [1640, 624] };
  // Area aman: YouTube 1235x338 di tengah 2560x1440; FB: tengah (HP memotong sisi).
  const SAFE = { banner: [662, 551, 1235, 338, true], fbcover: [360, 150, 920, 300, false] };
  const A = (location.hash || '#logo').slice(1);
  const [W, H] = SIZES[A];
  const C = window.CFG;
  document.documentElement.style.cssText = `width:${W}px;height:${H}px`;
  const css = document.createElement('style');
  css.textContent = `
    @font-face{font-family:${C.font.family};font-weight:${C.font.weight};src:url(${C.font.url})}
    @font-face{font-family:${C.sloganFont.family};font-weight:${C.sloganFont.weight};src:url(${C.sloganFont.url})}
    html,body{margin:0;background:transparent;overflow:hidden}
    #root{position:relative;width:${W}px;height:${H}px;overflow:hidden}
    .abs{position:absolute}
    .art{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
    .title{font-family:${C.font.family};font-weight:${C.font.weight};color:${C.ink};white-space:nowrap;line-height:1.05;letter-spacing:-.01em;text-shadow:${C.titleShadow||'none'}}
    .slogan{font-family:${C.sloganFont.family};font-weight:${C.sloganFont.weight};color:${C.accentInk};white-space:nowrap;line-height:1;letter-spacing:${C.sloganSpacing||'normal'}}`;
  document.head.appendChild(css);
  const root = document.createElement('div'); root.id = 'root'; document.body.appendChild(root);
  const el = (tag, cls, style, parent = root) => { const e = document.createElement(tag); if (cls) e.className = cls; Object.assign(e.style, style || {}); parent.appendChild(e); return e; };
  const img = (src, cls, style, parent) => { const e = el('img', cls, style, parent); e.src = src; return e; };

  function logoDisc(x, y, d) {
    const wrap = el('div', 'abs', { left: x + 'px', top: y + 'px', width: d + 'px', height: d + 'px', borderRadius: '50%', overflow: 'hidden',
      boxShadow: `0 0 0 ${d * .03}px ${C.ring}, 0 ${d * .04}px ${d * .1}px rgba(0,0,0,.18)` });
    img(C.avatar, 'art', {}, wrap);
  }

  function textBlock(sx, sy, sw, sh, withLogo) {
    let tx = sx, tw = sw;
    if (withLogo) { const d = sh * .96; logoDisc(sx, sy + (sh - d) / 2, d); tx = sx + d + sh * .14; tw = sx + sw - tx; }
    const title = el('div', 'abs title', { fontSize: '200px' }); title.textContent = C.title;
    let f = Math.min(200 * tw / title.offsetWidth, sh * .5); title.style.fontSize = f + 'px';
    const slogan = el('div', 'abs slogan', { fontSize: f * .3 + 'px', padding: `${f * .1}px ${f * .22}px`, background: C.sloganStyle === 'plain' ? 'none' : C.accent,
      borderRadius: C.sloganStyle === 'pill' ? '999px' : '3px',
      border: C.sloganStyle === 'pill' && C.pillBorder !== 'none' ? `${Math.max(3, f * .035)}px solid ${C.pillBorder || C.ink}` : 'none',
      transform: C.sloganStyle === 'tape' ? 'rotate(-2deg)' : 'none' });
    slogan.textContent = C.slogan;
    if (slogan.offsetWidth > tw) slogan.style.fontSize = f * .3 * tw / slogan.offsetWidth + 'px';
    const tH = title.offsetHeight, gap = f * .14, blockH = tH + gap + slogan.offsetHeight, top = sy + (sh - blockH) / 2;
    const tl = withLogo ? tx : tx + (tw - title.offsetWidth) / 2;
    title.style.left = tl + 'px'; title.style.top = top + 'px';
    slogan.style.left = (withLogo ? tl + f * .04 : tx + (tw - slogan.offsetWidth) / 2) + 'px'; slogan.style.top = top + tH + gap + 'px';
    if (C.titleHighlight) {
      const hl = el('div', 'abs', { left: tl - f * .06 + 'px', top: top + tH * .52 + 'px', width: title.offsetWidth + f * .12 + 'px', height: tH * .4 + 'px',
        background: C.titleHighlight, borderRadius: f * .06 + 'px', transform: 'rotate(-1deg)', opacity: .9 });
      root.insertBefore(hl, title);
    }
    // halo lembut di belakang blok teks agar terbaca di atas ilustrasi apa pun
    const pad = f * .35, bx = withLogo ? sx - pad : Math.min(tl, parseFloat(slogan.style.left)) - pad;
    const bw = (withLogo ? sx + sw : Math.max(tl + title.offsetWidth, parseFloat(slogan.style.left) + slogan.offsetWidth)) - bx + pad;
    const halo = el('div', 'abs', { left: bx + 'px', top: top - pad + 'px', width: bw + 'px', height: blockH + 2 * pad + 'px',
      background: `radial-gradient(closest-side, ${C.halo} 60%, transparent)`, filter: `blur(${f * .1}px)` });
    root.insertBefore(halo, root.children[1] || null);
  }

  function art(src, focus = [.5, .5]) { img(src, 'art', { objectPosition: `${focus[0] * 100}% ${focus[1] * 100}%` }); }

  const ready = Promise.all([document.fonts.load(`${C.font.weight} 40px ${C.font.family}`), document.fonts.load(`${C.sloganFont.weight} 40px ${C.sloganFont.family}`)]);
  ready.then(() => {
    if (A === 'logo') art(C.avatar);
    if (A === 'watermark') img(C.avatar, 'art', { borderRadius: '50%' });
    if (A === 'banner' || A === 'fbcover') { art(C.banner, C.bannerFocus); textBlock(...SAFE[A]); }
    return Promise.all([...document.images].map(i => i.decode().catch(() => {})));
  }).then(() => { document.title = 'ready'; });
})();
