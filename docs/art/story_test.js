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
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.screenshot({ path: 'st0_title.png' });
  await p.click('[data-a=tStory]'); await p.waitForTimeout(200); await p.screenshot({ path: 'st1_story.png' }); await p.click('[data-a=tBack]');
  await p.click('[data-a=tNew]'); await p.waitForTimeout(500);
  await p.screenshot({ path: 'st2_intro.png' });
  let n = 0; while (await p.$('[data-a=talkNext]') && n < 30) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(60); }
  await (async () => { const c = await p.$('[data-a=close]'); if (c) await c.click(); })(); await p.waitForTimeout(200);
  await p.screenshot({ path: 'st3_home.png' });
  // ゲームオーバー（4周目の本番で負けたことにする）
  await p.evaluate(() => { G.cycle = 4; G.day = 10; G.bossesBeaten = 3; G.over = true; render(); });
  await p.evaluate(() => { document.querySelector('#bottom').insertAdjacentHTML('beforeend', '<button data-a="gameover" id="go">go</button>'); });
  await p.click('#go'); await p.waitForTimeout(200);
  await p.screenshot({ path: 'st4_gotalk.png' });
  n = 0; while (await p.$('[data-a=talkNext]') && n < 30) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(60); }
  await p.waitForTimeout(200); await p.screenshot({ path: 'st5_gameover.png' });
  const dp1 = await p.evaluate(() => loadMeta().dp);
  await p.click('[data-a=toMeta]'); await p.waitForTimeout(200);
  await p.evaluate(k => { flow.metaCat = E.META[k].cat; metaRefresh(); }, 'gold'); await p.click('[data-a=metaBuy][data-k=gold]'); await p.evaluate(k => { flow.metaCat = E.META[k].cat; metaRefresh(); }, 'scout'); await p.click('[data-a=metaBuy][data-k=scout]'); await p.waitForTimeout(150);
  await p.screenshot({ path: 'st6_meta.png' });
  const meta = await p.evaluate(() => loadMeta());
  await p.click('[data-a=goBack]'); await p.waitForTimeout(150); await p.click('[data-a=toTitle]'); await p.waitForTimeout(300); await p.click('[data-a=tNew]'); await p.waitForTimeout(500);
  await p.screenshot({ path: 'st7_again.png' });
  n = 0; while (await p.$('[data-a=talkNext]') && n < 30) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(60); }
  const g2 = await p.evaluate(() => ({ gold: G.gold, meta: G.meta, rd: revealDay() }));
  // 勇者の周（10周目）と、ストーリークリアの流れ
  await p.evaluate(() => { G.cycle = 8; G.day = 10; G.bossesBeaten = 4; E.startNextCycle(G, rng); E.startNextCycle(G, rng); G.day = 9; /* ch60: 9周目の始めに10周目（100日目）の予告ができる */ save(); goHome(); });
  await p.waitForTimeout(400);
  await p.screenshot({ path: 'st8_herocycle.png' });
  await p.evaluate(() => nextDay()); await p.waitForTimeout(1900); // 本番前の会話は看板のあと
  await p.screenshot({ path: 'st9_heroday.png' });
  n = 0; while (await p.$('[data-a=talkNext]') && n < 30) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(60); }
  const fc = await p.evaluate(() => G.forecast);
  // 勇者パーティーを撃退できる配置にして戦う
  await p.evaluate(() => {
    G.items.forEach(it => { it.lv = 60; });
    ['dragonking', 'titan', 'lich'].forEach((t, i) => { const it = { id: G.nextId++, kind: 'mon', type: t, lv: 60, exp: 0 }; G.items.push(it); if (G.rooms[i]) G.rooms[i].mon = it.id; });
    speedPref.boss = 2; refreshHome();
  });
  await p.click('[data-a=boss]'); await p.waitForTimeout(250); { const g = await p.$('[data-a=bossGo]'); if (g) await g.click(); }
  await p.waitForSelector('[data-a=btResult]', { timeout: 120000 });
  await p.screenshot({ path: 'st10_herobattle.png' });
  await p.click('[data-a=btResult]'); await p.waitForTimeout(300);
  const win = await p.evaluate(() => ({ clear: G.storyClear, over: G.over }));
  if (win.clear) {
    await p.click('[data-a=expandOpen]'); await p.waitForTimeout(300);
    await p.screenshot({ path: 'st11_ending.png' });
    n = 0; while (await p.$('[data-a=talkNext]') && n < 30) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(60); }
    await p.waitForTimeout(200); await p.screenshot({ path: 'st12_clear.png' });
    await p.click('[data-a=expandOpen]'); await p.waitForTimeout(200); await p.click('[data-a=exCard]'); await p.waitForTimeout(600);
    await p.screenshot({ path: 'st13_endless.png' });
  }
  console.log(JSON.stringify({ dp1, meta, g2, fcName: fc.name, fcMembers: fc.members.map(m => m.cls + m.lv), win, cycle: await p.evaluate(() => G.cycle), clears: await p.evaluate(() => loadMeta().clears) }));
  console.log('errors:', errs);
  await b.close();
})();
