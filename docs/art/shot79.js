// ch79 図用のスクリーンショット（撃退で書が落ちる・書を使う・詳細）
// node shot79.js [index.html] [出力先]   ※ scratchpad で実行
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
  // 撃退の結果（書が落ちるまで同じ日をやり直す）
  const got = await p.evaluate(() => {
    talkQ = []; renderTalk(); closeSheet();
    for (const it of G.items) it.lv = 8;
    for (let i = 0; i < 60; i++) {
      const save0 = JSON.stringify(G);
      const res = E.battle(G, E.makeDailyParty(G, Math.random), Math.random);
      const set = E.settle(G, res, false, Math.random);
      if (set.book) { flow.res = res; flow.set = set; flow.isBoss = false; return set.book; }
      Object.assign(G, JSON.parse(save0));
    }
    return null;
  });
  if (got) { await p.evaluate(() => openSheet(resultSheet)); await p.waitForTimeout(1600); await p.evaluate(() => { const e = document.querySelector('.bk-got'); if (e) e.scrollIntoView({ block: 'center' }); }); await p.waitForTimeout(400); await p.screenshot({ path: OUT + '/shot79_drop.png' }); }
  // 書を使う画面
  const id = await p.evaluate(() => { closeSheet(); G.books = {}; E.addBook(G, 'ptooth'); E.addBook(G, 'brawn'); E.addBook(G, 'pact'); E.addBook(G, 'hidden'); E.addBook(G, 'venom', 2);
    const m = G.items.find(i => i.kind === 'mon'); m.trait = 'tough'; refreshHome(); return m.id; });
  await p.waitForTimeout(500);
  await p.evaluate(id => { openItem(id); openBooks(id); }, id); await p.waitForTimeout(900);
  await p.screenshot({ path: OUT + '/shot79_pick.png' });
  await p.click('.tal-card[data-k="ptooth"]'); await p.waitForTimeout(900);
  await p.evaluate(() => { const e = document.querySelector('.it-sec.tal'); e.scrollIntoView({ block: 'center' }); }); await p.waitForTimeout(300);
  await p.screenshot({ path: OUT + '/shot79_detail.png' });
  console.log('book', JSON.stringify(got), 'errors', errs.length, errs.slice(0, 3));
  await b.close();
})();
