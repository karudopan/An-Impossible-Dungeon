// ch58：魔王の呪文（本番中に唱える・魔法使い・イベント・ごほうび）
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
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 2; m.goalsDone = true; m.tips = { combo: 1, cards: 1, boons: 1, bossDay: 1 }; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(500);
  let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(40); }
  // ダンジョンを少し強くして、本番を長めに
  await p.evaluate(() => {
    const add = (k, ty, lv) => { const it = { id: G.nextId++, kind: k, type: ty, lv, exp: 0 }; G.items.push(it); return it.id; };
    G.rooms.push({ traps: [add('trap', 'arrow', 4)], trapSlots: 2, mon: add('mon', 'goblin', 4), type: 'basic' });
    G.rooms.push({ traps: [], trapSlots: 2, mon: add('mon', 'orc', 4), type: 'basic' });
    G.spells = { thunder: 1, bind: 1, rally: 2 };
    G.forecast.members = [{ cls: 'warrior', lv: 9 }, { cls: 'priest', lv: 9 }, { cls: 'mage', lv: 8 }];
    G.forecast.traits = []; save(); render();
  });
  // 予告に持っている呪文
  await p.evaluate(() => openSheet(forecastSheet)); await p.waitForTimeout(400);
  const fc = await p.evaluate(() => document.querySelector('#sheet-root').textContent);
  t(/魔王の呪文/.test(fc) && /落雷/.test(fc) && /4\/6/.test(fc), 'forecast shows spells');
  await p.screenshot({ path: 'tour/s58_forecast.png' });
  await p.evaluate(() => closeSheet()); await p.waitForTimeout(300);
  // 本番
  await p.evaluate(() => { OPT.speed = 0; startBattle(G.forecast.members, true); });
  await p.waitForTimeout(1200);
  const bar = await p.evaluate(() => [...document.querySelectorAll('#bottom [data-a=cast]')].map(e => e.textContent));
  t(bar.length === 3 && bar.some(x => /落雷×1/.test(x)) && bar.some(x => /魔王の激励×2/.test(x)), 'spell bar ' + JSON.stringify(bar));
  await p.screenshot({ path: 'tour/s58_bar.png' });
  const before = await p.evaluate(() => ({ ev: bt.res.events.map(e => e.text), idx: bt.idx }));
  await p.click('#bottom [data-a=cast][data-v=thunder]'); await p.waitForTimeout(150);
  const after = await p.evaluate(() => ({ ev: bt.res.events.map(e => e.text), casts: bt.casts.length, own: JSON.stringify(G.spells), wait: !!document.querySelector('#bottom .sp-wait') }));
  const k = before.idx + 1;
  t(JSON.stringify(after.ev.slice(0, k)) === JSON.stringify(before.ev.slice(0, k)), 'shown part unchanged');
  t(after.casts === 1 && !/thunder/.test(after.own) && after.wait, 'cast queued & consumed ' + after.own);
  t(after.ev.some(x => /落雷/.test(x)), 'new result has thunder');
  // 呪文の演出が出るまで待つ
  let seen = false;
  for (let i = 0; i < 80 && !seen; i++) { await p.waitForTimeout(100); seen = await p.evaluate(() => !!document.querySelector('.spell-cut')); }
  t(seen, 'spell cut-in shown');
  await p.waitForTimeout(250);
  await p.screenshot({ path: 'tour/s58_cast.png' });
  // 激励をモンスター戦の途中で
  for (let i = 0; i < 100; i++) { const m = await p.evaluate(() => bt.res.events[bt.idx] && ['matk', 'patk'].includes(bt.res.events[bt.idx].type)); if (m) break; await p.waitForTimeout(100); }
  await p.click('#bottom [data-a=cast][data-v=rally]').catch(() => {}); await p.waitForTimeout(200);
  const ral = await p.evaluate(() => ({ n: (G.spells || {}).rally, has: bt.res.events.some(e => e.type === 'spell' && e.spell === 'rally') }));
  t(ral.n === 1 && ral.has, 'rally cast mid fight ' + JSON.stringify(ral));
  // 最後まで
  await p.evaluate(() => skipBattle());
  for (let i = 0; i < 100; i++) { if (await p.evaluate(() => bt.done)) break; await p.waitForTimeout(100); }
  await p.click('[data-a=btResult]'); await p.waitForTimeout(700);
  const resTxt = await p.evaluate(() => ({ t: document.querySelector('#sheet-root').textContent, ico: !!document.querySelector('#sheet-root .dmg-row img[src]') }));
  t(/落雷/.test(resTxt.t) || /激励/.test(resTxt.t), 'result log mentions spell');
  await p.screenshot({ path: 'tour/s58_result.png' });
  // 魔法使い（商人）
  await p.evaluate(() => { closeSheet(); flow = {}; bt = newState('home'); G.day = 4; G.over = false; G.gold = 2000; G.spells = {}; G.merchant = { key: `${G.cycle}-${G.day}`, here: true, type: 'wizard' }; G.shop = null; save(); render(); restartScene(); });
  await p.waitForTimeout(800);
  await p.click('[data-a=shop]'); await p.waitForTimeout(600);
  const wares = await p.evaluate(() => shopToday().map(w => w.kind + ':' + w.spell));
  t(wares.length === 3 && wares.every(w => w.startsWith('spell:')) && new Set(wares).size === 3, 'wizard sells 3 spells ' + wares);
  await p.screenshot({ path: 'tour/s58_shop.png' });
  await p.click('#sheet-root [data-a=buy][data-i="0"]'); await p.waitForTimeout(400);
  t(await p.evaluate(() => E.spellCount(G) === 1), 'bought spell');
  // イベント
  await p.evaluate(() => { closeSheet(); G.day = 5; G.gold = 500; G.ev = { key: `${G.cycle}-${G.day}`, id: 'wizard', data: EVENTS.wizard.setup() }; render(); });
  await p.waitForTimeout(300);
  await p.click('[data-a=event]'); await p.waitForTimeout(500);
  await p.screenshot({ path: 'tour/s58_event.png' });
  await p.click('[data-a=evPick][data-i="1"]'); await p.waitForTimeout(400);
  t(await p.evaluate(() => E.spellCount(G) === 3), 'event gave 2 spells');
  await p.screenshot({ path: 'tour/s58_event2.png' });
  await p.click('#sheet-root [data-a=close]'); await p.waitForTimeout(200);
  // ごほうび
  const bo = await p.evaluate(() => { const r = E.applyBoon(G, 'spell', null, Math.random); return { r, n: E.spellCount(G) }; });
  t(bo.r.spells.length === 2 && bo.n === 5, 'boon spells ' + JSON.stringify(bo));
  const cap = await p.evaluate(() => { const s = { spells: { thunder: 5 }, rooms: [], cycle: 1 }; return E.drawBoons(s, Math.random, 9).includes('spell'); });
  t(cap === false, 'no spell boon when nearly full');
  // 襲来（本番以外）では呪文の欄が出ない
  await p.evaluate(() => { G.spells = { thunder: 1 }; startBattle([{ cls: 'warrior', lv: 2 }], false); }); await p.waitForTimeout(800);
  t(await p.evaluate(() => !document.querySelector('#bottom [data-a=cast]')), 'no spells in raids');
  console.log('ok', ok, 'bad', bad); console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
