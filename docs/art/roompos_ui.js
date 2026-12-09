// 部屋カード：建てる場所を選ぶ／部屋の並べ替え のUI確認
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  const errs = [], ok = [];
  const chk = (c, m) => { (c ? ok : errs).push(m); };
  p.on('pageerror', e => errs.push('PE ' + e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 1; m.tips = { noStone: 1, m_mon: 1, m_trap: 1, m_explorer: 1, m_magic: 1, bagFull: 1, cards: 1, zkClaim: 1 }; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(50); }
  await p.evaluate(() => {
    G.items = []; G.rooms = [];
    const mk = (type, traps, mon, lv) => { const R = E.ROOMS[type]; const room = { traps: [], trapSlots: R.traps, mon: null, type, noMon: !R.mon }; G.rooms.push(room);
      traps.forEach(t => { const it = { id: G.nextId++, kind: 'trap', type: t, lv, exp: 0 }; G.items.push(it); room.traps.push(it.id); });
      if (mon) { const it = { id: G.nextId++, kind: 'mon', type: mon, lv, exp: 0, trait: 'tough' }; G.items.push(it); room.mon = it.id; } };
    mk('gate', ['spike', 'arrow'], null, 3);
    mk('basic', ['minecart', 'stalag'], 'mole', 3);
    mk('turntable', ['gempile', 'saw'], 'lizardman', 3);
    mk('basic', ['scythe', 'crossbow'], 'wolf', 3);
    mk('lastwall', ['spike'], 'slime', 3);
    G.cards = ['swamp', 'hall', 'gate']; G.cardPicks = 1; flow.set = { gold: 120 };
    save(); goHome();
  });
  await p.waitForTimeout(600);
  await p.evaluate(() => openSheet(expandSheet));
  await p.waitForTimeout(900);
  await p.screenshot({ path: 'rp_cards.png' });
  // 毒沼を選ぶ → 場所の画面
  await p.click('.rcard[data-i="0"]'); await p.waitForTimeout(700);
  const slots = await p.$$eval('.bp-slot', a => a.map(x => +x.dataset.p));
  chk(JSON.stringify(slots) === '[1,2,3,4]', 'slots gate..lastwall ' + JSON.stringify(slots));
  await p.screenshot({ path: 'rp_pos.png' });
  // 戻る → もう一度 → 2番目（p=1）に作る
  await p.click('[data-a=exBack]'); await p.waitForTimeout(500);
  chk(!!(await p.$('.rcards')), 'back to cards');
  await p.click('.rcard[data-i="0"]'); await p.waitForTimeout(700);
  await p.click('.bp-slot[data-p="1"]'); await p.waitForTimeout(1200);
  const order = await p.evaluate(() => G.rooms.map(r => r.type).join(','));
  chk(order === 'gate,swamp,basic,turntable,basic,lastwall', 'built at 2: ' + order);
  chk(await p.evaluate(() => G.cards == null && G.cycle === 2), 'cycle advanced');
  await p.waitForTimeout(1800);
  await p.screenshot({ path: 'rp_built.png' });
  for (let k = 0; k < 40 && await p.$('[data-a=talkNext]'); k++) { await p.click('[data-a=talkNext]'); await p.waitForTimeout(60); }
  await p.waitForTimeout(400);
  // 編成 → 部屋一覧で並べ替え
  await p.evaluate(() => { flow.bagTab = 'rooms'; openSheet(bagSheet); });
  await p.waitForTimeout(500);
  const before = await p.evaluate(() => G.rooms.map(r => r.type + ':' + (r.mon != null ? E.getItem(G, r.mon).type : '-')).join(','));
  const dis = await p.$$eval('.rr-wrap', ws => ws.map(w => [...w.querySelectorAll('.mv')].map(b => b.disabled ? 0 : 1).join('') || 'fix'));
  chk(JSON.stringify(dis) === '["fix","01","11","11","10","fix"]', 'move buttons ' + JSON.stringify(dis));
  await p.click('.rr-wrap[data-ri="3"] [data-d="1"]'); await p.waitForTimeout(700);
  const after = await p.evaluate(() => G.rooms.map(r => r.type + ':' + (r.mon != null ? E.getItem(G, r.mon).type : '-')).join(','));
  chk(after === 'gate:-,swamp:-,basic:mole,basic:wolf,turntable:lizardman,lastwall:slime', 'moved down with contents: ' + after);
  await p.screenshot({ path: 'rp_list.png' });
  // 部屋の画面から ▲ 手前へ
  await p.evaluate(() => { closeSheet(); openSheet(roomSheet(3)); });
  await p.waitForTimeout(500);
  await p.click('[data-a=roomMvS][data-d="-1"]'); await p.waitForTimeout(800);
  const a2 = await p.evaluate(() => [G.rooms[2].type + ':' + E.getItem(G, G.rooms[2].mon).type, sheetFn.room]);
  chk(a2[0] === 'basic:wolf' && a2[1] === 2, 'room sheet move up ' + JSON.stringify(a2));
  await p.screenshot({ path: 'rp_room.png' });
  // 固定の部屋は動かない・範囲外は動かない
  chk(await p.evaluate(() => E.moveRoom(G, 0, 3) === -1 && E.moveRoom(G, 5, 1) === -1 && E.moveRoom(G, 1, 0) === -1 && E.moveRoom(G, 4, 9) === -1), 'fixed/out of range');
  // 入口の門カードは場所を選ばずに作る
  await p.evaluate(() => { closeSheet(); G.cards = ['gate', 'hall']; G.cardPicks = 1; openSheet(expandSheet); });
  await p.waitForTimeout(700);
  await p.click('.rcard[data-i="0"]'); await p.waitForTimeout(1300);
  chk(await p.evaluate(() => G.rooms[0].type === 'gate' && G.rooms[1].type === 'gate' && !document.querySelector('.bp-slot')), 'gate goes front without picker');
  // セーブから読み直しても順番が残る
  const saved = await p.evaluate(() => G.rooms.map(r => r.type).join(','));
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.click('[data-a=tContinue]').catch(() => {}); await p.waitForTimeout(500);
  chk(await p.evaluate(s => G.rooms.map(r => r.type).join(',') === s, saved), 'persisted');
  await p.waitForTimeout(300);
  console.log('ok', ok.length, JSON.stringify(ok));
  console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
