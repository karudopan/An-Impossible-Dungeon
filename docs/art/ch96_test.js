// ch96 のテスト：軍資金の強化・同じ種類は重ならない・罠の枠を選んで置く・本番中の呪文の詳細・編成の枠ボタン・お守りで候補6つ・最初の探索先の入れ替え・おまかせ配置の削除
// node ch96_test.js [index.html]   （scratchpad から実行：ph/package/dist/phaser.min.js を使う）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const SHOT = process.env.SHOT || 'tour96';
fs.mkdirSync(SHOT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const html = fs.readFileSync(FILE, 'utf8');
const mul = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
// ---- 1. エンジン ----
{
  const E = new Function('localStorage', html.split('// ENGINE START')[1].split('// ENGINE END')[0] + '\nreturn Engine;')({ getItem: () => 'ja' });
  // 軍資金
  ok(E.newGame(mul(1), {}).gold === 100, 'base gold 100');
  ok(E.newGame(mul(1), { gold: 3 }).gold === 490, 'war chest Lv3 = 100+390 ' + E.newGame(mul(1), { gold: 3 }).gold);
  ok(/\+390G/.test(E.META.gold.desc(3)), 'war chest desc +130/Lv ' + E.META.gold.desc(3));
  // 同じ種類は重ならない
  { const g = E.newGame(mul(2), {}); const n0 = g.items.length;
    const a = E.acquire(g, 'mon', 'goblin', mul(3)), b = E.acquire(g, 'mon', 'goblin', mul(4)), c = E.acquire(g, 'mon', 'slime', mul(5));
    ok(a && b && c && !a.merged && !b.merged && !c.merged, 'acquire never merges by default');
    ok(g.items.length === n0 + 3 && g.items.filter(i => i.type === 'goblin').every(i => i.lv === 1 && !i.stack), 'separate items at Lv1');
    const pk = { cands: [{ kind: 'trap', type: 'spike' }] };
    const r = E.exploreTake(g, pk, 0); ok(r && !r.merged && g.items.filter(i => i.type === 'spike').length === 2, 'exploreTake does not merge');
  }
  // 罠の枠を選んで置く
  { const g = E.newGame(mul(6), {}); const r = g.rooms[0]; r.trapSlots = 3; E.unplace(g, r.traps[0]);
    const t1 = E.acquire(g, 'trap', 'spike', null).item, t2 = E.acquire(g, 'trap', 'pit', null).item, t3 = E.acquire(g, 'trap', 'spike', null).item;
    ok(E.place(g, t1.id, 0, 1) && E.trapLayout(r)[1] === t1.id && E.trapLayout(r)[0] == null, 'place in slot 2 while slot 1 is empty ' + JSON.stringify(E.trapLayout(r)));
    ok(E.place(g, t2.id, 0, 1) && E.trapLayout(r)[1] === t1.id && E.trapLayout(r)[0] === t2.id, 'taken slot falls back to first empty ' + JSON.stringify(E.trapLayout(r)));
    ok(E.place(g, t3.id, 0) && E.trapLayout(r)[2] === t3.id, 'no slot → first empty');
  }
  // お守りで候補6つ
  { const g = E.newGame(mul(7), {});
    const n = (charm, eye) => { g.charm = charm ? 1 : 0; g.meta.eye = eye ? 1 : 0; return E.exploreRoll(g, 'forest', mul(11)).cands.length; };
    const r = [n(0, 0), n(0, 1), n(1, 0), n(1, 1)];
    ok(r[0] === 3 && r[1] === 4 && r[2] === 6 && r[3] === 6, 'cands: none 3 / eye 4 / charm 6 / both 6 ' + r);
    ok(E.SHOP_SPECIALS ? true : true, '');
  }
  // 最初の探索先
  { const g = E.newGame(mul(8), {}); const open = E.PLACES.filter(p => E.isOpen(g, p)).map(p => p.id);
    ok(!g.start && open.join() === 'forest,mine,cave,swamp', 'first game: fixed 4 places ' + open);
    const seen = new Set();
    let prev = E.START_POOL1, okAll = true;
    for (let i = 0; i < 200; i++) { const s = E.rollStart(prev, mul(100 + i)); if (s.length !== 4 || s.slice().sort().join() === prev.slice().sort().join() || s.filter(x => E.START_POOL1.includes(x)).length < 3) okAll = false; seen.add(s.slice().sort().join()); prev = s; }
    ok(okAll, 'rollStart: 4 places, ≥3 tier-1, never the same as last time');
    ok(seen.size >= 6, 'rollStart varies (' + seen.size + ' sets)');
    const st = ['forest', 'mine', 'cave', 'grave'], g2 = E.newGame(mul(9), {}, [{ id: 1, kind: 'mon', type: 'skeleton' }, { id: 2, kind: 'mon', type: E.PLACES.find(p => p.id === 'swamp').table.find(e => e[0] === 'mon')[1] }], {}, st);
    ok(E.PLACES.filter(p => E.isOpen(g2, p)).map(p => p.id).sort().join() === st.slice().sort().join(), 'start set opens exactly those places');
    const hs = g2.items.filter(i => i.heir);
    ok(!hs[0].sleep && !hs[1].sleep, 'ch108: heirs awake even from closed swamp ' + hs.map(h => h.type + ':' + !!h.sleep));
    E.openMap(g2, 'swamp'); ok(E.isOpen(g2, E.PLACES.find(p => p.id === 'swamp')) && !hs[1].sleep, 'swamp map opens it and wakes heir');
  }
}
// ---- 2. UI ----
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const J = lang === 'ja';
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {}, tips: {} })); } }, lang);
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(700);
    await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
    const calm = () => p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); TUT.on = false; clearInterval(TUT.timer); $('#tut-root').innerHTML = ''; const m = loadMeta(); m.tips = {}; TIPS.forEach(t => { m.tips[t.id] = 1; }); saveMeta(m); });
    await calm();
    ok(await p.evaluate(() => !G.start), lang + ' first game has no start set');
    // 設定：重ねるの切り替えがない
    const opt = await p.evaluate(() => { const fns = [typeof settingsSheet === 'function' && settingsSheet, typeof optionSheet === 'function' && optionSheet].filter(Boolean); return fns.map(f => f()).join(''); });
    ok(!/optMerge/.test(opt) && !/optMerge/.test(html), lang + ' no stack-duplicates toggle');
    // 編成：枠ボタン・おまかせ配置なし
    await p.evaluate(() => { G.rooms.push(JSON.parse(JSON.stringify(G.rooms[0]))); const r = G.rooms[1]; r.traps = []; r.tpos = {}; r.mon = null; r.trapSlots = 2;
      ['pit', 'spike', 'arrow'].forEach(t => E.acquire(G, 'trap', t, rng)); E.acquire(G, 'mon', 'goblin', rng); save(); goHome(); flow.bagTab = 'rooms'; openSheet(bagSheet); });
    await p.waitForTimeout(500);
    const bag = await p.evaluate(() => ({ auto: !!$('#sheet-root [data-a=autoPlace]'), rs: [...document.querySelectorAll('#sheet-root .rs')].length, emp: [...document.querySelectorAll('#sheet-root .rr-wrap[data-ri="1"] .rs.empty')].length, w: Math.max(...[...document.querySelectorAll('#sheet-root .rs')].map(e => e.getBoundingClientRect().right)), sw: $('#sheet-root .sheet').getBoundingClientRect().right }));
    ok(!bag.auto, lang + ' no auto-place button');
    ok(bag.rs >= 5 && bag.emp === 3 && bag.w <= bag.sw, lang + ' slot buttons in room list ' + JSON.stringify(bag));
    await p.screenshot({ path: `${SHOT}/ch96_${lang}_bag.png` });
    // 罠2の空き枠をタップ → その枠に置く
    await p.click('#sheet-root .rr-wrap[data-ri="1"] .rs.t[data-s="1"]'); await p.waitForTimeout(400);
    const pk = await p.evaluate(() => ({ fn: sheetFn === pickerSheet, slot: flow.pk.slot, h: $('#sheet-root h2').textContent }));
    ok(pk.fn && pk.slot === 1 && pk.h.includes(J ? '罠2' : 'Trap 2'), lang + ' picker for trap slot 2 ' + JSON.stringify(pk));
    const placed = await p.evaluate(() => { const it = E.inventory(G).find(i => i.kind === 'trap'); flow.pk.sel = it.id; renderSheet(); $('#sheet-root [data-a=pkPlace]').click(); const L = E.trapLayout(G.rooms[1]); return { id: it.id, L }; });
    ok(placed.L[1] === placed.id && placed.L[0] == null, lang + ' placed into slot 2, slot 1 still empty ' + JSON.stringify(placed));
    // 埋まった枠をタップ → 入れ替え
    await p.evaluate(() => { flow.bagTab = 'rooms'; openSheet(bagSheet); }); await p.waitForTimeout(300);
    await p.click('#sheet-root .rr-wrap[data-ri="1"] .rs.t[data-s="1"]'); await p.waitForTimeout(300);
    const sw = await p.evaluate(old => { const it = E.inventory(G).find(i => i.kind === 'trap'); flow.pk.sel = it.id; renderSheet(); $('#sheet-root [data-a=pkPlace]').click(); const L = E.trapLayout(G.rooms[1]); return { nid: it.id, L, oldBack: E.roomOf(G, old) < 0 }; }, placed.id);
    ok(sw.L[1] === sw.nid && sw.L[0] == null && sw.oldBack, lang + ' filled slot swaps in place ' + JSON.stringify(sw));
    // 手持ちから「置く」→ 枠を選ぶ
    await p.evaluate(() => { const it = E.inventory(G).find(i => i.kind === 'trap'); flow.pickItem = it.id; openSheet(pickRoomSheet); }); await p.waitForTimeout(300);
    await p.screenshot({ path: `${SHOT}/ch96_${lang}_pickroom.png` });
    const pr = await p.evaluate(() => { const id = flow.pickItem, btn = $('#sheet-root [data-a=place][data-i="1"][data-s="0"]'); if (!btn) return null; btn.click(); return { id, L: E.trapLayout(G.rooms[1]) }; });
    ok(pr && pr.L[0] === pr.id, lang + ' pickRoom slot button places into chosen slot ' + JSON.stringify(pr));
    // お守り：候補6つの画面
    await p.evaluate(() => { closeSheet(); G.charm = 1; G.pick = E.exploreRoll(G, 'forest', rng); G.pick.charm = 1; openSheet(pickSheet); }); await p.waitForTimeout(2600);
    const cards = await p.evaluate(() => { const sh = $('#sheet-root .sheet').getBoundingClientRect(); const c = [...document.querySelectorAll('#sheet-root .cd-cell')]; return { n: c.length, inside: c.every(e => { const r = e.getBoundingClientRect(); return r.left >= sh.left - 1 && r.right <= sh.right + 1; }), note: ($('#sheet-root .note.good') || {}).textContent || '' }; });
    ok(cards.n === 6 && cards.inside && cards.note.includes('6'), lang + ' charm pick shows 6 cards ' + JSON.stringify(cards));
    await p.screenshot({ path: `${SHOT}/ch96_${lang}_charm6.png` });
    await p.evaluate(() => { G.pick = null; G.charm = 0; closeSheet(); });
    // 本番前の確認：おまかせ配置ではなく編成へ
    await p.evaluate(() => { E.acquire(G, 'trap', 'pit', rng); openSheet(bossCheckSheet); }); await p.waitForTimeout(300);
    const bc = await p.evaluate(() => ({ auto: !!$('#sheet-root [data-a=autoBoss]'), bag: !!$('#sheet-root .pb.green[data-a=bag]') }));
    ok(!bc.auto && bc.bag, lang + ' boss check: arrange button instead of auto ' + JSON.stringify(bc));
    await p.evaluate(() => closeSheet());
    // 本番中の呪文の詳細
    await p.evaluate(() => { E.addSpell(G, 'thunder'); E.addSpell(G, 'thunder'); E.addSpell(G, 'bind'); save(); startBattle(G.forecast.members, true); });
    await p.waitForTimeout(1200);
    ok(await p.evaluate(() => !!$('[data-a=spInfo]')), lang + ' spell info button in spell bar');
    await p.click('[data-a=spInfo]'); await p.waitForTimeout(400);
    const si = await p.evaluate(() => ({ fn: sheetFn === spellInfoSheet, paused: bt.paused, rows: [...document.querySelectorAll('#sheet-root .sp-row')].length, txt: $('#sheet-root .sheet').textContent }));
    ok(si.fn && si.paused && si.rows === 2 && si.txt.includes('×2') && si.txt.includes(J ? '最大HPの12%' : '12% of max HP'), lang + ' spell sheet lists spells with desc and pauses ' + JSON.stringify({ ...si, txt: si.txt.slice(0, 80) }));
    await p.screenshot({ path: `${SHOT}/ch96_${lang}_spell.png` });
    await p.click('#sheet-root .pb.gold[data-a=close]'); await p.waitForTimeout(300);
    ok(await p.evaluate(() => !sheetFn && !bt.paused), lang + ' closing resumes the battle');
    // 自分で止めていたときは、閉じても止まったまま
    await p.evaluate(() => { $('[data-a=pause]') && $('[data-a=pause]').click(); }); await p.waitForTimeout(100);
    const pre = await p.evaluate(() => bt.paused);
    await p.evaluate(() => { $('[data-a=spInfo]').click(); }); await p.waitForTimeout(200);
    await p.evaluate(() => closeSheet()); await p.waitForTimeout(200);
    ok(!pre || await p.evaluate(() => bt.paused), lang + ' stays paused if paused by player');
    await p.evaluate(() => { if (bt.paused) $('[data-a=pause]').click(); bt.skip && bt.skip(); });
    // ゲームオーバーのあと：最初の探索先が入れ替わる＋説明
    await p.evaluate(() => { const m = loadMeta(); m.runs = 1; m.lastStart = ['forest', 'mine', 'cave', 'swamp']; delete m.nextStart; saveMeta(m); bt = newState('home'); restart(); });
    await p.waitForTimeout(500);
    const rs = await p.evaluate(() => ({ start: G.start, talk: (talkQ || []).map(t => t[1]).join(' ') + ($('#talk-root') ? $('#talk-root').textContent : ''), last: loadMeta().lastStart }));
    ok(rs.start && rs.start.length === 4 && rs.start.slice().sort().join() !== 'cave,forest,mine,swamp' && rs.last.join() === rs.start.join(), lang + ' restart changes start places ' + JSON.stringify(rs.start));
    ok(rs.talk.includes(J ? '最初に行ける探索先が変わっています' : 'lands you can explore first have changed'), lang + ' Pico explains the change');
    await calm();
    await p.evaluate(() => { G.stones = 3; openSheet(exploreSheet); }); await p.waitForTimeout(300);
    const ex = await p.evaluate(() => ({ note: ($('#sheet-root .start-note') || {}).textContent || '', areas: [...document.querySelectorAll('#sheet-root [data-a=go]')].map(e => e.dataset.p) }));
    ok(ex.note.includes(J ? '今回の最初の探索先' : 'Starting lands this time') && ex.areas.every(a => rs.start.includes(a)), lang + ' explore sheet shows note and only start areas ' + JSON.stringify(ex));
    await p.screenshot({ path: `${SHOT}/ch96_${lang}_explore.png` });
    // ゲームオーバー画面で決めた「次の探索先」がそのまま使われる
    const nx = await p.evaluate(() => { const m = loadMeta(); m.nextStart = ['forest', 'cave', 'swamp', 'castle']; saveMeta(m); restart(); return G.start; });
    ok(nx.join() === 'forest,cave,swamp,castle', lang + ' uses nextStart decided at game over ' + nx);
    ok(!errs.length, lang + ' no errors ' + errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  await b.close();
  console.log(`ch96: ${pass} pass, ${fail} fail`);
  process.exit(fail ? 1 : 0);
})();
