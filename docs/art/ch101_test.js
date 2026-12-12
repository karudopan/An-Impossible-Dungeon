// ch101: 節目（100・200・300日）のダンジョンから始め直す
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  NG', m); } };
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const p = await b.newPage({ viewport: { width: 390, height: 844 } }); const errs = [];
    p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.addInitScript(l => { if (!localStorage.getItem('impossible-dungeon-lang')) localStorage.setItem('impossible-dungeon-lang', l); }, lang);
    await p.route('**/phaser*.js', r => r.fulfill({ path: path.resolve(__dirname, 'ph/package/dist/phaser.min.js') }));
    await p.route('http://x/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.goto('http://x/'); await p.waitForTimeout(700);
    const ev = f => p.evaluate(f); const quiet = () => ev(() => { talkQ = []; if (typeof renderTalk === 'function') renderTalk(); if (TUT.on) { TUT.on = false; clearInterval(TUT.timer); document.querySelector('#tut-root').innerHTML = ''; } });
    const click = async sel => { await quiet(); await p.click(sel); };
    const sheet = () => ev(() => sheetFn ? sheetFn.name : null);
    await click('[data-a=tNew]'); await p.waitForTimeout(400); await quiet();
    ok(!(await ev(() => hasCP())), lang + ' no checkpoint at first');
    // 100日の節目
    const r1 = await ev(() => { const m = loadMeta(); m.tutorial = true; m.lv = { dpBonus: 1 }; saveMeta(m); G.cycle = 10; G.day = 10; G.storyClear = true; G.bossesBeaten = 10; G.gold = 4321; finishCycle(); talkQ = []; renderTalk(); const c = loadCP()[100]; return { has: !!c, cyc: c && c.cycle, day: c && c.day, gold: c && c.gold, saved: G.cpSaved }; });
    ok(r1.has && r1.cyc === 11 && r1.day === 1 && r1.gold === 4321 && r1.saved === 100, lang + ' cp100 saved at day 101 ' + JSON.stringify(r1));
    // 同じ周でもう一度呼んでも二重に残さない・200日
    const r2 = await ev(() => { G.gold = 999; const again = cpCheck(); G.cycle = 20; G.day = 10; G.clear200 = true; finishCycle(); talkQ = []; renderTalk(); const cp = loadCP(); return { again, g100: cp[100].gold, c200: cp[200] && cp[200].cycle }; });
    await p.waitForTimeout(700); await quiet();
    ok(r2.again === 0 && r2.g100 === 4321 && r2.c200 === 21, lang + ' no double save, cp200 ' + JSON.stringify(r2));
    // ゲームオーバー → どこから始めるか
    await ev(() => { G.cycle = 25; G.over = true; save(); const m = loadMeta(); m.heir = [{ kind: 'mon', type: 'slime', trait: null }]; saveMeta(m); openSheet(gameOverSheet); });
    await p.waitForTimeout(300);
    const goTxt = await p.textContent('#sheet-root [data-a=restart]');
    ok(/始める日|choose where/.test(goTxt), lang + ' restart label ' + goTxt);
    await click('#sheet-root [data-a=restart]'); await p.waitForTimeout(400); await quiet();
    ok(await sheet() === 'startPickSheet', lang + ' start picker opens');
    const opts = await ev(() => [...document.querySelectorAll('#sheet-root [data-a=startFrom]')].map(e => +e.dataset.lv));
    ok(JSON.stringify(opts) === '[0,100,200]', lang + ' options ' + opts);
    ok(!(await ev(() => !!document.querySelector('#sheet-root [data-a=startBack]'))), lang + ' no cancel after game over');
    const dpBefore = await ev(() => loadMeta().dp);
    await click('#sheet-root [data-a=startFrom][data-lv="100"]'); await p.waitForTimeout(500);
    const t = await ev(() => talkQ.map(x => x[1]).join(' ') + ' ' + (document.querySelector('#talk-root') || {}).textContent);
    ok(/101/.test(t), lang + ' resume talk mentions day 101');
    await quiet();
    const r3 = await ev(() => ({ cyc: G.cycle, day: G.day, gold: G.gold, over: !!G.over, base: G.dpBase, dp: E.dpointOf(G), from: G.cpFrom, heir: G.items.filter(i => i.heir).length, meta: G.meta.dpBonus, story: !!G.storyClear, c200: !!G.clear200 }));
    ok(r3.cyc === 11 && r3.day === 1 && r3.gold === 4321 && !r3.over, lang + ' restored state ' + JSON.stringify(r3));
    ok(r3.base > 0 && r3.dp === 0 && r3.from === 100, lang + ' dp base');
    ok(r3.heir >= 1 && r3.meta === 1 && r3.story && !r3.c200, lang + ' heirs + current meta + flags');
    ok(await ev(() => loadMeta().heir.length === 0), lang + ' heir list used up');
    // 少し進めてゲームオーバー：進んだ分だけ
    const r4 = await ev(() => { G.cycle = 12; G.day = 10; G.bossesBeaten += 1; G.over = true; save(); openSheet(gameOverSheet); return { dp: G.dpAwarded, rowShown: /101/.test(document.querySelector('#sheet-root').textContent) }; });
    ok(r4.dp > 0 && r4.dp < 100 && r4.rowShown, lang + ' dp only for progress after milestone ' + JSON.stringify(r4));
    ok(await ev(() => loadMeta().dp) - dpBefore === r4.dp, lang + ' meta dp added exactly');
    // タイトルから：確認 → 選ぶ → やめる → はじめから
    await ev(() => { closeSheet(); G.over = false; G.day = 3; save(); flow = {}; showTitle(); }); await p.waitForTimeout(300);
    await click('[data-a=tNew]'); await p.waitForTimeout(200);
    await click('[data-a=tNewYes]'); await p.waitForTimeout(400);
    ok(await sheet() === 'startPickSheet' && await ev(() => !!document.querySelector('#sheet-root [data-a=startBack]')), lang + ' title path: picker with cancel');
    ok(await ev(() => G.day === 3), lang + ' cancel keeps current game until chosen');
    await click('#sheet-root [data-a=startBack]'); await p.waitForTimeout(300);
    ok(await ev(() => !!document.querySelector('#title-root .title')), lang + ' back to title');
    await click('[data-a=tNew]'); await p.waitForTimeout(200); await click('[data-a=tNewYes]'); await p.waitForTimeout(400);
    await click('#sheet-root [data-a=startFrom][data-lv="0"]'); await p.waitForTimeout(500); await quiet();
    const r5 = await ev(() => ({ cyc: G.cycle, day: G.day, base: G.dpBase || 0, story: !!G.storyClear, cp: Object.keys(loadCP()) }));
    ok(r5.cyc === 1 && r5.day === 1 && !r5.base && !r5.story && r5.cp.join() === '100,200', lang + ' fresh start keeps checkpoints ' + JSON.stringify(r5));
    // 横はみ出しなし
    await ev(() => { flow.spTitle = true; openSheet(startPickSheet); }); await p.waitForTimeout(500);
    ok(await ev(() => { const s = document.querySelector('#sheet-root .sheet'); return s.scrollWidth <= s.clientWidth + 2; }), lang + ' picker fits');
    await p.screenshot({ path: `start101_${lang}.png` });
    ok(errs.length === 0, lang + ' no errors ' + errs.join(' | '));
    await p.close();
  }
  await b.close();
  console.log(`ch101: ${pass} pass, ${fail} fail`);
})();
