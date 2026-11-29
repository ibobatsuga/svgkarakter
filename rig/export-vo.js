// Render dengan time-warp: frame di waktu nyata t → animasi di waktu warp(t), supaya pas dengan voice-over.
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const [file, warpFile, fps, outdir] = process.argv.slice(2);
  const W = JSON.parse(fs.readFileSync(warpFile, 'utf8')); const A = W.anchors;
  const warp = t => { for (let i = 1; i < A.length; i++) if (t <= A[i][0]) { const [r0,a0]=A[i-1],[r1,a1]=A[i]; return a0 + (a1-a0)*(t-r0)/(r1-r0); } return A[A.length-1][1]; };
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + file + '?export=1', { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const n = Math.round(W.duration * +fps), stage = page.locator('#stage');
  for (let i = 0; i < n; i++) {
    await page.evaluate(t => window.render(t), warp(i / +fps));
    await stage.screenshot({ path: `${outdir}/f${String(i).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 92 });
  }
  await browser.close();
})();
