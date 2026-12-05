// Prof Pixel minimal-style shared library. Include in a video's anim.html before its scenes.
// Exposes globals: W, H, g, C, helpers, bg, prof, counter, progress, kinetic, paperRect, readyFonts.
const W = 1080, H = 1920;
const cv = document.getElementById('c'), g = cv.getContext('2d');
const C = {bg0: '#1b2131', bg1: '#0a0d15', white: '#f3f4f7', paper: '#f7f5ef', paperBack: '#d9d6cc', salmon: '#f0896a',
  salmonD: '#c9684c', cyan: '#5fe3f0', yellow: '#ffd34d', red: '#ff5a4e', grey: '#8a93a8', dim: '#3a4256', blue: '#4f8de0'};

const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, p) => a + (b - a) * p;
const ease = p => (p = clamp(p), p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2);
const easeOut = p => 1 - Math.pow(1 - clamp(p), 3);
const prog = (t, a, b) => clamp((t - a) / (b - a));
const back = p => { p = clamp(p); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(p - 1, 3) + c1 * Math.pow(p - 1, 2); };
const pulse = (t, at, d = .35) => (t > at && t < at + d) ? Math.sin(Math.PI * (t - at) / d) : 0;
function rr(x, y, w, h, r) { g.beginPath(); g.roundRect(x, y, w, h, r); }
function text(s, x, y, size, color, {weight = 700, align = 'center', alpha = 1, base = 'middle', shadow = true} = {}) {
  g.save(); g.globalAlpha *= alpha; g.font = `${weight} ${size}px Fredoka`; g.textAlign = align; g.textBaseline = base;
  if (shadow) { g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = size * .18; g.shadowOffsetY = size * .05; }
  g.fillStyle = color; g.fillText(s, x, y); g.restore();
}
function pill(label, x, y, w, h, fill, color = C.white, size = 50, scale = 1) {
  g.save(); g.translate(x, y); g.scale(scale, scale); g.fillStyle = fill; rr(-w / 2, -h / 2, w, h, h / 2); g.fill();
  text(label, 0, 2, size, color, {shadow: false}); g.restore();
}
function arrow(x0, y0, x1, y1, color, width = 18, head = 40) {
  const a = Math.atan2(y1 - y0, x1 - x0), L = Math.hypot(x1 - x0, y1 - y0);
  g.save(); g.translate(x0, y0); g.rotate(a); g.fillStyle = color; g.strokeStyle = color; g.lineWidth = width; g.lineCap = 'round';
  g.shadowColor = color; g.shadowBlur = 20;
  g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.max(0, L - head), 0); g.stroke();
  g.beginPath(); g.moveTo(L, 0); g.lineTo(L - head, -head * .7); g.lineTo(L - head, head * .7); g.closePath(); g.fill(); g.restore();
}

const stars = Array.from({length: 70}, (_, i) => ({x: (i * 397) % W, y: (i * 733) % H, r: (i % 3) * .6 + .6, a: .15 + (i % 5) * .06}));
function bg(t) {
  const gr = g.createRadialGradient(W / 2, H * .55, 50, W / 2, H * .55, H * .8);
  gr.addColorStop(0, C.bg0); gr.addColorStop(1, C.bg1);
  g.fillStyle = gr; g.fillRect(0, 0, W, H);
  for (const s of stars) { g.globalAlpha = s.a * (.7 + .3 * Math.sin(t * 1.3 + s.x)); g.fillStyle = '#fff'; g.beginPath(); g.arc(s.x, s.y, s.r, 0, 7); g.fill(); }
  g.globalAlpha = 1;
}

