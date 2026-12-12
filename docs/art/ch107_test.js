// ch107: タイトルの図鑑・強化・ストーリーで「戻る」が画面内に見えて押せる（図鑑は上にも）
//   node ch107_test.js [index.html] [tag]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const html = fs.readFileSync(process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8'); const tag = process.argv[3] || 'before';
(async () => {
  const b = await chromium.launch(); const out = []; let pass = 0, fail = 0;
  for (const [w, h] of [[360, 640], [390, 844], [844, 390], [960, 640]]) for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, isMobile: w < h, hasTouch: true }); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.route('**/phaser*.js', r => r.fulfill({ path: path.resolve(__dirname, 'ph/package/dist/phaser.min.js') }));
    await p.route('http://x/**', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html }));
    await p.addInitScript(l => localStorage.setItem('impossible-dungeon-lang', l), lang);
    await p.goto('http://x/'); await p.waitForTimeout(800);
    for (const [a, back] of [['tZukan', 'zkBack'], ['tMeta', 'tBack'], ['tStory', 'tBack']]) {
      await p.evaluate(a => { flow.titlePanel = null; showTitle(); }, a);
      await p.click(`[data-a=${a}]`); await p.waitForTimeout(700);
      const r = await p.evaluate(back => { const bs = [...document.querySelectorAll(`#title-root [data-a=${back}]`)]; const vh = innerHeight;
        return bs.map(x => { const q = x.getBoundingClientRect(); const e = document.elementFromPoint(q.left + q.width / 2, q.top + q.height / 2); return { top: Math.round(q.top), bot: Math.round(q.bottom), vis: q.top >= 0 && q.bottom <= vh && !!e && (e === x || x.contains(e)) }; }); }, back);
      out.push(`${w}x${h} ${lang} ${a}: ${JSON.stringify(r)}`); const ok = r.length === (a === 'tZukan' ? 2 : 1) && r.every(x => x.vis); ok ? pass++ : (fail++, out.push('  NG'));
      if (lang === 'ja' && w === 360) await p.screenshot({ path: `${__dirname}/tp_${tag}_${a}.png` });
    }
    if (errs.length) { fail++; out.push('ERR ' + errs.join('|')); }
    await ctx.close();
  }
  await b.close(); console.log(out.join('\n')); console.log(`ch107: ${pass} pass, ${fail} fail`);
})();
