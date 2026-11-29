// Export frame-by-frame (deterministik) → PNG still / urutan JPG untuk MP4.
// usage: node export.js <html> stills <t1,t2,...> <outdir>
//        node export.js <html> video <fps> <outdir>
const { chromium } = require('playwright');
(async () => {
  const [file, mode, arg, outdir] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + file + '?export=1', { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const stage = page.locator('#stage');
  if (mode === 'stills') {
    for (const t of arg.split(',')) {
      await page.evaluate(t => window.render(t), +t);
      await stage.screenshot({ path: `${outdir}/still_${t}.png` });
    }
  } else {
    const fps = +arg, n = Math.round(11 * fps);
    for (let i = 0; i < n; i++) {
      await page.evaluate(t => window.render(t), i / fps);
      await stage.screenshot({ path: `${outdir}/f${String(i).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 92 });
    }
  }
  await browser.close();
})();
