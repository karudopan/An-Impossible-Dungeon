// 目標・タップできるヒント・7〜10日目の案内の確認
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  const errs = [], ok = [];
  const chk = (c, m) => { (c ? ok : errs).push(m); };
  p.on('pageerror', e => errs.push('PE ' + e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  const talkAll = async () => { for (let n = 0; n < 40 && await p.$('[data-a=talkNext]'); n++) { await p.click('[data-a=talkNext]'); await p.waitForTimeout(50); } };
  const tipNow = () => p.evaluate(() => TUT.on && TUT.hint);
  const seenTips = []; const closeTip = async () => { const h = await p.evaluate(() => TUT.on && TUT.hint); if (h) seenTips.push(h); await p.click('.tut-bubble').catch(() => {}); await p.waitForTimeout(250); };
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  // チュートリアルは済み、目標はまだの人
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.tips = { m_mon: 1, m_trap: 1, m_explorer: 1, m_magic: 1, noStone: 1 }; m.goalsDone = false; saveMeta(m); });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400); await talkAll();
  chk(await p.evaluate(() => G.goalOn === true && !!$('#goal')), 'goal pill on new game');
  chk(await p.evaluate(() => $('#goal').textContent.includes('0/6')), 'pill 0/6');
  // 目標の画面
  await p.click('#goal'); await p.waitForTimeout(500);
  chk(await p.evaluate(() => sheetFn === goalsSheet && document.querySelectorAll('.goal-row').length === 6), 'goals sheet 6 rows');
  await p.screenshot({ path: 'goal_sheet0.png' });
  // やり方 → ピコが場所を教える
  await p.click('.goal-row [data-a=goalHow] >> nth=0'); await p.waitForTimeout(700);
  chk(await p.evaluate(() => TUT.on && TUT.hint === 'g_collect' && !!$('.tut-hole')), 'how-to spotlight');
  await p.screenshot({ path: 'goal_how.png' });
  await closeTip();
  // 達成 → お金
  const g0 = await p.evaluate(() => G.gold);
  await p.evaluate(() => { for (const t of ['spike', 'arrow']) G.items.push({ id: G.nextId++, kind: 'trap', type: t, lv: 1, exp: 0 }); save(); render(); });
  await p.waitForTimeout(900);
  const g1 = await p.evaluate(() => [G.gold, !!(G.goalGot || {}).collect, $('#goal').textContent]);
  chk(g1[0] === g0 + 30 && g1[1], 'collect reward +30 ' + JSON.stringify([g0, g1]));
  await p.screenshot({ path: 'goal_got.png' });
  // ヒントをタップ → 置ける部屋が開く
  await p.waitForTimeout(300); while (await tipNow()) await closeTip();
  const ht = await p.evaluate(() => $('#hint').textContent);
  await p.click('#hint', { force: true }); await p.waitForTimeout(500);
  chk(await p.evaluate(() => sheetFn && sheetFn.room != null), 'hint tap opens room: ' + ht);
  await p.evaluate(() => closeSheet()); await p.waitForTimeout(300);
  // 埋める・強化・撃退
  await p.evaluate(() => { G.items.push({ id: G.nextId++, kind: 'mon', type: 'slime', lv: 1, exp: 0 }); E.autoPlace(G, E.guessParty(G), 10, []); G.items[0].lv = 3; G.raidWon = 3; save(); render(); });
  for (let k = 0; k < 14; k++) { await p.waitForTimeout(400); while (await tipNow()) await closeTip(); }
  const st = await p.evaluate(() => Object.keys(G.goalGot || {}).join(','));
  chk(['fill', 'up', 'raid'].every(x => st.includes(x)), 'fill/up/raid got ' + st);
  // 7日目：正体の案内
  await p.evaluate(() => { G.day = 7; save(); render(); });
  let seen = null; for (let k = 0; k < 12 && !seen; k++) { await p.waitForTimeout(300); seen = await tipNow(); }
  chk(seen === 'reveal', 'reveal tip ' + seen);
  await p.screenshot({ path: 'goal_reveal.png' });
  await closeTip();
  await p.click('#info .fc'); await p.waitForTimeout(600); await p.evaluate(() => closeSheet()); await p.waitForTimeout(900);
  chk(await p.evaluate(() => !!G.goalGot.scout), 'scout goal');
  await p.evaluate(() => { G.day = 9; save(); render(); });
  seen = null; for (let k = 0; k < 12 && !seen; k++) { await p.waitForTimeout(300); seen = await tipNow(); }
  chk(seen === 'eve', 'eve tip ' + seen); await closeTip();
  await p.evaluate(() => { G.day = 10; save(); render(); });
  seen = null; for (let k = 0; k < 12 && !seen; k++) { await p.waitForTimeout(300); seen = await tipNow(); }
  chk(seen === 'bossDay', 'bossDay tip ' + seen);
  await p.screenshot({ path: 'goal_boss.png' });
  await closeTip();
  // 「得意：」の子が来たらコンボの説明
  await p.evaluate(() => { G.day = 5; G.items.push({ id: G.nextId++, kind: 'trap', type: 'stalag', lv: 1, exp: 0 }); save(); render(); });
  seen = null; for (let k = 0; k < 14 && !seen; k++) { await p.waitForTimeout(300); seen = await tipNow(); }
  if (seen) await closeTip(); chk(seenTips.includes('combo'), 'combo tip ' + seenTips.join(','));
  // 2周目：作戦の目標
  await p.evaluate(() => { G.bossesBeaten = 1; save(); }); await p.waitForTimeout(900);
  chk(await p.evaluate(() => !!G.goalGot.boss), 'boss goal');
  await p.evaluate(() => { E.startNextCycle(G, rng); save(); goHome(); });
  await p.waitForTimeout(800); await talkAll();
  seen = null; for (let k = 0; k < 14 && !seen; k++) { await p.waitForTimeout(300); seen = await tipNow(); }
  chk(seen === 'goal2', 'goal2 tip ' + seen); await closeTip();
  chk(await p.evaluate(() => $('#goal').textContent.includes('0/4')), 'chapter 2 pill 0/4 (ch96: おまかせ配置の目標はなくした)');
  await p.evaluate(() => { flow.bagTab = 'rooms'; openSheet(bagSheet); }); await p.waitForTimeout(300);
  chk(await p.evaluate(() => !$('#sheet-root [data-a=autoPlace]') && !GOALS.some(g => g.id === 'auto')), 'no auto-place (ch96)');
  await p.evaluate(() => closeSheet()); await p.waitForTimeout(500);
  await p.click('#goal'); await p.waitForTimeout(500); await p.screenshot({ path: 'goal_sheet2.png' }); await p.evaluate(() => closeSheet());
  // 3周目で目標は終わり、次のゲームでは出ない
  await p.evaluate(() => { E.startNextCycle(G, rng); save(); goHome(); }); await p.waitForTimeout(900); await talkAll();
  chk(await p.evaluate(() => !G.goalOn && loadMeta().goalsDone === true && !$('#goal')), 'goals end at cycle 3');
  await p.evaluate(() => restart()); await p.waitForTimeout(500); await talkAll();
  chk(await p.evaluate(() => !G.goalOn && !$('#goal')), 'not in next game');
  console.log('ok', ok.length, JSON.stringify(ok));
  console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
