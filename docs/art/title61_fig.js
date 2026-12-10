// ch61 図：タイトル画面の前後と、魔王軍が入口へ向かう場面
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const shot = async (file, w, h, meta, party, out) => {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync(file, 'utf8');
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    if (meta) await p.addInitScript(m => { localStorage.setItem('impossible-dungeon-meta', JSON.stringify(m)); }, meta);
    await p.goto('http://localhost/'); await p.waitForTimeout(2600);
    if (party != null) { await p.evaluate(k => { const L = TA.L, P = (L.gx + 24 + 45) / 11 + 2.2; TA.t0 = performance.now() - (P * k + (L.gx * 0.55 + 10) / 11) * 1000; }, party); await p.waitForTimeout(200); }
    const ms = await p.evaluate(() => { if (typeof taFrame !== 'function') return null; const t0 = performance.now(); for (let i = 0; i < 60; i++) taFrame(performance.now()); return ((performance.now() - t0) / 60).toFixed(2); });
    await p.screenshot({ path: out }); await ctx.close(); return ms;
  };
  const REC = { runs: 6, dp: 1240, bestDays: 214, clears: 2, clears200: 1, tutorial: true, goalsDone: true, lv: {} };
  const N = '/home/user/An-Impossible-Dungeon/prototype/index.html';
  await shot('pre61.html', 390, 844, null, null, 'tour/t61_a_old.png');
  console.log('frame ms phone', await shot(N, 390, 844, null, 0, 'tour/t61_a_new.png'));
  await shot(N, 390, 844, REC, 2, 'tour/t61_a_rec.png');
  console.log('frame ms wide', await shot(N, 1280, 800, REC, 1, 'tour/t61_a_wide.png'));
  const p = await b.newPage({ viewport: { width: 2170, height: 740 } });
  const im = f => 'data:image/png;base64,' + fs.readFileSync('tour/' + f).toString('base64');
  const col = (f, l, w) => `<div style="text-align:center"><div style="font-size:20px;margin-bottom:8px">${l}</div><img src="${im(f)}" style="width:${w}px;border:2px solid #333c57"></div>`;
  await p.setContent(`<body style="margin:0;background:#141826;color:#f0e6c8;font-family:sans-serif"><div style="display:flex;gap:16px;padding:16px;align-items:flex-start">
    ${col('t61_a_old.png', '前', 300)}${col('t61_a_new.png', '新：はじめて遊ぶとき', 300)}${col('t61_a_rec.png', '新：クリア記録あり（覚醒勇者が歩く）', 300)}${col('t61_a_wide.png', '新：広い画面（魔王軍が入口へ）', 1100)}</div></body>`);
  await p.waitForTimeout(300); await p.screenshot({ path: 'title61.png', fullPage: true });
  await b.close();
})();
