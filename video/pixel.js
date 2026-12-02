/* pixel.js — moteur « arcade pixel » (format TikTok par défaut depuis déc. 2026).
   Ciel étoilé, sol en grille néon, faisceaux, texte machine à écrire, perso pixel, cartes photo,
   quiz VRAI / FAUX 1:1, score, chrono, sunburst, bouton néon « LIEN EN BIO », musique chiptune originale.
   Inliné par build.mjs ; nécessite lib.js. Polices : PX (Press Start 2P), SK (Silkscreen). */
const pxs = s => String(s).normalize('NFD').replace(/[\u0300-\u036f]/g, ''); // la police pixel n'a pas les capitales accentuées
const PC = { night: '#0A1233', night2: '#18286A', neon: '#3D6BFF', yellow: '#FFD23F', green: '#2BD96B', red: '#FF3B5C', pink: '#FF4FA3', violet: '#7B4DFF', white: '#F4F4F8' };

// ---------- décor ----------
function PixelBG(stage, { seed = 3 } = {}) {
  const R = rng(seed);
  const root = E(stage, `background:linear-gradient(180deg,#060B22 0%,${PC.night} 35%,${PC.night2} 82%,#0B1338 100%)`, '', 'full');
  // étoiles (2 couches) + croix scintillantes
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H; cv.style.cssText = 'position:absolute;left:0;top:0';
  const g = cv.getContext('2d');
  for (let i = 0; i < 420; i++) { const a = .25 + R() * .6, s = R() < .85 ? 2 : 4; g.fillStyle = `rgba(255,255,255,${a})`; g.fillRect(Math.floor(R() * W / 2) * 2, Math.floor(R() * 1700 / 2) * 2, s, s); }
  root.appendChild(cv);
  const tw = Array.from({ length: 16 }, () => { const e = E(root, 'width:28px;height:28px', `<svg viewBox="0 0 7 7" width="28" height="28" shape-rendering="crispEdges"><path d="M3 0h1v3h3v1H4v3H3V4H0V3h3z" fill="#DDE6FF"/></svg>`, 'L'); return { e, x: R() * 1000 + 40, y: R() * 1550 + 60, p: R() * 6, f: 1 + R() * 2 }; });
  // halo vertical au centre
  E(root, `background:radial-gradient(ellipse 45% 60% at 50% 55%,rgba(61,107,255,.22),transparent 70%)`, '', 'full');
  // sol : ligne d'horizon + grille en perspective
  const HY = 1640;
  const fl = document.createElement('canvas'); fl.width = W; fl.height = H - HY; fl.style.cssText = `position:absolute;left:0;top:${HY}px`;
  root.appendChild(fl); const fg = fl.getContext('2d');
  E(root, `left:0;top:${HY - 3}px;width:1080px;height:6px;background:#6F95FF;box-shadow:0 0 24px 6px rgba(80,130,255,.8)`, '', 'L');
  const drawFloor = t => {
    const gh = H - HY; fg.clearRect(0, 0, W, gh);
    const grd = fg.createLinearGradient(0, 0, 0, gh); grd.addColorStop(0, '#0E1A55'); grd.addColorStop(1, '#050920'); fg.fillStyle = grd; fg.fillRect(0, 0, W, gh);
    fg.strokeStyle = 'rgba(90,140,255,.55)'; fg.lineWidth = 2;
    for (let i = -14; i <= 14; i++) { fg.beginPath(); fg.moveTo(540 + i * 22, 0); fg.lineTo(540 + i * 160, gh); fg.stroke(); }
    const sc = (t * .6) % 1;
    for (let k = 0; k < 9; k++) { const z = (k + sc) / 9, y = Math.pow(z, 2.2) * gh; fg.globalAlpha = .25 + .6 * z; fg.beginPath(); fg.moveTo(0, y); fg.lineTo(W, y); fg.stroke(); }
    fg.globalAlpha = 1;
  };
  // faisceaux lumineux
  const beams = [0, 1].map(i => E(root, `width:240px;height:3200px;background:linear-gradient(90deg,transparent,rgba(255,236,190,${i ? .10 : .16}) 40%,rgba(255,250,235,${i ? .16 : .26}) 50%,rgba(255,236,190,${i ? .10 : .16}) 60%,transparent);mix-blend-mode:screen`, '', 'L'));
  // scanlines + vignette
  E(stage, `background:repeating-linear-gradient(0deg,rgba(0,0,0,.10) 0 2px,transparent 2px 5px);pointer-events:none`, '', 'full');
  E(stage, `background:radial-gradient(ellipse 80% 70% at 50% 45%,transparent 60%,rgba(0,0,10,.45) 100%)`, '', 'full');
  return t => {
    tw.forEach(o => { const k = .5 + .5 * Math.sin(t * o.f + o.p); o.e.style.transform = `translate(${o.x}px,${o.y}px) scale(${.5 + k * .7})`; o.e.style.opacity = .3 + .7 * k; });
    beams.forEach((b, i) => { const x = ((t * (i ? 90 : 140) + i * 700) % 2200) - 600; b.style.transform = `translate(${x}px,-700px) rotate(${i ? -18 : 14}deg)`; });
    drawFloor(t);
  };
}

