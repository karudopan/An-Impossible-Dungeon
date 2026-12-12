// ch54：はじめは部屋1つ・罠とモンスターの詳細画面
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  const errs = []; let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
  p.on('pageerror', e => errs.push('PE ' + e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 2; m.goalsDone = true; m.tips = { combo: 1, cards: 1, boons: 1 }; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  const talkAll = async () => { let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(40); } };
  await talkAll(); await p.waitForTimeout(800);
  t(await p.evaluate(() => G.rooms.length) === 1, 'starts with 1 room');
  await p.screenshot({ path: 'tour/d_home.png' });
  t(await p.evaluate(() => G.forecast.cycle === 1 && E.nextRoomDay(G) === 20), 'first boss on day 10 / next room day 20 (ch66: 本番は10日ごと)');
  // 手持ちを用意
  await p.evaluate(() => { const add = (k, ty, lv) => { const it = { id: G.nextId++, kind: k, type: ty, lv, exp: 120 * lv }; if (k === 'mon') it.trait = 'tough'; G.items.push(it); return it; }; window._w = add('mon', 'mandrake', 3).id; window._tr = add('trap', 'sleepshroom', 2).id; G.gold = 500; render(); });
  // 部屋の行 → 詳細
  await p.evaluate(() => openSheet(roomSheet(0))); await p.waitForTimeout(500);
  await p.click('#sheet-root .row[data-row] .row-main >> nth=1'); await p.waitForTimeout(600);
  const d1 = await p.evaluate(() => ({ fn: sheetFn === itemSheet, h: document.querySelector('#sheet-root h2').textContent, stats: document.querySelectorAll('#sheet-root .it-stat').length, where: document.querySelector('#sheet-root .it-where').textContent }));
  t(d1.fn && /の詳細/.test(d1.h) && d1.stats === 3 && /部屋1/.test(d1.where), 'detail from room row ' + JSON.stringify(d1));
  await p.screenshot({ path: 'tour/d_mon_placed.png' });
  await p.click('#sheet-root [data-a=itemBack]'); await p.waitForTimeout(400);
  t(await p.evaluate(() => sheetFn && sheetFn.room === 0), 'back to room sheet');
  // 手持ちのモンスター（特性・得意あり）
  await p.evaluate(() => openItem(window._w)); await p.waitForTimeout(600);
  const d2 = await p.evaluate(() => ({ good: !!document.querySelector('#sheet-root .it-sec.good'), trait: !!document.querySelector('#sheet-root .it-sec.trait'), place: !!document.querySelector('#sheet-root [data-a=pickRoom]'), sell: !!document.querySelector('#sheet-root [data-a=sellAsk]'), exp: document.querySelector('#sheet-root .it-exp').textContent }));
  t(d2.good && d2.trait && d2.place && d2.sell, 'monster detail sections ' + JSON.stringify(d2));
  await p.screenshot({ path: 'tour/d_mon.png' });
  // 強化
  const lv0 = await p.evaluate(() => E.getItem(G, window._w).lv);
  await p.click('#sheet-root [data-a=up]'); await p.waitForTimeout(400);
  t(await p.evaluate(() => E.getItem(G, window._w).lv) === lv0 + 1 && await p.evaluate(() => sheetFn === itemSheet), 'upgrade from detail');
  // 罠
  await p.evaluate(() => openItem(window._tr)); await p.waitForTimeout(600);
  await p.screenshot({ path: 'tour/d_trap.png' });
  const d3 = await p.evaluate(() => [...document.querySelectorAll('#sheet-root .it-stat small')].map(e => e.textContent));
  t(d3.includes('ダメージ') && d3.includes('狙う相手'), 'trap stats ' + d3);
  // 売る → 前の画面へ
  await p.click('#sheet-root [data-a=sellAsk]'); await p.waitForTimeout(200);
  await p.click('#sheet-root [data-a=sell]'); await p.waitForTimeout(500);
  t(!(await p.evaluate(() => E.getItem(G, window._tr))) && await p.evaluate(() => sheetFn !== itemSheet), 'sold and returned');
  // 一覧（ピッカー）から「くわしく」
  await p.evaluate(() => { closeSheet(); openSheet(bagSheet); }); await p.waitForTimeout(400);
  await p.evaluate(() => { flow.pk = Object.assign(flow.pk || {}, {}); }); 
  await p.click('#sheet-root .tab >> nth=2'); await p.waitForTimeout(500);
  const hasGrid = await p.$('#sheet-root .pk-grid');
  if (hasGrid) {
    await p.click('#sheet-root .pk-grid [data-id] >> nth=0'); await p.waitForTimeout(400);
    const btn = await p.$('#sheet-root [data-a=itemOpen]');
    t(!!btn, 'picker has detail button');
    if (btn) { await btn.click(); await p.waitForTimeout(500); t(await p.evaluate(() => sheetFn === itemSheet), 'opened from picker'); await p.click('#sheet-root [data-a=itemBack]'); await p.waitForTimeout(400); t(await p.evaluate(() => sheetFn === pickerSheet), 'back to picker'); }
  } else t(false, 'picker grid');
  console.log('ok', ok, 'bad', bad); console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
