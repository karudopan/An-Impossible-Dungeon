// ch61：タイトルのサブ画面・はじめる・つづき・狭い画面
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
  const errs = [];
  const open = async (w, h, meta) => {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    p.on('pageerror', e => errs.push('PE ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    if (meta) await p.addInitScript(m => { localStorage.setItem('impossible-dungeon-meta', JSON.stringify(m)); }, meta);
    await p.goto('http://localhost/'); await p.waitForTimeout(1800);
    return [ctx, p];
  };
  const REC = { runs: 6, dp: 1240, bestDays: 214, clears: 2, clears200: 1, tutorial: true, goalsDone: true, lv: {} };
  let [ctx, p] = await open(390, 844, REC);
  // 絵が描かれている（真っ黒でない）・動いている
  const px = () => p.evaluate(() => { const c = document.querySelector('.title-art'); const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let s = 0, n = 0; for (let i = 0; i < d.length; i += 400) { s += d[i] + d[i + 1] + d[i + 2]; n++; } return [c.width, c.height, Math.round(s / n)]; });
  const a1 = await px(); t(a1[0] === 130 && a1[2] > 30, 'canvas drawn ' + a1);
  const sig = () => p.evaluate(() => { const c = document.querySelector('.title-art'); return c.toDataURL().length + ':' + c.toDataURL().slice(-40); });
  const s1 = await sig(); await p.waitForTimeout(700); const s2 = await sig(); t(s1 !== s2, 'animates');
  t(await p.evaluate(() => document.querySelectorAll('.md.on').length === 2), 'two medals lit');
  t(await p.evaluate(() => /214/.test(document.querySelector('.tm-num').textContent) && /1240/.test(document.querySelector('.tm-num').textContent)), 'records shown');
  t(await p.evaluate(() => { const b = document.querySelector('.title-pico').getBoundingClientRect(); return b.left >= 0 && b.right <= innerWidth && b.top > 200; }), 'pico bubble on screen');
  t(await p.evaluate(() => { const m = document.querySelector('.title-menu').getBoundingClientRect(); return m.bottom <= innerHeight; }), 'menu fits phone');
  // 地面の高さが舞台の下と合う
  t(await p.evaluate(() => Math.abs(TA.L.gy * TA.L.S - document.querySelector('.title-stage').getBoundingClientRect().bottom) <= 3), 'ground aligned');
  // サブ画面：強化・図鑑・あらすじ（暗くした絵の上）
  for (const [a, f] of [['tMeta', 'meta'], ['tZukan', 'zk'], ['tStory', 'story']]) {
    await p.click(`[data-a=${a}]`); await p.waitForTimeout(500);
    t(await p.evaluate(() => !!document.querySelector('.title.sub .title-art') && !!document.querySelector('.title-panel')), 'sub panel ' + f);
    await p.screenshot({ path: `tour/t61_sub_${f}.png` });
    const back = await p.$('[data-a=tBack]') || await p.$('[data-a=zkBack]') || await p.$('[data-a=goBack]'); await back.click(); await p.waitForTimeout(400);
    t(await p.evaluate(() => !!document.querySelector('.title-logo')), 'back to title from ' + f);
  }
  // はじめから → タイトルが消え、絵のループも止まる
  await p.click('[data-a=tNew]'); await p.waitForTimeout(800);
  t(await p.evaluate(() => !document.querySelector('#title-root .title')), 'title hidden');
  await p.waitForTimeout(300);
  t(await p.evaluate(() => TA.raf === 0), 'loop stopped');
  await ctx.close();
  // つづきから（ボタン2つ＋ボタン格子）が狭い画面でも収まる
  [ctx, p] = await open(375, 667, REC);
  await p.evaluate(() => { G.day = 5; G.items.push({ id: 999, kind: 'mon', type: 'slime', lv: 1, exp: 0 }); save(); showTitle(); });
  await p.waitForTimeout(800);
  t(await p.evaluate(() => /5日目/.test(document.querySelector('[data-a=tContinue]').textContent)), 'continue shows day');
  const sc = await p.evaluate(() => { const r = document.querySelector('.title'); return [r.scrollHeight, r.clientHeight]; });
  console.log('small screen scroll', sc);
  await p.screenshot({ path: 'tour/t61_small.png' });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(300);
  t(await p.evaluate(() => !!document.querySelector('[data-a=tNewYes]')), 'confirm new');
  t(await p.evaluate(() => !!document.querySelector('.title-art') && TA.raf !== 0), 'art kept after rerender');
  await ctx.close();
  // 動きを減らす設定：1枚だけ描いて止まる
  const ctx2 = await b.newContext({ viewport: { width: 390, height: 844 }, reducedMotion: 'reduce' }); const p2 = await ctx2.newPage();
  await ctx2.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx2.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await ctx2.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><body>' + html + '</body>' }));
  await p2.goto('http://localhost/'); await p2.waitForTimeout(1000);
  t(await p2.evaluate(() => TA.raf === 0 && !!TA.bg), 'reduced motion: static');
  await ctx2.close();
  console.log('ok', ok, 'bad', bad); console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
