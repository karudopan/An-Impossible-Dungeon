// ch72 画面のテスト：罠を外しても位置が動かない・とどめのズームが倒れる冒険者を映す・新しい職の絵と説明
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const NEW = ['merchant', 'knight', 'berserker', 'herbalist', 'dancer', 'monk', 'sage', 'sapper', 'samurai', 'seer'];
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } }, lang);
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync(FILE, 'utf8');
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(700);
    await p.click('[data-a=tNew]'); await p.waitForTimeout(300); await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); });
    // ---- 1. 罠を外しても、残りの罠は同じ枠のまま ----
    const slots = async () => p.$$eval('.sheet [data-slot], .sheet .trap-slot', els => els.map(e => e.textContent.trim()));
    const r = await p.evaluate(() => {
      const room = G.rooms[0]; room.trapSlots = 3; [...room.traps].forEach(id => E.unplace(G, id)); delete room.tpos;
      const mk = type => { const it = { id: G.nextId++, kind: 'trap', type, lv: 1, exp: 0 }; G.items.push(it); return it.id; };
      const a = mk('spike'), c = mk('arrow'); E.place(G, a, 0); E.place(G, c, 0); E.unplace(G, a);
      refreshHome(); openSheet(roomSheet(0));
      return { a, c, layout: E.trapLayout(room) };
    });
    await p.waitForTimeout(300);
    ok(JSON.stringify(r.layout) === JSON.stringify([null, r.c, null]), lang + ' layout after removal ' + JSON.stringify(r.layout));
    // 部屋の画面：2つ目の枠に矢の罠、1つ目は空
    const rows = await p.evaluate(() => { const sh = document.querySelector('.sheet'); return sh ? sh.innerText : ''; });
    const arrowName = await p.evaluate(() => E.TRAPS.arrow.name);
    const lines = rows.split('\n').filter(x => x.trim());
    const iArrow = lines.findIndex(x => x.includes(arrowName)), iEmpty = lines.findIndex(x => /罠の空き枠|Empty trap slot/.test(x));
    ok(iArrow > 0 && iEmpty >= 0 && iEmpty < iArrow, lang + ' room sheet: empty slot 1, arrow in slot 2 ' + iEmpty + ' ' + iArrow);
    await p.screenshot({ path: `tour72/${lang}_room.png` });
    // 戦闘の絵でも2つ目の枠の位置
    const pos = await p.evaluate(async () => {
      closeSheet(); startBattle([{ cls: 'warrior', lv: 1 }], false); await new Promise(r => setTimeout(r, 500));
      const ks = Object.keys(bt.traps); const t = bt.traps[ks[0]]; const out = { n: ks.length, x: t && t.x };
      return out;
    });
    ok(pos.n >= 1, lang + ' trap drawn in battle');
    const xs = await p.evaluate(() => { const room = G.rooms[0]; return { slot: E.trapLayout(room).indexOf(room.traps[0]) }; });
    ok(xs.slot === 1, lang + ' trap stays in slot 2 for battle');
    await p.evaluate(() => { bt.skipping = true; });
    await p.waitForTimeout(1500);
    await p.evaluate(() => { try { closeSheet(); } catch (e) {} goHome && goHome(); });
    await p.waitForTimeout(600);
    // ---- 2. とどめのズーム：罠まで歩いてから倒れても、倒れる冒険者を映す ----
    for (const free of [false, true]) {
      const res = await p.evaluate(async free => {
        talkQ = []; renderTalk(); closeSheet();
        // 部屋1・2は空、部屋3の強い罠で倒れる
        G.rooms.forEach(rm => { [...rm.traps].forEach(id => E.unplace(G, id)); if (rm.mon != null) E.unplace(G, rm.mon); });
        while (G.rooms.length < 3) E.expand ? E.expand(G) : G.rooms.push({ traps: [], trapSlots: 2, mon: null, type: 'basic' });
        const it = { id: G.nextId++, kind: 'trap', type: 'spike', lv: 30, exp: 0 }; G.items.push(it); E.place(G, it.id, G.rooms.length - 1);
        startBattle([{ cls: 'mage', lv: 1 }], false);
        const samples = [];
        await new Promise(done => {
          const t0 = Date.now();
          const tick = () => {
            if (!bt || bt.mode !== 'battle') return done();
            if (free && !bt.focus && !bt.free && bt.idx >= 1) setCamFree(true);
            const F = bt.focus;
            if (F && F.a) { const cam = bt.sc.cameras.main; samples.push({ dx: cam.midPoint.x - F.a.spr.x, dy: cam.midPoint.y - (F.a.spr.y - 10), z: cam.zoom, free: bt.free }); }
            if (bt.done || Date.now() - t0 > 20000) return done();
            requestAnimationFrame(tick);
          };
          tick();
        });
        return { samples, done: bt.done, x: bt.actors[0] && bt.actors[0].spr.x, room: bt.room };
      }, free);
      const S = res.samples, tail = S.slice(-Math.max(3, Math.floor(S.length / 3)));
      ok(S.length > 5, lang + ` climax sampled free=${free} ${S.length}`);
      const worst = Math.max(...tail.map(s => Math.hypot(s.dx, s.dy)));
      ok(worst < 14, lang + ` camera on dying adventurer at the end of the kill (free=${free}) worst=${worst.toFixed(1)}`);
      ok(S.every(s => !s.free), lang + ` free camera released at the kill (free=${free})`);
      if (!free) await p.screenshot({ path: `tour72/${lang}_kill.png` });
      await p.waitForTimeout(800);
      await p.evaluate(() => { try { closeSheet(); } catch (e) {} if (typeof goHome === 'function') goHome(); });
      await p.waitForTimeout(500);
    }
    // ---- 3. 新しい職：絵・説明・戦闘 ----
    const sp = await p.evaluate(NEW => NEW.map(k => ({ k, s0: !!SPR16[k + '0'], s1: !!SPR16[k + '1'], tex: bt && bt.sc ? bt.sc.textures.exists(k + '0') : null })), NEW);
    sp.forEach(x => ok(x.s0 && x.s1, lang + ' sprite ' + x.k));
    // ch90：職業の一覧は遊び方から冒険者図鑑へ移った。全部に出会った記録にして、図鑑に名前と出てくる時期が出ることを確かめる
    await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); const m = advMeta(); Object.keys(E.CLASSES).forEach(k => { m.adv[k] = 1; m.advv[k] = 1; }); saveMeta(m); flow.zkKind = 'adv'; flow.zkSel = null; openSheet(zukanSheet); });
    await p.waitForTimeout(300);
    const help = await p.evaluate(() => document.querySelector('.sheet').innerText);
    const names = await p.evaluate(NEW => NEW.map(k => E.CLASSES[k].name), NEW);
    names.forEach(n => ok(help.includes(n), lang + ' adventurer records list ' + n));
    await p.evaluate(() => { flow.zkSel = 'knight'; renderSheet(); });
    await p.waitForTimeout(200);
    const det = await p.evaluate(() => document.querySelector('.sheet').innerText);
    ok(lang === 'ja' ? /\d+周目（\d+日目）から/.test(det) : /From cycle \d+ \(day \d+\)/.test(det), lang + ' records appearance line');
    await p.evaluate(() => { flow.zkSel = null; renderSheet(); const t = [...document.querySelectorAll('.sheet .zk2')].find(x => x.innerText.includes(E.CLASSES.seer.name)); if (t) t.scrollIntoView(); });
    await p.waitForTimeout(200); await p.screenshot({ path: `tour72/${lang}_help.png` });
    // 予告：新しい職のパーティー
    await p.evaluate(NEW => { closeSheet(); G.forecast.members = NEW.slice(0, 5).map(k => ({ cls: k, lv: 10 })); G.forecast.revealed = true; refreshHome(); openSheet(forecastSheet); }, NEW);
    await p.waitForTimeout(300);
    const fcText = await p.evaluate(() => document.querySelector('.sheet').innerText);
    names.slice(0, 5).forEach(n => ok(fcText.includes(n), lang + ' forecast shows ' + n));
    await p.screenshot({ path: `tour72/${lang}_forecast.png` });
    // 全職で戦闘を最後まで（絵が出る・エラーなし）
    for (const grp of [NEW.slice(0, 5), NEW.slice(5)]) {
      const r2 = await p.evaluate(async grp => {
        closeSheet();
        G.rooms.forEach(rm => { [...rm.traps].forEach(id => E.unplace(G, id)); if (rm.mon != null) E.unplace(G, rm.mon); });
        const mk = (kind, type, lv) => { const it = { id: G.nextId++, kind, type, lv, exp: 0, trait: null }; G.items.push(it); return it.id; };
        E.place(G, mk('trap', 'poison', 3), 0); E.place(G, mk('mon', 'banshee', 4), 0); E.place(G, mk('trap', 'arrow', 3), 1); E.place(G, mk('mon', 'golem', 5), 1);
        startBattle(grp.map(k => ({ cls: k, lv: 12 })), false);
        await new Promise(r => setTimeout(r, 900));
        const keys = bt.actors.map(a => a.spr.texture.key);
        bt.skipping = true; bt.speed = 3;
        await new Promise(done => { const t0 = Date.now(); const f = () => (!bt || bt.done || Date.now() - t0 > 30000) ? done() : setTimeout(f, 100); f(); });
        return { keys, done: bt.done, texts: bt.res.events.map(e => e.text) };
      }, grp);
      ok(r2.done, lang + ' battle finished ' + grp.join(','));
      ok(grp.every(k => r2.keys.some(x => x.startsWith(k))), lang + ' actors use new sprites ' + r2.keys.join(','));
      ok(r2.texts.every(t => !/undefined|NaN/.test(t)), lang + ' battle text ok');
      if (grp[0] === 'merchant') await p.screenshot({ path: `tour72/${lang}_battle_new.png` });
    }
    ok(errs.length === 0, lang + ' no errors ' + errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  console.log(`${pass}/${pass + fail}`);
  await b.close();
})();
