// ch56：★ごとの差を縮め、★ほど育てやすく
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  const errs = []; let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
  p.on('pageerror', e => errs.push('PE ' + e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  // エンジン
  const e = await p.evaluate(() => {
    const avg = (r, f) => { const ks = Object.keys(E.MONSTERS).filter(k => E.MONSTERS[k].rank === r && k !== 'mimic'); return ks.reduce((a, k) => a + f(k), 0) / ks.length; };
    const pw = r => avg(r, k => { const s = E.monStats(k, 1); return Math.sqrt(s.hp * s.atk); });
    const s = E.newGame(Math.random, {}, []);
    const one = { id: 901, kind: 'mon', type: 'slime', lv: 6, exp: 0 }, three = { id: 902, kind: 'mon', type: 'crystalgolem', lv: 6, exp: 0 };
    s.items.push(one, three); s.gold = 10000;
    const c1 = E.upgradeCost(6, s, 1), c3 = E.upgradeCost(6, s, 3);
    E.upgrade(s, 901); const spent1 = 10000 - s.gold; E.upgrade(s, 902); const spent3 = 10000 - spent1 - s.gold;
    const x1 = { kind: 'mon', type: 'slime', lv: 1, exp: 0 }, x3 = { kind: 'mon', type: 'crystalgolem', lv: 1, exp: 0 };
    E.gainExp(x1, 130); E.gainExp(x3, 130);
    return { r: [1, 2, 3].map(r => pw(r) / pw(1)), ranks: [E.itemRank(one), E.itemRank(three)], c1, c3, spent1, spent3, lv: [x1.lv, x3.lv], need: [E.expNeed(5, 1), E.expNeed(5, 2), E.expNeed(5, 3)] };
  });
  t(e.ranks[0] === 1 && e.ranks[1] === 3, 'ranks ' + e.ranks);
  t(e.r[1] > 1.2 && e.r[1] < 1.5 && e.r[2] > 1.55 && e.r[2] < 1.9, 'gap compressed ' + e.r.map(x => x.toFixed(2)));
  t(e.c1 === 180 && e.c3 === 300 && e.spent1 === 180 && e.spent3 === 300, 'upgrade cost by rank ' + JSON.stringify(e));
  t(e.lv[0] === 2 && e.lv[1] === 1, 'exp: ★ levels faster ' + e.lv);
  t(e.need.join() === '600,800,1000', 'expNeed ' + e.need);
  // 画面
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 2; m.goalsDone = true; m.tips = { combo: 1, cards: 1, boons: 1 }; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(40); }
  await p.waitForTimeout(800);
  await p.evaluate(() => { const add = (k, ty, lv) => { const it = { id: G.nextId++, kind: k, type: ty, lv, exp: 0 }; G.items.push(it); return it.id; }; window._a = add('mon', 'slime', 4); window._c = add('mon', 'crystalgolem', 1); G.gold = 2000; render(); });
  const shot = async (id, f) => { await p.evaluate(i => openItem(i), id); await p.waitForTimeout(600); const r = await p.evaluate(() => ({ up: (document.querySelector('#sheet-root [data-a=up]') || {}).textContent || '', st: [...document.querySelectorAll('#sheet-root .it-stat')].map(x => x.textContent.replace(/\s+/g, ' ').trim()) })); await p.screenshot({ path: f }); return r; };
  const ra = await shot(await p.evaluate(() => window._a), 'tour/r56_one.png');
  const rc = await shot(await p.evaluate(() => window._c), 'tour/r56_three.png');
  console.log(JSON.stringify({ ra, rc }));
  t(/Lv4→5（120G）/.test(ra.up), 'one-star Lv4 upgrade cost 120 ' + ra.up);
  t(/Lv1→2（50G）/.test(rc.up), 'three-star Lv1 upgrade cost 50 ' + rc.up);
  // 遊び方
  await p.evaluate(() => { closeSheet(); }); 
  const help = await p.evaluate(() => document.documentElement.innerHTML.includes('育てやすい'));
  t(help, 'help mentions 育てやすい');
  console.log('ok', ok, 'bad', bad); console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