function prof(x, y, s, t, {wave = 0, bounce = 0, look = 0, shake = 0, float = 0} = {}) {
  g.save(); g.translate(x + Math.sin(t * 40) * shake * 10, y - bounce * 30 * s); g.scale(s, s);
  if (float) g.rotate(Math.sin(t * 1.7) * .35 * float);
  g.fillStyle = C.white; rr(-120, 120, 240, 230, 60); g.fill();
  g.fillStyle = '#dfe3ea'; g.beginPath(); g.moveTo(0, 125); g.lineTo(-45, 230); g.lineTo(0, 205); g.lineTo(45, 230); g.closePath(); g.fill();
  g.fillStyle = C.red; g.beginPath(); g.moveTo(0, 140); g.lineTo(-38, 120); g.lineTo(-38, 162); g.closePath(); g.fill();
  g.beginPath(); g.moveTo(0, 140); g.lineTo(38, 120); g.lineTo(38, 162); g.closePath(); g.fill();
  g.beginPath(); g.arc(0, 141, 10, 0, 7); g.fill();
  g.strokeStyle = C.white; g.lineCap = 'round'; g.lineWidth = 44;
  const la = float ? -1.2 + Math.sin(t * 2) * .3 : 0;
  g.save(); g.translate(-105, 170); g.rotate(la); g.beginPath(); g.moveTo(0, 0); g.lineTo(-45, 120); g.stroke();
  g.fillStyle = C.salmon; g.beginPath(); g.arc(-47, 130, 26, 0, 7); g.fill(); g.restore();
  const wa = wave ? Math.sin(t * 9) * .5 : 0;
  g.save(); g.translate(105, 170); g.rotate(wave ? -2.3 + wa : (float ? 1.2 + Math.sin(t * 2.3) * .3 : 0.35));
  g.beginPath(); g.moveTo(0, 0); g.lineTo(0, 125); g.stroke();
  g.fillStyle = C.salmon; g.beginPath(); g.arc(0, 140, 26, 0, 7); g.fill(); g.restore();
  const wob = Math.sin(t * 5) * .12;
  g.save(); g.translate(0, -150); g.rotate(wob);
  g.strokeStyle = '#b9c0cc'; g.lineWidth = 12; g.beginPath(); g.moveTo(0, 0); g.lineTo(0, -80); g.stroke();
  g.fillStyle = C.salmon; g.beginPath(); g.arc(0, -95, 26, 0, 7); g.fill();
  g.fillStyle = 'rgba(255,255,255,.5)'; g.beginPath(); g.arc(-8, -103, 8, 0, 7); g.fill(); g.restore();
  g.save(); g.translate(-130, -120); g.rotate(-.45);
  g.fillStyle = C.yellow; g.fillRect(-14, -10, 28, 120); g.fillStyle = '#f2d2a9'; g.beginPath(); g.moveTo(-14, -10); g.lineTo(14, -10); g.lineTo(0, -45); g.closePath(); g.fill();
  g.fillStyle = '#333'; g.beginPath(); g.moveTo(-5, -32); g.lineTo(5, -32); g.lineTo(0, -45); g.closePath(); g.fill(); g.restore();
  g.fillStyle = '#b9c0cc'; g.beginPath(); g.arc(-160, 0, 36, 0, 7); g.arc(160, 0, 36, 0, 7); g.fill();
  g.fillStyle = '#8f97a6'; g.beginPath(); g.arc(-160, 0, 18, 0, 7); g.arc(160, 0, 18, 0, 7); g.fill();
  const hg = g.createLinearGradient(0, -150, 0, 150); hg.addColorStop(0, '#ff9a4a'); hg.addColorStop(1, '#ec7424');
  g.fillStyle = hg; rr(-160, -150, 320, 300, 70); g.fill();
  g.fillStyle = C.white; rr(-120, -95, 85, 26, 13); g.fill(); rr(35, -95, 85, 26, 13); g.fill();
  const blink = (t % 3.7) > 3.55 ? .15 : 1;
  for (const ex of [-68, 68]) {
    g.lineWidth = 12; g.strokeStyle = '#1b1b22'; g.fillStyle = '#20232b';
    g.beginPath(); g.arc(ex, -5, 55, 0, 7); g.fill(); g.stroke();
    g.save(); g.shadowColor = C.cyan; g.shadowBlur = 25; g.fillStyle = C.cyan;
    g.beginPath(); g.ellipse(ex + look * 12, -5, 18, 26 * blink, 0, 0, 7); g.fill(); g.restore();
  }
  g.strokeStyle = '#1b1b22'; g.lineWidth = 10; g.beginPath(); g.moveTo(-13, -10); g.lineTo(13, -10); g.stroke();
  g.fillStyle = '#5b2412'; g.beginPath(); g.ellipse(0, 95, 16, 20, 0, 0, 7); g.fill();
  g.restore();
}