// ---------- texte machine à écrire (« UN SEUL EST {VRAI} ») ----------
// {mot} = couleur d'accent ; renvoie el avec el.type(t, t0, cps, color)
function PType(parent, txt, { size = 56, color = PC.white, accent = PC.green, font = 'PX', ls = .08, shadow = true } = {}) {
  const el = E(parent, `font:${size}px ${font};color:${color};letter-spacing:${ls}em;white-space:nowrap;line-height:1.3;${shadow ? 'text-shadow:0 6px 0 rgba(0,0,0,.55)' : ''};text-align:center`, '', 'T');
  const chars = []; let acc = false; if (font === 'PX') txt = pxs(txt);
  for (const ch of txt) { if (ch === '{') { acc = true; continue; } if (ch === '}') { acc = false; continue; } if (ch === '|') { el.appendChild(document.createElement('br')); chars.push(null); continue; } const s = document.createElement('span'); s.textContent = ch; if (acc) s.style.color = accent; el.appendChild(s); chars.push(s); }
  const cur = document.createElement('span'); cur.style.cssText = `display:inline-block;width:.8em;height:1em;background:${color};vertical-align:-.12em;margin-left:.05em`; el.appendChild(cur);
  el.n = chars.filter(Boolean).length;
  el.type = (t, t0, cps = 24, hideCur = 1.2) => {
    const n = Math.floor((t - t0) * cps); let k = 0;
    chars.forEach(s => { if (!s) return; s.style.visibility = k < n ? 'visible' : 'hidden'; k++; });
    const done = n >= el.n; cur.style.visibility = (!done || (t - t0 - el.n / cps < hideCur && Math.floor(t * 4) % 2 === 0)) ? 'visible' : 'hidden';
    if (!done) { /* place le curseur après le dernier caractère visible */ let last = null, j = 0; chars.forEach(s => { if (s && j++ < n) last = s; }); (last || el.firstChild).after(cur); } else el.appendChild(cur);
  };
  return el;
}

