// ch65：タイトル画面からピコを消す（日本語・英語）
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
  const errs = [];
  for (const lang of ['ja', 'en']) for (const vp of [{ width: 390, height: 844 }, { width: 1280, height: 800 }]) {
    const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    p.on('pageerror', e => errs.push('PE ' + e.message));
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync(process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.addInitScript(l => { localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ runs: 4, dp: 300, bestDays: 120, clears: 1, tutorial: true, goalsDone: true, lv: {} })); }, lang);
    // 絵に描いたスプライトの名前を記録する
    await p.addInitScript(() => { window.__spr = new Set(); });
    await p.goto('http://localhost/'); await p.waitForTimeout(600);
    await p.evaluate(() => { const o = taSpr; window.taSpr = (x, k, ...r) => { __spr.add(k); return o(x, k, ...r); }; });
    await p.waitForTimeout(1200);
    const r = await p.evaluate(() => ({ bub: !!document.querySelector('.title-pico'), spr: [...__spr], hasMenu: !!document.querySelector('.title-menu [data-a=tNew]') }));
    const tag = lang + ' ' + vp.width;
    t(!r.bub, tag + ' no speech bubble');
    t(r.spr.length > 0 && !r.spr.some(k => /^pico/.test(k)), tag + ' no pico sprite drawn ' + r.spr.join(','));
    t(r.hasMenu, tag + ' menu still there');
    if (vp.width === 390) await p.screenshot({ path: `tour64/t65_${lang}.png` });
    await ctx.close();
  }
  t(errs.length === 0, 'errors ' + errs.join(' / '));
  console.log('ok', ok, 'ng', bad); await b.close();
})();
