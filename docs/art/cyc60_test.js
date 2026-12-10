// ch60：本番は20日ごと・本番前の会話・部屋も20日ごと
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
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 2; m.goalsDone = true; m.tips = { combo: 1, cards: 1, boons: 1, bossDay: 1, reveal: 1, eve: 1, noStone: 1 }; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(500);
  const drain = async () => { let n = 0; while (await p.$('[data-a=talkNext]') && n < 60) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(30); } return n; };
  await drain();
  // エンジン：判定
  const eng = await p.evaluate(() => {
    const s = { cycle: 1, day: 10 }, r = [];
    r.push(E.isBossCycle(s), E.bossDay(s), E.cycDay(s), E.daysToBoss(s));
    s.cycle = 2; s.day = 10; r.push(E.isBossCycle(s), E.bossDay(s), E.cycDay(s), E.daysToBoss(s));
    return r;
  });
  t(JSON.stringify(eng) === '[false,false,10,10,true,true,20,0]', 'engine helpers ' + JSON.stringify(eng));
  t(await p.evaluate(() => G.cycle === 1 && G.forecast.cycle === 2), 'first forecast is cycle 2');
  t(await p.evaluate(() => G.forecast.members.every(m => m.nm)), 'members named');
  // 1周目10日目 → 次の日は11日目（本番ではない）
  await p.evaluate(() => { G.day = 9; save(); nextDay(); });
  await drain();
  t(await p.evaluate(() => G.cycle === 1 && G.day === 10 && !E.bossDay(G)), 'day10 is normal day');
  const left = await p.evaluate(() => document.querySelector('#info .fc-t').textContent);
  t(/あと\s*10\s*日/.test(left), 'countdown 10 ' + left);
  t(await p.evaluate(() => document.querySelectorAll('.track i').length === 20), 'track has 20 cells');
  await p.screenshot({ path: 'tour/c60_track.png' });
  await p.evaluate(() => { nextDay(); });
  await p.waitForTimeout(300); await drain();
  t(await p.evaluate(() => G.cycle === 2 && G.day === 1 && E.totalDays(G) === 11), 'rolled to day 11');
  t(await p.evaluate(() => G.forecast.cycle === 2), 'forecast kept across rollover');
  // 17日目に判明
  await p.evaluate(() => { G.day = 6; save(); nextDay(); });
  await p.waitForTimeout(200);
  const rv = await p.evaluate(() => [revealed(), E.totalDays(G)]);
  t(rv[0] && rv[1] === 17, 'reveal at day 17 ' + rv);
  await drain();
  // 20日目：会話シーン
  await p.evaluate(() => { G.day = 9; G.sceneSeen = 0; save(); nextDay(); });
  await p.waitForTimeout(1900);
  const sc = await p.evaluate(() => { const el = document.querySelector('.talk'); return el ? { cls: el.className, txt: el.textContent } : null; });
  t(sc && /narr/.test(sc.cls), 'scene starts with narration ' + JSON.stringify(sc));
  await p.click('[data-a=talkNext]'); await p.waitForTimeout(150);
  const sp = await p.evaluate(() => { const el = document.querySelector('.talk'); return { cls: el.className, txt: el.textContent, img: !!el.querySelector('img,canvas,.big,i') }; });
  const nm0 = await p.evaluate(() => G.forecast.members[0].nm);
  t(/scene/.test(sp.cls) && sp.txt.includes(nm0), 'adventurer speaks with name ' + JSON.stringify(sp).slice(0, 160));
  await p.screenshot({ path: 'tour/c60_scene.png' });
  await drain();
  t(await p.evaluate(() => G.sceneSeen === 2), 'scene seen flag');
  // 2回目は出ない
  await p.evaluate(() => { let c = 0; bossScene(() => c++); window.__c = c; });
  t(await p.evaluate(() => window.__c === 1), 'scene only once');
  // 本番に勝つ → 部屋 → ごほうび
  await p.evaluate(() => {
    G.items = []; G.rooms = [];
    const add = (k, ty, lv) => { const it = { id: G.nextId++, kind: k, type: ty, lv, exp: 0 }; G.items.push(it); return it.id; };
    for (let i = 0; i < 3; i++) G.rooms.push({ traps: [add('trap', 'spike', 30)], trapSlots: 2, mon: add('mon', 'dragon', 30), type: 'basic' });
    G.forecast.members = G.forecast.members.map(m => Object.assign(m, { lv: 1 }));
    save(); render(); restartScene();
  });
  await p.waitForTimeout(600);
  await p.evaluate(() => { OPT.speed = 0; startBattle(G.forecast.members, true); });
  await p.waitForTimeout(300);
  await p.evaluate(() => skipBattle());
  for (let i = 0; i < 100; i++) { if (await p.evaluate(() => bt.done)) break; await p.waitForTimeout(100); }
  t(await p.evaluate(() => !bt.res.breached), 'boss beaten');
  await p.click('[data-a=btResult]'); await p.waitForTimeout(1200);
  await drain();
  await p.click('[data-a=expandOpen]'); await p.waitForTimeout(500);
  t(await p.evaluate(() => G.boonNext === true && G.cards && G.cards.length >= 3), 'room cards then boon flag');
  const head = await p.evaluate(() => document.querySelector('#sheet-root') ? document.querySelector('#sheet-root').textContent : '');
  t(/このあと ごほうび/.test(head), 'expand header shows boon chip');
  await p.screenshot({ path: 'tour/c60_expand.png' });
  // 部屋を選ぶ（カードUIを直接押す）
  for (let i = 0; i < 6 && await p.evaluate(() => !!G.cards && G.cards.length); i++) {
    const btn = await p.$('#sheet-root [data-a=exCard]');
    if (!btn) break; await btn.click(); await p.waitForTimeout(700);
    const pos = await p.$('#sheet-root [data-a=exPos]'); if (pos) { await pos.click(); await p.waitForTimeout(900); }
  }
  const bo = await p.evaluate(() => ({ boons: (G.boons || []).length, next: G.boonNext, txt: document.querySelector('#sheet-root').textContent }));
  t(bo.boons >= 3 && !bo.next, 'boons drawn after room ' + JSON.stringify({ b: bo.boons, n: bo.next }));
  t(/また部屋が1つ増える/.test(bo.txt), 'boon view mentions next room ' + bo.txt.slice(0, 100));
  await p.screenshot({ path: 'tour/c60_boon.png' });
  // 物語：10/12/20/30周目の話し手
  const who = await p.evaluate(() => {
    const out = {}; const rng2 = E.seeded(5);
    for (const c of [4, 10, 12, 18, 20, 22, 30]) {
      const s = E.newGame(rng2, {}, []); s.cycle = c - 2; s.day = 10; E.startNextCycle(s, rng2);
      const fc = s.forecast, L = sceneLines(c, fc);
      out[c] = { ok: !!L && L.slice(1).every(l => l[0].cls && E.CLASSES[l[0].cls]), army: !!fc.army, name: fc.name, speakers: [...new Set(L.slice(1).map(l => l[0].cls))].join(',') };
    }
    return out;
  });
  console.log(JSON.stringify(who));
  t(Object.values(who).every(w => w.ok), 'all scenes resolve speakers');
  t(who[12].army && /blackknight/.test(who[12].speakers), 'army scene uses blackknight');
  t(/maou/.test(who[20].speakers), 'maou speaks at 200');
  t(/ahero/.test(who[30].speakers), 'awakened hero at 300');
  t(/hero/.test(who[10].speakers), 'hero at 100');
  t(await p.evaluate(() => Object.keys(SCENES).length === 15), '15 scenes');
  // 魔王軍（120日目）・魔王（200日目）の会話の画面
  for (const [c, f, k] of [[12, 'c60_army.png', 2], [20, 'c60_maou.png', 1]]) {
    await p.evaluate(c => { closeSheet(); flow = {}; G.over = false; G.storyClear = true; G.bossesBeaten = c / 2 - 1; G.cycle = c - 2; E.startNextCycle(G, rng); E.startNextCycle(G, rng); G.day = 10; G.sceneSeen = 0; G.forecast.revealed = true; save(); goHome(); }, c);
    await p.waitForTimeout(700);
    await p.evaluate(() => playScene(() => {}));
    await p.waitForTimeout(300);
    for (let i = 0; i < k; i++) { await p.click('[data-a=talkNext]'); await p.waitForTimeout(200); }
    await p.click('[data-a=talkNext]'); await p.waitForTimeout(150); // 文字送りを最後まで
    const lb = await p.evaluate(() => document.querySelector('.talk').textContent);
    t(c === 12 ? /黒騎士|闇の魔導士|ヴォルグ|ギース|ゼノ|リリス/.test(lb) : /魔王/.test(lb), 'speaker label ' + c + ' ' + lb.slice(0, 40));
    await p.screenshot({ path: 'tour/' + f });
    await drain();
  }
  // 遊び方
  await p.evaluate(() => { closeSheet(); flow = {}; openSheet(helpSheet); });
  await p.waitForTimeout(300);
  const help = await p.evaluate(() => document.querySelector('#sheet-root').textContent);
  t(/20日ごと/.test(help) && /魔王/.test(help), 'help mentions 20 days');
  console.log('ok', ok, 'bad', bad); console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
