// ホーム画面の地上のアップ（いろいろな日）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', TAG = process.argv[3] || 'now';
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  await p.addInitScript(() => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', 'ja'); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } });
  const errs = []; p.on('pageerror', e => errs.push('PE ' + e.message));
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync(FILE, 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(600);
  await p.click('[data-a=tNew]'); await p.waitForTimeout(300); await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); });
  for (const d of [1, 5, 9, 10]) {
    await p.evaluate(d => { G.day = d; goHome(); }, d); await p.waitForTimeout(700);
    const r = await p.evaluate(() => { const c = document.querySelector('#stage canvas').getBoundingClientRect(); return { x: c.x, y: c.y, w: c.width }; });
    await p.screenshot({ path: `tour70/${TAG}_surf_d${d}.png`, clip: { x: r.x, y: r.y + 30, width: r.w, height: 150 } });
  }
  console.log('errors', JSON.stringify(errs)); await b.close();
})();
