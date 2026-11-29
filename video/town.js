/* town.js — moteur « storytime 3D » commun (ville low-poly, personnages en blocs, sous-titre jaune,
   musique originale). Inliné par build.mjs. Nécessite three.min.js + lib.js. */
const C3 = { sky: 0x7EC8F5, grass: 0x6CC24A, road: 0x4A4F57, side: 0xC9CCD3, zab: 0x8E949C, zabD: 0x5B6068, white: 0xF4F4F4, black: 0x151518 };
const SKINS = ['#F2C9A0', '#E0AC7E', '#C68A5E', '#8D5A3B', '#F5D7B8'];

function Town(stage, { seed = 2026, shop = null, extra = null } = {}) {
  const R = rng(seed);
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(W, H); renderer.domElement.style.cssText = 'position:absolute;left:0;top:0;width:1080px;height:1920px';
  stage.appendChild(renderer.domElement);
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(C3.sky); scene.fog = new THREE.Fog(C3.sky, 60, 140);
  const cam = new THREE.PerspectiveCamera(50, W / H, .1, 400);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x6a8a5a, .75));
  const sun = new THREE.DirectionalLight(0xffffff, .8); sun.position.set(20, 40, 25); scene.add(sun);
  const M = c => new THREE.MeshLambertMaterial({ color: c });
  const box = (w, h, d, c, x = 0, y = 0, z = 0, parent = scene) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), Array.isArray(c) ? c : M(c)); m.position.set(x, y, z); parent.add(m); return m; };
  const texTxt = (txt, bg, fg, w = 512, h = 128, font = 'bold 72px AB') => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.fillStyle = bg; g.fillRect(0, 0, w, h); g.fillStyle = fg; g.font = font; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, w / 2, h / 2 + 4); return new THREE.CanvasTexture(c); };
  const signMat = (txt, bg, fg, w = 512, h = 96, font = 'bold 64px AB') => { const d = M(0x111111); return [d, d, d, d, new THREE.MeshBasicMaterial({ map: texTxt(txt, bg, fg, w, h, font) }), d]; };
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  // sol, route, trottoirs
  box(400, .2, 400, C3.grass, 0, -.1, 0);
  box(400, .05, 8, C3.road, 0, .03, 0);
  for (let x = -200; x < 200; x += 6) box(3, .02, .3, 0xffffff, x, .07, 0);
  box(400, .3, 4, C3.side, 0, .15, -6); box(400, .3, 4, C3.side, 0, .15, 6);
  // maisons
  const HC = [0xF4B6C2, 0xFFE08A, 0xA7D8F0, 0xC8E6A0, 0xF7C59F, 0xD7C4F0, 0xffffff], RC = [0xD9534F, 0x3B5BA5, 0x8B5A3C, 0x4A4F57];
  const house = (x, z, rot, i) => {
    const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rot; scene.add(g);
    const w = 6 + (i % 3), h = 4 + (i % 2) * 1.5;
    box(w, h, 6, HC[i % HC.length], 0, h / 2, 0, g);
    const roof = new THREE.Mesh(new THREE.ConeGeometry(w * .78, 3, 4), M(RC[i % RC.length])); roof.position.set(0, h + 1.5, 0); roof.rotation.y = Math.PI / 4; roof.scale.z = 6 / w; g.add(roof);
    box(1.2, 2.2, .1, 0x7A4E2D, 0, 1.1, 3.02, g);
    box(1.2, 1, .1, 0xBFE6FF, -w / 3.2, h * .6, 3.02, g); box(1.2, 1, .1, 0xBFE6FF, w / 3.2, h * .6, 3.02, g);
  };
  let hi = 0; for (let x = -90; x <= 90; x += 10) { if (!shop || Math.abs(x) > 8) house(x, -13, 0, hi++); house(x + 5, 13, Math.PI, hi++); }
  // bâtiment principal (boutique / point relais…)
  let shopG = null;
  if (shop) {
    shopG = new THREE.Group(); shopG.position.set(0, 0, -13); scene.add(shopG);
    box(14, 7, 6, shop.color || 0x23252B, 0, 3.5, 0, shopG);
    box(10, 1.6, .2, signMat(shop.sign, shop.signBg || '#111', shop.signFg || '#C6FF3D'), 0, 6, 3.05, shopG);
    box(10, 3.6, .1, 0xBFE6FF, 0, 2.4, 3.03, shopG);
    (shop.tags || []).forEach(([p, x]) => box(2.2, .9, .05, signMat(p, '#FF3B30', '#fff', 256, 104, 'bold 70px AB'), x, 3.2, 3.1, shopG));
  }
  for (let x = -85; x <= 85; x += 14) { const tr = box(.5, 2, .5, 0x8B5A3C, x + 7, 1, -9); const top = new THREE.Mesh(new THREE.SphereGeometry(1.6, 8, 6), M(0x4FA83D)); top.position.set(x + 7, 3, -9); scene.add(top); }
  for (let x = -80; x <= 80; x += 20) if (Math.abs(x) > 5) { box(.25, 5, .25, 0x2B2D31, x, 2.5, -6); box(1.2, .3, .5, 0xFFE27A, x, 5, -6); }
  const clouds = Array.from({ length: 12 }, (_, i) => { const g = new THREE.Group(); for (let k = 0; k < 4; k++) { const s = new THREE.Mesh(new THREE.SphereGeometry(2 + R() * 1.5, 8, 6), new THREE.MeshLambertMaterial({ color: 0xffffff, emissive: 0x888888 })); s.position.set(k * 2.4 - 3.6, R() * 1.2, R()); g.add(s); } g.position.set(-100 + i * 18, 28 + R() * 8, -40 - R() * 30); scene.add(g); return g; });

  // ---------- personnages ----------
  const faceTex = (skin, expr) => {
    const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d');
    g.fillStyle = skin; g.fillRect(0, 0, 128, 128); g.fillStyle = '#111';
    if (expr === 'shock') { g.beginPath(); g.arc(40, 52, 13, 0, 7); g.arc(88, 52, 13, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(40, 52, 5, 0, 7); g.arc(88, 52, 5, 0, 7); g.fill(); g.fillStyle = '#5A2320'; g.beginPath(); g.ellipse(64, 96, 14, 18, 0, 0, 7); g.fill(); }
    else if (expr === 'tired') { g.fillRect(28, 56, 20, 6); g.fillRect(80, 56, 20, 6); g.strokeStyle = '#111'; g.lineWidth = 6; g.beginPath(); g.moveTo(48, 96); g.lineTo(80, 92); g.stroke(); }
    else if (expr === 'pant') { g.fillRect(30, 44, 16, 20); g.fillRect(82, 44, 16, 20); g.fillStyle = '#5A2320'; g.beginPath(); g.ellipse(64, 96, 12, 10, 0, 0, 7); g.fill(); g.fillStyle = '#7FC8FF'; g.beginPath(); g.ellipse(104, 30, 6, 9, 0, 0, 7); g.fill(); }
    else {
      g.fillRect(30, 44, 16, 20); g.fillRect(82, 44, 16, 20);
      g.strokeStyle = '#111'; g.lineWidth = 7; g.lineCap = 'round'; g.beginPath();
      if (expr === 'smile') g.arc(64, 78, 22, .15 * Math.PI, .85 * Math.PI);
      else if (expr === 'smug') { g.moveTo(44, 92); g.quadraticCurveTo(70, 100, 88, 84); g.moveTo(24, 36); g.lineTo(48, 32); g.moveTo(80, 32); g.lineTo(104, 36); }
      else if (expr === 'sad') g.arc(64, 112, 22, 1.2 * Math.PI, 1.8 * Math.PI);
      else { g.moveTo(46, 92); g.lineTo(82, 92); }
      g.stroke();
    }
    return new THREE.CanvasTexture(c);
  };
  const makeChar = ({ skin = SKINS[0], top = C3.zab, pants = C3.zab, stripe = C3.zabD, hair = 0x2B1E16, cap = null, mustache = false, apron = null, shoes = C3.white, shoeAccent = null, bigShoes = false } = {}) => {
    const g = new THREE.Group(); g.rotation.order = 'YXZ'; scene.add(g);
    const faces = {}; ['neutral', 'smile', 'shock', 'smug', 'sad', 'tired', 'pant'].forEach(e => faces[e] = new THREE.MeshLambertMaterial({ map: faceTex(skin, e) }));
    const skinM = M(new THREE.Color(skin));
    const legL = new THREE.Group(), legR = new THREE.Group(); legL.position.set(-.26, 1.0, 0); legR.position.set(.26, 1.0, 0); g.add(legL, legR);
    [legL, legR].forEach(L => {
      box(.46, 1.0, .5, pants, 0, -.5, 0, L);
      const sh = bigShoes ? [.56, .3, .78] : [.48, .2, .62];
      box(sh[0], sh[1], sh[2], shoes, 0, -.95, .08, L);
      if (shoeAccent) { box(sh[0] + .02, .08, sh[2] * .7, shoeAccent, 0, -.88, .06, L); box(sh[0] + .02, .1, .18, shoeAccent, 0, -1.02, sh[2] / 2 - .02, L); }
      box(.08, .9, .52, stripe, .2 * (L === legL ? -1 : 1), -.48, 0, L);
    });
    const torso = box(1.04, 1.1, .56, top, 0, 1.55, 0, g);
    box(.06, 1.0, .58, stripe, -.5, 1.55, 0, g); box(.06, 1.0, .58, stripe, .5, 1.55, 0, g);
    if (apron) box(.9, 1.3, .05, apron, 0, 1.3, .3, g);
    const armL = new THREE.Group(), armR = new THREE.Group(); armL.position.set(-.72, 2.0, 0); armR.position.set(.72, 2.0, 0); g.add(armL, armR);
    [armL, armR].forEach(A => { box(.38, 1.0, .44, top, 0, -.45, 0, A); box(.36, .22, .4, skinM, 0, -1.03, 0, A); });
    const head = new THREE.Group(); head.position.set(0, 2.55, 0); g.add(head);
    const hm = box(.86, .86, .86, [skinM, skinM, skinM, skinM, faces.neutral, skinM], 0, .1, 0, head);
    box(.92, .26, .92, hair, 0, .58, 0, head); box(.92, .6, .2, hair, 0, .32, -.38, head);
    if (cap) { box(.96, .22, .96, cap, 0, .66, 0, head); box(.8, .06, .5, cap, 0, .56, -.6, head); }
    if (mustache) box(.5, .1, .05, 0x2B1E16, 0, -.06, .45, head);
    const shadow = new THREE.Mesh(new THREE.CircleGeometry(.8, 16), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: .22 })); shadow.rotation.x = -Math.PI / 2; shadow.position.y = .32; g.add(shadow);
    // objet tenu (colis) — attaché au bras droit
    const held = new THREE.Group(); held.position.set(-.35, -1.0, .45); armR.add(held); held.visible = false;
    box(.8, .6, .6, 0xC8955A, 0, 0, 0, held); box(.82, .1, .2, 0xF0DCA8, 0, .3, 0, held);
    const c = { g, legL, legR, armL, armR, head, hm, faces, torso, held };
    c.face = e => { if (hm.material[4] !== faces[e]) hm.material[4] = faces[e]; };
    c.pose = ({ x = 0, z = 0, y = .3, ry = 0, walk = 0, run = 0, ph = 0, wave = 0, armUp = 0, look = 0, bob = 0, jump = 0, point = 0, carry = 0, lean = 0 } = {}) => {
      g.position.set(x, y + Math.abs(Math.sin(ph)) * (.12 * walk + .3 * run) + bob + jump, z); g.rotation.set(lean, ry, 0);
      const sw = Math.sin(ph) * (.7 * walk + 1.1 * run);
      legL.rotation.x = sw; legR.rotation.x = -sw;
      armL.rotation.x = -sw * (run ? 1.2 : 1) - armUp * 2.6; armR.rotation.x = carry ? -1.2 : (sw * (run ? 1.2 : 1) - point * 1.5 - wave * 2.8); armR.rotation.z = wave ? Math.sin(ph * 3) * .3 : 0;
      held.visible = !!carry;
      head.rotation.y = look;
    };
    return c;
  };
  const PAL = [[0x111111, 0x111111, 0x444444], [0x1D2A44, 0x1D2A44, 0x3B4F7A], [0x2F47FF, 0x111111, 0xC6FF3D], [0x3A3F55, 0x3A3F55, 0x8E949C], [0x0E3B22, 0x111111, 0x3FA36C], [0xffffff, 0x111111, 0xcccccc]];
  const makeCrowd = (n, seed2 = 7) => { const r = rng(seed2); return Array.from({ length: n }, (_, i) => { const p = PAL[i % PAL.length]; const c = makeChar({ skin: SKINS[i % SKINS.length], top: p[0], pants: p[1], stripe: p[2], hair: [0x111111, 0x5A3A22, 0xC9A04A, 0x2B1E16][i % 4], cap: i % 5 === 0 ? [0x2F47FF, 0xFFD23F, 0x111111][i % 3] : null }); return { c, i, r: r() }; }); };
  const proj = v => { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H, p.z]; };
  return {
    THREE, scene, cam, renderer, M, box, texTxt, signMat, V, makeChar, makeCrowd, proj, shopG, clouds,
    shotCam(shots, t, DUR) { let i = 0; shots.forEach((s, k) => { if (t >= s[0]) i = k; }); const s = shots[i], e = i + 1 < shots.length ? shots[i + 1][0] : DUR; const u = ease(seg(t, s[0], e)); return { p: s[1].clone().lerp(s[2], u), l: s[3].clone().lerp(s[4], u), i, t0: s[0] }; },
    render(t, p, l, { fov = 50, shake = 0, sky = C3.sky } = {}) {
      clouds.forEach((c, i) => c.position.x = ((-100 + i * 18 + t * 1.5 + 300) % 220) - 110);
      cam.position.copy(p).add(V(Math.sin(t * 50) * shake, Math.cos(t * 43) * shake, 0)); cam.lookAt(l);
      if (cam.fov !== fov) { cam.fov = fov; cam.updateProjectionMatrix(); }
      scene.background.setHex(sky); scene.fog.color.setHex(sky);
      renderer.render(scene, cam);
    },
  };
}

