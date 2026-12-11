// ch80 図用のスクリーンショット（ゲームオーバーで書を持ち越す・引き継いだ子は書つき・次のゲームの手持ち）
// node shot80.js [index.html] [出力先]   ※ scratchpad で実行
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const OUT = process.argv[3] || __dirname;
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 1 }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.addInitScript(() => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', 'ja'); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, goalsDone: true, dp: 40, lv: { heirMon: 2 } })); } });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync(FILE, 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.click('[data-a=tNew]'); await p.waitForTimeout(300);
  // ゲームオーバー（使っていない書3冊・書を使った子）
  const id = await p.evaluate(() => {
    talkQ = []; renderTalk(); closeSheet();
    const m = G.items.find(i => i.kind === 'mon'); m.lv = 12; m.book = 'ptooth'; m.trait = 'tough';
    G.books = {}; E.addBook(G, 'brawn', 2); E.addBook(G, 'heavy');
    G.day = 10; G.cycle = 3; G.bossesBeaten = 2; G.over = true;
    const mt = loadMeta(); mt.heir = [{ id: m.id, kind: m.kind, type: m.type, trait: m.trait, book: m.book }]; saveMeta(mt);
    openSheet(gameOverSheet); return m.id;
  });
  await p.waitForTimeout(1400);
  await p.evaluate(() => { const e = document.querySelector('.tal-n'); if (e) e.scrollIntoView({ block: 'center' }); }); await p.waitForTimeout(300);
  await p.screenshot({ path: OUT + '/shot80_over.png' });
  // 次のゲーム：引き継いだ子の詳細（書つき）
  const st = await p.evaluate(() => { closeSheet(); $('#app').classList.remove('dim'); restart(); talkQ = []; renderTalk(); closeSheet(); refreshHome();
    const h = G.items.find(i => i.heir); return { hid: h && h.id, hb: h && h.book, books: E.bookCount(G) }; });
  await p.waitForTimeout(600);
  await p.evaluate(id => openItem(id), st.hid); await p.waitForTimeout(900);
  await p.evaluate(() => { const e = document.querySelector('.it-sec.tal'); if (e) e.scrollIntoView({ block: 'center' }); }); await p.waitForTimeout(300);
  await p.screenshot({ path: OUT + '/shot80_heir.png' });
  // 次のゲームの手持ち：持ち越した書
  await p.evaluate(() => { closeSheet(); flow.bagTab = 'bag'; openSheet(bagSheet); }); await p.waitForTimeout(900);
  await p.evaluate(() => { const e = document.querySelector('#sheet-root .bk-row'); if (e) e.scrollIntoView({ block: 'center' }); }); await p.waitForTimeout(300);
  await p.screenshot({ path: OUT + '/shot80_bag.png' });
  console.log(JSON.stringify(st), 'errors', errs.length, errs.slice(0, 3));
  await b.close();
})();
