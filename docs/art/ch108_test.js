// ch108: まだ行けない土地の引き継ぎの子も、すぐ使える
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  NG', m); } };
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.route('**/phaser*.js', r => r.fulfill({ path: path.resolve(__dirname, 'ph/package/dist/phaser.min.js') }));
    await p.route('http://x/**', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html }));
    await p.addInitScript(l => localStorage.setItem('impossible-dungeon-lang', l), lang);
    await p.goto('http://x/'); await p.waitForTimeout(700);
    // 最初は行けない土地（竜の巣など）の罠とモンスターを引き継ぐ
    const pre = await p.evaluate(() => {
      const start = E.START_POOL1.slice(0, 4), closed = E.PLACES.find(pl => !start.includes(pl.id) && Object.keys(E.MONSTERS).some(k => E.MONSTERS[k].place === pl.id) && Object.keys(E.TRAPS).some(k => E.TRAPS[k].place === pl.id));
      const mon = Object.keys(E.MONSTERS).find(k => E.MONSTERS[k].place === closed.id), trap = Object.keys(E.TRAPS).find(k => E.TRAPS[k].place === closed.id);
      const m = loadMeta(); m.runs = 1; m.tutorial = true; m.goalsDone = true; m.nextStart = start;
      m.heir = [{ id: 901, kind: 'mon', type: mon, trait: null, book: null }, { id: 902, kind: 'trap', type: trap, trait: null, book: null }]; saveMeta(m);
      return { place: closed.id, mon, trap };
    });
    await p.click('[data-a=tNew]'); await p.waitForTimeout(800);
    const r = await p.evaluate(pre => {
      talkQ = []; renderTalk(); if (TUT.on) { TUT.on = false; clearInterval(TUT.timer); } document.querySelector('#tut-root').innerHTML = ''; closeSheet();
      const hs = G.items.filter(it => it.heir), mon = hs.find(i => i.type === pre.mon), trap = hs.find(i => i.type === pre.trap);
      const placeOpen = E.isOpen(G, E.PLACES.find(pl => pl.id === pre.place));
      const r0 = G.rooms[0]; if (r0.mon != null) E.unplace(G, r0.mon); r0.traps.slice().forEach(t => E.unplace(G, t));
      const okMon = E.place(G, mon.id, 0), okTrap = E.place(G, trap.id, 0, 0);
      return { n: hs.length, sleep: hs.some(i => i.sleep), placeOpen, okMon, okTrap, inRoom: E.roomOf(G, mon.id) === 0 && E.roomOf(G, trap.id) === 0, bag: bagCount() };
    }, pre);
    ok(r.n === 2 && !r.placeOpen, lang + ' heirs from closed land ' + JSON.stringify(r));
    ok(!r.sleep, lang + ' not asleep');
    ok(r.okMon && r.okTrap && r.inRoom, lang + ' can be placed');
    // 倉庫の画面に「眠っている」が出ない
    await p.evaluate(() => { save(); goHome(); });
    ok(await p.evaluate(() => !/眠っている|Asleep/.test(document.body.innerText)), lang + ' no asleep text');
    // 古いセーブで眠っていた子も、読み込むと起きる
    const old = await p.evaluate(() => { const s = JSON.parse(localStorage.getItem(SAVE_KEY)); s.items.forEach(it => { if (it.heir) { it.sleep = true; } }); localStorage.setItem(SAVE_KEY, JSON.stringify(s)); const g = load(); return g.items.filter(it => it.sleep).length; });
    ok(old === 0, lang + ' old save wakes ' + old);
    // 引き継ぎの画面の説明
    const help = await p.evaluate(() => { flow.helpTab = 'sys'; return document.documentElement.innerHTML.includes('Will sleep') || document.documentElement.innerHTML.includes('>眠る<'); });
    ok(!help, lang + ' no will-sleep tag');
    ok(errs.length === 0, lang + ' errors ' + errs.join('|'));
  }
  await b.close(); console.log(`ch108: ${pass} pass, ${fail} fail`);
})();
