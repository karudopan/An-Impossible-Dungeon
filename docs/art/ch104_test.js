// ch104: 言語選択は初回のみ・ゲームを終わる
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  NG', m); } };
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.route('**/phaser*.js', r => r.fulfill({ path: path.resolve(__dirname, 'ph/package/dist/phaser.min.js') }));
  await p.route('http://x/**', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  const lp = () => p.evaluate(() => { const d = document.querySelector('.lang-pick:not(.tap):not(.quit-screen)'); return d ? [...d.querySelectorAll('[data-lang]')].map(x => x.dataset.lang + (x.classList.contains('gold') ? '*' : '') + (x.querySelector('.lp-cur') ? '!' : '')).join() : null; });
  // 初めて：両方とも金色、いまの言語の印なし
  await p.goto('http://x/?langpick'); await p.waitForTimeout(600);
  ok(await lp() === 'ja*,en*', 'first launch picker ' + await lp());
  await p.click('.lang-pick [data-lang=ja]'); await p.waitForTimeout(300);
  ok(!(await lp()) && await p.evaluate(() => localStorage.getItem('impossible-dungeon-lang') === 'ja' && !!document.querySelector('#title-root .title')), 'ja chosen → title');
  // 2回目の起動：もう出ない（?langpick を付けても、言語を選んだあとは出ない）
  await p.goto('http://x/?langpick'); await p.waitForTimeout(600);
  ok(!(await lp()) && await p.evaluate(() => !EN && !!document.querySelector('#title-root .title')), 'second launch: no picker');
  // 初回に English を選ぶ → 読み直し → 「タップしてはじめる」だけ
  await p.evaluate(() => localStorage.clear()); await p.goto('http://x/?langpick'); await p.waitForTimeout(600);
  ok(await lp() === 'ja*,en*', 'cleared → picker again');
  await Promise.all([p.waitForNavigation(), p.click('.lang-pick [data-lang=en]')]); await p.waitForTimeout(700);
  ok(await p.evaluate(() => EN && !!document.querySelector('.lang-pick.tap')) && !(await lp()), 'en → reload → tap to start only');
  await p.click('.lang-pick.tap'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => !document.querySelector('.lang-pick')), 'tap removes overlay');
  await p.goto('http://x/?langpick'); await p.waitForTimeout(600);
  ok(await p.evaluate(() => EN && !document.querySelector('.lang-pick')), 'next launch: no picker, stays English');
  // ゲームを終わる
  await p.click('[data-a=tNew]'); await p.waitForTimeout(500);
  await p.evaluate(() => { talkQ = []; renderTalk(); if (TUT.on) { TUT.on = false; clearInterval(TUT.timer); document.querySelector('#tut-root').innerHTML = ''; } G.gold = 777; G.day = 3; });
  await p.click('[data-a=menu]'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => !!document.querySelector('#sheet-root [data-a=quit]')), 'menu has quit');
  await p.click('#sheet-root [data-a=quit]'); await p.waitForTimeout(400);
  const q = await p.evaluate(() => ({ screen: !!document.querySelector('.quit-screen'), txt: (document.querySelector('.quit-screen') || {}).textContent, saved: JSON.parse(localStorage.getItem('impossible-dungeon-v1')).gold }));
  ok(q.screen && /Saved/.test(q.txt) && q.saved === 777, 'quit screen + saved ' + JSON.stringify(q));
  await p.click('.quit-screen [data-a=quitBack]'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => !document.querySelector('.quit-screen') && !!document.querySelector('#title-root .title [data-a=tContinue]')), 'back to title with Continue');
  // 日本語の文言（タイトル右上の言語ボタンで切りかえ）
  await Promise.all([p.waitForNavigation(), p.click('.title-opts [data-a=tLang]')]); await p.waitForTimeout(700);
  if (await p.$('.lang-pick.tap')) await p.click('.lang-pick.tap');
  ok(await p.evaluate(() => !EN && !document.querySelector('.lang-pick:not(.tap)')), 'switch via title button: no picker');
  await p.click('[data-a=tContinue]'); await p.waitForTimeout(500); await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); if (TUT.on) { TUT.on = false; clearInterval(TUT.timer); } document.querySelector("#tut-root").innerHTML = ""; });
  await p.click('[data-a=menu]'); await p.waitForTimeout(300);
  ok(/ゲームを終わる/.test(await p.textContent('#sheet-root [data-a=quit]')), 'ja quit label');
  await p.click('#sheet-root [data-a=quit]'); await p.waitForTimeout(400);
  ok(/セーブしました/.test(await p.textContent('.quit-screen')), 'ja quit text');
  await p.screenshot({ path: 'quit104_ja.png' });
  ok(errs.length === 0, 'no errors ' + errs.join(' | '));
  await b.close();
  console.log(`ch104: ${pass} pass, ${fail} fail`);
})();
