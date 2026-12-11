// ch86 画面のテスト：新しい10職（絵・説明・予告・戦闘・巫女の復活）と新しい7イベントの画面
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const NEW = ['alchemist', 'warder', 'gladiator', 'tamer', 'guardian', 'hexer', 'spellblade', 'assassin', 'miko', 'jester'];
const EVS = ['fortune', 'arena', 'lab', 'beast', 'festival', 'shrine', 'bookstall'];
fs.mkdirSync('tour86', { recursive: true });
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
    // ---- 1. 絵・説明 ----
    const sp = await p.evaluate(NEW => NEW.map(k => ({ k, s0: SPR16[k + '0'], s1: SPR16[k + '1'] })), NEW);
    sp.forEach(x => ok(x.s0 && x.s1 && x.s0.length === 16 && x.s1.length === 16 && x.s0.every(r => r.length === 16), lang + ' sprite 16x16 ' + x.k));
    // ch90：職業の一覧は遊び方から冒険者図鑑へ移った。全部に出会った記録にして、図鑑に名前と出てくる時期が出ることを確かめる
    await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); const m = advMeta(); Object.keys(E.CLASSES).forEach(k => { m.adv[k] = 1; m.advv[k] = 1; }); saveMeta(m); flow.zkKind = 'adv'; flow.zkSel = null; openSheet(zukanSheet); });
    await p.waitForTimeout(300);
    const help = await p.evaluate(() => document.querySelector('.sheet').innerText);
    const names = await p.evaluate(NEW => NEW.map(k => E.CLASSES[k].name), NEW);
    names.forEach(n => ok(help.includes(n), lang + ' adventurer records list ' + n));
    await p.evaluate(() => { flow.zkSel = 'alchemist'; renderSheet(); });
    await p.waitForTimeout(200);
    const det = await p.evaluate(() => document.querySelector('.sheet').innerText);
    ok(lang === 'ja' ? /\d+周目（\d+日目）から/.test(det) : /From cycle \d+ \(day \d+\)/.test(det), lang + ' records appearance line');
    await p.evaluate(() => { flow.zkSel = null; renderSheet(); const t = [...document.querySelectorAll('.sheet .zk2')].find(x => x.innerText.includes(E.CLASSES.miko.name)); if (t) t.scrollIntoView(); });
    await p.waitForTimeout(200); await p.screenshot({ path: `tour86/${lang}_help.png` });
    // ---- 2. 予告 ----
    for (const grp of [NEW.slice(0, 5), NEW.slice(5)]) {
      await p.evaluate(grp => { closeSheet(); G.forecast.members = grp.map(k => ({ cls: k, lv: 10 })); G.forecast.revealed = true; refreshHome(); openSheet(forecastSheet); }, grp);
      await p.waitForTimeout(300);
      const fc = await p.evaluate(() => document.querySelector('.sheet').innerText);
      grp.forEach(k => ok(fc.includes(names[NEW.indexOf(k)]), lang + ' forecast shows ' + k));
      ok(!/undefined|NaN/.test(fc), lang + ' forecast text ok');
      if (grp[0] === 'alchemist') await p.screenshot({ path: `tour86/${lang}_forecast.png` });
    }
    // ---- 3. 戦闘：全職で最後まで ----
    for (const grp of [NEW.slice(0, 5), NEW.slice(5)]) {
      const r2 = await p.evaluate(async grp => {
        closeSheet();
        while (G.rooms.length < 3) G.rooms.push({ traps: [], trapSlots: 2, mon: null, type: 'basic' });
        G.rooms.forEach(rm => { [...rm.traps].forEach(id => E.unplace(G, id)); if (rm.mon != null) E.unplace(G, rm.mon); });
        const mk = (kind, type, lv) => { const it = { id: G.nextId++, kind, type, lv, exp: 0, trait: null }; G.items.push(it); return it.id; };
        E.place(G, mk('trap', 'poison', 3), 0); E.place(G, mk('mon', 'banshee', 4), 0); E.place(G, mk('trap', 'arrow', 3), 1); E.place(G, mk('mon', 'golem', 5), 1);
        startBattle(grp.map(k => ({ cls: k, lv: 14 })), false);
        await new Promise(r => setTimeout(r, 900));
        const keys = bt.actors.map(a => a.spr.texture.key);
        bt.skipping = true; bt.speed = 3;
        await new Promise(done => { const t0 = Date.now(); const f = () => (!bt || bt.done || Date.now() - t0 > 30000) ? done() : setTimeout(f, 100); f(); });
        return { keys, done: bt.done, texts: bt.res.events.map(e => e.text) };
      }, grp);
      ok(r2.done, lang + ' battle finished ' + grp.join(','));
      ok(grp.every(k => r2.keys.some(x => x.startsWith(k))), lang + ' actors use new sprites ' + r2.keys.join(','));
      ok(r2.texts.every(t => !/undefined|NaN/.test(t)), lang + ' battle text ok');
      if (grp[0] === 'alchemist') await p.screenshot({ path: `tour86/${lang}_battle_a.png` });
      await p.evaluate(() => { try { closeSheet(); } catch (e) {} if (typeof goHome === 'function') goHome(); });
      await p.waitForTimeout(500);
    }
    // ---- 4. 巫女の復活：倒れた魔法使いが起き上がる ----
    const rv = await p.evaluate(async () => {
      talkQ = []; renderTalk(); closeSheet();
      while (G.rooms.length < 4) G.rooms.push({ traps: [], trapSlots: 2, mon: null, type: 'basic' });
      G.rooms.forEach(rm => { [...rm.traps].forEach(id => E.unplace(G, id)); if (rm.mon != null) E.unplace(G, rm.mon); rm.type = 'basic'; rm.trapSlots = Math.max(rm.trapSlots, 2); });
      const fr = Object.keys(E.TRAPS).find(k => { const t = E.TRAPS[k]; return t.target === 'front' && !t.percent && !t.undetectable && !t.swap && !t.pull && !t.ok; });
      const mk = (type, lv) => { const it = { id: G.nextId++, kind: 'trap', type, lv, exp: 0, trait: null }; G.items.push(it); return it.id; };
      E.place(G, mk(fr, 20), 0); E.place(G, mk(fr, 20), 0);
      startBattle([{ cls: 'mage', lv: 1 }, { cls: 'miko', lv: 40 }, { cls: 'guardian', lv: 40 }], false);
      bt.speed = 2;
      let wasDead = false, back = false, shot = false;
      await new Promise(done => {
        const t0 = Date.now();
        const f = () => {
          if (!bt || bt.done || Date.now() - t0 > 150000) return done();
          const m = bt.actors.find(a => a.cls === 'mage' || (a.key || '').startsWith('mage'));
          if (m) { if (m.dead) wasDead = true; else if (wasDead) back = true; }
          setTimeout(f, 50);
        };
        f();
      });
      const revEv = bt.res.events.filter(e => e.revive != null);
      return { fr, wasDead, back, n: revEv.length, done: bt.done };
    });
    ok(rv.done, lang + ' miko battle finished (' + rv.fr + ')');
    ok(rv.n === 1, lang + ' miko revive event once ' + rv.n);
    ok(rv.wasDead && rv.back, lang + ' fallen mage stood back up on screen ' + rv.wasDead + ' ' + rv.back);
    await p.evaluate(() => { try { closeSheet(); } catch (e) {} if (typeof goHome === 'function') goHome(); });
    await p.waitForTimeout(500);
    // ---- 5. 新しいイベントの画面 ----
    for (const id of EVS) {
      const st = await p.evaluate(id => {
        talkQ = []; renderTalk(); closeSheet(); TUT.on = false; clearInterval(TUT.timer); $('#tut-root').innerHTML = '';
        G.gold = 9999;
        if (!G.items.some(it => it.kind === 'mon' && E.roomOf(G, it.id) >= 0)) { const it = { id: G.nextId++, kind: 'mon', type: 'slime', lv: 3, exp: 0, trait: null }; G.items.push(it); E.place(G, it.id, 0); }
        const d = EVENTS[id]; const cond = d.cond ? d.cond() : true;
        G.ev = { key: `${G.cycle}-${G.day}`, id, data: d.setup ? d.setup() : null };
        openSheet(eventSheet);
        const sh = document.querySelector('.sheet');
        return { cond, text: sh.innerText, imgs: sh.querySelectorAll('.ev-scene .ev-sp').length, btns: [...sh.querySelectorAll('[data-a=evPick]')].map(x => x.disabled) };
      }, id);
      ok(st.cond, lang + ' ' + id + ' cond true');
      ok(st.imgs >= 1, lang + ' ' + id + ' scene sprites ' + st.imgs);
      ok(st.btns.length >= 2 && st.btns.some(x => !x), lang + ' ' + id + ' choices ' + st.btns.join(','));
      ok(!/undefined|NaN|\[object|function/.test(st.text), lang + ' ' + id + ' text ok');
      await p.waitForTimeout(250);
      await p.screenshot({ path: `tour86/${lang}_ev_${id}.png` });
      await p.click('.sheet [data-a=evPick]:not([disabled])');
      await p.waitForTimeout(300);
      const res = await p.evaluate(() => ({ res: !!G.ev.res, text: document.querySelector('.sheet').innerText }));
      ok(res.res, lang + ' ' + id + ' picked');
      ok(!/undefined|NaN|\[object/.test(res.text), lang + ' ' + id + ' result text ok');
      if (id === 'bookstall' || id === 'arena') await p.screenshot({ path: `tour86/${lang}_ev_${id}_res.png` });
    }
    ok(errs.length === 0, lang + ' no errors ' + errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  console.log(`${pass}/${pass + fail}`);
  await b.close();
})();