// étiquettes / bulles 2D
const TPill = (parent, txt, bg, fg, size = 64) => E(parent, `display:flex;align-items:center;gap:10px;background:${bg};color:${fg};font:${size}px AB;padding:12px 30px 6px;border-radius:26px;border:6px solid #fff;box-shadow:0 12px 24px rgba(0,0,0,.35);white-space:nowrap;width:max-content;line-height:1`, txt, 'L');
const TBubble = (parent, txt, size = 52) => E(parent, `background:#fff;color:${C.ink};font:${size}px AB;padding:18px 30px 12px;border-radius:30px;border:5px solid ${C.ink};box-shadow:0 10px 20px rgba(0,0,0,.25);white-space:nowrap;width:max-content;line-height:1`, txt, 'L');
const TPop = (el, t, t0, t1, x, y, rot = 0, from = 2.2) => { const v = t >= t0 && t < t1; on(el, v); if (!v) return; const k = spring(t - t0, 16, .45); el.style.transform = P(x, y) + ` rotate(${rot}deg) scale(${lerp(from, 1, k) * clamp(k * 3) * (1 - easeIn(seg(t, t1 - .15, t1)))})`; };
const TCard = (parent, txt, sub, bg, fg) => E(parent, `background:${bg};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px`, `<div style="font:500 34px JM;letter-spacing:.3em;color:${fg};opacity:.75">${sub}</div><div style="font:150px AB;color:${fg};letter-spacing:-.04em;text-align:center;line-height:1">${txt}</div>`, 'full');

