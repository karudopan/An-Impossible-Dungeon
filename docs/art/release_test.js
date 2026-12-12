// 公開用ビルド（release/web）が外部通信なしで動くか。itch.io と同じく iframe の中でも確かめる
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const DIR = '/home/user/An-Impossible-Dungeon/release/web';
const TYPES = { html: 'text/html', js: 'application/javascript', woff2: 'font/woff2' };
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  NG', m); } };
(async () => {
  const b = await chromium.launch();
  for (const [name, vp, frame] of [['phone', { width: 390, height: 844 }, false], ['pc-iframe', { width: 1280, height: 800 }, true], ['land', { width: 844, height: 390 }, false]]) {
    const ctx = await b.newContext({ viewport: vp }); const p = await ctx.newPage();
    const errs = [], external = [];
    p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await ctx.route('**/*', r => {
      const u = new URL(r.request().url());
      if (u.host === 'game.test') { const f = path.join(DIR, decodeURIComponent(u.pathname === '/' ? '/index.html' : u.pathname)); if (fs.existsSync(f)) return r.fulfill({ path: f, contentType: TYPES[f.split('.').pop()] || 'application/octet-stream' }); return r.fulfill({ status: 404 }); }
      if (u.host === 'host.test') return r.fulfill({ contentType: 'text/html', body: '<!doctype html><body style="margin:0;background:#000"><iframe src="http://game.test/index.html" style="border:0;width:960px;height:600px" allow="autoplay; fullscreen"></iframe></body>' });
      external.push(u.href); return r.abort();
    });
    await p.goto(frame ? 'http://host.test/' : 'http://game.test/'); await p.waitForTimeout(1500);
    const f = frame ? p.frames().find(x => x.url().includes('game.test')) : p.mainFrame();
    ok(!!f, name + ' frame');
    const r = await f.evaluate(async () => { await document.fonts.ready; return { phaser: typeof Phaser !== 'undefined' && Phaser.VERSION, font: document.fonts.check('16px DotGothic16'), title: !!document.querySelector('#title-root .title'), doctype: document.compatMode }; });
    ok(r.phaser === '3.80.1', name + ' phaser bundled ' + r.phaser);
    ok(r.font, name + ' font bundled');
    ok(r.title && r.doctype === 'CSS1Compat', name + ' title + standards mode ' + JSON.stringify(r));
    await f.click('[data-a=tNew]'); await p.waitForTimeout(600);
    for (let i = 0; i < 40; i++) { const t = await f.$('#talk-root [data-a=talkNext]'); if (!t) break; await t.click(); await p.waitForTimeout(120); }
    const g = await f.evaluate(() => ({ day: G.day, canvas: !!document.querySelector('#stage canvas'), saved: !!localStorage.getItem('impossible-dungeon-v1') }));
    ok(g.day === 1 && g.canvas && g.saved, name + ' game starts, canvas, save works ' + JSON.stringify(g));
    await p.screenshot({ path: `release_${name}.png` });
    ok(external.length === 0, name + ' no external requests ' + external.slice(0, 3).join(' '));
    ok(errs.length === 0, name + ' no errors ' + errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  await b.close();
  console.log(`release: ${pass} pass, ${fail} fail`);
})();
