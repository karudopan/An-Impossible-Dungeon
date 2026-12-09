// 初期化：メニューの入口の撮影
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  for (let n = 0; n < 40 && await p.$('[data-a=talkNext]'); n++) { await p.click('[data-a=talkNext]'); await p.waitForTimeout(50); }
  await p.evaluate(() => openSheet(menuSheet)); await p.waitForTimeout(400);
  await p.evaluate(() => $('[data-a=wipe]').scrollIntoView({ block: 'center' })); await p.waitForTimeout(200);
  await p.screenshot({ path: 'wipe_menu.png' });
  await b.close();
})();
