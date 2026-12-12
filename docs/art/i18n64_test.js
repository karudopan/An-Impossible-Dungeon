// ch64：英語対応・初回の言語選択・タイトルのBGM
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
(async () => {
  const b = await chromium.launch(); let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
  const errs = [];
  const open = async (init, q = '') => {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    p.on('pageerror', e => errs.push('PE ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync(FILE, 'utf8');
    await ctx.route(u => u.origin === 'http://localhost' && u.pathname === '/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    if (q === 'human') { await p.addInitScript(() => Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false })); q = ''; }
    if (init) await p.addInitScript(init);
    await p.goto('http://localhost/' + q); await p.waitForTimeout(1200);
    return [ctx, p];
  };
  const JA = /[぀-ヿ一-鿿]/;
  const jaLeft = async (p, sel = 'body') => p.evaluate(([sel, src]) => {
    const re = new RegExp(src); const el = document.querySelector(sel); if (!el) return ['(no ' + sel + ')'];
    return el.innerText.replace(/日本語/g, '').split('\n').filter(l => re.test(l)).slice(0, 4);
  }, [sel, JA.source]);
  const drain = async p => { let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(30); } };
  // 1) 初めての起動：言語選択 → English → 読み直し → タップで開始 → タイトル曲
  let [ctx, p] = await open(null, 'human');
  t(await p.$('.lang-pick [data-lang=en]') && await p.$('.lang-pick [data-lang=ja]'), 'picker shown on first run');
  await p.screenshot({ path: 'tour64/l1_pick.png' });
  await p.click('[data-lang=en]'); await p.waitForTimeout(1500);
  t(await p.evaluate(() => EN === true && localStorage.getItem('impossible-dungeon-lang') === 'en'), 'EN after reload');
  t(await p.$('.lang-pick.tap') && !(await p.$('.lang-pick [data-lang]')), 'tap-to-start after reload');
  await p.screenshot({ path: 'tour64/l2_tap.png' });
  await p.mouse.click(195, 500); await p.waitForTimeout(800);
  const bg = await p.evaluate(() => ({ un: BGM.unlocked, cur: BGM.current, title: document.title, lang: document.documentElement.lang, logo: document.querySelector('.title-logo').getAttribute('aria-label') }));
  t(bg.un && bg.cur === 'title', 'title BGM plays after tap ' + JSON.stringify(bg));
  t(bg.title === 'Build an Unclearable Dungeon' && bg.lang === 'en' && bg.logo === 'Build an Unclearable Dungeon', 'EN page title ' + JSON.stringify(bg));
  t((await jaLeft(p)).length === 0, 'EN title has no japanese ' + (await jaLeft(p)).join(' | '));
  await p.screenshot({ path: 'tour64/l3_title_en.png' });
  // 音のボタン：切り替え
  await p.click('[data-a=tSound]'); await p.waitForTimeout(300);
  t(await p.evaluate(() => OPT.bgm === false && BGM.current === null && /OFF/.test(document.querySelector('[data-a=tSound]').textContent)), 'sound off');
  await p.click('[data-a=tSound]'); await p.waitForTimeout(300);
  t(await p.evaluate(() => OPT.bgm !== false && BGM.current === 'title'), 'sound on again');
  // 言語ボタンで日本語へ
  await p.click('.title-opts [data-a=tLang]'); await p.waitForTimeout(1500);
  t(await p.evaluate(() => EN === false && !!document.querySelector('.title-logo:not(.en)')), 'switched to JA from title');
  await ctx.close();
  // 2) 日本語を選ぶ：その場でタイトル曲
  [ctx, p] = await open(null, 'human');
  await p.click('[data-lang=ja]'); await p.waitForTimeout(600);
  t(await p.evaluate(() => !document.querySelector('.lang-pick') && EN === false && BGM.current === 'title' && localStorage.getItem('impossible-dungeon-lang') === 'ja'), 'JA pick: title BGM right away');
  await p.screenshot({ path: 'tour64/l4_title_ja.png' });
  await ctx.close();
  // 3) 2回目以降：言語選択は出ない。音のボタンが「押してね」になる
  [ctx, p] = await open(() => { localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ runs: 1, dp: 10, tutorial: true, goalsDone: true, lv: {} })); }, 'human');
  t(!(await p.$('.lang-pick')), 'returning player: no picker');
  const ask = await p.evaluate(() => ({ ask: document.querySelector('[data-a=tSound]').classList.contains('ask'), un: BGM.unlocked }));
  t(ask.un || ask.ask, 'sound button invites a tap when locked ' + JSON.stringify(ask));
  await p.click('[data-a=tSound]'); await p.waitForTimeout(300);
  t(await p.evaluate(() => BGM.unlocked && OPT.bgm !== false && BGM.current === 'title'), 'first tap on sound button just starts music');
  await ctx.close();
  // 4) 英語でゲームの画面を回り、日本語が残っていないか
  const base = { runs: 3, dp: 420, bestDays: 64, clears: 0, tutorial: true, goalsDone: false, lv: {}, tips: {} };
  [ctx, p] = await open(() => { if (sessionStorage.getItem('seeded')) return; sessionStorage.setItem('seeded', '1'); localStorage.setItem('impossible-dungeon-lang', 'en'); }, '');
  await p.evaluate(m => localStorage.setItem('impossible-dungeon-meta', JSON.stringify(m)), base);
  const report = {};
  const scan = async (name, sel = 'body', shot) => { const l = await jaLeft(p, sel); report[name] = l; if (shot) await p.screenshot({ path: 'tour64/' + shot }); t(l.length === 0, name + ': ' + l.join(' | ')); };
  for (const [a, n] of [['tStory', 'story'], ['tMeta', 'meta'], ['tZukan', 'zukan']]) {
    await p.click(`[data-a=${a}]`); await p.waitForTimeout(400); await scan(n, '#title-root', 'e_' + n + '.png');
    await p.click(a === 'tZukan' ? '[data-a=zkBack]' : '[data-a=tBack]'); await p.waitForTimeout(300);
  }
  await p.click('[data-a=tNew]'); await p.waitForTimeout(600);
  await p.screenshot({ path: 'tour64/e_talk.png' });
  await scan('intro talk');
  await drain(p); await p.evaluate(() => closeSheet()); await p.waitForTimeout(400);
  await scan('home', 'body', 'e_home.png');
  const sheets = [['menu', 'menuSheet'], ['help', 'helpSheet'], ['bag', 'bagSheet'], ['upgrade', 'upgradeSheet'], ['forecast', 'forecastSheet'], ['explore', 'exploreSheet'], ['room', 'roomSheet(0)'], ['goals', 'goalsSheet'], ['backup', 'backupSheet']];
  for (const [n, fn] of sheets) {
    const okOpen = await p.evaluate(fn => { try { openSheet(eval(fn)); return true; } catch (e) { return e.message; } }, fn);
    await p.waitForTimeout(350);
    if (okOpen !== true) { t(false, n + ' open: ' + okOpen); continue; }
    await scan(n, '#sheet-root', 'e_' + n + '.png');
    await p.evaluate(() => closeSheet()); await p.waitForTimeout(200);
  }
  // 探索：持ち帰り
  await p.evaluate(() => openSheet(exploreSheet)); await p.waitForTimeout(300);
  const ex = await p.$('#sheet-root [data-a=go]'); if (ex) { await ex.click(); await p.waitForTimeout(900); await scan('explore result', '#sheet-root', 'e_exres.png'); }
  await p.evaluate(() => closeSheet()); await p.waitForTimeout(300);
  // 戦闘
  await p.evaluate(() => { OPT.tips = false; startBattle([{ cls: 'warrior', lv: 3 }, { cls: 'priest', lv: 3 }, { cls: 'thief', lv: 3 }], false); });
  await p.waitForTimeout(1600); await p.screenshot({ path: 'tour64/e_battle.png' });
  await scan('battle', 'body');
  await p.evaluate(() => skipBattle());
  for (let i = 0; i < 60; i++) { if (await p.evaluate(() => bt.done)) break; await p.waitForTimeout(100); }
  await p.click('[data-a=btResult]'); await p.waitForTimeout(700);
  await scan('result', '#sheet-root', 'e_result.png');
  await p.evaluate(() => closeSheet()); await p.waitForTimeout(300);
  // 設定の言語切り替え
  await p.evaluate(() => openSheet(menuSheet)); await p.waitForTimeout(300);
  t(await p.evaluate(() => /Language/.test(document.querySelector('#sheet-root').textContent)), 'language row in settings');
  await p.click('#sheet-root [data-a=tLang]'); await p.waitForTimeout(1500);
  t(await p.evaluate(() => EN === false && G.day >= 1), 'switched to JA from settings, save kept');
  await ctx.close();
  // 5) 日本語は前と同じ文（タイトル）
  [ctx, p] = await open(() => localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ runs: 1, dp: 10, tutorial: true, goalsDone: true, lv: {} })));
  t(await p.evaluate(() => document.title === document.title && /はじめから/.test(document.body.innerText) && !EN), 'JA default for existing players');
  await ctx.close();
  fs.writeFileSync('tour64/report.json', JSON.stringify(report, null, 1));
  t(errs.length === 0, 'errors ' + errs.slice(0, 5).join(' / '));
  console.log('ok', ok, 'ng', bad); await b.close();
})();
