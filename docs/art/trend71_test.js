// ch71 テスト：探索先の説明が「★★★の名前」ではなく「手に入る傾向」になる
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } }, lang);
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync(FILE, 'utf8');
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(700);
    await p.click('[data-a=tNew]'); await p.waitForTimeout(300); await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); });
    const ids = await p.evaluate(() => E.PLACES.map(x => x.id));
    ok(ids.length === 13, 'places 13');
    const all = await p.evaluate(() => E.PLACES.map(x => ({ id: x.id, trend: x.trend, tier: x.tier })));
    for (const x of all) ok(typeof x.trend === 'string' && x.trend.length >= 8, lang + ' trend ' + x.id + ' ' + x.trend);
    ok(new Set(all.map(x => x.trend)).size === 13, lang + ' trends are all different');
    if (lang === 'ja') ok(all.every(x => /[ぁ-んァ-ン一-龥]/.test(x.trend)), 'ja text'); else ok(all.every(x => !/[ぁ-んァ-ン一-龥]/.test(x.trend)), 'en text');
    // 3つずつ見せる
    for (let i = 0; i < ids.length; i += 3) {
      const show = ids.slice(i, i + 3);
      await p.evaluate(show => { G.mapsOwned = E.PLACES.map(x => x.id); E.PLACES.forEach(x => { if (!E.isOpen(G, x)) { G.maps = G.maps || []; if (!G.maps.includes(x.id)) G.maps.push(x.id); } }); G.offer = { key: `${G.cycle}-${G.day}`, ids: show }; G.stones = 3; openSheet(exploreSheet); }, show);
      await p.waitForTimeout(250);
      const cells = await p.$$eval('.area-cell', els => els.map(e => { const r = e.querySelector('.area-rare'); return { id: e.querySelector('[data-p]').dataset.p, text: r.textContent, clip: r.scrollHeight > r.clientHeight + 1 }; }));
      const want = await p.evaluate(show => show.map(id => E.PLACES.find(x => x.id === id).trend), show);
      cells.forEach((c, k) => {
        ok(c.id === show[k], lang + ' cell order ' + c.id);
        ok(c.text === want[k], lang + ' cell shows trend ' + c.id + ': ' + c.text);
        ok(!c.clip, lang + ' not cut off ' + c.id);
        ok(!/★★★/.test(c.text), lang + ' no ★★★ name list ' + c.id);
      });
      if (i === 0 || i === 9) await p.screenshot({ path: `tour71/${lang}_explore_${i}.png` });
    }
    // 地図（商人）の説明にも傾向
    const md = await p.evaluate(() => { const pl = E.PLACES.find(x => x.id === 'ruins'); return (typeof shopEntry === 'function') ? '' : pl.trend; });
    const src = fs.readFileSync(FILE, 'utf8');
    ok(src.includes(lang === 'ja' ? '手に入る傾向：${p.trend}' : 'Finds: ${p.trend}'), lang + ' map item mentions trend');
    ok(errs.length === 0, lang + ' no errors ' + errs.join(' | '));
    await ctx.close();
  }
  console.log(`trend71 ${pass}/${pass + fail}`); await b.close();
})();
