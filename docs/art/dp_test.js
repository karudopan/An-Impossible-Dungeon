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
  await p.evaluate(() => { const m = loadMeta(); m.dp = 380; saveMeta(m); OPT.tips = false; }); // ch60: 本番1回=20DP（以前10DP）。合計は以前と同じ480DP
  await p.click('[data-a=tNew]'); await p.waitForTimeout(300); await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); OPT.tips = false; });
  await p.evaluate(() => { const add = (k, t) => { const it = { id: G.nextId++, kind: k, type: t, lv: 7, exp: 0 }; if (k === 'mon') it.trait = E.rollTrait(t, rng); G.items.push(it); }; ['orc', 'vampire', 'wolf', 'goblin'].forEach(t => add('mon', t)); ['bolt', 'cavein'].forEach(t => add('trap', t)); G.cycle = 3; G.day = 10; G.bossesBeaten = 2; G.over = true; render(); document.querySelector('#bottom').insertAdjacentHTML('beforeend', '<button data-a="gameover" id="go">go</button>'); });
  await p.click('#go'); await p.waitForTimeout(150);
  let n = 0; while (await p.$('[data-a=talkNext]') && n < 12) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(60); }
  await p.waitForTimeout(500);
  out.dp0 = await p.evaluate(() => loadMeta().dp);
  await p.click('[data-a=heirAuto][data-k=mon]'); await p.waitForTimeout(100);
  out.cap0 = await p.evaluate(() => heirMax('mon'));
  out.upPick = await p.$$eval('[data-a=heirUpPick]', e => e.length);
  await p.evaluate(() => { const h = [...document.querySelectorAll('h3')].find(e => e.textContent.includes('引き継ぐ')); h.scrollIntoView(); });
  await p.screenshot({ path: 'dp1_heir.png' });
  // 枠+1して選ぶ
  const target = await p.$eval('[data-a=heirUpPick]', e => +e.dataset.id);
  await p.click(`[data-a=heirUpPick][data-id="${target}"]`); await p.waitForTimeout(120);
  out.afterPick = await p.evaluate(t => ({ cap: heirMax('mon'), picked: loadMeta().heir.some(h => h.id === t), dp: loadMeta().dp }), target);
  // 全部選べるまで増やす（2回タップ）
  await p.click('[data-a=heirUpAll][data-k=mon]'); await p.waitForTimeout(100);
  out.askLabel = await p.$eval('[data-a=heirUpAll][data-k=mon]', e => e.textContent);
  await p.screenshot({ path: 'dp2_ask.png' });
  await p.click('[data-a=heirUpAll][data-k=mon]'); await p.waitForTimeout(120);
  out.afterAll = await p.evaluate(() => ({ cap: heirMax('mon'), mons: G.items.filter(i => i.kind === 'mon').length, dp: loadMeta().dp }));
  await p.click('[data-a=heirAuto][data-k=mon]'); await p.waitForTimeout(100);
  await p.click('[data-a=heirUp][data-k=trap]'); await p.waitForTimeout(100);
  await p.click('[data-a=heirAuto][data-k=trap]'); await p.waitForTimeout(100);
  await p.click('[data-a=heirLvUp]'); await p.waitForTimeout(150);
  out.heirs = await p.evaluate(() => ({ n: loadMeta().heir.length, lv: loadMeta().lv.heirLv, dp: loadMeta().dp, trapCap: heirMax('trap') }));
  await p.screenshot({ path: 'dp3_heir_after.png' });
  // シート内の強化画面へ → もどる
  await p.click('[data-a=toMeta]'); await p.waitForTimeout(300);
  out.sheetMeta = await p.evaluate(() => sheetFn === metaSheet && !document.querySelector('[data-a=close]'));
  await p.screenshot({ path: 'dp4_sheetmeta.png' });
  const k1 = await p.$eval('[data-a=metaBuy]:not([disabled])', e => e.dataset.k).catch(() => null);
  if (k1) { await p.click(`[data-a=metaBuy][data-k=${k1}]`); await p.waitForTimeout(100); }
  out.k1 = k1;
  await p.click('[data-a=goBack]'); await p.waitForTimeout(200);
  out.back = await p.evaluate(() => sheetFn === gameOverSheet && loadMeta().heir.length);
  // タイトルの強化画面：まとめ買い・スクロール保持
  await p.evaluate(() => { const m = loadMeta(); m.dp = 5000; saveMeta(m); G = null; closeSheet(); flow = {}; showTitle(); });
  await p.waitForTimeout(300);
  await p.click('[data-a=tMeta]'); await p.waitForTimeout(400);
  out.defTab = await p.$eval('.mcats .chip.on', e => e.textContent);
  await p.screenshot({ path: 'dp5_title_can.png' });
  await p.click('[data-a=metaCat][data-v=育成]'); await p.waitForTimeout(100);
  await p.evaluate(() => { document.querySelector('#title-root .title-panel').scrollTop = 200; });
  await p.click('[data-a=metaBulk][data-k=trapPow]'); await p.waitForTimeout(80);
  out.bulkAsk = await p.$eval('[data-a=metaBulk][data-k=trapPow]', e => e.textContent);
  out.scrollKept = await p.evaluate(() => document.querySelector('#title-root .title-panel').scrollTop);
  await p.click('[data-a=metaBulk][data-k=trapPow]'); await p.waitForTimeout(200);
  out.trapPow = await p.evaluate(() => [loadMeta().lv.trapPow, loadMeta().dp]);
  await p.screenshot({ path: 'dp6_bulk.png' });
  await p.click('[data-a=metaCat][data-v=引き継ぎ]'); await p.waitForTimeout(100);
  await p.evaluate(() => { const m = loadMeta(); m.dp = 3; saveMeta(m); }); await p.click('[data-a=metaCat][data-v=買える]'); await p.waitForTimeout(100);
  out.empty = await p.$eval('.mempty', e => e.textContent).catch(() => null);
  await p.screenshot({ path: 'dp7_empty.png' });
  console.log(JSON.stringify(out, null, 1)); console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