// ---------- perso pixel ----------
function PixelGuy(parent, { scale = 10, skin = '#F1C27D', skinD = '#D9A066', hair = '#5A3A22', suit = '#F2F2F5', suitD = '#B9BCC8', accent = '#C6FF3D', shoe = '#FFFFFF' } = {}) {
  const GW = 34, GH = 38, cv = document.createElement('canvas'); cv.width = GW; cv.height = GH;
  cv.style.cssText = `width:${GW * scale}px;height:${GH * scale}px;image-rendering:pixelated;position:absolute;left:0;top:0`;
  const wrap = E(parent, `width:${GW * scale}px;height:${GH * scale}px`, '', 'L'); wrap.appendChild(cv);
  const bub = E(parent, `font:${scale * 6}px PX;color:${PC.yellow};text-shadow:0 5px 0 #000`, '', 'L');
  const g = cv.getContext('2d'); g.imageSmoothingEnabled = false;
  const O = 9; // décalage horizontal du corps dans la grille
  const parts = pose => {
    const P = [];
    const r = (x, y, w, h, c) => P.push([x + O, y, w, h, c]);
    // jambes + chaussures
    r(5, 24, 6, 9, suit); r(12, 24, 6, 9, suit); r(10, 24, 3, 3, suit); r(10, 26, 1, 7, suitD); r(12, 26, 1, 7, suitD);
    r(4, 33, 7, 3, shoe); r(12, 33, 7, 3, shoe); r(4, 35, 7, 1, accent); r(12, 35, 7, 1, accent);
    // torse
    r(4, 13, 15, 12, suit); r(11, 14, 1, 11, suitD); r(8, 13, 7, 2, suitD); r(15, 16, 2, 1, accent); r(4, 23, 15, 1, suitD);
    // bras
    const armL = pose.armL || 'down', armR = pose.armR || 'down';
    if (armL === 'down') { r(1, 14, 3, 9, suit); r(1, 23, 3, 2, skin); }
    if (armL === 'up') { r(1, 5, 3, 9, suit); r(1, 3, 3, 2, skin); }
    if (armL === 'point') { r(-6, 14, 10, 3, suit); r(-8, 14, 2, 3, skin); }
    if (armR === 'down') { r(19, 14, 3, 9, suit); r(19, 23, 3, 2, skin); }
    if (armR === 'up') { r(19, 5, 3, 9, suit); r(19, 3, 3, 2, skin); }
    if (armR === 'point') { r(19, 14, 10, 3, suit); r(29, 14, 2, 3, skin); }
    // cou + tête
    r(9, 11, 5, 2, skinD);
    r(5, 1, 13, 11, skin); r(5, 1, 13, 4, hair); r(5, 5, 2, 3, hair); r(16, 5, 2, 3, hair); r(7, 5, 4, 1, hair); r(4, 3, 1, 5, skinD); r(18, 3, 1, 5, skinD);
    const eyeY = pose.look === 'up' ? 6 : 7;
    if (pose.blink) { r(8, eyeY + 1, 2, 1, '#111'); r(13, eyeY + 1, 2, 1, '#111'); }
    else { r(8, eyeY, 2, 2, '#111'); r(13, eyeY, 2, 2, '#111'); }
    if (pose.mouth === 'o') r(10, 9, 3, 2, '#5A2320'); else if (pose.mouth === 'smile') { r(9, 9, 1, 1, '#5A2320'); r(10, 10, 3, 1, '#5A2320'); r(13, 9, 1, 1, '#5A2320'); } else r(10, 10, 3, 1, '#5A2320');
    return P;
  };
  let last = '';
  const draw = pose => {
    const key = JSON.stringify(pose); if (key === last) return; last = key;
    g.clearRect(0, 0, GW, GH); const P = parts(pose);
    g.fillStyle = '#05060C'; P.forEach(([x, y, w, h]) => g.fillRect(x - 1, y - 1, w + 2, h + 2));
    P.forEach(([x, y, w, h, c]) => { g.fillStyle = c; g.fillRect(x, y, w, h); });
  };
  // pose : { x, y (pieds), armL, armR, mouth, look, bubble, t, jump }
  wrap.pose = (t, { x = 540, y = 1650, armL, armR, mouth, look, bubble = '', jump = 0, tb = 0 } = {}) => {
    const blink = (t % 3.1) < .12;
    draw({ armL, armR, mouth, look, blink });
    const bob = Math.round(Math.sin(t * 4) * 1) * scale, wv = armR === 'up' ? Math.round(Math.sin(t * 14)) * scale : 0;
    wrap.style.transform = `translate(${x - (O + 11.5) * scale}px,${y - GH * scale + bob - jump}px)`;
    on(bub, !!bubble); if (bubble) { bub.textContent = bubble; const k = spring(t - tb, 18, .4); bub.style.transform = P(x + scale, y - GH * scale - scale * 5 - jump) + ` scale(${k})`; }
    cv.style.transform = wv ? `translateX(${wv * 0}px)` : '';
  };
  return wrap;
}

// ---------- étiquettes pixel ----------
const PTag = (parent, txt, bg = PC.yellow, fg = '#0A0A12', size = 30, font = 'PX') => E(parent, `font:${size}px ${font};color:${fg};background:${bg};padding:${size * .45}px ${size * .6}px ${size * .3}px;letter-spacing:.06em;box-shadow:0 0 0 4px #05060C,0 8px 0 4px rgba(0,0,0,.45);white-space:nowrap;width:max-content;line-height:1`, font === 'PX' ? pxs(txt) : txt, 'L');

