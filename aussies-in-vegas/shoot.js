// Screenshots each slide of slides.html to export/av-N.png and reports overflow / safe-zone problems.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1440 }, deviceScaleFactor: 1 });
  await pg.goto('file://' + path.join(__dirname, process.argv[2] || 'slides.html')); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(500);
  const bad = await pg.evaluate(() => { const bad = []; document.querySelectorAll('section').forEach((s, i) => { const r = s.getBoundingClientRect();
    s.querySelectorAll('.panel').forEach(p => { const q = p.getBoundingClientRect(); p.querySelectorAll('*').forEach(x => { const z = x.getBoundingClientRect(); if ((z.bottom > q.bottom - 10 || z.right > q.right - 10) && z.height > 0) bad.push((i + 1) + ': overflow ' + x.textContent.trim().slice(0, 30)); }); });
    s.querySelectorAll('.row .b em').forEach(x => { if (x.scrollWidth > x.clientWidth) bad.push((i + 1) + ': clipped ' + x.textContent.trim()); });
    s.querySelectorAll('*').forEach(x => { if (![...x.childNodes].some(c => c.nodeType === 3 && c.textContent.trim())) return; const rg = document.createRange(); rg.selectNodeContents(x); const q = rg.getBoundingClientRect();
      if (q.right > r.left + 960 || q.left < r.left + 50 || q.bottom > r.top + 1260 || q.top < r.top + 180) bad.push((i + 1) + ': safe zone ' + x.textContent.trim().slice(0, 30));
      if (parseFloat(getComputedStyle(x).fontSize) < 22) bad.push((i + 1) + ': small ' + x.textContent.trim().slice(0, 20)); }); }); return [...new Set(bad)]; });
  console.log(bad.join('\n') || 'checks ok');
  const els = await pg.$$('section.slide'); let k = 0; for (const el of els) await el.screenshot({ path: path.join(__dirname, 'export', `${process.argv[3] || 'av'}-${++k}.png`) });
  await b.close(); console.log('wrote', k);
})();
