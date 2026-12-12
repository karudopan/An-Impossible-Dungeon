// ch92 のテスト：本番前の強化忘れ防止（↑の小さな点・ヒント・確認シート・まとめて強化して迎え撃つ）＋ 同じ種類の引き継ぎが重ならない
// node ch92_test.js [index.html]   （scratchpad から実行：ph/package/dist/phaser.min.js を使う）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const SHOT = process.env.SHOT || 'tour92';
fs.mkdirSync(SHOT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const html = fs.readFileSync(FILE, 'utf8');
const mul = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
// ---- 1. エンジン：同じ種類の引き継ぎ ----
{
  const E = new Function(html.split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')();
  const cases = [
    [{ id: 1, kind: 'mon', type: 'goblin' }, { id: 2, kind: 'mon', type: 'goblin' }],
    [{ id: 1, kind: 'trap', type: 'spike' }, { id: 2, kind: 'trap', type: 'spike' }, { id: 3, kind: 'trap', type: 'spike' }],
    [{ id: 1, kind: 'mon', type: 'goblin', trait: 'tough' }, { id: 2, kind: 'mon', type: 'goblin' }, { id: 3, kind: 'trap', type: 'spike' }],
  ];
  for (const hl of [0, 3]) cases.forEach((c, ci) => {
    const g = E.newGame(mul(7 + ci), { heirLv: hl }, c);
    const h = g.items.filter(i => i.heir);
    ok(h.length === c.length, `heir count kept (case ${ci}, heirLv ${hl}): ${h.length}/${c.length}`);
    ok(h.every(i => i.lv === 1 + hl), `each heir has its own level 1+${hl} (case ${ci}): ${h.map(i => i.lv)}`);
    ok(new Set(h.map(i => i.id)).size === h.length, `heirs have different ids (case ${ci})`);
    c.forEach(x => ok(h.filter(i => i.type === x.type).length === c.filter(y => y.type === x.type).length, `type ${x.type} count kept (case ${ci})`));
  });
  { const g = E.newGame(mul(3), {}, [{ id: 1, kind: 'mon', type: 'goblin', trait: 'tough' }, { id: 2, kind: 'mon', type: 'goblin', trait: 'strong' }]);
    const h = g.items.filter(i => i.heir); ok(h.length === 2 && h[0].trait === 'tough' && h[1].trait === 'strong', 'twins keep their own traits ' + JSON.stringify(h.map(i => i.trait))); }
}
// ---- 2. UI：本番前の強化リマインド ----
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
    await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
    await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); TUT.on = false; clearInterval(TUT.timer); $('#tut-root').innerHTML = ''; const m = loadMeta(); m.tips = {}; TIPS.forEach(t => { m.tips[t.id] = 1; }); saveMeta(m); });
    const home = async (day, gold) => { await p.evaluate(([d, g]) => { G.day = d; G.gold = g; E.autoPlace(G, E.guessParty(G), 60, []); G.rooms.forEach((r, i) => { if (!r.traps.length && r.mon == null) { const it = E.inventory(G)[0]; if (it) E.place(G, it.id, i); } }); save(); closeSheet(); goHome(); }, [day, gold]); await p.waitForTimeout(600); };
    const st = () => p.evaluate(() => ({ dot: !!$('.up-dot'), ready: !!$('[data-a=upgrade].up-ready'), hint: (nextHint() || {}).t || '', go: (nextHint() || {}).go, plan: bossUpPlan(), empty: G.rooms.some(r => !r.traps.length && r.mon == null), pl: placeable().length }));
    // 本番の日でない：点も出ない
    await home(5, 99999);
    let s = await st();
    ok(!s.dot && !s.ready && s.plan.n === 0, lang + ' no reminder on a normal day ' + JSON.stringify(s));
    // 本番の日・お金なし：点も確認も出ない
    await home(10, 0);
    s = await st();
    ok(!s.dot && s.plan.n === 0, lang + ' no reminder with no gold ' + JSON.stringify(s));
    await p.evaluate(() => { window.__boss = 0; goBoss = () => { window.__boss++; }; }); // 本番は呼ばれたかだけ見る
    if (!s.empty && !s.pl) { await p.evaluate(() => { $('[data-a=boss]').click(); }); await p.waitForTimeout(300); const m = await p.evaluate(() => ({ n: window.__boss, sheet: !!$('#sheet-root [data-a=bossGo]') })); ok(m.n === 1 && !m.sheet, lang + ' boss starts directly when nothing to do ' + JSON.stringify(m)); }
    else ok(true, 'skip direct');
    // 本番の日・お金あり：点・ヒント・確認シート
    await home(10, 5000);
    s = await st();
    ok(s.dot && s.ready && s.plan.n > 0, lang + ' dot on ↑ on boss day with gold ' + JSON.stringify(s));
    ok(s.empty || s.pl || (s.go === 'upgrade' && s.hint.includes(String(s.plan.n))), lang + ' hint says how many upgrades left ' + s.hint);
    const box = await p.evaluate(() => { const r = $('.up-dot').getBoundingClientRect(), q = $('[data-a=upgrade]').getBoundingClientRect(); return { w: r.width, near: r.right <= q.right + 4 && r.top >= q.top - 4 && r.left > q.left + q.width / 2 && r.bottom < q.top + q.height / 2 }; });
    ok(box.w <= 10 && box.near, lang + ' dot is small, on the top-right corner ' + JSON.stringify(box));
    if (lang === 'ja') { await p.evaluate(() => { bt.sc.cameras.main.scrollY = 0; }); await p.waitForTimeout(150); await p.screenshot({ path: `${SHOT}/home_dot.png`, clip: { x: 0, y: 0, width: 390, height: 844 } }); }
    await p.evaluate(() => { $('[data-a=boss]').click(); }); await p.waitForTimeout(400);
    const sh = await p.evaluate(() => ({ note: !!$('#sheet-root .up-note'), upBoss: !!$('#sheet-root [data-a=upBoss]'), auto: !!$('#sheet-root .pb.green[data-a=bag]'), go: !!$('#sheet-root [data-a=bossGo]'), pick: !!$('#sheet-root [data-a=upgrade]'), txt: $('#sheet-root') ? $('#sheet-root').innerText : '' }));
    ok(sh.note && sh.go && sh.pick, lang + ' check sheet shows upgrade note ' + JSON.stringify(sh));
    ok(sh.upBoss !== sh.auto, lang + ' one green action (upBoss or autoBoss) ' + JSON.stringify(sh));
    if (lang === 'ja') await p.screenshot({ path: `${SHOT}/boss_check.png` });
    if (sh.upBoss) {
      const before = await p.evaluate(() => ({ gold: G.gold, lv: G.items.filter(i => E.roomOf(G, i.id) >= 0).reduce((a, i) => a + i.lv, 0), plan: bossUpPlan() }));
      await p.evaluate(() => { $('#sheet-root [data-a=upBoss]').click(); }); await p.waitForTimeout(900);
      const after = await p.evaluate(() => ({ gold: G.gold, lv: G.items.filter(i => E.roomOf(G, i.id) >= 0).reduce((a, i) => a + i.lv, 0), boss: window.__boss, sheet: !!$('#sheet-root [data-a=bossGo]') }));
      ok(after.lv - before.lv === before.plan.n && before.gold - after.gold <= before.plan.spent && after.gold < before.gold, lang + ' upBoss spends as planned ' + JSON.stringify([before, after]));
      ok(after.boss === 2 && !after.sheet, lang + ' boss starts after upgrading ' + JSON.stringify(after));
    } else ok(true, 'skip upBoss');
    // 「このまま迎え撃つ」も今まで通り（強化しない）
    await home(10, 5000);
    await p.evaluate(() => { $('[data-a=boss]').click(); }); await p.waitForTimeout(300);
    const g0 = await p.evaluate(() => G.gold);
    await p.evaluate(() => { $('#sheet-root [data-a=bossGo]').click(); }); await p.waitForTimeout(300);
    const g1 = await p.evaluate(() => ({ gold: G.gold, boss: window.__boss }));
    ok(g1.gold === g0 && g1.boss === 3, lang + ' fight as is keeps gold ' + JSON.stringify(g1));
    ok(errs.length === 0, lang + ' no errors ' + errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  await b.close();
  console.log(`ch92: ${pass}/${pass + fail}`);
  process.exit(fail ? 1 : 0);
})();