// ---------- carte photo (cadre blanc) ----------
// img = data URI ; crop = [ox, oy, ow, oh, iw, ih] optionnel ; w,h = taille intérieure
function PCard(parent, img, { w = 420, h = 520, crop = null, tag = null, tagBg = PC.yellow, tagFg = '#0A0A12', cap = '', capColor = PC.green } = {}) {
  const c = E(parent, `width:${w + 36}px;height:${h + 36}px;background:linear-gradient(180deg,#FFFFFF,#D9DCE6);border-radius:14px;padding:18px;box-shadow:0 0 0 5px #05060C,0 18px 40px rgba(0,0,0,.55)`, '', 'L');
  const ph = E(c, `width:${w}px;height:${h}px;border-radius:6px;overflow:hidden;background:#222 center/cover no-repeat;${img ? `background-image:url(${img})` : ''}`, '');
  if (crop) { const [ox, oy, ow, oh, iw, ih] = crop, s = Math.max(w / ow, h / oh); ph.style.backgroundSize = `${iw * s}px ${ih * s}px`; ph.style.backgroundPosition = `${-ox * s + (w - ow * s) / 2}px ${-oy * s + (h - oh * s) / 2}px`; }
  c.ph = ph;
  c.tag = tag ? PTag(c, tag, tagBg, tagFg, 24) : null;
  if (c.tag) c.tag.style.transform = `translate(${(w + 36) / 2}px,-14px) translate(-50%,-50%)`;
  c.cap = cap ? E(c, `position:absolute;left:0;right:0;top:${h + 56}px;text-align:center;font:24px PX;color:${capColor};letter-spacing:.06em;text-shadow:0 4px 0 #000;white-space:nowrap`, pxs(cap)) : null;
  // cadre de verdict : coins + tampon
  c.mark = E(c, `position:absolute;inset:-6px;pointer-events:none`, '');
  const corner = (css) => E(c.mark, `position:absolute;width:56px;height:56px;${css}`);
  c.corners = [corner('left:0;top:0;border-left:8px solid;border-top:8px solid'), corner('right:0;top:0;border-right:8px solid;border-top:8px solid'), corner('left:0;bottom:0;border-left:8px solid;border-bottom:8px solid'), corner('right:0;bottom:0;border-right:8px solid;border-bottom:8px solid')];
  c.stamp = E(c.mark, `position:absolute;left:30px;bottom:44px;font:34px PX;padding:14px 18px 8px;border:6px solid;background:rgba(0,0,0,.55);transform:rotate(-8deg);letter-spacing:.04em;white-space:nowrap`, '');
  c.badge = E(c, `position:absolute;right:-26px;top:-26px;width:64px;height:64px;display:flex;align-items:center;justify-content:center;font:38px PX;color:#fff;box-shadow:0 0 0 5px #05060C`, '');
  on(c.mark, false); on(c.badge, false);
  // verdict(t, t0, 'legit' | 'fake')
  c.verdict = (t, t0, kind) => {
    const v = t >= t0; on(c.mark, v); on(c.badge, v); if (!v) return;
    const col = kind === 'legit' ? PC.green : PC.red, k = spring(t - t0, 18, .5);
    c.corners.forEach(e => e.style.borderColor = col);
    c.stamp.style.color = col; c.stamp.style.borderColor = col; c.stamp.textContent = kind === 'legit' ? 'LEGIT ✓' : '1:1';
    if (kind !== 'legit') { c.stamp.style.left = '50%'; c.stamp.style.top = '40px'; c.stamp.style.bottom = ''; c.stamp.style.transform = 'translateX(-50%) rotate(-6deg)'; }
    c.stamp.style.scale = String(lerp(2.4, 1, k)); c.stamp.style.opacity = clamp(k * 3);
    c.mark.style.transform = `scale(${lerp(1.15, 1, k)})`;
    c.badge.style.background = col; c.badge.textContent = kind === 'legit' ? '✓' : '✕'; c.badge.style.transform = `scale(${spring(t - t0 - .05, 20, .4)})`;
  };
  return c;
}

// ---------- score (■■□ 1/3) ----------
function PScore(parent, N) {
  const el = E(parent, `display:flex;align-items:center;gap:14px;padding:14px 26px 10px;border-radius:40px;border:4px solid ${PC.neon};background:rgba(5,8,30,.75);width:max-content;box-shadow:0 0 18px rgba(61,107,255,.6)`, '', 'L');
  const sq = Array.from({ length: N }, () => E(el, `width:26px;height:26px;background:#2A3366;box-shadow:0 0 0 3px #05060C`));
  const tx = E(el, `font:26px PX;color:#fff;margin-left:10px`, `0/${N}`);
  const plus = Tx(parent, '+1', `font:40px PX;color:${PC.green};text-shadow:0 5px 0 #000`); on(plus, false);
  // hits = [t de chaque point gagné] ; cur = index de la question en cours
  el.set = (t, hits, x, y, cur = 0) => {
    el.style.transform = P(x, y);
    const n = hits.filter(h => t >= h).length; tx.textContent = `${n}/${N}`;
    sq.forEach((s, i) => s.style.background = i < n ? PC.green : (i === cur ? PC.yellow : '#2A3366'));
    const lastH = hits.filter(h => t >= h).pop(); const d = lastH !== undefined ? t - lastH : 9;
    on(plus, d < .8); if (d < .8) { plus.style.transform = P(x + 260, y - 20 - d * 60); plus.style.opacity = 1 - seg(d, .5, .8); }
  };
  return el;
}

