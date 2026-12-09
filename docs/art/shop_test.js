const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  await p.addInitScript(() => { try { const m = JSON.parse(localStorage.getItem('impossible-dungeon-meta') || '{}'); if (!m.tutorial) { m.tutorial = true; localStorage.setItem('impossible-dungeon-meta', JSON.stringify(m)); } } catch (e) {} });
  const errs = [];
  p.on('pageerror', e => errs.push('PE ' + e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await p.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await p.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(600);
  await p.click('[data-a=tNew]'); await p.waitForTimeout(250); await p.evaluate(() => { talkQ = []; renderTalk(); }); await p.waitForTimeout(100); await (async () => { const c = await p.$('[data-a=close]'); if (c) await c.click(); })();
  await p.screenshot({ path: 's0_home.png' });
  // 強化は日を使わない
  await p.evaluate(() => { G.gold = 2000; render(); });
  await p.click('[data-a=upgrade]'); await p.waitForTimeout(150);
  await p.click('[data-a=up]'); await p.waitForTimeout(150);
  await p.screenshot({ path: 's1_up.png' });
  await (async () => { const c = await p.$('[data-a=close]'); if (c) await c.click(); })();
  const day1 = await p.evaluate(() => G.day);
  // 品ぞろえを地図・大工道具・卵に固定して買う
  await p.evaluate(() => { G.merchant = { key: `${G.cycle}-${G.day}`, here: true }; G.shop = { key: `${G.cycle}-${G.day}`, wares: [{ kind: 'map', place: 'ruins', price: 200, sold: false }, { kind: 'tools', price: 260, sold: false }, { kind: 'mon', type: 'dragon', price: 220, sold: false }] }; });
  await p.evaluate(() => refreshHome()); await p.click('[data-a=shop]'); await p.waitForTimeout(200);
  await p.screenshot({ path: 's2_shop.png' });
  await p.click('[data-a=buy][data-i="0"]'); await p.waitForTimeout(150);
  await p.click('[data-a=buy][data-i="1"]'); await p.waitForTimeout(150);
  await p.screenshot({ path: 's3_tools.png' });
  await p.click('[data-a=toolsRoom][data-i="0"]'); await p.waitForTimeout(150);
  await p.click('[data-a=buy][data-i="2"]'); await p.waitForTimeout(400);
  await p.screenshot({ path: 's4_bought.png' });
  const st = await p.evaluate(() => ({ maps: G.maps, slots: G.rooms.map(r => r.trapSlots), items: G.items.map(i => i.type), gold: G.gold, day: G.day }));
  await p.click('[data-a=shopDone]'); await p.waitForTimeout(300);
  const day2 = await p.evaluate(() => G.day);
  // ランダム生成のチェック（いろんな日で）
  const gen = await p.evaluate(() => { const kinds = {}; for (let i = 0; i < 300; i++) { G.day = 1 + (i % 9); G.shop = null; for (const w of shopToday()) kinds[w.kind] = (kinds[w.kind] || 0) + 1; } G.day = 2; G.shop = null; return kinds; });
  const offerHasRuins = await p.evaluate(() => { for (let i = 0; i < 40; i++) { G.offer = null; G.day = 2 + (i % 7); if (exploreOffer().some(x => x.id === 'ruins')) return true; } return false; });
  // 偵察の手紙とお守り
  await p.evaluate(() => { G.day = 2; G.offer = null; G.merchant = { key: `${G.cycle}-${G.day}`, here: true }; G.shop = { key: `${G.cycle}-${G.day}`, wares: [{ kind: 'letter', price: 60, sold: false }, { kind: 'charm', price: 70, sold: false }, { kind: 'trap', type: 'fire', price: 220, sold: false }] }; render(); });
  await p.evaluate(() => refreshHome()); await p.click('[data-a=shop]'); await p.waitForTimeout(150);
  await p.click('[data-a=buy][data-i="0"]'); await p.click('[data-a=buy][data-i="1"]'); await p.waitForTimeout(150);
  await p.screenshot({ path: 's5_letter.png' });
  await p.click('[data-a=shopDone]'); await p.waitForTimeout(200);
  await p.click('[data-a=explore]'); await p.waitForTimeout(150);
  await p.screenshot({ path: 's6_explore.png' });
  await p.click('[data-a=go]'); await p.waitForTimeout(200); await p.screenshot({ path: 's6b_pick.png' }); await p.click('[data-a=take]'); await p.waitForTimeout(200);
  await p.screenshot({ path: 's7_exres.png' });
  const ex = await p.evaluate(() => ({ charm: G.charm, revealed: G.forecast.revealed }));
  console.log(JSON.stringify({ day1, st, day2, gen, offerHasRuins, ex }));
  console.log('errors:', errs);
  await b.close();
})();
