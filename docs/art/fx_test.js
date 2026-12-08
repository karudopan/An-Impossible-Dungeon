// 演出の強化：転移・カードめくり・配置・部屋の建設・空の色・お金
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
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 1; m.tips = { noStone: 1, m_mon: 1, m_trap: 1, m_explorer: 1, m_magic: 1, bagFull: 1, cards: 1, zkClaim: 1 }; saveMeta(m); });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  const talkAll = async () => { let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(50); } };
  await talkAll(); await p.waitForTimeout(1500);
  const out = {};
  // 1. 転移
  await p.click('[data-a=explore]'); await p.waitForTimeout(500);
  // ★★★を含む候補になるよう、何回か試す代わりに exploreRoll を差し替え
  await p.evaluate(() => { const orig = E.exploreRoll; window._er = orig; E.exploreRoll = (s, pl, r) => { const pk = orig(s, pl, r); const D = E.MONSTERS; const r3 = Object.keys(D).find(k => D[k].rank === 3), r2 = Object.keys(D).find(k => D[k].rank === 2); pk.cands[1] = { kind: 'mon', type: r2 }; pk.cands[2] = { kind: 'mon', type: r3 }; return pk; }; });
  await p.click('#sheet-root .area >> nth=0');
  for (const [t, n] of [[150, 'a'], [450, 'b'], [850, 'c'], [1250, 'd']]) { await p.waitForTimeout(t - (n === 'a' ? 0 : [150, 450, 850, 1250][['a', 'b', 'c', 'd'].indexOf(n) - 1])); await p.screenshot({ path: `tour/fx_warp_${n}.png` }); }
  out.warpGone = await p.waitForFunction(() => !document.querySelector('.warp') && sheetFn === pickSheet, null, { timeout: 4000 }).then(() => true).catch(() => false);
  for (const [t, n] of [[300, 'a'], [700, 'b'], [1300, 'c']]) { await p.waitForTimeout(t === 300 ? 300 : t === 700 ? 400 : 600); await p.screenshot({ path: `tour/fx_cards_${n}.png` }); }
  out.stones = await p.evaluate(() => E.stonesOf(G));
  // 2. 持ち帰って配置
  await p.click('#sheet-root .cd >> nth=0'); await p.waitForTimeout(700);
  await p.evaluate(() => { closeSheet(); });
  await p.waitForTimeout(400);
  await p.evaluate(() => { const it = E.inventory(G)[0]; const ri = G.rooms.findIndex(r => (it.kind === 'mon' ? r.mon == null : r.traps.length < r.trapSlots)); focusRoom(ri); openSheet(roomSheet(ri)); window._pl = { id: it.id, ri }; });
  await p.waitForTimeout(500);
  await p.click('#sheet-root [data-a=place] >> nth=0');
  await p.waitForTimeout(300);
  await p.click('#sheet-root .pb.wide[data-a=close]');
  await p.waitForTimeout(160); await p.screenshot({ path: 'tour/fx_place_a.png' });
  await p.waitForTimeout(220); await p.screenshot({ path: 'tour/fx_place_b.png' });
  out.placed = await p.evaluate(() => E.roomOf(G, window._pl.id));
  // 3. 部屋の建設
  await p.evaluate(() => { G.cards = E.drawCards(Math.random, 3); G.cardPicks = null; flow.set = { gold: 100 }; openSheet(expandSheet); });
  await p.waitForTimeout(800);
  const nBefore = await p.evaluate(() => G.rooms.length);
  await p.click('#sheet-root [data-a=exCard] >> nth=0');
  await p.waitForTimeout(1300); await p.screenshot({ path: 'tour/fx_build_a.png' });
  await talkAll();
  await p.waitForTimeout(500); await p.screenshot({ path: 'tour/fx_build_b.png' });
  out.rooms = [nBefore, await p.evaluate(() => G.rooms.length)];
  await talkAll(); await p.waitForTimeout(2500);
  // 4. 空の色：6→7日目、9→10日目
  await p.evaluate(() => { G.day = 6; nextDay(); }); await p.waitForTimeout(1600); await talkAll(); await p.waitForTimeout(300);
  await p.evaluate(() => { homeScroll = -1e9; restartScene(); }); await p.waitForTimeout(500);
  await p.screenshot({ path: 'tour/fx_sky7.png' });
  await p.evaluate(() => { G.day = 9; nextDay(); }); await p.waitForTimeout(1700); await talkAll(); await p.waitForTimeout(300);
  await p.evaluate(() => { homeScroll = -1e9; restartScene(); }); await p.waitForTimeout(500);
  await p.screenshot({ path: 'tour/fx_sky10.png' });
  // 5. 商人で買う
  await p.evaluate(() => { G.day = 4; G.gold = 2000; G.merchant = { key: `${G.cycle}-${G.day}`, here: true, type: 'trap' }; G.shop = null; flow.merchArrived = G.merchant.key; restartScene(); render(); });
  await p.waitForTimeout(600);
  await p.click('[data-a=shop]'); await p.waitForTimeout(500);
  await p.click('#sheet-root [data-a=buy] >> nth=0'); await p.waitForTimeout(250);
  await p.screenshot({ path: 'tour/fx_buy.png' });
  out.bought = await p.evaluate(() => flow.shopBought);
  // 6. 襲来の結果でお金が飛ぶ
  await p.evaluate(() => { closeSheet(); G.day = 5; });
  await p.evaluate(() => { const sp = E.makeDailyParty(G, Math.random); startBattle(sp, false); setTimeout(() => skipBattle(), 300); });
  await p.waitForTimeout(2500);
  await p.click('[data-a=btResult]').catch(() => {});
  await p.waitForTimeout(1150); await p.screenshot({ path: 'tour/fx_coins.png' });
  // reduced motion: 転移なしですぐ
  await p.emulateMedia({ reducedMotion: 'reduce' });
  await p.evaluate(() => { closeSheet(); G.stones = 3; G.pick = null; });
  await p.waitForTimeout(400);
  await p.evaluate(() => { E.exploreRoll = window._er; openSheet(exploreSheet); });
  await p.waitForTimeout(300);
  await p.click('#sheet-root .area >> nth=0', { force: true });
  await p.waitForTimeout(100);
  out.reducedPick = await p.evaluate(() => sheetFn === pickSheet && !document.querySelector('.warp'));
  console.log(JSON.stringify(out));
  console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