// sous-titre jaune mot par mot
function WordCaption(stage, words, { hideAfter = 1e9, y = 1300, map = {} } = {}) {
  const el = Tx(stage, '', `font:96px AB;color:#FFE14D;-webkit-text-stroke:18px ${C.ink};paint-order:stroke fill;letter-spacing:-.01em`);
  // fusion des nombres écrits en toutes lettres (« cent trente » -> 130)
  const UN = { deux: 2, trois: 3, quatre: 4, cinq: 5, six: 6, sept: 7, huit: 8, neuf: 9, dix: 10, onze: 11, douze: 12, treize: 13, quatorze: 14, quinze: 15, seize: 16, vingt: 20, trente: 30, quarante: 40, cinquante: 50, soixante: 60, cent: 100, cents: 100 };
  const isN = w => { const p = w.toLowerCase().replace(/[.,!?…]+$/, '').split('-'); return p.every(x => x in UN) ? p : null; };
  const W2 = []; for (let i = 0; i < words.length; i++) { let p = isN(words[i][0]); if (!p || /\.\.\.|…/.test(words[i][0])) { W2.push(words[i]); continue; } let tot = 0, cur = 0, j = i; const eat = ps => ps.forEach(x => { const v = UN[x]; if (v === 100) cur = (cur || 1) * 100; else cur += v; }); eat(p); while (!/[.,!?]$/.test(words[j][0]) && j + 1 < words.length && (p = isN(words[j + 1][0])) && !/\.\.\./.test(words[j + 1][0])) { j++; eat(p); } W2.push([String(tot + cur) + (words[j][0].match(/[.,!?]$/) || [''])[0], words[i][1], words[j][2]]); i = j; }
  const CW = W2.filter(w => !/^[?!:;«»]$/.test(w[0]));
  const NUM = Object.assign({ 'euros': '€' }, map);
  return t => {
    let cw = null; for (const w of CW) if (t >= w[1] - .02 && t < w[2] + .25) cw = w;
    on(el, !!cw && t < hideAfter);
    if (!cw) return;
    const raw = cw[0].replace(/[.,!?…]+$/, ''), txt = (NUM[raw.toLowerCase()] || raw).toUpperCase() + (/[!?]$/.test(cw[0]) ? cw[0].slice(-1) : '');
    if (el.textContent !== txt) el.textContent = txt;
    const k = spring(t - cw[1], 22, .5); el.style.transform = P(540, y) + ` scale(${lerp(1.35, 1, k)})`;
  };
}

