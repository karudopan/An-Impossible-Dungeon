// ch66：本番は10日ごと。会話と部屋カードは20日ごと、10・30・50…日目はごほうびだけ。転移石は3つから
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
  const errs = [];
  const open = async lang => {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    p.on('pageerror', e => errs.push('PE ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    if (lang) await p.addInitScript(l => localStorage.setItem('impossible-dungeon-lang', l), lang);
    await p.goto('http://localhost/'); await p.waitForTimeout(700);
    await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 2; m.goalsDone = true; m.tips = { combo: 1, cards: 1, boons: 1, bossDay: 1, reveal: 1, eve: 1, noStone: 1 }; saveMeta(m); OPT.tips = false; });
    await p.click('[data-a=tNew]'); await p.waitForTimeout(500);
    return [ctx, p];
  };
  const drain = async p => { let n = 0; while (await p.$('[data-a=talkNext]') && n < 60) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(30); } return n; };
  const winBoss = async p => {
    await p.evaluate(() => {
      G.items = []; G.rooms = [];
      const add = (k, ty, lv) => { const it = { id: G.nextId++, kind: k, type: ty, lv, exp: 0 }; G.items.push(it); return it.id; };
      for (let i = 0; i < 3; i++) G.rooms.push({ traps: [add('trap', 'spike', 30)], trapSlots: 2, mon: add('mon', 'dragon', 30), type: 'basic' });
      G.forecast.members = G.forecast.members.map(m => Object.assign(m, { lv: 1 }));
      save(); render(); restartScene();
    });
    await p.waitForTimeout(600);
    await p.evaluate(() => { OPT.speed = 0; startBattle(G.forecast.members, true); });
    await p.waitForTimeout(300); await p.evaluate(() => skipBattle());
    for (let i = 0; i < 100; i++) { if (await p.evaluate(() => bt.done)) break; await p.waitForTimeout(100); }
    const won = await p.evaluate(() => !bt.res.breached);
    await p.click('[data-a=btResult]'); await p.waitForTimeout(1200); await drain(p);
    await p.click('[data-a=expandOpen]'); await p.waitForTimeout(500);
    return won;
  };
  let [ctx, p] = await open();
  await drain(p);
  // エンジンの判定
  const eng = await p.evaluate(() => { const r = []; for (const c of [1, 2]) { const s = { cycle: c, day: 10 }; r.push(E.isBossCycle(s), E.bossDay(s), E.cycDay(s), E.daysToBoss(s)); } return r; });
  t(JSON.stringify(eng) === '[false,true,10,0,true,true,10,0]', 'engine helpers ' + JSON.stringify(eng));
  // 始まり：転移石3つ（上限5）、予告は1周目、目盛り10こ、あと9日
  const st = await p.evaluate(() => ({ n: E.stonesOf(G), cap: E.stoneCap(G), fc: G.forecast.cycle, cells: document.querySelectorAll('.track i').length, left: document.querySelector('#info .fc-t').textContent, btn: document.querySelector('[data-a=explore]').textContent }));
  t(st.n === 3 && st.cap === 5, 'start with 3 stones of 5 ' + JSON.stringify(st));
  t(/3\s*\/\s*5/.test(st.btn), 'explore button shows 3/5 ' + st.btn);
  t(st.fc === 1 && st.cells === 10 && /あと\s*9\s*日/.test(st.left), 'forecast cycle 1, 10 cells, 9 days ' + JSON.stringify(st));
  await p.screenshot({ path: 'tour/c66_home.png' });
  // 7日目に判明
  await p.evaluate(() => { G.day = 6; save(); nextDay(); }); await p.waitForTimeout(200);
  t(await p.evaluate(() => revealed() && E.totalDays(G) === 7), 'revealed on day 7');
  await drain(p);
  // 10日目：本番の日・会話なし
  await p.evaluate(() => { G.day = 9; G.sceneSeen = 0; save(); nextDay(); }); await p.waitForTimeout(1900);
  t(await p.evaluate(() => E.bossDay(G) && G.cycle === 1 && !sceneDue() && !document.querySelector('.talk.narr')), 'day 10 boss, no scene');
  t(await p.evaluate(() => /今日は本番/.test(document.querySelector('#info .fc-t').textContent)), 'boss today label');
  await drain(p);
  // 勝つ → 部屋カードなし、ごほうびだけ
  t(await winBoss(p), 'day 10 boss beaten');
  const ex1 = await p.evaluate(() => ({ cards: G.cards ? G.cards.length : 0, boons: (G.boons || []).length, next: G.boonNext, txt: document.querySelector('#sheet-root').textContent }));
  t(ex1.cards === 0 && ex1.boons >= 3 && !ex1.next, 'day 10: boons only ' + JSON.stringify({ c: ex1.cards, b: ex1.boons }));
  t(/20日目/.test(ex1.txt), 'boon view says next room on day 20 ' + ex1.txt.slice(0, 120));
  await p.screenshot({ path: 'tour/c66_boon10.png' });
  const rooms0 = await p.evaluate(() => G.rooms.length);
  const pick = await p.evaluate(() => { const i = G.boons.findIndex(id => !E.BOONS[id].room); return i; });
  await p.click(`#sheet-root [data-a=boonPick][data-i="${pick}"]`); await p.waitForTimeout(1200);
  const c2 = await p.evaluate(() => ({ cycle: G.cycle, day: G.day, fc: G.forecast.cycle, rooms: G.rooms.length, talk: document.querySelector('.talk') ? document.querySelector('.talk').textContent : '' }));
  t(c2.cycle === 2 && c2.day === 1 && c2.fc === 2 && c2.rooms === rooms0, 'next cycle without new room ' + JSON.stringify(c2));
  t(/はじめての本番/.test(c2.talk) && await p.evaluate(() => /10日ごと/.test(JSON.stringify(STORY.cycle2)) && /20・40・60/.test(JSON.stringify(STORY.cycle2))), 'pico explains 10-day bosses and 20-day rooms');
  await drain(p);
  // 20日目：会話あり → 勝つと部屋カード→ごほうび
  await p.evaluate(() => { G.day = 9; G.sceneSeen = 0; save(); nextDay(); }); await p.waitForTimeout(1900);
  t(await p.evaluate(() => !!document.querySelector('.talk') && /narr/.test(document.querySelector('.talk').className)), 'day 20 scene plays');
  await drain(p);
  t(await winBoss(p), 'day 20 boss beaten');
  t(await p.evaluate(() => G.boonNext === true && G.cards && G.cards.length >= 3), 'day 20: room cards then boon');
  await p.screenshot({ path: 'tour/c66_room20.png' });
  // 遊び方
  await p.evaluate(() => { closeSheet(); flow = {}; openSheet(helpSheet); }); await p.waitForTimeout(300);
  const help = await p.evaluate(() => document.querySelector('#sheet-root').textContent);
  t(/10日ごと/.test(help) && !/20日ごと/.test(help), 'help says every 10 days');
  // 文章に「20日ごと」が残っていない（物語の会話は別）
  t(await p.evaluate(() => !/20日ごと/.test(helpSheet()) && !/20日ごと/.test(JSON.stringify(STORY))), 'no 20-day wording left');
  await ctx.close();
  // 英語
  [ctx, p] = await open('en'); await drain(p);
  const en = await p.evaluate(() => ({ left: document.querySelector('#info .fc-t').textContent, btn: document.querySelector('[data-a=explore]').textContent }));
  t(/Boss Raid in\s*9\s*days/.test(en.left) && /3\s*\/\s*5/.test(en.btn), 'EN countdown and stones ' + JSON.stringify(en));
  await ctx.close();
  t(errs.length === 0, 'errors ' + errs.slice(0, 4).join(' / '));
  console.log('ok', ok, 'ng', bad); await b.close();
})();
