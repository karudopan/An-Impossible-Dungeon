// 本番のあとの部屋選択画面：見た目と選んだあとの流れ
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
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 1; m.tips = { cards: 1 }; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  const talkAll = async () => { let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(50); } };
  await talkAll(); await p.waitForTimeout(800);
  const out = {};
  const sets = [['guardian', 'corridor', 'fog', 'lava'], ['chapel', 'vault', 'ice', 'basic']];
  for (let k = 0; k < sets.length; k++) {
    await p.evaluate(ids => { G.cards = ids.filter(id => E.ROOMS[id]); G.cardRerolls = 1; G.cardPicks = 2; flow.set = { gold: 240 }; openSheet(expandSheet); }, sets[k]);
    await p.waitForTimeout(900);
    await p.screenshot({ path: `tour/rcard_${k}.png` });
    await p.screenshot({ path: `tour/rcard_${k}_full.png`, fullPage: false });
    const sh = await p.$('#sheet-root .sheet'); await sh.evaluate(e => { e.scrollTop = e.scrollHeight; }); await p.waitForTimeout(200);
    await p.screenshot({ path: `tour/rcard_${k}_bottom.png` });
  }
  out.pics = await p.evaluate(() => [...document.querySelectorAll('.rc-pic')].map(e => e.style.backgroundImage.length > 100));
  out.layout = await p.evaluate(() => [...document.querySelectorAll('.rcard')].map(e => Math.round(e.getBoundingClientRect().width)));
  out.allTypes = await p.evaluate(() => Object.keys(E.ROOMS).filter(t => !roomThumb(t)).join(',') || 'ok');
  // 1枚目を選ぶ→もう1枚選べる→2枚目→周の終わり
  const n0 = await p.evaluate(() => G.rooms.length);
  await p.click('#sheet-root [data-a=exCard] >> nth=0'); await p.waitForTimeout(700); if (await p.$('.bp-slot')) { await p.click('.bp-slot >> nth=-1'); } await p.waitForTimeout(900);
  out.afterFirst = await p.evaluate(() => ({ sheet: sheetFn === expandSheet, cards: G.cards.length, chip: (document.querySelector('.ex-chip.gold') || {}).textContent }));
  await p.click('#sheet-root [data-a=exCard] >> nth=0'); await p.waitForTimeout(700); if (await p.$('.bp-slot')) { await p.click('.bp-slot >> nth=-1'); } await p.waitForTimeout(1500);
  await talkAll();
  out.rooms = [n0, await p.evaluate(() => G.rooms.length)];
  out.cycle = await p.evaluate(() => G.cycle);
  // 全部の種類の絵
  await p.evaluate(() => { const ids = Object.keys(E.ROOMS); const d = document.createElement('div'); d.id = 'allth'; d.style.cssText = 'position:fixed;inset:0;z-index:999;background:#0b0c14;display:grid;grid-template-columns:repeat(3,1fr);gap:4px;padding:6px;overflow:auto'; d.innerHTML = ids.map(id => `<div style="color:#fff;font-size:10px"><img src="${roomThumb(id)}" style="width:100%;image-rendering:pixelated">${E.ROOMS[id].name}</div>`).join(''); document.body.appendChild(d); });
  await p.waitForTimeout(300); await p.screenshot({ path: 'tour/rcard_all.png' });
  console.log(JSON.stringify(out));
  console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