function counter(label, value, sub, subColor = C.cyan) {
  text(value, 70, 175, value.length > 4 ? 84 : 120, C.white, {align: 'left'});
  text(label, 74, 255, 34, C.grey, {align: 'left', weight: 600, shadow: false});
  if (sub) text(sub, 74, 305, 44, subColor, {align: 'left', weight: 600});
}
function progress(t, scenes, end) {
  const x0 = 440, x1 = 1010, n = scenes.length - 1, y = 170;
  g.lineWidth = 6; g.strokeStyle = C.dim; g.beginPath(); g.moveTo(x0, y); g.lineTo(x1, y); g.stroke();
  let p = 0; for (let i = 0; i < n; i++) if (t >= scenes[i]) p = i + clamp((t - scenes[i]) / ((scenes[i + 1] || end) - scenes[i]));
  const xp = x0 + (x1 - x0) * clamp(p / n);
  g.strokeStyle = C.salmon; g.beginPath(); g.moveTo(x0, y); g.lineTo(xp, y); g.stroke();
  for (let i = 0; i <= n; i++) {
    const x = x0 + (x1 - x0) * i / n, done = p >= i;
    g.fillStyle = done ? '#ffd9cc' : C.bg1; g.strokeStyle = done ? C.salmon : C.grey; g.lineWidth = 5;
    g.beginPath(); g.arc(x, y, 13, 0, 7); g.fill(); g.stroke();
  }
}

