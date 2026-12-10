// ch52：1日目は朝→10日目は夜の空、勝率予測の削除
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
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 1; m.goalsDone = true; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  const talkAll = async () => { let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(50); } };
  await talkAll(); await p.waitForTimeout(800);
  // 空の色：world テクスチャの上のほうの画素
  const skyPix = () => p.evaluate(() => { const sc = game.scene.getScene('dungeon'); const c = sc.textures.get('world').getSourceImage(); const x = c.getContext('2d'); const px = (X, Y) => [...x.getImageData(X, Y, 1, 1).data.slice(0, 3)]; return { top: px(90, 58), hor: px(5, GROUND - 24) }; });
  const lum = c => 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2];
  const shots = [], L = [];
  for (let d = 1; d <= 10; d++) {
    await p.evaluate(dd => { /* ch60: 空は20日で朝→夜。2日ごとに1段 */ G.cycle = dd <= 5 ? 1 : 2; dd = dd <= 5 ? dd * 2 : dd * 2 - 10; G.day = dd - 1; G.merchant = { key: `${G.cycle}-${dd}`, here: false, type: 'mon' }; G.noEvent = true; nextDay(); }, d);
    await p.waitForTimeout(900); await talkAll(); await p.evaluate(() => closeSheet && closeSheet()); await p.waitForTimeout(600);
    const px = await skyPix(); L.push(Math.round(lum(px.top)));
    await p.screenshot({ path: `tour/sky_${d}.png`, clip: { x: 0, y: 0, width: 390, height: 430 } });
    shots.push(`tour/sky_${d}.png`);
  }
  console.log('sky luminance by day', L.join(','));
  t(L[0] > 100 && L[3] > 100, 'day1/4 bright');
  t(L[8] < 40 && L[9] < 40, 'day9/10 dark');
  t(L[0] > L[6] && L[6] > L[8], 'gets darker toward the boss');
  const sun = await p.evaluate(() => [1, 4, 7, 8, 10].map(d => { const o = skyOf(d); return o.sun ? [o.sun.x, o.sun.y] : null; }));
  t(sun[0][0] < 60 && sun[1][1] < sun[0][1] && sun[2][0] > 100 && !sun[3] && !sun[4], 'sun path ' + JSON.stringify(sun));
  // 勝率予測が消えたこと
  await p.evaluate(() => openSheet(forecastSheet)); await p.waitForTimeout(500);
  const fc = await p.evaluate(() => ({ txt: document.querySelector('#sheet-root .sheet').textContent, pred: !!document.querySelector('.pred') }));
  t(!/勝率/.test(fc.txt) && !fc.pred, 'no win rate in forecast');
  await p.evaluate(() => openSheet(bossCheckSheet)); await p.waitForTimeout(400);
  t(!(await p.evaluate(() => /勝率|予想/.test(document.querySelector('#sheet-root .sheet').textContent))), 'no win rate in boss check');
  t(!(await p.evaluate(() => typeof predict !== 'undefined' || document.documentElement.innerHTML.includes('勝率'))), 'no 勝率 anywhere');
  fs.writeFileSync('tour/sky_list.json', JSON.stringify(shots));
  console.log('ok', ok, 'bad', bad); console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
