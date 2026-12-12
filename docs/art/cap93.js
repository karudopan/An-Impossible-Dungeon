// ch93 図の素材：7系統の攻撃と罠（振り子）をスローで連続撮影する
// node cap93.js <index.html> <out dir>   （scratchpad から実行）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2], OUT = process.argv[3]; fs.mkdirSync(OUT, { recursive: true });
const html = fs.readFileSync(FILE, 'utf8');
const ROWS = [['swing', 'goblin'], ['bounce', 'slime'], ['pounce', 'wolf'], ['swoop', 'bat'], ['stomp', 'golem'], ['cast', 'witch'], ['breath', 'salamander']];
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  await p.addInitScript(() => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', 'ja'); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {}, tips: {} })); } });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); TUT.on = false; clearInterval(TUT.timer); $('#tut-root').innerHTML = ''; const m = loadMeta(); m.tips = {}; TIPS.forEach(t => { m.tips[t.id] = 1; }); saveMeta(m); });
  await p.evaluate(() => {
    G.rooms.forEach(r => { r.traps.slice().forEach(id => E.unplace(G, id)); if (r.mon != null) E.unplace(G, r.mon); });
    const mon = E.acquire(G, 'mon', 'slime', Math.random, false).item, bl = E.acquire(G, 'trap', 'blade', Math.random, false).item;
    mon.lv = 1; bl.lv = 1; E.place(G, bl.id, 0); E.place(G, mon.id, 0); save(); goHome();
  });
  await p.waitForTimeout(500);
  await p.evaluate(() => { $('[data-a=raid]').click(); }); await p.waitForTimeout(300);
  await p.evaluate(() => { bt.skipping = true; flushPending(); }); // 戦いは一気に進める
  for (let i = 0; i < 60; i++) { if (await p.evaluate(() => bt.done)) break; await p.waitForTimeout(100); }
  await p.evaluate(() => { closeSheet(); const r = document.querySelector('#sheet-root'); if (r) r.innerHTML = ''; bt.skipping = false; bt.free = true; bt.slow = 0.09; document.querySelectorAll('.banner, .combo-pop').forEach(e => e.remove()); const st = document.createElement('style'); st.textContent = '.banner{display:none!important}'; document.head.appendChild(st); });
  const setup = (type, style) => p.evaluate(([type, style]) => {
    const m = bt.monList[0]; m.type = type; m.key = monTex(type); m.style = style; m.dead = false; m.busy = 0;
    m.spr.setTexture(m.key + '0').setVisible(true).setAlpha(1).setAngle(0).setScale(1); m.by = floorY(0) + (E.MONSTERS[type].fly ? -3 : 0); m.spr.x = m.bx; m.spr.y = m.by;
    bt.dir = 1; bt.order = null;
    bt.actors.forEach((a, k) => { a.dead = false; a.hp = a.maxhp; a.st = ''; a.spr.setTexture(a.key + '0').setVisible(true).setAlpha(1).setFlipX(false); a.spr.x = m.bx - 18 - k * 15; a.spr.y = floorY(0); });
    const cam = bt.sc.cameras.main; cam.centerOn(m.bx - 20, floorY(0) - 16);
    const cv = document.querySelector('#stage canvas'), c = cv.getBoundingClientRect(), wv = cam.worldView, z = cam.zoom * c.width / cv.width;
    const X = x => c.left + (x - wv.x) * z, Y = y => c.top + (y - wv.y) * z;
    return { x: X(m.bx - 50), y: Y(floorY(0) - 34), width: 64 * z, height: 38 * z };
  }, [type, style]);
  const meta = {};
  for (const [style, type] of ROWS) {
    const clip = await setup(type, style); console.log(style, JSON.stringify(clip)); await p.waitForTimeout(250);
    await p.evaluate(() => { window.__done = false; monAttack(bt.monList[0], { hits: [0], hp: bt.actors.map(a => a.hp - 3) }).then(() => { window.__done = true; }); });
    let k = 0; const t0 = Date.now();
    while (k < 8 && Date.now() - t0 < 12000) { await p.screenshot({ path: `${OUT}/${style}_${k}.png`, clip }); k++; await p.waitForTimeout(330); if (await p.evaluate(() => window.__done)) break; }
    meta[style] = { type, n: k };
    for (let i = 0; i < 80 && !(await p.evaluate(() => window.__done)); i++) await p.waitForTimeout(150);
    await p.waitForTimeout(300);
  }
  // 罠：振り子の待機（ゆれ）と発動
  { const clip = await setup('slime', 'bounce'); await p.evaluate(() => { const m = bt.monList[0]; m.spr.setVisible(false); m.dead = true; const tr = Object.values(bt.traps)[0]; bt.sc.cameras.main.centerOn(tr.x - 10, floorY(0) - 18); bt.actors.forEach((a, k) => { a.spr.x = tr.x - 2 - k * 15; }); });
    const c2 = await p.evaluate(() => { const tr = Object.values(bt.traps)[0], cam = bt.sc.cameras.main, cv = document.querySelector('#stage canvas'), c = cv.getBoundingClientRect(), wv = cam.worldView, z = cam.zoom * c.width / cv.width; return { x: c.left + (tr.x - 36 - wv.x) * z, y: c.top + (floorY(0) - 48 - wv.y) * z, width: 64 * z, height: 50 * z }; });
    await p.waitForTimeout(300);
    await p.evaluate(() => { window.__done = false; const id = Object.keys(bt.traps)[0]; bt.slow = 0.12; window.__t0 = performance.now(); act({ type: 'trap', trapId: +id, hits: [0], hp: bt.actors.map((a, i) => i ? a.hp : 0), text: '' }).then(() => { window.__done = true; window.__dt = performance.now() - window.__t0; }, err => { window.__done = true; window.__err = String(err); }); });
    let k = 0; const t0 = Date.now();
    while (k < 8 && Date.now() - t0 < 9000) { await p.screenshot({ path: `${OUT}/trap_${k}.png`, clip: c2 }); k++; await p.waitForTimeout(300); if (await p.evaluate(() => window.__done)) break; }
    meta.trap = { type: "blade", n: k, info: await p.evaluate(() => [window.__dt, window.__err, bt.slow, bt.skipping]) };
  }
  fs.writeFileSync(`${OUT}/meta.json`, JSON.stringify(meta));
  console.log(JSON.stringify(meta));
  await b.close();
})();
