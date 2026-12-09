// 初めてのプレイ：チュートリアルの指示どおりに進められるか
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
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(50); }
  const log = [];
  const step = () => p.evaluate(() => TUT.on ? TUT.steps[TUT.i].id : 'off');
  for (let k = 0; k < 60; k++) {
    await p.waitForTimeout(450);
    const id = await step();
    if (id === 'off') break;
    if (log[log.length - 1] !== id) { log.push(id); await p.screenshot({ path: `tour/tut_${String(log.length).padStart(2, '0')}_${id}.png` }); }
    const st = await p.evaluate(() => ({ wait: TUT.steps[TUT.i].wait, tip: !!TUT.steps[TUT.i].tip }));
    if (st.tip) { await p.evaluate(() => { if (bt && bt.mode === 'battle' && !bt.done) skipBattle(); }); continue; }
    if (st.wait === 'tap') { await p.click('.tut-bubble', { timeout: 3000 }).catch(() => {}); continue; }
    // ハイライトされた場所の中央をタップ（本物の指と同じく、穴を通して下の要素へ）
    const hole = await p.$('.tut-hole');
    if (!hole) continue;
    const r = await hole.boundingBox();
    const pt = id === 'merchant' ? null : id === 'go' || id === 'take' ? { x: r.x + r.width / 2, y: r.y + 40 } : { x: r.x + r.width / 2, y: r.y + r.height / 2 };
    if (!pt) { await p.waitForTimeout(3500); await p.click('[data-a=shop]', { force: true }).catch(() => {}); continue; }
    await p.mouse.click(pt.x, pt.y);
  }
  const st = await p.evaluate(() => ({ tut: TUT.on, done: loadMeta().tutorial, day: G.day, placed: G.items.filter(it => E.roomOf(G, it.id) >= 0).length, items: G.items.length, gold: G.gold }));
  console.log(log.join(' > '));
  console.log(JSON.stringify(st));
  // 2回目のゲームでは出ない
  await p.evaluate(() => { const m = loadMeta(); m.runs = 1; saveMeta(m); restart(); });
  await p.waitForTimeout(300);
  let n2 = 0; while (await p.$('[data-a=talkNext]') && n2 < 40) { await p.click('[data-a=talkNext]'); n2++; await p.waitForTimeout(50); }
  console.log('second game tutorial:', await p.evaluate(() => TUT.on));
  console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
