// Re-render study pages with the fresh theme (common/theme.css).
// node restyle.js jobs.json   jobs = [{src, out, title, mode: "doc"|"one", pages?}]
//  doc: same layout as make-pdf.js (A4, footer with page numbers)
//  one: fitted sheets (7 mm margins, no footer); shrinks until it fits `pages`
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const THEME = fs.readFileSync(path.join(__dirname, 'theme.css'), 'utf8');
const PRINT_DOC = fs.readFileSync(path.join(__dirname, 'make-pdf.js'), 'utf8').match(/const PRINT_CSS = `([\s\S]*?)`;/)[1];
const PRINT_ONE = ':root{padding:0!important}html,body{background:#fff!important;margin:0}.wrap{padding:0!important;max-width:none!important}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}';
const SCRATCH = '/tmp/claude-0/-home-user-STAT2101/521e5d47-fbd3-5206-8b60-93d1c3cc1629/scratchpad/restyle';
fs.mkdirSync(SCRATCH, { recursive: true });
const footer = (t) => `<div style="width:100%;font-family:Inter,sans-serif;font-size:7.5px;color:#7d8799;padding:0 11mm;display:flex;justify-content:space-between;align-items:center;">
 <span><span style="display:inline-block;width:6px;height:6px;border-radius:50%;background:#6d28d9;margin-right:5px;vertical-align:middle"></span>STAT 2101 · ${t}</span>
 <span style="font-weight:600;color:#4a5468"><span class="pageNumber"></span> <span style="color:#b6bdca">/ <span class="totalPages"></span></span></span></div>`;
function build(raw, mode) {
  const i = raw.indexOf('<div class="wrap">'); if (i < 0) throw new Error('no wrap');
  return `<!doctype html><html lang="en" data-theme="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
${raw.slice(0, i)}<style>${mode === 'one' ? PRINT_ONE : PRINT_DOC}</style><style>${THEME}</style></head><body>${raw.slice(i)}</body></html>`;
}
const { PDFDocument } = (() => { try { return require('pdf-lib'); } catch (e) { return {}; } })();
async function count(file) { const b = fs.readFileSync(file).toString('latin1'); return (b.match(/\/Type\s*\/Page[^s]/g) || []).length; }
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch({ args: ['--no-sandbox'] });
  for (const j of jobs) {
    const tmp = path.join(SCRATCH, path.basename(j.out, '.pdf') + '.html');
    fs.writeFileSync(tmp, build(fs.readFileSync(j.src, 'utf8'), j.mode));
    const page = await browser.newPage({ viewport: { width: 820, height: 1160 } });
    await page.emulateMedia({ media: 'print', colorScheme: 'light' });
    await page.goto('file://' + tmp, { waitUntil: 'networkidle', timeout: 90000 });
    await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(600);
    let n, scale = 1;
    if (j.mode === 'one') {
      for (;;) {
        await page.pdf({ path: j.out, format: 'A4', printBackground: true, scale, margin: { top: '7mm', bottom: '7mm', left: '7mm', right: '7mm' } });
        n = await count(j.out); if (n <= (j.pages || 1) || scale < 0.72) break; scale = +(scale - 0.03).toFixed(2);
      }
    } else {
      await page.pdf({ path: j.out, format: 'A4', printBackground: true, displayHeaderFooter: true, headerTemplate: '<div></div>',
        footerTemplate: footer(j.title), margin: { top: '10mm', bottom: '12mm', left: '10mm', right: '10mm' } });
      n = await count(j.out);
    }
    await page.close();
    console.log(JSON.stringify({ out: path.basename(j.out), pages: n, scale }));
  }
  await browser.close();
})().catch(e => { console.error('FAILED:', e.message); process.exit(1); });
