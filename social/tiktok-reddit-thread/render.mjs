import { chromium } from 'playwright-core';
import { readFileSync, readdirSync } from 'fs';
const order = JSON.parse(readFileSync('order.json', 'utf8'));
const icon = 'data:image/png;base64,' + readFileSync('witness-icon.png').toString('base64');
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', args: ['--no-sandbox'] });
const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
for (const stem of order) {
  let doc = readFileSync(stem + '.html', 'utf8').split('"witness-icon.png"').join(`"${icon}"`);
  await p.setContent(doc, { waitUntil: 'load' });
  const fit = await p.locator('.card').first().evaluate(el => ({ h: Math.round(el.getBoundingClientRect().height), top: Math.round(el.getBoundingClientRect().top) }));
  await p.screenshot({ path: stem + '.png' });
  const low = fit.top + fit.h;
  const warn = (fit.top < 180 ? '  TOP-CLIP' : '') + (low > 1555 ? '  BOTTOM-CLIP' : '');
  console.log(`${stem}.png  card ${fit.h}px  spans ${fit.top}-${low}${warn}`);
}
await b.close();
