// ch93 のテスト：戦闘の演出（モンスター6系統の攻撃・登場・待機、罠の予兆・待機・決めポーズ、当たりの火花）
// node ch93_test.js [index.html]   （scratchpad から実行：ph/package/dist/phaser.min.js を使う）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const SHOT = process.env.SHOT || 'tour93';
fs.mkdirSync(SHOT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const html = fs.readFileSync(FILE, 'utf8');
const STYLES = ['swing', 'bounce', 'pounce', 'swoop', 'stomp', 'cast', 'breath'];
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {}, tips: {} })); } }, lang);
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(700);
    // ---- 1. 系統の割りふり・絵 ----
    const sty = await p.evaluate(() => { const c = {}; Object.keys(E.MONSTERS).forEach(k => { const s = monStyle(k); c[s] = (c[s] || 0) + 1; }); return { c, n: Object.keys(E.MONSTERS).length, fly: Object.keys(E.MONSTERS).filter(k => E.MONSTERS[k].fly && !['swoop', 'cast', 'breath'].includes(monStyle(k))) }; });
    ok(Object.values(sty.c).reduce((a, x) => a + x, 0) === sty.n, lang + ' every monster has a style');
    STYLES.forEach(s => ok((sty.c[s] || 0) >= 5, lang + ' style used by 5+ monsters: ' + s + ' ' + sty.c[s]));
    ok(sty.fly.length === 0, lang + ' flying monsters fly/cast/breathe ' + sty.fly);
    await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
    await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); TUT.on = false; clearInterval(TUT.timer); $('#tut-root').innerHTML = ''; const m = loadMeta(); m.tips = {}; TIPS.forEach(t => { m.tips[t.id] = 1; }); saveMeta(m); });
    const tex = await p.evaluate(() => ['hitspk', 'slash', 'claw', 'dustp', 'star3', 'orb', 'ember'].filter(k => !bt.sc.textures.exists(k)));
    ok(tex.length === 0, lang + ' new textures exist ' + tex);
    // ---- 2. 部屋：スライム＋振り子・のこぎり ----
    await p.evaluate(() => {
      G.rooms.forEach((r, i) => { r.traps.slice().forEach(id => E.unplace(G, id)); if (r.mon != null) E.unplace(G, r.mon); });
      const mon = E.acquire(G, 'mon', 'slime', Math.random, false).item, bl = E.acquire(G, 'trap', 'blade', Math.random, false).item, sw = E.acquire(G, 'trap', 'saw', Math.random, false).item;
      mon.lv = bl.lv = sw.lv = 30;
      E.place(G, bl.id, 0); E.place(G, mon.id, 0);
      if (G.rooms[1]) E.place(G, sw.id, 1);
      save(); goHome();
    });
    await p.waitForTimeout(600);
    // 記録：作った絵・攻撃の動き
    await p.evaluate(() => {
      window.__img = {}; const oi = img; img = (k, ...a) => { window.__img[k] = (window.__img[k] || 0) + 1; return oi(k, ...a); };
      window.__atk = []; const oa = monAttack; monAttack = async (m, e) => { const t0 = performance.now(); await oa(m, e); window.__atk.push({ style: m.style, ms: performance.now() - t0, x: m.spr.x === m.bx, y: m.spr.y === m.by, sc: m.spr.scaleX === 1 && m.spr.scaleY === 1, busy: m.busy }); };
    });
    await p.evaluate(() => { $('[data-a=raid]').click(); }); await p.waitForTimeout(400);
    // 待機の動き（冒険者が地上を歩いている間）
    const idle = [];
    for (let i = 0; i < 12; i++) { idle.push(await p.evaluate(() => { const m = bt.monList[0], t = Object.values(bt.traps); return m ? { y: m.spr.y - m.by, sy: +m.spr.scaleY.toFixed(3), blade: t.filter(x => x.vis === 'blade').map(x => Math.round(x.spr.angle)), saw: t.filter(x => x.vis === 'saw').map(x => Math.round(x.spr.angle)) } : null; })); await p.waitForTimeout(110); }
    const iv = idle.filter(Boolean);
    ok(new Set(iv.map(q => q.y + ':' + q.sy)).size >= 2, lang + ' slime idles (hops/squashes) ' + JSON.stringify(iv.map(q => [q.y, q.sy])));
    ok(iv.every(q => q.y <= 0 && q.y >= -3), lang + ' slime stays near the floor');
    ok(new Set(iv.map(q => q.blade[0])).size >= 3 && iv.every(q => Math.abs(q.blade[0]) <= 8), lang + ' pendulum sways ' + iv.map(q => q.blade[0]));
    ok(!iv[0].saw.length || new Set(iv.map(q => q.saw[0])).size >= 4, lang + ' saw spins');
    if (lang === 'ja') { await p.evaluate(() => { bt.free = true; bt.sc.cameras.main.scrollY = floorY(0) - 70; }); await p.waitForTimeout(100); await p.screenshot({ path: `${SHOT}/idle.png`, clip: { x: 0, y: 0, width: 390, height: 360 } }); await p.evaluate(() => { bt.free = false; }); }
    // 戦いを最後まで（ふつうの速さ）
    let shots = 0;
    for (let i = 0; i < 160; i++) {
      const st = await p.evaluate(() => ({ done: !bt || bt.done || bt.mode !== 'battle', atk: window.__atk.length, spk: window.__img.hitspk || 0 }));
      if (st.done) break;
      if (lang === 'ja' && shots < 6 && (st.spk > shots * 2)) { await p.screenshot({ path: `${SHOT}/fight${shots}.png`, clip: { x: 0, y: 0, width: 390, height: 360 } }); shots++; }
      await p.waitForTimeout(150);
    }
    const rec = await p.evaluate(() => ({ img: window.__img, atk: window.__atk, done: bt.done }));
    ok(rec.done, lang + ' battle finished');
    ok((rec.img.hitspk || 0) > 0, lang + ' hit sparks shown ' + JSON.stringify(rec.img));
    ok((rec.img.spark || 0) + (rec.img.sparkle || 0) > 0, lang + ' trap tell glint / room wake ' + JSON.stringify(rec.img));
    ok(rec.atk.every(a => a.x && a.y && a.sc), lang + ' monster back in place after each attack ' + JSON.stringify(rec.atk.slice(0, 3)));
    // ---- 3. 6系統の攻撃を1つずつ（戦いのあと、同じ場面で） ----
    const per = await p.evaluate(async (S) => {
      const out = {}, m = bt.monList[0]; if (!m) return null;
      m.dead = false; m.spr.setVisible(true).setAlpha(1).setAngle(0); m.spr.x = m.bx; m.spr.y = m.by; m.busy = 0;
      bt.actors.forEach(a => { a.dead = false; }); bt.dir = 1;
      for (const s of S) {
        m.style = s; window.__img = {};
        const e = { hits: [0], hp: bt.actors.map(a => a.hp) };
        const t0 = performance.now(); await monAttack(m, e);
        out[s] = { ms: Math.round(performance.now() - t0), img: Object.keys(window.__img), back: m.spr.x === m.bx && m.spr.y === m.by && m.spr.scaleX === 1 && m.spr.angle === 0 && !m.busy };
      }
      return out;
    }, STYLES);
    ok(per, lang + ' per-style run');
    if (per) STYLES.forEach(s => {
      ok(per[s].back, lang + ' ' + s + ' returns to place');
      ok(per[s].ms > 150 && per[s].ms < 1100, lang + ' ' + s + ' takes a short time ' + per[s].ms);
    });
    if (per) {
      ok(per.swing.img.includes('slash') && per.swoop.img.includes('slash'), lang + ' swing/swoop slash ' + JSON.stringify(per.swing.img));
      ok(per.pounce.img.includes('claw'), lang + ' pounce claws');
      ok(per.stomp.img.includes('dustp') && per.bounce.img.includes('dustp'), lang + ' stomp/bounce dust');
      ok(per.cast.img.includes('orb'), lang + ' cast orb');
      ok(per.breath.img.includes('ember'), lang + ' breath embers');
    }
    // スキップ中は絵を作らない
    const sk = await p.evaluate(async () => { const m = bt.monList[0]; window.__img = {}; bt.skipping = true; m.style = 'stomp'; await monAttack(m, { hits: [0], hp: bt.actors.map(a => a.hp) }); idleLife(1e6); bt.skipping = false; return Object.keys(window.__img).length; });
    ok(sk === 0, lang + ' nothing drawn while skipping ' + sk);
    ok(errs.length === 0, lang + ' no errors ' + errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  await b.close();
  console.log(`ch93: ${pass}/${pass + fail}`);
  process.exit(fail ? 1 : 0);
})();
