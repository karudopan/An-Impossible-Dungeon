// ch76 図鑑のマスと詳細の見え方
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', TAG = process.argv[3] || 'after';
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.addInitScript(() => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', 'ja'); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync(FILE, 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.click('[data-a=tNew]'); await p.waitForTimeout(300);
  await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); const m = zkMeta(); for (const k of ['mon', 'trap']) for (const id of Object.keys(zkDefs(k))) m.seen[k + ':' + id] = 1; saveMeta(m); flow.zkKind = 'mon'; openSheet(zukanSheet); });
  await p.waitForTimeout(800);
  await p.evaluate(() => { const s = zkScroller(); s.scrollTop = 900; });
  await p.waitForTimeout(300); await p.screenshot({ path: `tour76/${TAG}_zk.png` });
  await p.evaluate(() => { flow.zkSel = 'treant'; zkRefresh(0); }); await p.waitForTimeout(500);
  await p.screenshot({ path: `tour76/${TAG}_zkd.png`, clip: { x: 0, y: 0, width: 390, height: 420 } });
  console.log('errors', errs);
  await b.close();
})();