// ---------- chrono circulaire ----------
function PCount(parent) {
  const el = E(parent, 'width:120px;height:120px', `<svg viewBox="0 0 120 120" width="120" height="120"><circle cx="60" cy="60" r="50" fill="rgba(5,8,30,.8)" stroke="#2A3366" stroke-width="10"/><circle class="arc" cx="60" cy="60" r="50" fill="none" stroke="${PC.yellow}" stroke-width="10" stroke-dasharray="314" transform="rotate(-90 60 60)"/></svg><div class="n" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:56px PX;color:${PC.yellow};padding-top:8px">3</div>`, 'L');
  const arc = el.querySelector('.arc'), n = el.querySelector('.n');
  el.set = (t, t0, dur = 3, x = 540, y = 220) => { const u = seg(t, t0, t0 + dur); on(el, t >= t0 && t < t0 + dur + .2); el.style.transform = P(x, y) + ` scale(${spring(t - t0, 16, .5)})`; n.textContent = String(Math.max(1, 3 - Math.floor(u * 3))); arc.setAttribute('stroke-dashoffset', String(314 * ((u * 3) % 1))); };
  return el;
}

// ---------- sunburst ----------
function PBurst(parent, { c1 = 'rgba(214,196,150,.42)', c2 = 'rgba(20,28,70,.0)' } = {}) {
  // rayons nets, beige doux sur le bleu nuit (comme les références), pas de dégradé chaud
  const el = E(parent, `width:3200px;height:3200px;background:repeating-conic-gradient(${c1} 0deg 9deg,${c2} 9deg 20deg);-webkit-mask:radial-gradient(circle,#000 18%,rgba(0,0,0,.35) 45%,transparent 60%)`, '', 'L');
  el.set = (t, t0, t1, x = 540, y = 700) => { const v = t >= t0 && t < t1; on(el, v); if (v) { el.style.transform = P(x, y) + ` rotate(${t * 12}deg) scale(${spring(t - t0, 10, .7)})`; el.style.opacity = 1 - seg(t, t1 - .2, t1); } };
  return el;
}

// ---------- bouton néon + flèches ----------
function PButton(parent, txt = 'LIEN EN BIO', { color = PC.violet, size = 60 } = {}) {
  const el = E(parent, `font:${size}px PX;color:#fff;background:linear-gradient(180deg,#9C7BFF,${color});padding:${size * .55}px ${size * .7}px ${size * .4}px;border-radius:26px;border:5px solid #CDB9FF;box-shadow:0 0 0 5px #05060C,0 0 40px 10px rgba(123,77,255,.65),0 10px 0 5px #2B1470;letter-spacing:.06em;white-space:nowrap;width:max-content`, pxs(txt), 'L');
  const arr = E(parent, `display:flex;gap:30px;width:max-content`, [0, 1, 2].map(() => `<svg viewBox="0 0 8 7" width="44" height="38" shape-rendering="crispEdges"><path d="M4 0h0v0L8 7H0z" fill="${PC.yellow}"/></svg>`).join(''), 'L');
  el.set = (t, t0, x = 540, y = 1000, arrows = true) => { const v = t >= t0; on(el, v); on(arr, v && arrows); if (!v) return; const k = spring(t - t0, 14, .5), pulse = 1 + .03 * Math.sin(t * 8); el.style.transform = P(x, y) + ` scale(${k * pulse})`; arr.style.transform = P(x, y - 130 + Math.round(Math.sin(t * 8) * 2) * 4) + ` scale(${k})`; };
  return el;
}

// ---------- panneaux de fond verdict (vert à gauche / rose à droite) ----------
function PPanels(parent) {
  const L = E(parent, `width:540px;background:linear-gradient(180deg,rgba(20,150,90,.55),rgba(20,150,90,.15))`, '', 'L'), Rr = E(parent, `width:540px;background:linear-gradient(180deg,rgba(220,40,110,.5),rgba(220,40,110,.12))`, '', 'L');
  return (t, tl, tr, y0 = 240, y1 = 1640) => { [[L, tl, 0], [Rr, tr, 540]].forEach(([e, t0, x]) => { const v = t0 != null && t >= t0; on(e, v); if (v) { const k = easeOut(seg(t, t0, t0 + .25)); e.style.height = (y1 - y0) * k + 'px'; e.style.transform = `translate(${x}px,${y0}px)`; } }); };
}

