// Render full-bleed designed pages: node pages.js job.json   job = [{src, out}]
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2]));
  const b = await chromium.launch({ args: ['--no-sandbox'] }); const p = await b.newPage();
  for (const j of jobs) {
    await p.goto('file://' + j.src, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.pdf({ path: j.out, format: 'A4', printBackground: true, preferCSSPageSize: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  }
  await b.close();
})();
