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
  const out = {};
  await p.goto('http://localhost/'); await p.waitForTimeout(600);
  // ゲームオーバー画面：★の数だけ枠
  await p.click('[data-a=tNew]'); await p.waitForTimeout(300);
  await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); OPT.tips = false; const m = loadMeta(); m.dp = 300; m.runs = 1; saveMeta(m); });
  await p.evaluate(() => { const add = (k, t) => { const it = { id: G.nextId++, kind: k, type: t, lv: 9, exp: 0 }; if (k === 'mon') it.trait = E.rollTrait(t, rng); G.items.push(it); }; add('mon', 'vampire'); add('mon', 'goblin'); add('mon', 'dragonking'); add('trap', 'stonearrow'); add('trap', 'bolt'); G.cycle = 3; G.day = 10; G.over = true; render(); document.querySelector('#bottom').insertAdjacentHTML('beforeend', '<button data-a="gameover" id="go">go</button>'); });
  await p.click('#go'); await p.waitForTimeout(150);
  let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(60); }
  await p.waitForTimeout(400);
  const ids = await p.evaluate(() => Object.fromEntries(G.items.map(i => [i.type, i.id])));
  out.dragonBtn = await p.$eval(`[data-hid="${ids.dragonking}"] button`, e => e.dataset.a + ':' + e.textContent);
  await p.click(`[data-a=heirUpPick][data-id="${ids.dragonking}"]`); await p.waitForTimeout(150);
  out.afterDragon = await p.evaluate(() => ({ used: heirUsed(loadMeta(), 'mon'), max: heirMax('mon'), dp: loadMeta().dp }));
  await p.click(`[data-a=heir][data-id="${ids.goblin}"]`).catch(() => {}); await p.waitForTimeout(100);
  await p.click('[data-a=heirAuto][data-k=trap]'); await p.waitForTimeout(100);
  out.chosen = await p.evaluate(() => loadMeta().heir.map(h => h.type));
  await p.evaluate(() => { const h = [...document.querySelectorAll('.heir-block')][0]; h.scrollIntoView(); document.querySelector('#sheet-root .sheet').scrollTop -= 90; });
  await p.screenshot({ path: 'sl1_heir.png' });
  // 新しいゲーム：眠り
  await p.evaluate(() => { const m = loadMeta(); m.heir = [ ...m.heir, { id: 999, kind: 'mon', type: 'vampire', trait: null } ]; m.nextStart = ['forest', 'mine', 'cave', 'swamp']; saveMeta(m); }); // ch96: 最初の探索先を固定
  await p.click('[data-a=restart]'); await p.waitForTimeout(400);
  out.talk = await p.evaluate(() => talkQ.map(t => t[1]).join(' / ').slice(-80));
  n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(60); }
  out.sleep = await p.evaluate(() => G.items.filter(i => i.heir).map(i => [i.type, !!i.sleep]));
  out.placeBlocked = await p.evaluate(() => { const it = G.items.find(i => i.sleep); return E.place(G, it.id, 1) === false; });
  out.bagCount = await p.evaluate(() => [bagCount(), E.inventory(G).length]);
  await p.click('[data-a=bag]'); await p.waitForTimeout(250);
  await p.screenshot({ path: 'sl2_bag.png' });
  await p.evaluate(() => closeSheet());
  // 次の周：墓地が開いて吸血鬼が目覚める
  await p.evaluate(() => { G.day = 10; G.bossesBeaten = 1; finishCycle(); });
  await p.waitForTimeout(600);
  out.woke = await p.evaluate(() => ({ cycle: G.cycle, sleep: G.items.filter(i => i.sleep).map(i => i.type), talk: talkQ.map(t => t[1]).join(' / ').slice(0, 90) }));
  n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(60); }
  // 地図を買う：遺跡の子が目覚める
  out.map = await p.evaluate(() => { G.gold = 9999; G.shop = { key: `${G.cycle}-${G.day}`, wares: [{ kind: 'map', place: 'ruins', price: 100 }] }; const r = E.buy(G, 0); return { woke: r && r.woke && r.woke.length, sleep: G.items.filter(i => i.sleep).map(i => i.type) }; });
  out.sellHeir = await p.evaluate(() => { const it = G.items.find(i => i.heir); return [it.lv, it.lv0, E.sellValue(it)]; });
  console.log(JSON.stringify(out, null, 1)); console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