// ---------- sons chiptune ----------
function PixelSFX(ctx) {
  const out = ctx.createGain(); out.gain.value = .8; out.connect(ctx.destination);
  const tone = (t, d, type, f0, f1, g, a = .002) => { const o = ctx.createOscillator(); o.type = type; o.frequency.setValueAtTime(f0, t); if (f1 !== f0) o.frequency.linearRampToValueAtTime(f1, t + d); const gg = ctx.createGain(); gg.gain.setValueAtTime(0.0001, t); gg.gain.exponentialRampToValueAtTime(g, t + a); gg.gain.setValueAtTime(g, t + d * .7); gg.gain.exponentialRampToValueAtTime(0.0001, t + d); o.connect(gg).connect(out); o.start(t); o.stop(t + d + .02); };
  const r = rng(9), nb = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate), nd = nb.getChannelData(0); for (let i = 0; i < nd.length; i++) nd[i] = r() * 2 - 1;
  const noise = (t, d, f, g) => { const s = ctx.createBufferSource(); s.buffer = nb; const fl = ctx.createBiquadFilter(); fl.type = 'bandpass'; fl.frequency.value = f; const gg = ctx.createGain(); gg.gain.setValueAtTime(g, t); gg.gain.exponentialRampToValueAtTime(0.0001, t + d); s.connect(fl).connect(gg).connect(out); s.start(t); s.stop(t + d + .02); };
  return {
    tone, noise,
    type: (t0, n, cps = 24, g = .05) => { for (let i = 0; i < n; i++) tone(t0 + i / cps, .025, 'square', 1500 + (i % 3) * 180, 1500 + (i % 3) * 180, g); },
    select: (t, g = .12) => { tone(t, .06, 'square', 660, 660, g); tone(t + .06, .08, 'square', 990, 990, g); },
    coin: (t, g = .12) => { tone(t, .07, 'square', 988, 988, g); tone(t + .07, .25, 'square', 1319, 1319, g); },
    good: (t, g = .12) => [523, 659, 784, 1047].forEach((f, i) => tone(t + i * .07, .12, 'square', f, f, g)),
    bad: (t, g = .14) => { tone(t, .18, 'square', 220, 180, g); tone(t + .2, .3, 'square', 165, 120, g); },
    beep: (t, f = 880, g = .12) => tone(t, .12, 'square', f, f, g),
    whoosh: (t, g = .25) => { const s = ctx.createBufferSource(); s.buffer = nb; const fl = ctx.createBiquadFilter(); fl.type = 'bandpass'; fl.Q.value = 1.2; fl.frequency.setValueAtTime(400, t - .25); fl.frequency.exponentialRampToValueAtTime(3500, t + .1); const gg = ctx.createGain(); gg.gain.setValueAtTime(0.0001, t - .25); gg.gain.exponentialRampToValueAtTime(g, t); gg.gain.exponentialRampToValueAtTime(0.0001, t + .2); s.connect(fl).connect(gg).connect(out); s.start(t - .25); s.stop(t + .25); },
    power: (t, g = .1) => { for (let i = 0; i < 10; i++) tone(t + i * .035, .04, 'square', 300 + i * 90, 300 + i * 90, g); },
    jingle: (t, g = .11) => [[784, 0], [988, .1], [1175, .2], [1568, .3], [1175, .45], [1568, .55]].forEach(([f, d]) => tone(t + d, .14, 'square', f, f, g)),
  };
}

