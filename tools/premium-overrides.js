// Include AFTER pp.js in an older anim.html to restyle it in the premium layer.
// Also: call bloom(.5, 22) at the end of draw(), use kineticLow() instead of kinetic(), keep labels above y~1350 (captions sit at 1500).
// ===== PREMIUM STYLE OVERRIDES (style test v1) =====
function bg(t) { bgPremium(t); }
function counter(label, value, sub) { hud(label, value, 70, 120, {valCol: P.line}); if (sub) text(sub.toUpperCase(), 72, 230, 26, P.acc, {align: 'left', weight: 600, shadow: false}); }
function pill(label, x, y, w, h, fill, color, size = 50, scale = 1) {
  if (scale <= 0) return; g.save(); g.translate(x, y); g.scale(scale, scale);
  const acc = (fill === C.salmon || fill === C.red || fill === C.yellow) ? P.acc : P.line;
  g.shadowColor = acc; g.shadowBlur = 24; g.fillStyle = 'rgba(4,5,7,.82)'; rr(-w / 2, -h / 2, w, h, h / 2); g.fill();
  g.shadowBlur = 0; g.strokeStyle = acc; g.lineWidth = 3; rr(-w / 2, -h / 2, w, h, h / 2); g.stroke();
  text(label.toUpperCase(), 0, 2, size * .78, acc, {shadow: false}); g.restore();
}
function progress(t, scenes, end) {
  const x0 = 640, x1 = 1010, y = 150, n = scenes.length - 1;
  let p = 0; for (let i = 0; i < n; i++) if (t >= scenes[i]) p = i + clamp((t - scenes[i]) / ((scenes[i + 1] || end) - scenes[i]));
  g.fillStyle = P.faint; rr(x0, y - 3, x1 - x0, 6, 3); g.fill();
  g.save(); g.shadowColor = P.acc; g.shadowBlur = 14; g.fillStyle = P.acc; rr(x0, y - 3, (x1 - x0) * clamp(p / n), 6, 3); g.fill(); g.restore();
}
