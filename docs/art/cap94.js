// ch94 図の素材：歩きの絵（JSON）と、地上を歩くパーティのスロー連続撮影（変更前・変更後）
// node cap94.js <変更前 index.html> <変更後 index.html> <out dir>   （scratchpad から実行）
const { chromium } = require('playwright'); const fs = require('fs');
const [PRE, POST, OUT] = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
const KEYS = ['warrior', 'thief', 'mage', 'priest', 'knight', 'ninja', 'dancer', 'mm_trap'];
(async () => {
  const b = await chromium.launch(); const dump = {};
  for (const [tag, f] of [['pre', PRE], ['post', POST]]) {
    const html = fs.readFileSync(f, 'utf8');
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    await p.addInitScript(() => { let x = 7; Math.random = () => { x = (x * 16807) % 2147483647; return x / 2147483647; }; if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', 'ja'); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {}, tips: {} })); } });
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(700);
    dump[tag] = await p.evaluate(K => { const o = { pal: SP_PAL }; K.forEach(k => { o[k] = [0, 1, 2, 3].map(i => SPR16[k + i] || null); }); return o; }, KEYS);
    await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
    await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); TUT.on = false; clearInterval(TUT.timer); $('#tut-root').innerHTML = ''; const m = loadMeta(); m.tips = {}; TIPS.forEach(t => { m.tips[t.id] = 1; }); saveMeta(m); });
    await p.evaluate(() => { $('[data-a=raid]').click(); }); await p.waitForTimeout(150);
    for (let i = 0; i < 60; i++) { const x = await p.evaluate(() => bt.actors[0] && bt.actors[0].moving ? bt.actors[0].spr.x : 999); if (x < 175) break; await p.waitForTimeout(50); }
    await p.evaluate(() => { bt.sc.tweens.timeScale = 0.15; bt.free = true; bt.actors[0].key = 'warrior'; window.__ai = 0; }); // 図では足のある戦士にする（絵だけ）
    await p.waitForTimeout(300);
    for (let k = 0; k < 8; k++) {
      await p.evaluate(() => { window.__ai = window.__ai != null ? window.__ai : Math.max(0, bt.actors.findIndex(a => /#([^#.])#([^#.])#/.test(SPR16[a.key + '0'][14]))); bt.sc.cameras.main.centerOn(bt.actors[window.__ai].spr.x - 8, GROUND - 30); }); await p.waitForTimeout(40);
      const clip = await p.evaluate(() => { const a = bt.actors[window.__ai], cam = bt.sc.cameras.main; const cv = document.querySelector('#stage canvas'), c = cv.getBoundingClientRect(), z = cam.zoom * c.width / cv.width, wv = cam.worldView; return { x: c.left + (a.spr.x - 22 - wv.x) * z, y: c.top + (GROUND - 22 - wv.y) * z, width: 44 * z, height: 26 * z, ax: a.spr.x, key: a.key }; });
      console.log(tag, k, Math.round(clip.ax), clip.key); delete clip.ax; delete clip.key;
      await p.screenshot({ path: `${OUT}/${tag}_${k}.png`, clip });
      await p.waitForTimeout(120);
    }
    await ctx.close();
  }
  fs.writeFileSync(`${OUT}/frames.json`, JSON.stringify(dump));
  await b.close(); console.log('ok');
})();
