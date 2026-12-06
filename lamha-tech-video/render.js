// Usage: node render.js [preview]   -> renders lamha-tech-loyalty.mp4 (or preview frames)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
(async () => {
  const preview = process.argv[2] === 'preview';
  const FPS = 30;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.addInitScript(() => { window.__CAPTURE__ = true; });
  await page.goto('file://' + path.join(__dirname, 'video.html'));
  await page.evaluate(() => document.fonts.ready);
  const D = await page.evaluate(() => window.DURATION);
  if (preview) {
    const out = process.argv[3];
    for (const t of [3, 9.5, 16, 24.5, 31.5, 38, 45]) {
      await page.evaluate(t => render(t), t);
      await page.screenshot({ path: `${out}/f_${t}.jpg`, type: 'jpeg', quality: 80 });
    }
    await browser.close(); return;
  }
  const ff = spawn('ffmpeg', ['-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart',
    path.join(__dirname, 'lamha-tech-loyalty.mp4')], { stdio: ['pipe', 'inherit', 'inherit'] });
  const N = Math.round(D * FPS);
  for (let i = 0; i < N; i++) {
    await page.evaluate(t => render(t), i / FPS);
    const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 150 === 0) console.log(`frame ${i}/${N}`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await browser.close();
})();
