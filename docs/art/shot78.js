// ch78 図用のスクリーンショット（才能を選ぶ・詳細・強化画面）
// node shot78.js [index.html] [出力先]   ※ scratchpad で実行
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const OUT = process.argv[3] || __dirname;
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 1 }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.addInitScript(() => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', 'ja'); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync(FILE, 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.click('[data-a=tNew]'); await p.waitForTimeout(300);
  // 罠：Lv3 の候補（固定）
  const ids = await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); G.talHint = 1;
    const t = G.items.find(i => i.kind === 'trap'); t.lv = 3; t.offer = { lv: 3, ids: ['sharp', 'venom', 'hidden'] };
    const m = G.items.find(i => i.kind === 'mon'); m.lv = 10; m.trait = 'tough'; m.tal = ['brawn', 'ptooth', 'stalk']; m.exp = 900;
    refreshHome(); return { t: t.id, m: m.id }; });
  await p.waitForTimeout(500);
  await p.evaluate(() => openSheet(upgradeSheet)); await p.waitForTimeout(900);
  await p.screenshot({ path: OUT + '/shot78_up.png' });
  await p.evaluate(id => openTalent(id), ids.t); await p.waitForTimeout(900);
  await p.screenshot({ path: OUT + '/shot78_pick.png' });
  await p.evaluate(id => { closeSheet(); }, ids.m); await p.waitForTimeout(500);
  await p.evaluate(id => openItem(id), ids.m); await p.waitForTimeout(900);
  await p.evaluate(() => { const e = document.querySelector('.it-sec.tal'); e.scrollIntoView({ block: 'center' }); });
  await p.waitForTimeout(300);
  await p.screenshot({ path: OUT + '/shot78_detail.png' });
  console.log('errors', errs.length, errs.slice(0, 3));
  await b.close();
})();
