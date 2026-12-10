// ch63：タイトル画面を静かに（新旧を比べる）
const { chromium } = require('playwright'); const fs = require('fs');
const run = async (b, file) => {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push('PE ' + e.message));
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync(file, 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.addInitScript(() => localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ runs: 6, dp: 1240, bestDays: 214, clears: 2, clears200: 1, tutorial: true, goalsDone: true, lv: {} })));
  await p.goto('http://localhost/'); await p.waitForTimeout(2000);
  const r = await p.evaluate(() => {
    const cs = s => getComputedStyle(document.querySelector(s));
    const L = TA.L, lg = L.logo;
    const inLogo = s => lg && s[0] >= lg[0] && s[0] <= lg[2] && s[1] >= lg[1] && s[1] <= lg[3];
    return { stars: L.stars.length, flies: L.flies.length, logoStars: L.stars.filter(inLogo).length,
      spk: cs('.tl-spk').display, logoAnim: cs('.title-logo').animationName, medal: cs('.md.on .md-c').animationName,
      menuBg: cs('.title-menu').backgroundImage, shine: cs('.tl-f').animationDuration };
  });
  // 1秒の間に変わった画素の数（動きの量）
  const diff = await p.evaluate(async () => {
    const c = document.querySelector('.title-art'), x = c.getContext('2d');
    const a = x.getImageData(0, 0, c.width, c.height).data; await new Promise(r => setTimeout(r, 1000));
    const b = x.getImageData(0, 0, c.width, c.height).data; let n = 0;
    for (let i = 0; i < a.length; i += 4) if (a[i] !== b[i] || a[i + 1] !== b[i + 1] || a[i + 2] !== b[i + 2]) n++;
    return n;
  });
  await ctx.close(); return { ...r, diff, errs };
};
(async () => {
  const b = await chromium.launch(); let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
  const o = await run(b, 'pre63.html'), n = await run(b, '/home/user/An-Impossible-Dungeon/prototype/index.html');
  console.log('old', JSON.stringify(o)); console.log('new', JSON.stringify(n));
  t(n.stars < o.stars / 2, 'twinkling stars halved ' + o.stars + '→' + n.stars);
  t(n.flies < o.flies, 'fewer fireflies');
  t(n.logoStars === 0, 'no stars behind logo');
  t(n.spk === 'none', 'logo sparkles hidden');
  t(!/float/.test(n.logoAnim), 'logo does not float ' + n.logoAnim);
  t(n.medal === 'none', 'medal no blink');
  t(!/rgba/.test(n.menuBg), 'menu opaque');
  t(parseFloat(n.shine) >= 10, 'logo shine rarer');
  t(n.diff < o.diff * 0.75, 'less motion per second ' + o.diff + '→' + n.diff);
  t(!n.errs.length, 'no errors ' + n.errs);
  console.log('ok', ok, 'bad', bad); await b.close();
})();
