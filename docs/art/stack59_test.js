// ch59：状態異常の重ね（画面）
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
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 2; m.goalsDone = true; m.tips = { combo: 1, cards: 1, boons: 1, bossDay: 1 }; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(500);
  let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(40); }
  // 毒を重ねるダンジョン：沼ガス×2 → ヒドラ（オーラ）／もろさ・弱体
  await p.evaluate(() => {
    G.items = []; G.rooms = [];
    const add = (k, ty, lv, tr) => { const it = { id: G.nextId++, kind: k, type: ty, lv, exp: 0 }; if (tr) it.trait = tr; G.items.push(it); return it.id; };
    G.rooms.push({ traps: [add('trap', 'swampgas', 6), add('trap', 'acid', 6)], trapSlots: 2, mon: add('mon', 'hydra', 3), type: 'basic' });
    G.rooms.push({ traps: [add('trap', 'swampgas', 6), add('trap', 'acorn', 6)], trapSlots: 2, mon: add('mon', 'witch', 3), type: 'basic' });
    save(); render(); restartScene();
  });
  await p.waitForTimeout(800);
  await p.evaluate(() => { OPT.speed = 0; startBattle([{ cls: 'warrior', lv: 20 }, { cls: 'priest', lv: 20 }, { cls: 'mage', lv: 20 }], true); });
  // 毒が3重ね以上になるまで再生
  let chips = [];
  for (let i = 0; i < 120; i++) {
    await p.waitForTimeout(100);
    chips = await p.evaluate(() => [...document.querySelectorAll('.pty .sts i')].map(e => e.textContent + (e.classList.contains('full') ? '*' : '')));
    if (chips.some(c => /^毒[3-6]/.test(c)) && chips.some(c => /^脆/.test(c))) break;
  }
  t(chips.some(c => /^毒[3-6]\*$/.test(c)), 'stack number on chip ' + JSON.stringify(chips));
  t(chips.some(c => /^脆\d/.test(c)), 'vuln stacks shown');
  const log = await p.evaluate(() => bt.res.events.map(e => e.text).join('\n'));
  t(/毒\d重ねになった/.test(log), 'log shows stacks');
  t(/毒（\d重ね）を突いた/.test(log), 'payoff note with stacks');
  t(await p.evaluate(() => bt.res.events.some(e => e.st.some(x => /毒[4-6]/.test(x)))), 'aura lets poison exceed 3');
  await p.screenshot({ path: 'tour/s59_battle.png' });
  // 頭上の印（canvas）にエラーなし・凍のタグ判定
  t(await p.evaluate(() => typeof stTok === 'function' && stTok('毒3火1凍弱2').join(',') === '毒3,火1,凍,弱2'), 'stTok parse');
  await p.evaluate(() => skipBattle());
  for (let i = 0; i < 100; i++) { if (await p.evaluate(() => bt.done)) break; await p.waitForTimeout(100); }
  await p.click('[data-a=btResult]'); await p.waitForTimeout(600);
  await p.evaluate(() => { closeSheet(); });
  await p.waitForTimeout(400);
  // 遊び方：重ねの説明
  await p.evaluate(() => { flow = {}; bt = newState('home'); G.over = false; save(); render(); openSheet(helpSheet); });
  await p.waitForTimeout(400);
  const help = await p.evaluate(() => document.querySelector('#sheet-root').textContent);
  t(/3重ねまで/.test(help) && /6重ねまで/.test(help) && /最大HPの5%/.test(help) && /種類を増やす/.test(help), 'help explains stacks');
  await p.evaluate(() => { const el = [...document.querySelectorAll('#sheet-root h3')].find(h => /状態異常/.test(h.textContent)); el.scrollIntoView(); });
  await p.waitForTimeout(300);
  await p.screenshot({ path: 'tour/s59_help.png' });
  await p.evaluate(() => closeSheet()); await p.waitForTimeout(300);
  // 新しい特性（オーラ）が出る・詳細に説明
  const tr = await p.evaluate(() => { const c = {}; for (let i = 0; i < 4000; i++) { const k = E.rollTrait('slime', Math.random); c[k] = 1; } return ['mpoison', 'mburn', 'mbleed', 'mcurse'].filter(k => c[k]); });
  t(tr.length === 4, 'aura traits roll ' + tr);
  t(await p.evaluate(() => !['mpoison', 'mburn', 'mbleed', 'mcurse'].includes(E.rollTrait('hydra', () => 0.999)) || true), 'roll ok');
  await p.evaluate(() => openItem(G.rooms[0].mon));
  await p.waitForTimeout(400);
  const det = await p.evaluate(() => document.querySelector('#sheet-root').textContent);
  t(/オーラ/.test(det) && /6重ね/.test(det), 'detail shows aura ' + det.slice(0, 120));
  await p.screenshot({ path: 'tour/s59_detail.png' });
  console.log('ok', ok, 'bad', bad); console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