// musique chiptune originale (≈128 BPM, la mineur : basse triangle, arpèges carrés, batterie bruit)
function PixelMusic(ctx, END, silent = () => false, { bpm = 128, gain = .4 } = {}) {
  const s16 = 60 / bpm / 4, out = ctx.createGain(); out.gain.value = gain; out.connect(ctx.destination);
  const tone = (t, d, type, f, g) => { const o = ctx.createOscillator(); o.type = type; o.frequency.value = f; const gg = ctx.createGain(); gg.gain.setValueAtTime(0.0001, t); gg.gain.exponentialRampToValueAtTime(g, t + .004); gg.gain.setValueAtTime(g, t + d * .6); gg.gain.exponentialRampToValueAtTime(0.0001, t + d); o.connect(gg).connect(out); o.start(t); o.stop(t + d + .02); };
  const r = rng(4), nb = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate), nd = nb.getChannelData(0); for (let i = 0; i < nd.length; i++) nd[i] = r() * 2 - 1;
  const nz = (t, d, f, g) => { const s = ctx.createBufferSource(); s.buffer = nb; const fl = ctx.createBiquadFilter(); fl.type = 'highpass'; fl.frequency.value = f; const gg = ctx.createGain(); gg.gain.setValueAtTime(g, t); gg.gain.exponentialRampToValueAtTime(0.0001, t + d); s.connect(fl).connect(gg).connect(out); s.start(t, r() * .5); s.stop(t + d + .02); };
  const CH = [[220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 293.7], [164.8, 207.7, 246.9]]; // Am F G E
  for (let st = 0, t = 0; t < END; st++, t = st * s16) {
    if (silent(t)) continue;
    const bar = Math.floor(st / 16), i = st % 16, ch = CH[bar % 4];
    if (i % 4 === 0) { tone(t, .12, 'triangle', 110, .5); nz(t, .04, 200, .18); }
    if (i === 4 || i === 12) nz(t, .12, 1500, .35);
    if (i % 2 === 0) nz(t, .025, 7000, .08);
    tone(t, s16 * .9, 'triangle', ch[0] / 2, .28);
    if (bar >= 1) tone(t, s16 * .7, 'square', ch[i % 3] * (i % 8 < 4 ? 2 : 4), .035);
  }
}

// ---------- icônes pixel (grilles) ----------
const PX_ICONS = {
  globe: { p: { k: '#05060C', b: '#2F6BFF', g: '#2BD96B', w: '#9FC0FF' }, r: ['....kkkk....', '..kkbbbbkk..', '.kbbggbbbwk.', '.kbgggbbbbk.', 'kbbggggbbggk', 'kbbbggbbgggk', 'kbbbbbbbggbk', 'kbggbbbbbbbk', '.kbgggbbbbk.', '.kbbggbbbbk.', '..kkbbbbkk..', '....kkkk....'] },
  plane: { p: { k: '#05060C', w: '#F4F4F8', g: '#9AA3B8', r: '#FF3B5C' }, r: ['.....kk.....', '.....kwk....', '.....kwwk...', 'kk...kwwk...', 'kwk.kkwwkkkk', 'kwwkwwwwwwwk', 'kgwwwwwwwwrk', 'kkkkkwwwkkkk', '....kwwk....', '....kwk.....', '....kk......', '............'] },
  house: { p: { k: '#05060C', r: '#FF3B5C', y: '#FFD23F', d: '#7A4E2D', b: '#9FC0FF' }, r: ['.....kk.....', '....krrk....', '...krrrrk...', '..krrrrrrk..', '.krrrrrrrrk.', 'kkkkkkkkkkkk', '.kyyyyyyyyk.', '.kybbyyddyk.', '.kybbyyddyk.', '.kyyyyyddyk.', '.kyyyyyddyk.', '.kkkkkkkkkk.'] },
  box: { p: { k: '#05060C', o: '#C8955A', d: '#A57540', t: '#F0DCA8' }, r: ['kkkkkkkkkkkk', 'kooootttoook', 'kooootttoook', 'kddddtttdddk', 'kooooooooook', 'kooooooooook', 'kooooooooook', 'kooooooooook', 'kooooooooook', 'kddddddddddk', 'kkkkkkkkkkkk'] },
  heart: { p: { k: '#05060C', r: '#FF3B5C', w: '#FFB3C1' }, r: ['............', '.kkk....kkk.', 'krwrk..krrrk', 'krrrrkkrrrrk', 'krrrrrrrrrrk', 'krrrrrrrrrrk', '.krrrrrrrrk.', '..krrrrrrk..', '...krrrrk...', '....krrk....', '.....kk.....', '............'] },
  heartE: { p: { k: '#05060C', g: '#2A3366' }, r: ['............', '.kkk....kkk.', 'kgggk..kgggk', 'kggggkkggggk', 'kggggggggggk', 'kggggggggggk', '.kggggggggk.', '..kggggggk..', '...kggggk...', '....kggk....', '.....kk.....', '............'] },
  gavel: { p: { k: '#05060C', b: '#8B5A3C', d: '#5A3A22', y: '#FFD23F' }, r: ['..kkkkkk....', '.kbbbbbbk...', '.kbbbbbbk...', '.kddddddk...', '..kkkbkkk...', '....kbk.....', '....kbk.....', '....kbk.....', '....kbk.....', '..kkkkkkkk..', '.kyyyyyyyyk.', 'kkkkkkkkkkkk'] },
  lock: { p: { k: '#05060C', y: '#FFD23F', o: '#C9981A', g: '#BFC6D8' }, r: ['...kkkkkk...', '..kggggggk..', '.kgk....kgk.', '.kgk....kgk.', '.kgk....kgk.', 'kkkkkkkkkkkk', 'kyyyyyyyyyyk', 'kyyyykkyyyyk', 'kyyyykkyyyyk', 'kyyyyykyyyyk', 'kooooooooook', 'kkkkkkkkkkkk'] },
};
function PIcon(parent, name, scale = 12) {
  const ic = PX_ICONS[name], rows = ic.r.map(r => r.padEnd(12, '.').slice(0, 12)), cv = document.createElement('canvas');
  cv.width = 12; cv.height = rows.length; const g = cv.getContext('2d');
  rows.forEach((r, y) => [...r].forEach((ch, x) => { if (ic.p[ch]) { g.fillStyle = ic.p[ch]; g.fillRect(x, y, 1, 1); } }));
  cv.style.cssText = `width:${12 * scale}px;height:${rows.length * scale}px;image-rendering:pixelated;display:block`;
  const el = E(parent, '', '', 'L'); el.appendChild(cv); return el;
}