// musique originale (boucle 100 BPM, Am F C G) + kit sfx
function TownMusic(ctx, END, silent = () => false, { bpm = 100, gain = .55 } = {}) {
  const b = 60 / bpm, out = ctx.createGain(); out.gain.value = gain; out.connect(ctx.destination);
  const r = rng(5), nb = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate), nd = nb.getChannelData(0); for (let i = 0; i < nd.length; i++) nd[i] = r() * 2 - 1;
  const env = (node, t, a, d, g) => { const gg = ctx.createGain(); gg.gain.setValueAtTime(0.0001, t); gg.gain.exponentialRampToValueAtTime(g, t + a); gg.gain.exponentialRampToValueAtTime(0.0001, t + d); node.connect(gg).connect(out); };
  const osc = (t, d, type, f0, f1, g, a = .005) => { const o = ctx.createOscillator(); o.type = type; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + d); env(o, t, a, d, g); o.start(t); o.stop(t + d + .05); };
  const nz = (t, d, type, f, g, q = 1) => { const src = ctx.createBufferSource(); src.buffer = nb; const fl = ctx.createBiquadFilter(); fl.type = type; fl.frequency.value = f; fl.Q.value = q; src.connect(fl); env(fl, t, .002, d, g); src.start(t, r() * .5); src.stop(t + d + .05); };
  const CH = [[220, 261.6, 329.6], [174.6, 220, 261.6], [261.6, 329.6, 392], [196, 246.9, 293.7]];
  for (let beat = 0, t = 0; t < END; beat++, t = beat * b) {
    if (silent(t)) continue;
    const bar = Math.floor(beat / 4), inBar = beat % 4, ch = CH[bar % 4];
    if (inBar === 0 || inBar === 2 || (inBar === 3 && bar % 2)) osc(t, .35, 'sine', 120, 42, .9);
    if (inBar === 1 || inBar === 3) { nz(t, .18, 'bandpass', 1800, .5, .8); osc(t, .08, 'triangle', 220, 160, .15); }
    for (let h = 0; h < 2; h++) nz(t + h * b / 2, .05, 'highpass', 8000, h ? .12 : .18);
    if (inBar === 0) osc(t, b * 3.6, 'triangle', ch[0] / 4, ch[0] / 4, .35, .02);
    if (inBar === 0 || inBar === 2) ch.forEach((f, i) => osc(t + i * .03, .5, 'sine', f * 2, f * 2, .05, .01));
  }
  return { osc, nz, scratch: t => { osc(t, .25, 'sawtooth', 900, 120, .12, .002); nz(t, .25, 'bandpass', 2500, .35, 2); osc(t + .25, .2, 'sawtooth', 200, 1200, .08, .002); }, crowd: (t, d) => { for (let i = 0; i < d / .12; i++) nz(t + i * .12, .3, 'bandpass', 500 + r() * 800, .05, 2); } };
}
