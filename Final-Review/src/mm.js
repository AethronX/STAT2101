// Render html/05-Mind-Maps.html to a landscape A4 PDF. Connectors are drawn in-page by draw().
const { chromium } = require('playwright');
(async () => {
  const src = '/home/user/STAT2101/Final-Review/html/05-Mind-Maps.html';
  const out = process.argv[2] || '/home/user/STAT2101/Final-Review/STAT2101-Final-05-Mind-Maps.pdf';
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1123, height: 794 } });
  await p.emulateMedia({ media: 'print', colorScheme: 'light' });
  await p.goto('file://' + src, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  const rep = await p.evaluate(() => draw());
  console.log(JSON.stringify(rep));
  await p.pdf({ path: out, printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