// ---------- barre de censure « BIP » ----------
function PCensor(parent, w = 760) {
  const el = E(parent, `width:${w}px;height:170px;background:#05060C;box-shadow:0 0 0 6px #fff;display:flex;align-items:center;justify-content:center;font:110px PX;color:${PC.red};letter-spacing:.1em`, 'BIP', 'L');
  el.set = (t, t0, x = 540, y = 560) => { const v = t > t0 - .02; on(el, v); if (v) { el.style.transform = P(x, y) + ` rotate(-3deg) scale(${lerp(1.6, 1, spring(t - t0, 22, .5))})`; el.style.color = Math.floor(t * 10) % 2 ? PC.red : '#fff'; } };
  return el;
}
// ---------- jauge pixel (12 segments vert → rouge) ----------
function PGauge(parent, label = 'FLOCO-METRE') {
  const w = E(parent, `display:flex;flex-direction:column;gap:16px;width:max-content;align-items:center`, `<div style="font:30px PX;color:#fff;letter-spacing:.08em;text-shadow:0 4px 0 #000">${pxs(label)}</div>`, 'L');
  const row = E(w, `display:flex;gap:8px;padding:10px;background:rgba(5,8,30,.85);box-shadow:0 0 0 4px #05060C,0 0 0 8px #2A3366`);
  const segs = Array.from({ length: 12 }, () => E(row, `width:56px;height:64px;background:#1B2250`));
  const pct = E(w, `font:56px PX;color:#fff;text-shadow:0 5px 0 #000`, '0%');
  const COL = i => i < 4 ? PC.green : i < 8 ? PC.yellow : PC.red;
  w.set = (t, v, x = 540, y = 1060) => { w.style.transform = P(x, y); const n = Math.round(v * 12); segs.forEach((e, i) => e.style.background = i < n ? COL(i) : '#1B2250'); pct.textContent = Math.round(v * 100) + '%'; pct.style.color = v >= .99 ? (Math.floor(t * 8) % 2 ? PC.red : '#fff') : '#fff'; };
  return w;
}
// ---------- bulle de dialogue pixel ----------
function PSay(parent, txt, { size = 30, bg = '#fff', fg = '#0A0A12' } = {}) {
  return E(parent, `font:${size}px PX;color:${fg};background:${bg};padding:22px 26px 16px;letter-spacing:.04em;line-height:1.4;box-shadow:0 0 0 5px #05060C,0 10px 0 5px rgba(0,0,0,.4);width:max-content;max-width:820px;white-space:normal;text-align:center`, pxs(txt), 'L');
}
// gros texte pixel (GROS FLOCO, GAME OVER, COUPABLE…)
function PBig(parent, html, color = PC.yellow, size = 150, shadow = '#B8860B') {
  return E(parent, `font:${size}px PX;color:${color};text-shadow:8px 8px 0 #05060C,0 12px 0 ${shadow};letter-spacing:.02em;text-align:center;line-height:1.15;white-space:nowrap`, pxs(html), 'T');
}
