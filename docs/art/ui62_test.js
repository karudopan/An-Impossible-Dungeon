// ch62：倍速（2倍まで・100日目のあと4倍）・スキップなし・D・POINT強化の画面・疲れの文
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
  const errs = [];
  const open = async meta => {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    p.on('pageerror', e => errs.push('PE ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.addInitScript(m => { localStorage.setItem('impossible-dungeon-meta', JSON.stringify(m)); localStorage.setItem('impossible-dungeon-opt', JSON.stringify({ speed: 2, tips: false })); }, meta);
    await p.goto('http://localhost/'); await p.waitForTimeout(900);
    return [ctx, p];
  };
  const drain = async p => { let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(30); } };
  const base = { runs: 2, dp: 300, bestDays: 40, tutorial: true, goalsDone: true, lv: {}, tips: { combo: 1, cards: 1, boons: 1, bossDay: 1 } };
  // 1) 100日目を越える前：×1・×2のみ、×4は鍵、スキップなし
  let [ctx, p] = await open(base);
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400); await drain(p); await p.evaluate(() => closeSheet());
  await p.evaluate(() => { OPT.tips = false; startBattle([{ cls: 'warrior', lv: 3 }, { cls: 'priest', lv: 3 }], false); });
  await p.waitForTimeout(500);
  const sp = await p.evaluate(() => ({ btns: [...document.querySelectorAll('[data-a=speed]')].map(e => e.textContent), lock: !!document.querySelector('[data-a=speedLock]'), skip: !!document.querySelector('[data-a=skip]'), speed: bt.speed }));
  t(sp.btns.join() === '×1,×2' && sp.lock && !sp.skip, 'speeds before 100: ' + JSON.stringify(sp));
  t(sp.speed === 1, 'saved ×4 clamps to ×2 ' + sp.speed);
  await p.keyboard.press('3'); await p.waitForTimeout(100);
  t(await p.evaluate(() => bt.speed === 1), 'key 3 does nothing before 100');
  await p.keyboard.press('s'); await p.waitForTimeout(100);
  t(await p.evaluate(() => !bt.skipping), 's key no longer skips');
  await p.click('[data-a=speedLock]'); await p.waitForTimeout(200);
  t(await p.evaluate(() => /100日目/.test(document.querySelector('.toast') ? document.querySelector('.toast').textContent : '')), 'lock toast');
  await p.screenshot({ path: 'tour/u62_speed_locked.png', clip: { x: 0, y: 0, width: 390, height: 140 } });
  await p.evaluate(() => setSpeed(2));
  t(await p.evaluate(() => bt.speed === 1), 'setSpeed clamps');
  // 設定に「襲来は結果だけ」がない
  await p.evaluate(() => { skipBattle(); });
  for (let i = 0; i < 60; i++) { if (await p.evaluate(() => bt.done)) break; await p.waitForTimeout(100); }
  await p.click('[data-a=btResult]'); await p.waitForTimeout(600); await p.evaluate(() => closeSheet()); await p.waitForTimeout(300);
  await p.evaluate(() => openSheet(menuSheet)); await p.waitForTimeout(300);
  t(await p.evaluate(() => !/結果だけ/.test(document.querySelector('#sheet-root').textContent)), 'raid skip option removed');
  await ctx.close();
  // 2) 100日目を越えたあと：×4が使える
  [ctx, p] = await open({ ...base, clears: 1 });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400); await drain(p); await p.evaluate(() => closeSheet());
  await p.evaluate(() => { OPT.tips = false; startBattle([{ cls: 'warrior', lv: 3 }], false); });
  await p.waitForTimeout(500);
  const sp2 = await p.evaluate(() => ({ btns: [...document.querySelectorAll('[data-a=speed]')].map(e => e.textContent), lock: !!document.querySelector('[data-a=speedLock]'), speed: bt.speed }));
  t(sp2.btns.join() === '×1,×2,×4' && !sp2.lock && sp2.speed === 2, 'x4 after clear ' + JSON.stringify(sp2));
  await p.screenshot({ path: 'tour/u62_speed_open.png', clip: { x: 0, y: 0, width: 390, height: 140 } });
  // 疲れの文がログに出る（ナメクジ×僧侶）
  await p.evaluate(() => { skipBattle(); });
  for (let i = 0; i < 60; i++) { if (await p.evaluate(() => bt.done)) break; await p.waitForTimeout(100); }
  await p.click('[data-a=btResult]'); await p.waitForTimeout(600); await p.evaluate(() => closeSheet());
  await p.evaluate(() => { G.items = []; G.rooms = []; const it = { id: G.nextId++, kind: 'mon', type: 'slug', lv: 15, exp: 0 }; G.items.push(it); G.rooms.push({ traps: [], trapSlots: 1, mon: it.id, type: 'basic' }); save(); render(); restartScene(); });
  await p.waitForTimeout(500);
  await p.evaluate(() => { OPT.speed = 2; startBattle([{ cls: 'warrior', lv: 15 }, { cls: 'priest', lv: 15 }, { cls: 'priest', lv: 15 }], false); });
  await p.waitForTimeout(300);
  t(await p.evaluate(() => bt.res.events.some(e => /疲れてきた/.test(e.text)) && bt.res.events.some(e => /疲れ×/.test(e.text))), 'fatigue in battle log');
  // 疲れの文がキャプションに出るまで再生
  let cap = '';
  for (let i = 0; i < 200; i++) { cap = await p.evaluate(() => bt.caption || ''); if (/疲れ/.test(cap)) break; await p.waitForTimeout(100); }
  t(/疲れ/.test(cap), 'fatigue caption shown ' + cap);
  await p.screenshot({ path: 'tour/u62_tire.png' });
  await ctx.close();
  // 3) D・POINT強化の画面
  [ctx, p] = await open({ runs: 6, dp: 640, bestDays: 214, clears: 1, tutorial: true, goalsDone: true, lv: { gold: 10, raidGold: 2, smith: 3, train: 3, heirMon: 4 } });
  await p.click('[data-a=tMeta]'); await p.waitForTimeout(500);
  const mu = await p.evaluate(() => ({ tabs: document.querySelectorAll('.mtab').length, tabIco: document.querySelectorAll('.mtab img').length, tabH: document.querySelector('.mcats').getBoundingClientRect().height, tiles: document.querySelectorAll('.mrow .mtile').length, rows: document.querySelectorAll('.mrow').length, dp: document.querySelector('[data-dp]').textContent, pct: document.querySelector('.mh-p').textContent, desc: document.querySelector('.mcat-d').textContent }));
  t(mu.tabs === 8 && mu.tabIco === 8 && mu.tabH > 30, 'tabs with icons ' + JSON.stringify(mu));
  t(mu.tiles === mu.rows && mu.rows > 5, 'each row has icon tile');
  t(mu.dp === '640' && /%/.test(mu.pct) && /買える/.test(mu.desc), 'header ' + mu.pct + ' ' + mu.desc);
  await p.evaluate(() => { flow.metaCat = '資金'; metaRefresh(); }); await p.waitForTimeout(300);
  t(await p.evaluate(() => !!document.querySelector('[data-mk=gold] .mstamp') && /MAX/.test(document.querySelector('[data-mk=gold] .mtl').textContent)), 'maxed row stamp');
  t(await p.evaluate(() => /16\/38|\d+\/\d+/.test(document.querySelector('.mcat-d').textContent)), 'category progress');
  await p.click('[data-a=metaBuy][data-k=raidGold]'); await p.waitForTimeout(500);
  t(await p.evaluate(() => loadMeta().lv.raidGold === 3 && loadMeta().dp === 565), 'buy works');
  t(await p.evaluate(() => /Lv3/.test(document.querySelector('[data-mk=raidGold] .mtl').textContent)), 'tile level updates');
  await p.evaluate(() => { flow.metaCat = '本番'; metaRefresh(); }); await p.waitForTimeout(300);
  t(await p.evaluate(() => /偵察網/.test(document.querySelector('[data-mk=oracle] .mlock').textContent)), 'locked row shows requirement');
  await p.screenshot({ path: 'tour/u62_meta_boss.png' });
  await p.evaluate(() => { const m = loadMeta(); m.dp = 5; saveMeta(m); flow.metaCat = '買える'; metaRefresh(); }); await p.waitForTimeout(300);
  t(await p.evaluate(() => /あと/.test(document.querySelector('.mempty').textContent) && !!document.querySelector('.mempty img')), 'empty state with pico');
  await ctx.close();
  console.log('ok', ok, 'bad', bad); console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
