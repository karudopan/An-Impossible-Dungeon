// ch111: 100日・200日から始めて引き継ぐと、同じ子が二重になって無限に増えていた → 節目にもういる子は連れて来ない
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
    await p.click('[data-a=tNew]'); await p.waitForTimeout(600);
    const r = await p.evaluate(() => {
      const quiet = () => { talkQ = []; renderTalk(); if (TUT.on) { TUT.on = false; clearInterval(TUT.timer); } document.querySelector('#tut-root').innerHTML = ''; closeSheet(); };
      quiet();
      // 100日を越えたダンジョン：モンスターと罠を10ずつ持っている
      const m0 = loadMeta(); m0.tutorial = true; m0.goalsDone = true; m0.lv.heirMon = 299; m0.lv.heirTrap = 299; saveMeta(m0);
      ['slime', 'goblin', 'bat', 'golem', 'harpy'].forEach(t => { if (E.MONSTERS[t]) { E.acquire(G, 'mon', t, rng); E.acquire(G, 'mon', t, rng); } });
      ['arrow', 'pit', 'flame', 'blade', 'poison'].forEach(t => { if (E.TRAPS[t]) { E.acquire(G, 'trap', t, rng); E.acquire(G, 'trap', t, rng); } });
      G.cycle = E.STORY_CYCLE + 1; G.storyClear = true; G.cpSaved = 0; cpCheck();
      const base = loadCP()[100].items.length, uids = loadCP()[100].items.every(it => it.uid);
      // 何度も：全員を引き継ぎに選ぶ → 101日目から → 1体だけ新しく手に入れて → また全員を選ぶ
      const counts = []; let lastNew = null;
      for (let k = 0; k < 4; k++) {
        const m = loadMeta(); m.heir = G.items.map(it => ({ id: it.id, uid: it.uid || null, kind: it.kind, type: it.type, trait: it.trait || null, book: it.book || null })); saveMeta(m);
        restartFrom(100); quiet();
        counts.push(G.items.length);
        lastNew = E.acquire(G, 'mon', 'slime', rng);
      }
      // 古いデータ：個体番号のない引き継ぎでも、番号と種類で見分ける
      const cp = loadCP(); cp[100].items.forEach(it => delete it.uid); localStorage.setItem(CP_KEY, JSON.stringify(cp));
      restartFrom(100); quiet();
      const m2 = loadMeta(); m2.heir = G.items.map(it => ({ id: it.id, kind: it.kind, type: it.type, trait: null, book: null })); saveMeta(m2);
      restartFrom(100); quiet();
      const legacy = G.items.length;
      // 1日目から始めるときは、今までどおり全員連れて行ける
      const m3 = loadMeta(); m3.heir = G.items.map(it => ({ id: it.id, uid: it.uid || null, kind: it.kind, type: it.type, trait: null, book: null })); saveMeta(m3);
      const n3 = m3.heir.length; restart(); quiet();
      return { base, uids, counts, legacy, day1: G.items.filter(it => it.heir).length, n3 };
    });
    ok(r.uids, lang + ' items have uid');
    // k回目：節目の子（base）＋それまでの回で新しく手に入れた子（k体）だけ。前は毎回ほぼ倍に増えていた
    ok(r.counts.every((n, k) => n === r.base + k), lang + ' bounded (no infinite growth) ' + JSON.stringify(r));
    ok(r.legacy === r.base, lang + ' old data without uid also deduped ' + r.legacy + ' vs ' + r.base);
    ok(r.day1 === r.n3, lang + ' day-1 start still brings all heirs');
    ok(errs.length === 0, lang + ' errors ' + errs.join('|'));
  }
  await b.close(); console.log(`ch111: ${pass} pass, ${fail} fail`);
})();
