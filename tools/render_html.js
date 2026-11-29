// Render an HTML canvas animation (window.draw(t)) to MP4 frames via ffmpeg.
// node render_html.js <anim.html> <words.json> <out.mp4> <duration> [fps] [--preview t1,t2,...]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');

(async () => {
  const [html, wordsPath, out, durS, fpsS] = process.argv.slice(2);
  const pv = process.argv.indexOf('--preview');
  const fps = Number(fpsS || 30), dur = Number(durS);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const words = JSON.parse(fs.readFileSync(wordsPath, 'utf8'));
  await page.addInitScript(w => { window.WORDS = w; }, words);
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => window.ready);
  const canvas = await page.$('#c');
  if (pv > 0) {
    for (const t of process.argv[pv + 1].split(',').map(Number)) {
      await page.evaluate(t => window.draw(t), t);
      await canvas.screenshot({ path: out.replace(/\.\w+$/, `_${t}.png`) });
    }
    await browser.close(); return;
  }
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const n = Math.ceil(dur * fps);
  for (let i = 0; i < n; i++) {
    await page.evaluate(t => window.draw(t), i / fps);
    const buf = await canvas.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 150 === 0) console.log(`frame ${i}/${n}`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await browser.close();
  console.log('done', out);
})();
