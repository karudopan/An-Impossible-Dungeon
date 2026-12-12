// ch99：通しプレイの確認。画面のボタンを優先順に押して進める自動プレイヤー
// 新規 → 1〜9日目（探索・襲来・商人） → 10日目の本番 → 100日目の勇者 → 200日目の魔王 → 300日目の覚醒勇者 → ゲームオーバー → 引き継ぎ → 2回目
// 各段階で：エラー・横はみ出し・画面外のボタン・進めなくなった場所を記録する
// node ch99_play.js <ja|en> <phone|land|pc> [index.html]   （scratchpad から実行）
const { chromium } = require('playwright'); const fs = require('fs');
const LANG = process.argv[2] || 'ja', VP = process.argv[3] || 'phone';
const FILE = process.argv[4] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const SIZES = { phone: { width: 390, height: 844 }, land: { width: 844, height: 390 }, pc: { width: 1280, height: 800 } };
const SHOT = `play99/${LANG}_${VP}`; fs.mkdirSync(SHOT, { recursive: true });
const html = fs.readFileSync(FILE, 'utf8');
const log = [], issues = []; let pass = 0;
const ok = (c, m) => { if (c) pass++; else issues.push('FAIL ' + m); };
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: SIZES[VP], deviceScaleFactor: 1, hasTouch: VP !== 'pc' }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.clear(); localStorage.setItem('impossible-dungeon-lang', l); } }, LANG);
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(900);
  let shotN = 0;
  const shot = async name => { await p.screenshot({ path: `${SHOT}/${String(++shotN).padStart(2, '0')}_${name}.png` }); };
  // 横はみ出し・画面外のボタン
  const layout = async where => {
    const r = await p.evaluate(() => {
      const W = innerWidth, H = innerHeight, out = [];
      if (document.documentElement.scrollWidth > W + 1) out.push('page scrolls sideways ' + document.documentElement.scrollWidth);
      for (const e of document.querySelectorAll('#sheet-root button, #app button, #talk-root [data-a], #tut-root [data-a]')) {
        const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden' || e.closest('[hidden]')) continue;
        const b = e.getBoundingClientRect(); if (!b.width || !b.height) continue;
        if (b.right > W + 2 || b.left < -2) out.push(`button off-screen x: ${e.dataset.a || e.textContent.trim().slice(0, 12)} ${Math.round(b.left)}..${Math.round(b.right)}`);
      }
      // シートの中身：横にはみ出していないか
      const sh = document.querySelector('#sheet-root .sheet');
      if (sh && sh.scrollWidth > sh.clientWidth + 2) { const R = sh.getBoundingClientRect().right; const wide = [...sh.querySelectorAll('*')].filter(e => e.getBoundingClientRect().right > R + 1).slice(0, 3).map(e => (e.className && e.className.baseVal === undefined ? e.className : e.tagName) + ':' + getComputedStyle(e).animationName); if (!(getComputedStyle(sh).overflowX === 'hidden' && wide.length && wide.every(w => !/:none$/.test(w)))) out.push('sheet scrolls sideways ' + sh.scrollWidth + '/' + sh.clientWidth + ' ' + wide.join(',')); }
      if (sh) out.forEach((x, i) => { out[i] = x + ' [' + (sheetFn && sheetFn.name) + ']'; });
      return out;
    });
    for (const x of r) { const k = where + ': ' + x; if (!issues.includes(k)) issues.push(k); }
  };
  const vis = sel => p.evaluate(s => { const e = [...document.querySelectorAll(s)].find(x => { const b = x.getBoundingClientRect(); return b.width && b.height && !x.disabled && getComputedStyle(x).visibility !== 'hidden'; }); return !!e; }, sel);
  const press = async (sel, why) => {
    const done = await p.evaluate(s => { const e = [...document.querySelectorAll(s)].find(x => { const b = x.getBoundingClientRect(); return b.width && b.height && !x.disabled; }); if (!e) return null; e.scrollIntoView({ block: 'center' }); return e.dataset.a || s; }, sel);
    if (!done) return false;
    try { await p.click(sel + ':not([disabled]) >> nth=0', { timeout: 3000 }); }
    catch (e) {
      // 画面の切り替え（wipe）・会話・ヒント・カードの動き・アニメ中は、少し待って押し直す。それ以外にふさがれたら問題として記録
      const why2 = e.message.split('\n').find(l => /intercepts/.test(l)) || '';
      if (why2 && !/class="wipe|talk|tut-|rcards/.test(why2)) issues.push(`can't tap ${sel} (${why}): ${why2}`);
      await p.waitForTimeout(500);
      await p.evaluate(s => { const e = [...document.querySelectorAll(s)].find(x => !x.disabled); if (e) e.click(); }, sel);
    }
    log.push(done); await p.waitForTimeout(220); return true;
  };
  const state = () => p.evaluate(() => ({ mode: bt && bt.mode, done: bt && bt.done, sheet: sheetFn ? sheetFn.name || 'fn' : null, day: G ? E.totalDays(G) : 0, cyc: G && G.cycle, d: G && G.day, over: G && G.over, talk: !!document.querySelector('#talk-root [data-a=talkNext]'), tut: !!document.querySelector('#tut-root [data-a=tutNext]') }));
  // 1歩進める（何もできなければ false）
  const SHEET_BTNS = ['[data-a=take]', '[data-a=startFrom][data-lv="0"]', '[data-a=exPos]', '[data-a=exCard]', '[data-a=gameover]', '[data-a=boonPick]', '[data-a=boonRoom]', '[data-a=toolsRoom]', '[data-a=bookPick]', '[data-a=boonDone]', '[data-a=bossGo]', '[data-a=evPick]', '[data-a=expandOpen]', '[data-a=nextday]', '[data-a=shopDone]', '#sheet-root [data-a=close]'];
  const step = async (plan) => {
    const s = await state();
    if (s.talk) { await press('#talk-root [data-a=talkNext]', 'talk'); return true; }
    if (s.tut) { await press('#tut-root [data-a=tutNext]', 'tip'); return true; }
    if (s.mode === 'battle') {
      if (!s.done) { await p.evaluate(() => { if (!bt.skipping) skipBattle(); }); await p.waitForTimeout(400); return true; }
      return press('[data-a=btResult]', 'result');
    }
    if (s.sheet) {
      if (s.sheet === 'gameOverSheet') return 'over';
      if (s.sheet === 'pickSheet') { const t = await press('#sheet-root [data-a=take]', 'take'); if (t) return true; }
      for (const sel of SHEET_BTNS) if (await vis('#sheet-root ' + sel.replace('#sheet-root ', ''))) { await press('#sheet-root ' + sel.replace('#sheet-root ', ''), s.sheet); return true; }
      issues.push('stuck in sheet ' + s.sheet); await p.evaluate(() => closeSheet()); return true;
    }
    if (s.mode === 'home') return plan(s);
    await p.waitForTimeout(300); return true;
  };
  const run = async (plan, until, max = 160) => {
    for (let i = 0; i < max; i++) {
      if (await until()) return true;
      const r = await step(plan); if (r === 'over') return 'over';
      if (i % 6 === 0) await layout(`day ${(await state()).day}`);
    }
    issues.push('did not reach goal in ' + max + ' steps, at ' + JSON.stringify(await state()) + ' last: ' + log.slice(-8).join(','));
    return false;
  };
  // ふだんの日：探索（石があれば）→ 襲来。商人がいれば買い物
  let flip = 0;
  const dayPlan = async s => {
    if (await vis('[data-a=boss]')) { await press('[data-a=boss]', 'boss'); return true; }
    if (await vis('.merchant-in[data-a=shop]') && await p.evaluate(() => !flow.__shop)) { await p.evaluate(() => { flow.__shop = 1; }); await press('.merchant-in[data-a=shop]', 'shop'); await press('#sheet-root [data-a=buy]', 'buy'); await press('#sheet-root [data-a=shopDone]', 'shopDone'); return true; }
    if (await vis('[data-a=event]')) { await press('[data-a=event]', 'event'); return true; }
    flip++;
    if (flip % 2 && await p.evaluate(() => E.stonesOf(G) > 0)) { await press('[data-a=explore]', 'explore'); await press('#sheet-root [data-a=go]', 'go'); await p.waitForTimeout(2200); return true; }
    await press('[data-a=raid]', 'raid'); await p.waitForTimeout(600); return true;
  };
  const strong = () => p.evaluate(() => { G.items.forEach(it => { if (E.roomOf(G, it.id) >= 0) it.lv = Math.max(it.lv, 60 + G.cycle * 3); }); G.rooms.forEach(r => { r.trapSlots = Math.max(r.trapSlots, 2); }); for (let i = G.rooms.length; i < 5; i++) G.rooms.push(JSON.parse(JSON.stringify(G.rooms[0]))) ; G.rooms.forEach((r, i) => { if (i) { r.traps = []; r.tpos = {}; r.mon = null; } }); ['dragonking', 'hydra', 'phoenix', 'lich'].forEach(t => E.acquire(G, 'mon', t, rng)); ['cavein', 'furnace', 'laser', 'hellgate', 'toxicfog'].forEach(t => { if (E.TRAPS[t]) E.acquire(G, 'trap', t, rng); }); E.autoPlace(G, G.forecast.members, 20, []); G.items.forEach(it => { if (E.roomOf(G, it.id) >= 0) it.lv = 80 + G.cycle * 4; }); save(); goHome(); });

  // ---- 1. タイトル → 新規（チュートリアルあり） ----
  await shot('title'); await layout('title');
  await press('[data-a=tNew]', 'new'); await p.waitForTimeout(600);
  await shot('intro');
  // チュートリアルは tut_test が細かく見るので、ここでは始まることだけ確かめて抜ける
  ok(await p.evaluate(() => TUT.on || !!talkQ.length), 'tutorial / intro starts');
  for (let i = 0; i < 40 && (await state()).talk; i++) await press('#talk-root [data-a=talkNext]', 'intro');
  await p.evaluate(() => { if (TUT.on) { TUT.on = false; clearInterval(TUT.timer); $('#tut-root').innerHTML = ''; } const m = loadMeta(); m.tutorial = true; saveMeta(m); closeSheet(); goHome(); });
  await p.waitForTimeout(500); await shot('home1'); await layout('home day1');
  // ---- 2. 1〜9日目 ----
  ok(await run(dayPlan, async () => (await state()).d >= 10), 'played days 1-9');
  await shot('day10');
  // ---- 3. 10日目の本番（勝つ） ----
  await strong();
  ok(await run(dayPlan, async () => (await state()).cyc >= 2 && (await state()).mode === 'home' && !(await state()).sheet && !(await state()).talk), 'won first boss and moved on');
  await shot('cycle2'); await layout('cycle 2');
  // ---- 4. 100・200・300日目 ----
  for (const [cyc, name] of [[10, 'hero100'], [20, 'maou200'], [30, 'ahero300']]) {
    await p.evaluate(c => { closeSheet(); talkQ = []; renderTalk(); G.cycle = c - 1; G.day = 10; G.bossesBeaten = c - 1; G.storyClear = c > 10; G.clear200 = c > 20; finishCycle(); }, cyc);
    await p.waitForTimeout(800);
    for (let i = 0; i < 40 && (await state()).talk; i++) await press('#talk-root [data-a=talkNext]', 'cycle talk');
    await p.evaluate(() => { G.day = 9; save(); nextDay(); }); await p.waitForTimeout(900);
    for (let i = 0; i < 40 && ((await state()).talk || (await state()).tut); i++) await step(dayPlan);
    await strong(); await shot(name + '_before');
    const fcOk = await p.evaluate(c => ({ hero: !!G.forecast.hero, maou: !!G.forecast.maou, ahero: !!G.forecast.ahero, cyc: G.cycle }), cyc);
    ok(fcOk.cyc === cyc && (cyc === 10 ? fcOk.hero : cyc === 20 ? fcOk.maou : fcOk.ahero), name + ' forecast ' + JSON.stringify(fcOk));
    let sawEnd = false;
    const r = await run(async s => { if (await vis('[data-a=boss]')) { await press('[data-a=boss]', 'boss'); return true; } issues.push('no boss button on day ' + s.day); return false; },
      async () => { const s = await state(); const e = await p.evaluate(() => !!flow.endingTalk || !!flow.clearLv); if (e) sawEnd = true; return s.cyc > cyc && s.mode === 'home' && !s.sheet && !s.talk; }, 220);
    ok(r === true, name + ' cleared and moved on');
    ok(sawEnd, name + ' ending talk played');
    await shot(name + '_after'); await layout(name);
  }
  // ---- 5. ゲームオーバー → 引き継ぎ → 2回目 ----
  await p.evaluate(() => { G.items.forEach(it => { it.lv = 1; }); G.rooms.forEach(r => { r.traps.forEach(t => E.unplace(G, t)); }); G.day = 10; save(); goHome(); });
  await p.waitForTimeout(500);
  const ov = await run(dayPlan, async () => (await state()).sheet === 'gameOverSheet' || !!(await state()).over && (await state()).sheet === 'gameOverSheet', 120);
  ok(ov === 'over' || ov === true, 'reached game over');
  await shot('gameover'); await layout('game over');
  ok(await press('#sheet-root [data-a=restart]', 'restart'), 'restart button');
  await p.waitForTimeout(700);
  // ch101: 節目のダンジョンが残っているので、どこから始めるか選ぶ（ここでは1日目から）
  ok((await state()).sheet === 'startPickSheet', 'start picker after milestones');
  ok(await p.evaluate(() => [...document.querySelectorAll('#sheet-root [data-a=startFrom]')].map(e => e.dataset.lv).join()) === '0,100,200,300', 'picker lists day 1 + 3 milestones');
  await shot('start_pick'); await layout('start picker');
  ok(await press('#sheet-root [data-a=startFrom][data-lv="0"]', 'startFrom'), 'start from day 1');
  await p.waitForTimeout(700);
  const st2 = await p.evaluate(() => ({ start: G.start, talk: talkQ.map(t => t[1]).join(' '), runs: loadMeta().runs }));
  ok(st2.runs === 1 && st2.start && st2.start.length === 4, 'second run with new start places ' + JSON.stringify(st2.start));
  ok(st2.talk.includes(LANG === 'ja' ? '最初に行ける探索先が変わっています' : 'lands you can explore first have changed'), 'start places explained');
  await shot('run2');
  for (let i = 0; i < 40 && (await state()).talk; i++) await press('#talk-root [data-a=talkNext]', 'run2 talk');
  ok(await run(dayPlan, async () => (await state()).d >= 4), 'second run plays');
  await shot('run2_day4'); await layout('run 2');
  ok(!errs.length, 'no console errors ' + errs.slice(0, 4).join(' | '));
  await b.close();
  fs.writeFileSync(`${SHOT}/log.txt`, log.join('\n'));
  console.log(`ch99 ${LANG} ${VP}: ${pass} pass, ${issues.length} issues`);
  issues.forEach(x => console.log('  ' + x));
  process.exit(issues.length ? 1 : 0);
})();
