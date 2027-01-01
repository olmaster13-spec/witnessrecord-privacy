import { chromium } from 'playwright-core';
import { readFileSync, readdirSync } from 'fs';
const order = JSON.parse(readFileSync('order.json', 'utf8'));
const inline = {};
for (const f of readdirSync('.').filter(f => f.endsWith('.png') && !f.startsWith('slide-')))
  inline[f] = 'data:image/png;base64,' + readFileSync(f).toString('base64');
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', args: ['--no-sandbox'] });
const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
for (const stem of order) {
  let doc = readFileSync(stem + '.html', 'utf8');
  for (const [f, uri] of Object.entries(inline)) doc = doc.split(`"${f}"`).join(`"${uri}"`);
  await p.setContent(doc, { waitUntil: 'load' });
  const fit = await p.locator('.card').first().evaluate(el => ({ h: Math.round(el.getBoundingClientRect().height), top: Math.round(el.getBoundingClientRect().top) }));
  await p.screenshot({ path: stem + '.png' });
  const low = fit.top + fit.h;
  const warn = (fit.top < 180 ? '  TOP-CLIP' : '') + (low > 1555 ? '  BOTTOM-CLIP' : '');
  console.log(`${stem}.png  card ${fit.h}px  spans ${fit.top}-${low}${warn}`);
}
await b.close();
