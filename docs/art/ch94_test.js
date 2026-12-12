// ch94 のテスト：冒険者・商人の歩き方（足を開く絵・体が上がる絵、歩いた距離で足を出す）
// node ch94_test.js [index.html]   （scratchpad から実行：ph/package/dist/phaser.min.js を使う）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const html = fs.readFileSync(FILE, 'utf8');
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {}, tips: {} })); } }, lang);
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(700);
    // ---- 1. 絵 ----
    const fr = await p.evaluate(() => {
      buildWalkFrames();
      const keys = [...Object.keys(E.CLASSES), ...Object.values(MERCH).map(m => m.spr)];
      return keys.map(k => { const r0 = SPR16[k + '0'], a = SPR16[k + '2'], c = SPR16[k + '3']; if (!a || !c) return { k, miss: true };
        const legs = /#([^#.])#([^#.])#/.test(r0[14]);
        return { k, size: a.length === 17 && c.length === 17 && a.every(x => x.length === 16) && c.every(x => x.length === 16), shadow: a[16] === r0[15] && c[16] === r0[15],
          feetA: a[15] !== r0[15] && /[^.#]/.test(a[15]) || !legs, feetC: c[15] === r0[14], up: c[0] === r0[0] && c[13] === r0[13] && c[14] === r0[13],
          spread: !legs || a[15] !== r0[14], body: a.slice(1, 15).join() === r0.slice(0, 14).join(), legs, tex: !!bt.sc.textures.exists(k + '2') && !!bt.sc.textures.exists(k + '3w') }; });
    });
    ok(fr.length >= 43 && fr.every(f => !f.miss), lang + ' walk frames for all classes and merchants ' + fr.filter(f => f.miss).map(f => f.k));
    ['size', 'shadow', 'feetA', 'feetC', 'up', 'spread', 'body', 'tex'].forEach(t => ok(fr.every(f => f.miss || f[t]), lang + ' frames: ' + t + ' ' + fr.filter(f => !f.miss && !f[t]).map(f => f.k)));
    ok(fr.filter(f => f.legs).length >= 28, lang + ' most classes step with their legs ' + fr.filter(f => f.legs).length);
    // ---- 2. 襲来：地上を歩くとき ----
    await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
    await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); TUT.on = false; clearInterval(TUT.timer); $('#tut-root').innerHTML = ''; const m = loadMeta(); m.tips = {}; TIPS.forEach(t => { m.tips[t.id] = 1; }); saveMeta(m); });
    await p.evaluate(() => { $('[data-a=raid]').click(); }); await p.waitForTimeout(250);
    const smp = [];
    for (let i = 0; i < 40; i++) {
      smp.push(await p.evaluate(() => bt && bt.mode === 'battle' && bt.actors.length ? bt.actors.map(a => ({ x: a.spr.x, y: a.spr.y, key: a.spr.texture.key, base: a.key, mv: !!a.moving, cl: !!a.climb, h: a.spr.height, dead: a.dead })) : null));
      await p.waitForTimeout(45);
    }
    const all = smp.filter(Boolean).flat();
    const mv = all.filter(s => s.mv && !s.cl && !s.dead), st = all.filter(s => !s.mv && !s.cl && !s.dead);
    ok(mv.length > 10, lang + ' samples while walking ' + mv.length);
    ok(mv.every(s => /[23]w?$/.test(s.key.slice(s.base.length))), lang + ' walking uses step frames ' + [...new Set(mv.map(s => s.key))].slice(0, 6));
    ok(new Set(mv.map(s => s.key.slice(-1))).size === 2, lang + ' both step frames shown');
    const sf = x => (Math.floor(Math.abs(x) / 5) % 2 ? 3 : 2), match = mv.filter(s => s.key.replace(/w$/, '').endsWith(String(sf(s.x)))).length;
    ok(match >= mv.length * 0.9, lang + ' step follows the distance walked ' + match + '/' + mv.length);
    ok(!all.some(s => s.key === s.base + '1'), lang + ' old sinking frame never used for walking');
    ok(st.every(s => s.key.replace(/w$/, '') === s.base + '0' || s.key === 'tomb'), lang + ' standing still uses the stand frame');
    // HPバーは歩いても上下しない（17行の絵でも16で計算）
    const bars = await p.evaluate(() => { const a = bt.actors[0]; return [actH(a), actH(bt.monList[0] || { isMon: true, spr: { height: 20 } })]; });
    ok(bars[0] === 16 && bars[1] > 0, lang + ' bar height fixed for adventurers ' + bars);
    await p.evaluate(() => { bt.skipping = true; flushPending(); });
    for (let i = 0; i < 60; i++) { if (await p.evaluate(() => bt.done)) break; await p.waitForTimeout(100); }
    // ---- 3. 商人が歩いてくる ----
    await p.evaluate(() => { try { goHome(); } catch (e) {} talkQ = []; renderTalk(); closeSheet(); G.merchant = { key: `${G.cycle}-${G.day}`, here: true, type: 'trap' }; flow.merchArrived = null; save(); goHome(); });
    const ms = [];
    for (let i = 0; i < 25; i++) { ms.push(await p.evaluate(() => bt.merch ? { key: bt.merch.s.texture.key, walking: bt.merch.walking, x: bt.merch.s.x } : null)); await p.waitForTimeout(60); }
    const mw = ms.filter(q => q && q.walking);
    ok(mw.length > 5 && mw.every(q => /[23]$/.test(q.key)) && new Set(mw.map(q => q.key)).size === 2, lang + ' merchant steps while walking ' + [...new Set(mw.map(q => q.key))]);
    ok(errs.length === 0, lang + ' no errors ' + errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  await b.close();
  console.log(`ch94: ${pass}/${pass + fail}`);
  process.exit(fail ? 1 : 0);
})();
