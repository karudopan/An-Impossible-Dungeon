// 襲来の強化と経験値：ボタンの表示、結果画面の経験値一覧（全員・MVP 1.5倍）
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  const errs = [];
  p.on('pageerror', e => errs.push('PE ' + e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 1; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(50); }
  const out = {};
  // ボタン表示：1日目と9日目
  out.btn1 = await p.evaluate(() => $('.raid-n').textContent);
  await p.evaluate(() => { G.day = 9; render(); });
  out.btn9 = await p.evaluate(() => $('.raid-n').textContent);
  // モンスターを4体並べる（部屋を増やす）
  await p.evaluate(() => {
    G.day = 5; G.cycle = 3;
    while (G.rooms.length < 4) E.expand(G, 'room', 'basic');
    const mons = ['slime', 'goblin', 'bat', 'wolf'].filter(t => E.MONSTERS[t]);
    G.rooms.forEach((r, i) => { if (r.mon != null) E.unplace(G, r.mon); const t = mons[i % mons.length]; const got = E.acquire(G, 'mon', t, Math.random, false); got.item.lv = 6; E.place(G, got.item.id, i); });
    goHome();
  });
  await p.waitForTimeout(500);
  out.btn = await p.evaluate(() => $('.raid-n').textContent);
  await p.screenshot({ path: 'tour/xp_home.png' });
  await p.click('[data-a=raid]'); await p.waitForTimeout(600);
  await p.evaluate(() => skipBattle()); await p.waitForTimeout(800);
  await p.click('[data-a=btResult]'); await p.waitForTimeout(1400);
  out.res = await p.evaluate(() => ({ placedMons: G.items.filter(it => it.kind === 'mon' && E.roomOf(G, it.id) >= 0).length, exp: flow.set.exp.map(e => [e.amt, e.mvp]), rows: document.querySelectorAll('.xp').length, mvpRows: document.querySelectorAll('.xp.mvp').length, defeated: flow.res.defeated, party: flow.res.party.length, gold: flow.set.gold }));
  const sh = await p.$('#sheet-root .xp-list'); if (sh) await sh.scrollIntoViewIfNeeded();
  await p.waitForTimeout(300);
  await p.screenshot({ path: 'tour/xp_result.png' });
  // 旧セーブ：経験値が10倍に直る
  out.migrate = await p.evaluate(() => { const o = JSON.parse(JSON.stringify(G)); delete o.xp10; o.items[0].exp = 7; localStorage.setItem(SAVE_KEY, JSON.stringify(o)); const g = load(); return [g.items[0].exp, g.xp10]; });
  console.log(JSON.stringify(out));
  console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
