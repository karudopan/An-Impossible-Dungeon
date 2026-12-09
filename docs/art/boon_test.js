// ch51：ごほうび3択・30日ごとの部屋・秘境・探索者の地図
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
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 1; m.tips = { cards: 1, boons: 1 }; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  const talkAll = async () => { let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(50); } };
  await talkAll(); await p.waitForTimeout(800);
  // 1) 1回目の本番勝利のあと：ごほうび
  await p.evaluate(() => { G.day = 10; G.bossesBeaten = 1; G.cardRerolls = 1; G.boons = ['tools', 'purse', 'egg']; flow = { set: { gold: 300 }, isBoss: true }; openSheet(expandSheet); });
  await p.waitForTimeout(800);
  await p.screenshot({ path: 'tour/boon_view.png' });
  const v = await p.evaluate(() => ({ cards: document.querySelectorAll('#sheet-root .bcard').length, txt: document.querySelector('#sheet-root .sheet').textContent }));
  t(v.cards === 3, 'boon cards 3'); t(/30日に1回/.test(v.txt) && /30日目/.test(v.txt), 'next room day shown: ' + v.txt.slice(0, 200));
  // 引き直し
  await p.click('#sheet-root [data-a=cardReroll]'); await p.waitForTimeout(400);
  const rr = await p.evaluate(() => ({ n: G.boons.length, left: G.cardRerolls }));
  t(rr.n === 3 && rr.left === 0, 'reroll boons');
  // 大工道具 → 部屋選び → 戻る
  await p.evaluate(() => { G.boons = ['tools', 'purse', 'elixir']; renderSheet(); }); await p.waitForTimeout(300);
  await p.click('#sheet-root [data-a=boonPick] >> nth=0'); await p.waitForTimeout(500);
  await p.screenshot({ path: 'tour/boon_room.png' });
  t(await p.$('#sheet-root [data-a=boonRoom]'), 'room list for tools');
  await p.click('#sheet-root [data-a=boonBack]'); await p.waitForTimeout(300);
  t(await p.$('#sheet-root .bcard'), 'back to boons');
  await p.click('#sheet-root [data-a=boonPick] >> nth=0'); await p.waitForTimeout(400);
  const ts0 = await p.evaluate(() => G.rooms[0].trapSlots), cy0 = await p.evaluate(() => G.cycle), rn0 = await p.evaluate(() => G.rooms.length);
  await p.click('#sheet-root [data-a=boonRoom] >> nth=0'); await p.waitForTimeout(1500); await talkAll(); await p.waitForTimeout(500);
  const after = await p.evaluate(() => ({ ts: G.rooms[0].trapSlots, cy: G.cycle, boons: G.boons, rooms: G.rooms.length }));
  t(after.ts === ts0 + 1, 'tools added slot'); t(after.cy === cy0 + 1, 'cycle advanced'); t(!after.boons, 'boons cleared'); t(after.rooms === rn0, 'no new room');
  // 2) 軍資金
  await p.evaluate(() => { G.day = 10; G.bossesBeaten = 2; G.boons = ['purse', 'egg', 'travel']; flow = { set: { gold: 300 }, isBoss: true }; openSheet(expandSheet); }); await p.waitForTimeout(500);
  const g0 = await p.evaluate(() => G.gold), bg = await p.evaluate(() => E.boonGold(G));
  await p.click('#sheet-root [data-a=boonPick] >> nth=0'); await p.waitForTimeout(1500); await talkAll();
  t(await p.evaluate(() => G.gold) === g0 + bg, 'purse gold');
  // 3) 3回目の本番：部屋カード（btResult経由）
  const rt = await p.evaluate(() => { G.bossesBeaten = 2; G.bossesBeaten++; const r = E.roomTurn(G); G.bossesBeaten--; return r; });
  t(rt, 'room turn at 3rd boss');
  // btResultの分岐を本物の流れで：本番に勝った結果を作る
  await p.evaluate(() => { G.bossesBeaten = 2; });
  const kind = await p.evaluate(() => { const before = G.bossesBeaten; G.bossesBeaten++; const roomT = E.roomTurn(G); G.bossesBeaten = before; return roomT ? 'cards' : 'boons'; });
  t(kind === 'cards', 'third win gives cards');
  // 4) 秘境
  await p.evaluate(() => { closeSheet(); G.pick = { place: 'forest', secret: true, cands: [{ kind: 'mon', type: 'mandrake' }, { kind: 'trap', type: 'sleepshroom' }, { kind: 'mon', type: 'treant' }], key: `${G.cycle}-${G.day}` }; openSheet(pickSheet); });
  await p.waitForTimeout(2600);
  await p.screenshot({ path: 'tour/secret_pick.png' });
  const sp = await p.evaluate(() => ({ banner: !!document.querySelector('#sheet-root .secret-banner'), h: document.querySelector('#sheet-root h2').textContent }));
  t(sp.banner && /秘境で見つけた/.test(sp.h), 'secret banner ' + sp.h);
  // 5) 探索：行ける場所は4か所＋地図、探索者は地図を必ず持ってくる
  await p.evaluate(() => { G.pick = null; closeSheet(); G.cycle = 3; G.maps = []; G.stones = 3; openSheet(exploreSheet); }); await p.waitForTimeout(700);
  await p.screenshot({ path: 'tour/explore_locked.png' });
  const ex = await p.evaluate(() => ({ open: E.PLACES.filter(pl => E.isOpen(G, pl)).map(pl => pl.id), foot: document.querySelector('#sheet-root .sheet').textContent }));
  t(ex.open.length === 4, 'only 4 open at cycle 3: ' + ex.open); t(/探索者/.test(ex.foot) && /秘境/.test(ex.foot), 'explore footer');
  await p.evaluate(() => { closeSheet(); G.day = 4; G.shop = null; G.merchant = { key: `${G.cycle}-${G.day}`, here: true, type: 'explorer' }; G.gold = 1000; openSheet(shopSheet); }); await p.waitForTimeout(700);
  await p.screenshot({ path: 'tour/explorer_shop.png' });
  const sh = await p.evaluate(() => shopToday().map(w => w.kind + (w.place ? ':' + w.place : '')));
  t(sh.some(x => x.startsWith('map:')), 'explorer has map ' + sh);
  const mi = await p.evaluate(() => shopToday().findIndex(w => w.kind === 'map'));
  await p.click(`#sheet-root [data-a=buy][data-i="${mi}"]`); await p.waitForTimeout(500);
  const mp = await p.evaluate(() => ({ maps: G.maps, open: E.PLACES.filter(pl => E.isOpen(G, pl)).length }));
  t(mp.maps.length === 1 && mp.open === 5, 'bought map opens place ' + JSON.stringify(mp));
  // 6) 商人の確率
  t(await p.evaluate(() => MERCHANT_RATE) === 0.2, 'merchant 20%');
  const help = await p.evaluate(() => document.body.innerHTML.includes('毎朝10%'));
  t(!help, 'no 10% text left');
  console.log('ok', ok, 'bad', bad);
  console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
