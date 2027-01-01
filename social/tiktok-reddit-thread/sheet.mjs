import { chromium } from 'playwright-core';
import { readFileSync } from 'fs';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', args: ['--no-sandbox'] });
const p = await b.newPage({ viewport: { width: 1000, height: 560 }, deviceScaleFactor: 1 });
await p.setContent(readFileSync('sheet.html','utf8'), { waitUntil: 'load' });
await p.screenshot({ path: 'sheet.png', fullPage: true });
await b.close();
