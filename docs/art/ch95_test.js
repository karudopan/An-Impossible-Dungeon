// ch95 のテスト：タイトル画面で入口へ歩く冒険者も、ゲームの中と同じ歩く絵（足を開く・体が上がる）を使う
// node ch95_test.js [index.html]   （scratchpad から実行：ph/package/dist/phaser.min.js を使う）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const html = fs.readFileSync(FILE, 'utf8');
(async () => {
  const b = await chromium.launch();
  for (const [lang, vw, vh] of [['ja', 390, 844], ['en', 390, 844], ['ja', 900, 700]]) {
    const ctx = await b.newContext({ viewport: { width: vw, height: vh } }); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.addInitScript(l => { localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {}, tips: {} })); }, lang);
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(1200);
    const tag = `${lang} ${vw}x${vh}`;
    const r = await p.evaluate(() => {
      const cls = new Set(TA_PARTIES.flat()), log = [];
      const o = taSpr; taSpr = (x, key, X, Y, flip, solid) => { const c = key.replace(/\d+$/, ''); if (cls.has(c)) log.push({ key, c, f: +key.slice(c.length), X, Y }); return o(x, key, X, Y, flip, solid); };
      cancelAnimationFrame(TA.raf); TA.raf = 0;
      // 3つのパーティが入れかわるまで、少しずつ時間を進めて描く
      for (let k = 0; k < 900; k++) taFrame(TA.t0 + k * 70);
      taSpr = o; TA.key = ''; taStart();
      return { log, gy: TA.L.gy, walkers: TA_PARTIES.flat().filter(c => !SPR16[c + '2']) };
    });
    ok(r.walkers.length === 0, tag + ' every title walker has walk frames ' + r.walkers);
    ok(r.log.length > 100, tag + ' party drawn ' + r.log.length);
    ok(r.log.every(q => q.f === 2 || q.f === 3), tag + ' only step frames (no sinking frame) ' + [...new Set(r.log.map(q => q.key))].filter(k => !/[23]$/.test(k)).slice(0, 5));
    ok(['hero', 'blackknight', 'ahero'].every(c => r.log.some(q => q.c === c)), tag + ' all three parties appear');
    ok(r.log.every(q => q.Y === r.gy + 1), tag + ' feet stay on the ground (Y fixed) ' + [...new Set(r.log.map(q => q.Y))]);
    // 同じ人は進んだ距離で足を出す：3ドットごとに切りかわる
    const per = {}; r.log.forEach(q => { (per[q.c] = per[q.c] || []).push(q); });
    const sw = Object.values(per).map(a => { let n = 0, d = 0; for (let i = 1; i < a.length; i++) { const dx = a[i].X - a[i - 1].X; if (dx <= 0 || dx > 5) continue; d += dx; if (a[i].f !== a[i - 1].f) n++; } return { n, d: Math.round(d) }; });
    ok(sw.every(s => s.n > 0), tag + ' each walker changes steps');
    ok(sw.every(s => s.n <= s.d / 3 + 3 && s.n >= s.d / 3 - 6), tag + ' steps follow distance (no rapid flicker) ' + JSON.stringify(sw.slice(0, 3)));
    ok(errs.length === 0, tag + ' no errors ' + errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  await b.close();
  console.log(`ch95: ${pass}/${pass + fail}`);
  process.exit(fail ? 1 : 0);
})();