// kinetic one-word captions. words: [{w,s,e}], num: {spoken: shown}, keys: {shown: color}
let _TOK = null;
function kinetic(t, words, num = {}, keys = {}, y = 470) {
  if (!_TOK) {
    _TOK = [];
    for (const w of words) {
      if (w.w.startsWith('-') && _TOK.length) { const p = _TOK[_TOK.length - 1]; p.w += w.w; p.e = w.e; continue; }
      _TOK.push({...w});
    }
    for (const k of _TOK) {
      let s = k.w.replace(/[.,"!]/g, '');
      const low = s.toLowerCase().replace('?', '');
      if (num[low] !== undefined) s = num[low] + (s.endsWith('?') ? '?' : '');
      k.show = s.toLowerCase();
      k.col = keys[k.show] || keys[k.show.replace('?', '')] || C.white;
    }
  }
  let cur = null;
  for (let i = 0; i < _TOK.length; i++) {
    const nx = _TOK[i + 1] ? _TOK[i + 1].s : _TOK[i].e + .6;
    if (t >= _TOK[i].s && t < Math.min(nx, _TOK[i].e + .7)) cur = _TOK[i];
  }
  if (!cur) return;
  const p = prog(t, cur.s, cur.s + .14), sc = .82 + .18 * back(p);
  g.save(); g.translate(W / 2, y); g.scale(sc, sc);
  text(cur.show, 0, 0, cur.show.length > 9 ? 120 : 150, cur.col);
  g.restore();
}

function paperRect(x, y, w, h, layers, backSide = false) {
  const th = Math.min(2 + layers * 0.25, 22);
  g.save(); g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 30; g.shadowOffsetY = 14;
  g.fillStyle = '#bdb8ab'; rr(x, y + th, w, h, 6); g.fill(); g.restore();
  for (let i = Math.min(layers, 6) - 1; i > 0; i--) { g.fillStyle = i % 2 ? '#e6e2d8' : '#cfcabd'; rr(x, y + th * i / 6, w, h, 6); g.fill(); }
  g.fillStyle = backSide ? C.paperBack : C.paper; rr(x, y, w, h, 6); g.fill();
}

// run scene functions with crossfade. scenes: start times; fns: same length
function runScenes(t, scenes, fns, fade = .35) {
  let s = 0; scenes.forEach((v, i) => { if (t >= v) s = i; });
  const st = scenes[s], a = s === 0 ? 1 : easeOut(prog(t, st, st + fade));
  g.save(); g.globalAlpha = a; fns[s](t); g.restore();
  if (s > 0 && t < st + fade) { g.save(); g.globalAlpha = 1 - a; fns[s - 1](t); g.restore(); }
  return s;
}
const readyFonts = document.fonts.ready.then(() => Promise.all([document.fonts.load('700 50px Fredoka'), document.fonts.load('600 50px Fredoka')])).then(() => true);

// ================= CAMERA LAYER (additive; older videos don't use it) =================
// keys: [{t, x, y, z, r, e}] world-space camera centre (x,y), zoom z, roll r (rad), e = ease into this key: 'io' | 'out' | 'in' | 'lin' | 'hold'
const _EZ = {io: ease, out: easeOut, in: p => clamp(p) ** 3, lin: clamp, hold: p => (p >= 1 ? 1 : 0)};
function camAt(t, keys) {
  if (t <= keys[0].t) return {...keys[0]};
  for (let i = 1; i < keys.length; i++) {
    const a = keys[i - 1], b = keys[i];
    if (t <= b.t) {
      const p = (_EZ[b.e || 'io'])((t - a.t) / (b.t - a.t));
      return {x: lerp(a.x, b.x, p), y: lerp(a.y, b.y, p), z: Math.exp(lerp(Math.log(a.z), Math.log(b.z), p)), r: lerp(a.r || 0, b.r || 0, p)};
    }
  }
  return {...keys[keys.length - 1]};
}
// draw fn in world space. depth < 1 = background layer (parallax), > 1 = foreground
function withCam(cam, fn, depth = 1) {
  g.save(); g.translate(W / 2, H / 2 + 120); g.rotate((cam.r || 0) * depth);
  const z = Math.pow(cam.z, depth); g.scale(z, z); g.translate(-cam.x * depth, -cam.y * depth);
  fn(); g.restore();
}
// blend a camera toward a moving target (tracking shot). amt 0..1
const track = (cam, x, y, amt = 1) => ({...cam, x: lerp(cam.x, x, amt), y: lerp(cam.y, y, amt)});
// impact shake applied to camera
function shake(cam, t, at, dur = .35, amp = 18) {
  if (t < at || t > at + dur) return cam;
  const k = (1 - (t - at) / dur) * amp / cam.z;
  return {...cam, x: cam.x + Math.sin(t * 97) * k, y: cam.y + Math.cos(t * 83) * k};
}
// subtle edge vignette for a cinematic frame (screen space)
function vignette(a = .55) {
  const v = g.createRadialGradient(W / 2, H / 2, H * .35, W / 2, H / 2, H * .75);
  v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(0,0,0,${a})`);
  g.fillStyle = v; g.fillRect(0, 0, W, H);
}
// world-space speed lines behind a moving object
function speedLines(x, y, vx, vy, n = 5, len = 120, col = 'rgba(255,255,255,.35)') {
  const m = Math.hypot(vx, vy); if (m < 1e-3) return;
  const ux = vx / m, uy = vy / m; g.strokeStyle = col; g.lineWidth = 6; g.lineCap = 'round';
  for (let i = 0; i < n; i++) { const o = (i - (n - 1) / 2) * 16; g.beginPath(); g.moveTo(x - uy * o - ux * 60, y + ux * o - uy * 60); g.lineTo(x - uy * o - ux * (60 + len), y + ux * o - uy * (60 + len)); g.stroke(); }
}

// ================= PREMIUM STYLE LAYER (opt-in, 2026-12) =================
// Near-black stage, dot grid, ONE accent (Prof Pixel orange), white light-emitting line art, bloom, reflection.
const P = {bg: '#040507', grid: 'rgba(255,255,255,.05)', line: '#f4f6fb', soft: 'rgba(244,246,251,.55)', faint: 'rgba(244,246,251,.18)',
  acc: '#ff8a3d', accSoft: 'rgba(255,138,61,.35)'};
function bgPremium(t) {
  g.fillStyle = P.bg; g.fillRect(0, 0, W, H);
  g.fillStyle = P.grid; for (let y = 20; y < H; y += 40) for (let x = 20; x < W; x += 40) g.fillRect(x, y, 2, 2);
}
// bloom: blur a copy of the frame and add it back (light spill). Call once at the end of draw().
let _bloomCv = null;
function bloom(strength = .55, radius = 22) {
  if (!_bloomCv) { _bloomCv = document.createElement('canvas'); _bloomCv.width = W / 2; _bloomCv.height = H / 2; }
  const b = _bloomCv.getContext('2d'); b.clearRect(0, 0, W / 2, H / 2); b.filter = `blur(${radius / 2}px) brightness(1.1)`;
  b.drawImage(cv, 0, 0, W / 2, H / 2); b.filter = 'none';
  g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = strength; g.drawImage(_bloomCv, 0, 0, W, H); g.restore();
}
function glowStroke(col = P.line, w = 5, blur = 18) { g.strokeStyle = col; g.lineWidth = w; g.shadowColor = col; g.shadowBlur = blur; g.lineCap = 'round'; g.lineJoin = 'round'; }
// faceless glowing figure ("you"); feet at (x, y)
function figure(x, y, s = 1, {alpha = 1, col = P.line} = {}) {
  g.save(); g.globalAlpha *= alpha; g.translate(x, y); g.scale(s, s); g.shadowColor = col; g.shadowBlur = 40; g.fillStyle = col;
  g.beginPath(); g.arc(0, -250, 42, 0, 7); g.fill();
  g.beginPath(); g.moveTo(-62, 0); g.lineTo(-62, -150); g.quadraticCurveTo(-62, -196, 0, -196); g.quadraticCurveTo(62, -196, 62, -150); g.lineTo(62, 0); g.closePath(); g.fill();
  g.restore();
}
function groundLine(y, x0 = -2000, x1 = 2000) { g.save(); g.setLineDash([14, 12]); glowStroke(P.faint, 3, 0); g.beginPath(); g.moveTo(x0, y); g.lineTo(x1, y); g.stroke(); g.restore(); }
function spotCone(x, yTop, yBot, w, a = .12) {
  const gr = g.createLinearGradient(0, yTop, 0, yBot); gr.addColorStop(0, `rgba(255,255,255,${a})`); gr.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = gr; g.beginPath(); g.moveTo(x - 30, yTop); g.lineTo(x + 30, yTop); g.lineTo(x + w / 2, yBot); g.lineTo(x - w / 2, yBot); g.closePath(); g.fill();
}
// draw fn mirrored below floorY with fading alpha (glossy floor reflection)
function reflect(floorY, fn, a = .22) {
  g.save(); g.translate(0, 2 * floorY); g.scale(1, -1); g.globalAlpha *= a; fn(); g.restore();
  const gr = g.createLinearGradient(0, floorY, 0, floorY + 500); gr.addColorStop(0, 'rgba(4,5,7,0)'); gr.addColorStop(1, 'rgba(4,5,7,1)');
  g.fillStyle = gr; g.fillRect(-3000, floorY, 6000, 500);
}
// refined HUD: tiny caps label above a medium number
function hud(label, value, x = 70, y = 120, {col = P.line, valCol = P.line} = {}) {
  text(label.toUpperCase(), x, y, 26, P.soft, {align: 'left', weight: 600, shadow: false});
  text(value, x, y + 52, 64, valCol, {align: 'left', shadow: false});
}
function tag(label, x, y, {inverse = false, col = P.line} = {}) {
  g.save(); g.font = '600 26px Fredoka'; const w = g.measureText(label).width + 36;
  g.shadowColor = col; g.shadowBlur = 16; g.fillStyle = inverse ? col : 'rgba(4,5,7,.85)'; rr(x - w / 2, y - 22, w, 44, 22); g.fill();
  g.shadowBlur = 0; g.strokeStyle = col; g.lineWidth = 2; g.stroke(); g.restore();
  text(label.toUpperCase(), x, y + 1, 26, inverse ? P.bg : col, {weight: 600, shadow: false});
}
// lower-third kinetic word (white, accent for keys)
const CAP_Y = 1300; // IG safe zone (Demir OK 12-05); was 1500
function kineticLow(t, words, num = {}, keys = {}) {
  if (!_TOK) kinetic(-1, words, num, keys);       // builds tokens
  let cur = null;
  for (let i = 0; i < _TOK.length; i++) { const nx = _TOK[i + 1] ? _TOK[i + 1].s : _TOK[i].e + .6; if (t >= _TOK[i].s && t < Math.min(nx, _TOK[i].e + .7)) cur = _TOK[i]; }
  if (!cur) return;
  const sc = .9 + .1 * back(prog(t, cur.s, cur.s + .14));
  g.save(); g.translate(W / 2, CAP_Y); g.scale(sc, sc);
  const fs = cur.show.length > 9 ? 84 : 100;   // dark outline: caption now sits over Prof's coat/legs
  g.font = `700 ${fs}px Fredoka`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
  g.strokeStyle = 'rgba(4,5,7,.92)'; g.lineWidth = fs * .16; g.strokeText(cur.show, 0, 0);
  text(cur.show, 0, 0, fs, cur.col === C.white ? P.line : P.acc, {shadow: false});
  g.restore();
}

// ================= X-RAY / INSTRUMENT LAYER (2026-12, from the "9G" reference) =================
// perspective floor grid (3/4 view depth). horizon y in screen px.
function perspGrid(horizon = 760, vx = 540, alpha = .18) {
  g.save(); g.strokeStyle = `rgba(244,246,251,${alpha})`; g.lineWidth = 2;
  for (let i = -14; i <= 14; i++) { g.beginPath(); g.moveTo(vx, horizon); g.lineTo(vx + i * 260, H + 200); g.stroke(); }
  for (let k = 1; k < 18; k++) { const y = horizon + Math.pow(k / 18, 2.2) * (H - horizon + 200); g.globalAlpha = .4 + .6 * k / 18; g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }
  g.restore();
}
// stacked force chevrons; n = magnitude (number of chevrons), angle = direction of the force (rad, 0 = right)
function chevrons(x, y, n, angle, t = 0, {size = 34, gap = 22, col = P.acc} = {}) {
  g.save(); g.translate(x, y); g.rotate(angle); glowStroke(col, 9, 18);
  for (let i = 0; i < n; i++) { const a = .45 + .55 * ((Math.sin(t * 8 - i * .6) + 1) / 2); g.globalAlpha = a; const cx = i * gap;
    g.beginPath(); g.moveTo(cx - size * .5, -size); g.lineTo(cx + size * .5, 0); g.lineTo(cx - size * .5, size); g.stroke(); }
  g.restore(); g.shadowBlur = 0;
}
// x-ray seated figure: translucent white body, bones as lines, `hot` parts glow red/orange (0..1 each)
function xraySeated(x, y, s = 1, hot = {}, lean = 0) {
  const HOT = '#ff4d2e';
  g.save(); g.translate(x, y); g.scale(s, s); g.rotate(lean);
  // body shell
  g.fillStyle = 'rgba(244,246,251,.10)'; g.strokeStyle = 'rgba(244,246,251,.55)'; g.lineWidth = 3; g.shadowColor = P.line; g.shadowBlur = 14;
  g.beginPath(); g.ellipse(0, -330, 48, 56, 0, 0, 7); g.fill(); g.stroke();
  rr(-55, -270, 110, 210, 40); g.fill(); g.stroke();
  rr(-40, -80, 200, 70, 30); g.fill(); g.stroke();                                   // thigh
  rr(130, -60, 60, 200, 28); g.fill(); g.stroke();                                   // shin
  g.shadowBlur = 0;
  // bones
  const bone = (k, pts, w = 10) => { const c = k > 0 ? HOT : 'rgba(244,246,251,.85)'; g.save(); g.strokeStyle = c; g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round';
    g.shadowColor = c; g.shadowBlur = 10 + 30 * k; g.globalAlpha = .6 + .4 * Math.max(.3, k); g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.stroke(); g.restore(); };
  bone(hot.spine || 0, [[0, -280], [0, -70]]);
  bone(hot.legs || 0, [[0, -60], [150, -45], [160, 120]]);
  bone(hot.arms || 0, [[0, -240], [70, -170], [150, -190]], 9);
  bone(hot.neck || 0, [[0, -300], [0, -275]], 8);
  if (hot.head) { g.save(); g.fillStyle = HOT; g.globalAlpha = .35 * hot.head; g.shadowColor = HOT; g.shadowBlur = 40; g.beginPath(); g.ellipse(0, -330, 44, 52, 0, 0, 7); g.fill(); g.restore(); }
  // heart / blood
  g.save(); g.fillStyle = HOT; g.shadowColor = HOT; g.shadowBlur = 24; g.beginPath(); g.arc(-12, -200, 13, 0, 7); g.fill(); g.restore();
  g.restore();
}
// instrument HUD: big value + unit, segmented bar, tiny body icon tinted by status (0 ok .. 1 danger)
function gauge2(label, value, unit, frac, status, x = 60, y = 90) {
  g.save(); g.fillStyle = 'rgba(4,5,7,.75)'; g.strokeStyle = P.faint; g.lineWidth = 2; rr(x, y, 330, 150, 16); g.fill(); g.stroke(); g.restore();
  text(label.toUpperCase(), x + 24, y + 30, 22, P.soft, {align: 'left', weight: 600, shadow: false});
  text(value, x + 24, y + 80, 64, P.acc, {align: 'left', shadow: false});
  g.save(); g.font = '700 64px Fredoka'; const vw = g.measureText(value).width; g.restore();
  text(unit, x + 32 + vw, y + 92, 28, P.line, {align: 'left', shadow: false});
  for (let i = 0; i < 10; i++) { g.fillStyle = i < Math.round(frac * 10) ? P.acc : P.faint; rr(x + 24 + i * 22, y + 118, 16, 12, 3); g.fill(); }
  const col = status > .6 ? '#ff4d2e' : status > .3 ? P.acc : P.line;
  g.save(); g.fillStyle = col; g.shadowColor = col; g.shadowBlur = 12; g.beginPath(); g.arc(x + 290, y + 48, 11, 0, 7); g.fill(); rr(x + 278, y + 62, 24, 52, 10); g.fill(); g.restore();
}
// callout tag with a leader line to (px, py)
function callout(label, px, py, tx, ty, col = P.line) {
  g.save(); g.strokeStyle = col; g.lineWidth = 2; g.globalAlpha = .8; g.beginPath(); g.moveTo(px, py); g.lineTo(tx, ty); g.stroke();
  g.fillStyle = col; g.beginPath(); g.arc(px, py, 5, 0, 7); g.fill(); g.restore();
  tag(label, tx, ty, {col});
}
// karaoke caption: chunk of ~3-4 words in a box, active word in accent
let _CH = null;
function captionChunk(t, words, y = CAP_Y) {
  if (!_CH) { _CH = []; let cur = [];
    for (let i = 0; i < words.length; i++) { const w = words[i]; if (w.w.startsWith('-') && cur.length) { cur[cur.length - 1].w += w.w; continue; }
      cur.push({...w}); const gapNext = words[i + 1] ? words[i + 1].s - w.e : 9;
      if (cur.length >= 4 || /[.,?!:]$/.test(w.w) || gapNext > .35) { _CH.push(cur); cur = []; } }
    if (cur.length) _CH.push(cur); }
  const ch = _CH.find(c => t >= c[0].s - .05 && t < c[c.length - 1].e + .25); if (!ch) return;
  g.save(); g.font = '700 46px Fredoka';
  const parts = ch.map(w => w.w.replace(/[",]/g, '').toUpperCase()); const sp = 16;
  const widths = parts.map(p => g.measureText(p).width), total = widths.reduce((a, b) => a + b, 0) + sp * (parts.length - 1);
  g.fillStyle = 'rgba(4,5,7,.8)'; g.strokeStyle = P.faint; g.lineWidth = 2; rr(W / 2 - total / 2 - 26, y - 40, total + 52, 80, 14); g.fill(); g.stroke();
  let x = W / 2 - total / 2;
  ch.forEach((w, i) => { const active = t >= w.s && t < (ch[i + 1] ? ch[i + 1].s : w.e + .25); g.fillStyle = active ? P.acc : (t >= w.s ? P.line : P.soft);
    g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText(parts[i], x, y + 2); x += widths[i] + sp; });
  g.restore();
}
