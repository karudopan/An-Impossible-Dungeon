// ch61：タイトル画面
const { chromium } = require('playwright');
const fs = require('fs');
const FILE = process.env.F || '/home/user/An-Impossible-Dungeon/prototype/index.html', TAG = process.env.TAG || 'now';
(async () => {
  const b = await chromium.launch();
  const out = [];
  for (const [w, h, nm] of [[390, 844, 'phone'], [1280, 800, 'wide']]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
    const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push('PE ' + e.message + ' ' + (e.stack||'').split('\n').slice(1,3).join('|'))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync(FILE, 'utf8');
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    if (process.env.REC) await p.addInitScript(() => { localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ runs: 6, dp: 1240, bestDays: 214, clears: 2, clears200: 1, tutorial: true, goalsDone: true, lv: {} })); });
    await p.goto('http://localhost/'); await p.waitForTimeout(2500);
    await p.screenshot({ path: `tour/t61_${TAG}_${nm}.png` });
    out.push(nm + ' ' + JSON.stringify(errs));
    await ctx.close();
  }
  console.log(out.join('\n'));
  await b.close();
})();
