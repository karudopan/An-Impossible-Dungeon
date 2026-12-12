// ch69: 部屋の「全部外す」「強化」・一覧の「選んで売る」・強化画面・戦闘中のカメラ・揺れと光
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const html = fs.readFileSync(FILE, 'utf8');
(async () => {
  const b = await chromium.launch(); const out = {}, fails = [];
  const ok = (k, v) => { out[k] = v; if (!v) fails.push(k); };
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: false }); const p = await ctx.newPage();
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } }, lang);
    const errs = []; p.on('pageerror', e => errs.push('PE ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(600);
    await p.click('[data-a=tNew]'); await p.waitForTimeout(300);
    await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); G.gold = 5000;
      const mk = Object.keys(E.MONSTERS), tk = Object.keys(E.TRAPS);
      for (let i = 0; i < 3; i++) { G.rooms.push(JSON.parse(JSON.stringify(G.rooms[0]))); G.rooms[i + 1].traps = []; G.rooms[i + 1].mon = null; }
      for (let i = 0; i < 10; i++) E.acquire(G, 'mon', mk[(i * 7) % mk.length], rng, false);
      for (let i = 0; i < 12; i++) E.acquire(G, 'trap', tk[(i * 5) % tk.length], rng, false);
      E.autoPlace(G, E.guessParty(G), 60, []); refreshHome(); });
    const click = sel => p.evaluate(s => { const e = document.querySelector(s); if (!e) return false; e.click(); return true; }, sel);
    // ---- 部屋 ----
    await p.evaluate(() => openSheet(roomSheet(1))); await p.waitForTimeout(300);
    const r1 = await p.evaluate(() => ({ ids: [...G.rooms[1].traps, G.rooms[1].mon].filter(x => x != null), ups: document.querySelectorAll('#sheet-root .row [data-a=up]').length, acts: !!document.querySelector('.room-acts [data-a=roomClear]') && !!document.querySelector('.room-acts [data-a=upBulk][data-i="1"]') }));
    ok(lang + ' room has up buttons', r1.ups === r1.ids.length && r1.ids.length >= 2); ok(lang + ' room acts', r1.acts);
    const u1 = await p.evaluate(() => { const id = G.rooms[1].traps[0], it = E.getItem(G, id), lv = it.lv, g = G.gold; document.querySelector(`#sheet-root .row[data-row="${id}"] [data-a=up]`).click(); return { lv: E.getItem(G, id).lv - lv, paid: g - G.gold, still: sheetFn && sheetFn.room === 1 }; });
    ok(lang + ' room up +1', u1.lv === 1 && u1.paid > 0 && u1.still);
    await p.waitForTimeout(900); await p.screenshot({ path: `tour69/ui69_${lang}_room.png` });
    const ub = await p.evaluate(() => { const other = G.items.filter(it => E.roomOf(G, it.id) === 0).map(it => it.lv).join(); document.querySelector('.room-acts [data-a=upBulk]').click(); return { other: G.items.filter(it => E.roomOf(G, it.id) === 0).map(it => it.lv).join() === other, minLv: Math.min(...G.items.filter(it => E.roomOf(G, it.id) === 1).map(it => it.lv)) }; });
    ok(lang + ' room bulk only this room', ub.other && ub.minLv >= 2);
    const rc = await p.evaluate(() => { const n = [...G.rooms[1].traps, G.rooms[1].mon].filter(x => x != null).length, bag = bagCount(); document.querySelector('[data-a=roomClear]').click(); return { empty: !G.rooms[1].traps.length && G.rooms[1].mon == null, moved: bagCount() - bag === n, noActs: !document.querySelector('.room-acts') }; });
    ok(lang + ' room clear', rc.empty && rc.moved && rc.noActs);
    // ---- 一覧：選んで売る ----
    await p.evaluate(() => { closeSheet(); pkInit('trap', null); openSheet(pickerSheet); }); await p.waitForTimeout(300);
    ok(lang + ' picker chips wrap (no hidden)', await p.evaluate(() => { const c = document.querySelector('.pk-chips'); return c.scrollWidth <= c.clientWidth + 1; }));
    await click('[data-a=pkMulti]'); await p.waitForTimeout(150);
    ok(lang + ' multi bar', await p.evaluate(() => !!document.querySelector('.pk-multi') && !document.querySelector('.pk-detail:not(.pk-multi)')));
    const ids = await p.evaluate(() => { for (let k = 0; k < 3; k++) document.querySelectorAll('.pk-card')[k].click(); return flow.pk.picked; });
    ok(lang + ' picked 3', ids.length === 3);
    await p.screenshot({ path: `tour69/ui69_${lang}_multi.png` });
    const s1 = await p.evaluate(() => { const g = G.gold, n = G.items.length; document.querySelector('[data-a=pkMultiSell]').click(); return { ask: flow.pk.multiAsk, same: G.gold === g && G.items.length === n }; });
    ok(lang + ' sell asks first', s1.ask && s1.same);
    const s2 = await p.evaluate(ids => { const g = G.gold, val = ids.reduce((a, id) => a + E.sellValue(E.getItem(G, id)), 0); document.querySelector('[data-a=pkMultiSell]').click(); return { gold: G.gold - g === val, gone: ids.every(id => !E.getItem(G, id)) }; }, ids);
    ok(lang + ' sold 3', s2.gold && s2.gone);
    const pa = await p.evaluate(() => { document.querySelector('[data-a=pkPickAll]').click(); return flow.pk.picked.length === document.querySelectorAll('.pk-card').length; });
    ok(lang + ' pick all shown', pa);
    await click('[data-a=pkMulti]'); ok(lang + ' multi off', await p.evaluate(() => !flow.pk.multi && !document.querySelector('.pk-check')));
    // ---- 強化画面 ----
    await p.evaluate(() => { closeSheet(); listFilter.kind = 'all'; listFilter.upSt = 'all'; listFilter.sort = 'rank'; openSheet(upgradeSheet); }); await p.waitForTimeout(300);
    const up = await p.evaluate(() => ({ heads: [...document.querySelectorAll('h3.up-h')].map(h => h.textContent), rows: document.querySelectorAll('#sheet-root .row').length, n: G.items.length, sticky: getComputedStyle(document.querySelector('.up-head')).position }));
    ok(lang + ' up grouped by room', up.heads.length >= 2 && up.rows === up.n && up.sticky === 'sticky');
    await p.evaluate(() => { document.querySelector('[data-a=fUpSt][data-v=bag]').click(); });
    const ubag = await p.evaluate(() => ({ allBag: [...document.querySelectorAll('#sheet-root .row')].every(r => E.roomOf(G, +r.dataset.row) < 0), n: document.querySelectorAll('#sheet-root .row').length }));
    ok(lang + ' up filter bag', ubag.allBag && ubag.n > 0);
    const ubulk = await p.evaluate(() => { const placed = G.items.filter(it => E.roomOf(G, it.id) >= 0).map(it => it.lv).join(); G.gold = 400; document.querySelector('.up-head [data-a=upBulk]').click(); return G.items.filter(it => E.roomOf(G, it.id) >= 0).map(it => it.lv).join() === placed; });
    ok(lang + ' up bulk only shown', ubulk);
    await p.evaluate(() => { G.gold = 5000; const s = document.querySelector('#up-sort'); s.value = 'cheap'; s.dispatchEvent(new Event('change', { bubbles: true })); });
    ok(lang + ' up sort cheap', await p.evaluate(() => { const c = [...document.querySelectorAll('#sheet-root .list')].map(l => [...l.querySelectorAll('.row')].map(r => { const it = E.getItem(G, +r.dataset.row); return E.upgradeCost(it.lv, G, E.itemRank(it)); })); return listFilter.sort === 'cheap' && c.every(a => a.every((v, i) => !i || a[i - 1] <= v)); }));
    await p.evaluate(() => { document.querySelector('[data-a=fUpSt][data-v=all]').click(); const sh = document.querySelector('#sheet-root .sheet'); sh.scrollTop = 600; });
    await p.waitForTimeout(200);
    ok(lang + ' up head stays', await p.evaluate(() => { const h = document.querySelector('.up-head').getBoundingClientRect(), sh = document.querySelector('#sheet-root .sheet').getBoundingClientRect(); return Math.abs(h.top - sh.top) < 12; })); // ch81 の枠線ぶん（8px）ずれる
    await p.screenshot({ path: `tour69/ui69_${lang}_up.png` });
    // ---- 設定：揺れ・光 ----
    await p.evaluate(() => { closeSheet(); openSheet(menuSheet); }); await p.waitForTimeout(200);
    ok(lang + ' fx default low', await p.evaluate(() => fxLevel() === 'low' && !!document.querySelector('[data-a=tFx]')));
    const cyc = await p.evaluate(() => { const r = []; for (let i = 0; i < 3; i++) { document.querySelector('[data-a=tFx]').click(); r.push(fxLevel()); } return r.join(); });
    ok(lang + ' fx cycles', cyc === 'off,high,low');
    await p.evaluate(() => closeSheet());
    // ---- 戦闘：カメラを動かす・揺れ ----
    await p.click('[data-a=raid]'); await p.waitForTimeout(1500);
    ok(lang + ' in battle', await p.evaluate(() => bt.mode === 'battle' && !bt.free && !document.querySelector('#camFollow')));
    const cv = await p.evaluate(() => { const r = document.querySelector('#stage canvas').getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2 }; });
    const y0 = await p.evaluate(() => bt.sc.cameras.main.scrollY);
    await p.mouse.move(cv.x, cv.y); await p.mouse.down(); await p.mouse.move(cv.x, cv.y - 40, { steps: 4 }); await p.mouse.move(cv.x, cv.y - 160, { steps: 8 }); await p.mouse.up();
    await p.waitForTimeout(400);
    const fr = await p.evaluate(() => ({ free: bt.free, btn: !!document.querySelector('#camFollow'), y: bt.sc.cameras.main.scrollY }));
    ok(lang + ' drag frees camera', fr.free && fr.btn && Math.abs(fr.y - y0) > 20);
    await p.waitForTimeout(800);
    ok(lang + ' camera stays while free', Math.abs(await p.evaluate(() => bt.sc.cameras.main.scrollY) - fr.y) < 2);
    await p.screenshot({ path: `tour69/ui69_${lang}_battle.png` });
    await p.mouse.move(cv.x, cv.y); await p.mouse.wheel(0, 200); await p.waitForTimeout(200);
    ok(lang + ' wheel scrolls', Math.abs(await p.evaluate(() => bt.sc.cameras.main.scrollY) - fr.y) > 5);
    await click('#camFollow'); await p.waitForTimeout(200);
    ok(lang + ' follow again', await p.evaluate(() => !bt.free && !document.querySelector('#camFollow')));
    // 揺れ：弱め＝0.3倍、なし＝揺れない、強め＝前と同じ
    const sh = await p.evaluate(() => { const cam = bt.sc.cameras.main, o = cam.shake.bind(cam), got = []; cam.shake = (d, i) => { got.push(+i.toFixed(4)); return o(d, i); };
      const set = l => localStorage.setItem('impossible-dungeon-fx', l); const r = {};
      for (const l of ['low', 'off', 'high']) { set(l); got.length = 0; shake(0.02); trapShake(0.02); r[l] = got.slice(); }
      cam.shake = o; set('low'); return r; });
    ok(lang + ' shake low', JSON.stringify(sh.low) === JSON.stringify([0.006, 0.0021]));
    ok(lang + ' shake off', sh.off.length === 0);
    ok(lang + ' shake high', JSON.stringify(sh.high) === JSON.stringify([0.02, 0.007]));
    const fl = await p.evaluate(() => { const cam = bt.sc.cameras.main, o = cam.flash.bind(cam), got = []; cam.flash = (d, r, g, b2, f) => { got.push([d, +cam.flashEffect.alpha.toFixed(2)]); return o(d, r, g, b2, f); };
      const set = l => localStorage.setItem('impossible-dungeon-fx', l); const r = {};
      for (const l of ['low', 'off', 'high']) { set(l); got.length = 0; camFlash(200, 255, 0, 0, 1); r[l] = got.slice(); }
      cam.flash = o; set('low'); return r; });
    ok(lang + ' flash low soft', fl.low.length === 1 && fl.low[0][1] <= 0.25 && fl.low[0][0] > 200);
    ok(lang + ' flash off', fl.off.length === 0); ok(lang + ' flash high', fl.high.length === 1 && fl.high[0][1] === 1);
    const wf = await p.evaluate(() => { const a = bt.actors.concat(bt.monList).find(x => !x.dead && x.spr.visible); localStorage.setItem('impossible-dungeon-fx', 'low'); flash(a); return new Promise(res => setTimeout(() => res({ key: a.spr.texture.key, tint: a.tintK }), 50)); });
    ok(lang + ' low: no white frame, red tint', !/w$/.test(wf.key) && wf.tint === 'hit');
    ok(lang + ' low HP bar not blinking', await p.evaluate(() => { const st = [...document.styleSheets].flatMap(s => { try { return [...s.cssRules]; } catch (e) { return []; } }).find(r => r.selectorText === '.pty .hpb i.low'); return st && !/steps/.test(st.style.animation); }));
    ok(lang + ' no errors', errs.length === 0); if (errs.length) console.log(errs);
    await ctx.close();
  }
  console.log(JSON.stringify(out));
  console.log(fails.length ? 'FAIL ' + fails.join(', ') : `ok ${Object.keys(out).length}/${Object.keys(out).length}`);
  await b.close();
})();
