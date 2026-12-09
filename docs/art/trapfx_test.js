// 罠の揺れ・フラッシュが控えめになったか（実際の戦闘で記録）
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
  const p = await ctx.newPage();
  const errs = [];
  p.on('pageerror', e => errs.push('PE ' + e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 1; m.tips = { noStone: 1, m_mon: 1, m_trap: 1, m_explorer: 1, m_magic: 1, bagFull: 1, cards: 1, zkClaim: 1 }; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(50); }
  // 派手な罠を並べる：爆弾樽・雷・落石・氷・鏡
  await p.evaluate(() => {
    const want = ['barrel', 'bolt', 'rock', 'ice', 'mirror'];
    const ids = Object.keys(E.TRAPS).filter(k => want.includes(E.TRAPS[k].vis));
    const pick = want.map(v => ids.find(k => E.TRAPS[k].vis === v)).filter(Boolean);
    G.rooms.forEach(r => { r.trapSlots = 3; });
    let k = 0;
    for (const r of G.rooms.keys()) for (let s = 0; s < 3 && k < pick.length; s++, k++) { const it = E.acquire(G, 'trap', pick[k], 5, false); E.place(G, (it.item || it).id, r); }
    window._log = { shake: [], flash: [] };
    const cam0 = () => game.scene.getScene('dungeon').cameras.main;
    const P = Phaser.Cameras.Scene2D.Camera.prototype;
    const os = P.shake, of = P.flash;
    P.shake = function (d, i) { window._log.shake.push(+(typeof i === 'number' ? i : 0.05).toFixed(4)); return os.apply(this, arguments); };
    P.flash = function () { window._log.flash.push(+this.flashEffect.alpha.toFixed(2)); return of.apply(this, arguments); };
    window._traps = pick;
  });
  await p.evaluate(() => { const sp = E.makeDailyParty(G, Math.random); startBattle(sp, false); setSpeed(2); });
  await p.waitForFunction(() => bt && bt.done, null, { timeout: 60000 }).catch(() => {});
  const out = await p.evaluate(() => ({ traps: window._traps, log: window._log }));
  console.log(JSON.stringify(out));
  console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
