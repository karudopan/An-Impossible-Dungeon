// ch55：転移石は最初5つまで・選んだ速さを保つ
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
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 2; m.clears = 1; /* ch62: ×4は100日目を越えてから */ m.goalsDone = true; m.tips = { combo: 1, cards: 1, boons: 1, bossDay: 1, eve: 1, reveal: 1 }; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  const talkAll = async () => { let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(40); } };
  await talkAll(); await p.waitForTimeout(800);
  const st = await p.evaluate(() => ({ n: E.stonesOf(G), cap: E.stoneCap(G), btn: document.querySelector('[data-a=explore]').textContent }));
  t(st.n === 3 && st.cap === 5 && /3\/5/.test(st.btn), 'stones 3/5 (start with 3, cap 5) ' + JSON.stringify(st));
  t(await p.evaluate(() => E.META.stones.desc(3)) === '転移石を8つまで持てる', 'meta desc');
  // 襲来で×4を選ぶ
  await p.click('[data-a=raid]'); await p.waitForTimeout(1500);
  t(await p.evaluate(() => bt.speed) === 1, 'default ×2');
  await p.click('[data-a=speed][data-i="2"]'); await p.waitForTimeout(300);
  t(await p.evaluate(() => bt.speed) === 2, 'chose ×4');
  await p.evaluate(() => skipBattle()); await p.waitForSelector('[data-a=btResult]', { timeout: 60000 }); await p.click('[data-a=btResult]'); await p.waitForTimeout(500);
  await p.click('#sheet-root [data-a=nextday]'); await p.waitForTimeout(1200); await talkAll();
  // 次の襲来も×4
  await p.click('[data-a=raid]'); await p.waitForTimeout(1500);
  t(await p.evaluate(() => bt.speed) === 2, 'next raid keeps ×4');
  await p.evaluate(() => skipBattle()); await p.waitForSelector('[data-a=btResult]', { timeout: 60000 }); await p.click('[data-a=btResult]'); await p.waitForTimeout(500);
  await p.click('#sheet-root [data-a=nextday]'); await p.waitForTimeout(1200); await talkAll();
  // 本番も×4
  await p.evaluate(() => { G.day = 10; closeSheet(); render(); goBoss(); }); await p.waitForTimeout(2500); await talkAll();
  t(await p.evaluate(() => bt.mode === 'battle' && bt.isBoss && bt.speed === 2), 'boss keeps ×4 ' + await p.evaluate(() => bt.mode + bt.isBoss + bt.speed));
  // ×1にして読み込み直し
  await p.click('[data-a=speed][data-i="0"]'); await p.waitForTimeout(200);
  await p.reload(); await p.waitForTimeout(800);
  t(await p.evaluate(() => speedPref()) === 0, 'persisted ×1 after reload');
  console.log('ok', ok, 'bad', bad); console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
