// Prof Pixel as an ACTOR inside the scene (Demir 2026-12-05). Full body, posable, lip-sync from WORDS.
// Usage: actor(x, feetY, scale, t, poseAt(t, KEYS), {talk: talkAt(t, WORDS), walk: phase, hold: {r: fn, l: fn}})
// Local units: feet at y=0, head top ~ -760. Arm angles in degrees: 0 = hanging down, 90 = straight out sideways,
// 180 = straight up. Elbow bend: + bends the forearm up/inward (toward the head).
const POSE = {
  idle:    {rA: 12, rE: 10, lA: 12, lE: 10, rH: 'fist', lH: 'fist', brow: 0, lean: 0, tilt: 0, mouth: 'n', crouch: 0, eyeX: 0},
  point:   {rA: 95, rE: 0, lA: 14, lE: 15, rH: 'point', lH: 'fist', brow: .3, lean: 3, tilt: 4, mouth: 'n', crouch: 0, eyeX: .7},
  pointUp: {rA: 150, rE: 10, lA: 14, lE: 15, rH: 'point', lH: 'fist', brow: .5, lean: 0, tilt: -4, mouth: 'n', crouch: 0, eyeX: .3},
  pointL:  {rA: 12, rE: 12, lA: 95, lE: 0, rH: 'fist', lH: 'point', brow: .3, lean: -3, tilt: -4, mouth: 'n', crouch: 0, eyeX: -.7},
  shrug:   {rA: 40, rE: 95, lA: 40, lE: 95, rH: 'open', lH: 'open', brow: .8, lean: 0, tilt: 8, mouth: 'flat', crouch: -10, eyeX: 0},
  thumb:   {rA: 25, rE: 115, lA: 14, lE: 12, rH: 'thumb', lH: 'fist', brow: .4, lean: 0, tilt: -5, mouth: 'smile', crouch: 0, eyeX: 0},
  hips:    {rA: 38, rE: -95, lA: 38, lE: -95, rH: 'fist', lH: 'fist', brow: -.4, lean: 0, tilt: 0, mouth: 'flat', crouch: 0, eyeX: 0},
  shock:   {rA: 70, rE: 80, lA: 70, lE: 80, rH: 'open', lH: 'open', brow: 1, lean: -4, tilt: 0, mouth: 'o', crouch: 25, eyeX: 0},
  think:   {rA: 30, rE: -95, lA: -65, lE: -136, rH: 'fist', lH: 'fist', brow: -.2, lean: 0, tilt: 7, mouth: 'flat', crouch: 0, eyeX: .5},
  explain: {rA: 55, rE: 55, lA: 20, lE: 30, rH: 'open', lH: 'fist', brow: .3, lean: 2, tilt: 3, mouth: 'n', crouch: 0, eyeX: .2},
  press:   {rA: 75, rE: 20, lA: 14, lE: 12, rH: 'point', lH: 'fist', brow: -.3, lean: 6, tilt: 3, mouth: 'flat', crouch: 0, eyeX: .8},
  hold:    {rA: 60, rE: 40, lA: 14, lE: 12, rH: 'fist', lH: 'fist', brow: 0, lean: 0, tilt: 0, mouth: 'n', crouch: 0, eyeX: .6},
  chin:    {rA: -65, rE: -136, lA: 14, lE: 12, rH: 'fist', lH: 'fist', brow: .4, lean: 0, tilt: -6, mouth: 'flat', crouch: 0, eyeX: .4},
  cheer:   {rA: 150, rE: 20, lA: 150, lE: 20, rH: 'fist', lH: 'fist', brow: .6, lean: 0, tilt: 0, mouth: 'smile', crouch: -20, eyeX: 0},
  wave:    {rA: 140, rE: 30, lA: 14, lE: 12, rH: 'open', lH: 'fist', brow: .5, lean: 0, tilt: -5, mouth: 'smile', crouch: 0, eyeX: 0},
  carry:   {rA: 14, rE: 5, lA: 14, lE: 12, rH: 'fist', lH: 'fist', brow: 0, lean: 0, tilt: 0, mouth: 'n', crouch: 0, eyeX: .4},
};
const _NUM = ['rA', 'rE', 'lA', 'lE', 'brow', 'lean', 'tilt', 'crouch', 'eyeX'];
// keys: [[t, 'poseName' | {...override}], ...] sorted. Each change blends in `dur` s.
function poseAt(t, keys, dur = .3) {
  const get = k => typeof k === 'string' ? POSE[k] : {...POSE[k.base || 'idle'], ...k};
  let i = -1; for (let j = 0; j < keys.length; j++) if (t >= keys[j][0]) i = j;
  if (i < 0) return {...get(keys[0][1])};
  const cur = get(keys[i][1]), prev = i > 0 ? get(keys[i - 1][1]) : cur, p = ease((t - keys[i][0]) / dur);
  const o = {...(p < .5 ? prev : cur)};
  for (const n of _NUM) o[n] = lerp(prev[n] ?? 0, cur[n] ?? 0, p);
  return o;
}
// Mouth opening 0..1 from word timings, syllable-like flapping while a word is spoken.
function talkAt(t, words) {
  for (const w of words) if (t >= w.s - .03 && t <= w.e + .02) return .35 + .65 * Math.abs(Math.sin((t - w.s) * 17 + w.s));
  return 0;
}
// Walk helper: x position along keys [[t,x],...] and a phase for the leg cycle.
function walkAt(t, keys, stride = 160) {
  let x = keys[0][1], moving = 0;
  for (let i = 1; i < keys.length; i++) {
    const [t0, x0] = keys[i - 1], [t1, x1] = keys[i];
    if (t >= t0 && t <= t1) { x = lerp(x0, x1, (t - t0) / (t1 - t0)); moving = x1 !== x0 ? Math.sign(x1 - x0) : 0; break; }
    if (t > t1) x = x1;
  }
  return {x, phase: moving ? (x / stride) * Math.PI : 0, moving};
}
const AC = {coat: '#e4e8ef', coatSh: '#b4bbc8', pants: '#474b5c', shoe: '#ff9a3c', sole: '#3a3d48', skin: '#e2563c', cuff: '#ffd04a', ink: '#1b1b22'};
function _hand(type, ang, side) {
  // drawn at origin, forearm direction = ang (radians, screen), side = +1 right / -1 left
  g.fillStyle = AC.skin; g.strokeStyle = AC.skin; g.lineCap = 'round';
  g.beginPath(); g.arc(0, 0, 30, 0, 7); g.fill();
  if (type === 'point') { g.lineWidth = 15; g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.sin(ang) * 48, Math.cos(ang) * 48); g.stroke(); }
  if (type === 'thumb') { g.lineWidth = 15; g.beginPath(); g.moveTo(0, -5); g.lineTo(0, -48); g.stroke(); }
  if (type === 'open') {
    g.lineWidth = 11;
    for (const d of [-.55, -.18, .18, .55]) { const a = ang + d; g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.sin(a) * 40, Math.cos(a) * 40); g.stroke(); }
    const a = ang - side * 1.3; g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.sin(a) * 32, Math.cos(a) * 32); g.stroke();
  }
}
function _arm(side, A, E, hand, holdFn, swing) {
  // shoulder at (side*112, -505). A, E in degrees.
  const a1 = (A + swing) * Math.PI / 180, a2 = a1 + E * Math.PI / 180 * 1;
  const d1 = [side * Math.sin(a1), Math.cos(a1)], L1 = 125, L2 = 115;
  const ex = side * 112 + d1[0] * L1, ey = -505 + d1[1] * L1;
  const d2 = [side * Math.sin(a2), Math.cos(a2)];
  const hx = ex + d2[0] * L2, hy = ey + d2[1] * L2;
  g.lineCap = 'round'; g.lineJoin = 'round';
  g.strokeStyle = AC.coatSh; g.lineWidth = 50; g.beginPath(); g.moveTo(side * 112, -505); g.lineTo(ex, ey); g.lineTo(hx - d2[0] * 18, hy - d2[1] * 18); g.stroke();
  g.strokeStyle = AC.coat; g.lineWidth = 42; g.stroke();
  g.strokeStyle = AC.cuff; g.lineWidth = 40; g.beginPath(); g.moveTo(hx - d2[0] * 26, hy - d2[1] * 26); g.lineTo(hx - d2[0] * 16, hy - d2[1] * 16); g.stroke();
  g.save(); g.translate(hx, hy);
  if (holdFn) { g.save(); holdFn(Math.atan2(d2[0], d2[1])); g.restore(); }
  _hand(hand, Math.atan2(d2[0], d2[1]), side); g.restore();
  return {x: hx, y: hy};
}
// Main draw. Returns world positions of both hands (handy for attaching effects).
function actor(x, y, s, t, P0, {talk = 0, walk = 0, moving = 0, hold = {}, jump = 0, face = 1, alpha = 1} = {}) {
  const P = P0 || POSE.idle;
  const step = Math.sin(walk), bob = moving ? Math.abs(Math.cos(walk)) * 14 : 0;
  g.save(); g.globalAlpha *= alpha; g.translate(x, y - jump); g.scale(s * face, s);
  // shadow
  g.fillStyle = 'rgba(0,0,0,.35)'; g.beginPath(); g.ellipse(0, 6, 150 - jump * .1, 22, 0, 0, 7); g.fill();
  const cr = P.crouch || 0;
  // legs
  for (const side of [-1, 1]) {
    const sw = moving ? step * side * .45 : 0;
    const hx = side * 48, hy = -260 + cr;
    const kx = hx + Math.sin(sw) * 125, ky = hy + Math.cos(sw) * 125 * (1 - cr / 400);
    const lift = moving ? Math.max(0, -step * side) * 30 : 0;
    const fx = kx + Math.sin(sw * .4) * 110, fy = -28 - lift;
    g.strokeStyle = AC.pants; g.lineWidth = 58; g.lineCap = 'round'; g.lineJoin = 'round';
    g.beginPath(); g.moveTo(hx, hy); g.lineTo(kx, ky); g.lineTo(fx, fy); g.stroke();
    g.fillStyle = AC.sole; rr(fx - 46, fy + 8, 112 * 1, 26, 12); g.fill();
    g.fillStyle = AC.shoe; rr(fx - 44, fy - 30, 100, 46, 22); g.fill();
    g.fillStyle = 'rgba(255,255,255,.5)'; rr(fx - 30, fy - 22, 30, 9, 5); g.fill();
  }
  g.save(); g.translate(0, cr - bob); g.rotate((P.lean || 0) * Math.PI / 180);
  const armSwing = moving ? step * 18 : 0;
  // back layer: left arm drawn first if it is low, so the coat overlaps the shoulder
  // torso (lab coat)
  g.fillStyle = AC.pants; rr(-95, -330, 190, 90, 30); g.fill();
  g.fillStyle = AC.coatSh; rr(-128, -548, 256, 330, 70); g.fill();
  g.fillStyle = AC.coat; rr(-122, -548, 244, 318, 66); g.fill();
  g.fillStyle = '#e8ebf1'; g.beginPath(); g.moveTo(-38, -548); g.lineTo(0, -440); g.lineTo(38, -548); g.closePath(); g.fill();
  g.strokeStyle = AC.coatSh; g.lineWidth = 6; g.beginPath(); g.moveTo(0, -440); g.lineTo(0, -235); g.stroke();
  g.beginPath(); g.moveTo(-38, -548); g.lineTo(-62, -430); g.lineTo(-20, -400); g.moveTo(38, -548); g.lineTo(62, -430); g.lineTo(20, -400); g.stroke();
  g.fillStyle = AC.coatSh; rr(-100, -330, 60, 50, 10); g.fill();
  g.fillStyle = '#3c3f4c'; g.fillRect(-122, -265, 244, 16);
  // bow tie
  g.fillStyle = '#ff5f4a';
  g.beginPath(); g.moveTo(0, -540); g.lineTo(-40, -562); g.lineTo(-40, -515); g.closePath(); g.fill();
  g.beginPath(); g.moveTo(0, -540); g.lineTo(40, -562); g.lineTo(40, -515); g.closePath(); g.fill();
  g.beginPath(); g.arc(0, -539, 11, 0, 7); g.fill();
  const hands = {
    l: _arm(-1, P.lA, P.lE, P.lH, hold.l, -armSwing),
    r: _arm(1, P.rA, P.rE, P.rH, hold.r, armSwing),
  };
  // head
  g.save(); g.translate(0, -690); g.rotate((P.tilt || 0) * Math.PI / 180);
  // antenna
  g.fillStyle = '#9aa1ae'; rr(-30, -150, 60, 18, 8); g.fill();
  g.strokeStyle = '#b9c0cc'; g.lineWidth = 12; g.beginPath(); g.moveTo(0, -140); g.lineTo(Math.sin(t * 5) * 8, -200); g.stroke();
  const ag = g.createRadialGradient(-6, -222, 4, 0, -215, 30); ag.addColorStop(0, '#ffc07a'); ag.addColorStop(1, '#f07a1c');
  g.fillStyle = ag; g.beginPath(); g.arc(Math.sin(t * 5) * 9, -215, 28, 0, 7); g.fill();
  // pencil
  g.save(); g.translate(-125, -115); g.rotate(-.45);
  g.fillStyle = '#ffd04a'; g.fillRect(-14, -10, 28, 110); g.fillStyle = '#f2d2a9'; g.beginPath(); g.moveTo(-14, -10); g.lineTo(14, -10); g.lineTo(0, -45); g.closePath(); g.fill();
  g.fillStyle = '#333'; g.beginPath(); g.moveTo(-5, -32); g.lineTo(5, -32); g.lineTo(0, -45); g.closePath(); g.fill(); g.restore();
  // headphones
  g.fillStyle = '#b9c0cc'; g.beginPath(); g.arc(-150, 5, 38, 0, 7); g.arc(150, 5, 38, 0, 7); g.fill();
  g.fillStyle = '#8f97a6'; g.beginPath(); g.arc(-150, 5, 19, 0, 7); g.arc(150, 5, 19, 0, 7); g.fill();
  const hg = g.createLinearGradient(0, -140, 0, 140); hg.addColorStop(0, '#ffa452'); hg.addColorStop(1, '#ea7020');
  g.fillStyle = hg; rr(-150, -140, 300, 280, 64); g.fill();
  g.fillStyle = 'rgba(255,255,255,.18)'; rr(-130, -128, 120, 30, 15); g.fill();
  // brows
  const br = (P.brow || 0) * 22;
  g.fillStyle = C.white;
  g.save(); g.translate(-68, -78 - br); g.rotate(-(P.brow || 0) * .15); rr(-46, -13, 92, 26, 13); g.fill(); g.restore();
  g.save(); g.translate(68, -78 - br); g.rotate((P.brow || 0) * .15); rr(-46, -13, 92, 26, 13); g.fill(); g.restore();
  // glasses + eyes
  const blink = (t % 3.7) > 3.58 ? .12 : 1;
  for (const ex of [-66, 66]) {
    g.lineWidth = 11; g.strokeStyle = AC.ink; g.fillStyle = '#20232b';
    g.beginPath(); g.arc(ex, -5, 50, 0, 7); g.fill(); g.stroke();
    g.save(); g.shadowColor = '#46e0ff'; g.shadowBlur = 22; g.fillStyle = '#5ee6ff';
    const big = P.mouth === 'o' ? 1.25 : 1;
    g.beginPath(); g.ellipse(ex + (P.eyeX || 0) * 14, -5, 16 * big, 24 * blink * big, 0, 0, 7); g.fill(); g.restore();
  }
  g.strokeStyle = AC.ink; g.lineWidth = 9; g.beginPath(); g.moveTo(-16, -12); g.lineTo(16, -12); g.stroke();
  // mouth
  const op = Math.max(talk, P.mouth === 'o' ? .9 : 0);
  g.fillStyle = '#5b2412';
  if (op > .05) { g.beginPath(); g.ellipse(0, 88, 20 + op * 8, 6 + op * 22, 0, 0, 7); g.fill();
    g.fillStyle = '#e0605a'; g.beginPath(); g.ellipse(0, 88 + op * 12, 12 + op * 4, 3 + op * 7, 0, 0, 7); g.fill(); }
  else if (P.mouth === 'smile') { g.strokeStyle = '#5b2412'; g.lineWidth = 10; g.lineCap = 'round'; g.beginPath(); g.arc(0, 70, 30, .3, Math.PI - .3); g.stroke(); }
  else if (P.mouth === 'flat') { g.strokeStyle = '#5b2412'; g.lineWidth = 10; g.lineCap = 'round'; g.beginPath(); g.moveTo(-22, 92); g.lineTo(22, 88); g.stroke(); }
  else { g.beginPath(); g.ellipse(0, 90, 14, 9, 0, 0, 7); g.fill(); }
  g.restore();
  g.restore(); g.restore();
  const m = (px, py) => ({x: x + px * s * face, y: y - jump + (py + cr - bob) * s});
  return {r: m(hands.r.x, hands.r.y), l: m(hands.l.x, hands.l.y), head: m(0, -690)};
}
// Presenter mode for older videos: lip-synced, gestures change at each sentence, thumbs-up at the end.
let _NAR = null;
function narrator(t, words, x, y, s, {end = 99, hops = []} = {}) {
  if (!_NAR) { _NAR = [[0, 'explain']]; const cyc = ['pointL', 'explain', 'think', 'pointL', 'hold', 'explain'];
    let k = 0; for (let i = 0; i < words.length - 1; i++) if (/[.?!]$/.test(words[i].w)) _NAR.push([words[i + 1].s - .15, cyc[k++ % cyc.length]]);
    _NAR.push([end - 3, 'thumb']); _NAR.sort((a, b) => a[0] - b[0]); }
  const jump = hops.reduce((j, a) => j + (t > a && t < a + .45 ? Math.sin(prog(t, a, a + .45) * Math.PI) * 40 : 0), 0);
  actor(x, y, s, t, poseAt(t, _NAR), {talk: talkAt(t, words) * .9, jump});
}
