// Render html/t-Table.html (or, with arg 'ztable', html/z-Table.html) to A4 PDF (page size and margins come from the CSS).
const { chromium } = require('playwright');
(async () => {
  const which = process.argv[2] === 'ztable' ? ['z-Table', '09-z-Table'] : ['t-Table', '08-t-Table'];
  const src = `/home/user/STAT2101/Chapter7/html/${which[0]}.html`;
  const out = `/home/user/STAT2101/Chapter7/STAT2101-Ch7-${which[1]}.pdf`;
  const b = await chromium.launch({ args: ['--no-sandbox'] }); const p = await b.newPage();
  await p.emulateMedia({ media: 'print', colorScheme: 'light' });
  await p.goto('file://' + src, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  const over = await p.evaluate(() => [...document.querySelectorAll('.page')].map(s => s.scrollHeight - s.clientHeight));
  console.log('overflow px per page:', over.join(', '));
  await p.pdf({ path: out, printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
