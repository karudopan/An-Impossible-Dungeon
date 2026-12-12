const { chromium, devices } = require('playwright'); const fs = require('fs'); const path = require('path');
const DOCS = '/home/user/An-Impossible-Dungeon/docs'; const T = { html: 'text/html', js: 'application/javascript', woff2: 'font/woff2', png: 'image/png' };
(async () => {
  const b = await chromium.launch(); let ok = 0, ng = 0; const chk = (c, m) => { c ? ok++ : (ng++, console.log('NG', m)); };
  for (const dev of ['phone', 'pc']) {
    const ctx = await b.newContext(dev === 'phone' ? { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true } : { viewport: { width: 1280, height: 800 } });
    const ext = [];
    await ctx.route('**/*', r => { const u = new URL(r.request().url()); if (u.host !== 'karudopan.github.io') { ext.push(u.href); return r.abort(); }
      let f = path.join(DOCS, u.pathname.replace('/An-Impossible-Dungeon', '')); if (f.endsWith('/')) f += 'index.html';
      return fs.existsSync(f) ? r.fulfill({ path: f, contentType: T[f.split('.').pop()] }) : r.fulfill({ status: 404 }); });
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto('https://karudopan.github.io/An-Impossible-Dungeon/'); await p.waitForURL('**/play/'); await p.waitForTimeout(2500);
    chk(/\/play\/$/.test(p.url()), 'redirect ' + p.url());
    await p.goto('https://karudopan.github.io/An-Impossible-Dungeon/play/?langpick'); await p.waitForTimeout(2000);
    chk(await p.evaluate(() => !!document.querySelector('.lang-pick') && typeof Phaser === 'object'), dev + ' language picker on first visit');
    await p.click('.lang-pick [data-lang=ja]'); await p.waitForTimeout(500);
    await p.click('[data-a=tNew]'); await p.waitForTimeout(800);
    chk(await p.evaluate(() => !!G && G.day === 1 && !!document.querySelector('#stage canvas')), dev + ' game started');
    chk(await p.evaluate(() => document.fonts.check('16px DotGothic16')), dev + ' font');
    chk(ext.length === 0, 'external ' + ext.join()); chk(errs.length === 0, 'errors ' + errs.join());
    await ctx.close();
  }
  await b.close(); console.log(`pages: ${ok} pass, ${ng} fail`);
})();
