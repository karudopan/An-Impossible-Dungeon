// ch87 のテスト：引き継ぎ枠の費用・D・POINT・罠の枠は1部屋1回・前回の引き継ぎを自動で選ぶ・新しいヒント
// node ch87_test.js [index.html]   （Playwright のテストは scratchpad から実行：ph/package/dist/phaser.min.js を使う）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const SHOT = process.env.SHOT || 'tour87';
fs.mkdirSync(SHOT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const html = fs.readFileSync(FILE, 'utf8');
const mul = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
// ---- エンジン ----
for (const lang of ['ja', 'en']) {
  const E = new Function('localStorage', html.slice(html.indexOf('// ENGINE START'), html.indexOf('// ENGINE END')) + '\nreturn Engine;')({ getItem: () => lang });
  const L = s => lang + ' ' + s;
  ok(E.META.heirMon.cost(0) === 30 && E.META.heirMon.cost(1) === 45 && E.META.heirTrap.cost(4) === 90, L('heir slot cost 30+15*lv'));
  let tot = 0; for (let l = 0; l < 10; l++) tot += E.META.heirMon.cost(l); ok(tot === 800 && E.META.heirMon.cost(5) === 100 && E.META.heirTrap.cost(48) === 100, L('ch109: 10 slots cost 800, capped at 100 ' + tot));
  const s0 = E.newGame(mul(1));
  s0.cycle = 11; s0.day = 1; s0.bossesBeaten = 10; s0.legendsBeaten = 0;
  ok(E.dpointOf(s0) === Math.round(2.5 * 101 + 100), L('dpoint 2.5/day ' + E.dpointOf(s0)));
  // 罠の枠は1部屋1回
  const s = E.newGame(mul(2)), r = s.rooms[0], n0 = r.trapSlots;
  ok(E.SLOT_UP_MAX === 1 && E.canWiden(r), L('fresh room can widen'));
  ok(E.widen(r) && r.trapSlots === n0 + 1 && r.up === 1, L('widen +1'));
  ok(!E.canWiden(r) && !E.widen(r) && r.trapSlots === n0 + 1, L('second widen refused'));
  // ごほうび
  s.rooms.push({ traps: [], trapSlots: 2, mon: null, type: 'basic', noMon: false });
  ok(E.applyBoon(s, 'tools', 0, mul(3)) === null && s.rooms[0].trapSlots === n0 + 1, L('boon tools refused on widened room'));
  ok(E.applyBoon(s, 'tools', 1, mul(3)) && s.rooms[1].trapSlots === 3 && !E.canWiden(s.rooms[1]), L('boon tools on fresh room'));
  let seenTools = 0; for (let i = 0; i < 300; i++) if (E.drawBoons(s, mul(10 + i), 5).includes('tools')) seenTools++;
  ok(seenTools === 0, L('no tools boon when every room is widened ' + seenTools));
  const s2 = E.newGame(mul(4)); let seen2 = 0; for (let i = 0; i < 300; i++) if (E.drawBoons(s2, mul(10 + i), 5).includes('tools')) seen2++;
  ok(seen2 > 0, L('tools boon still offered when a room can widen ' + seen2));
  // 商人の大工道具
  let shopT = 0; for (let i = 0; i < 200; i++) if (E.makeShop(s, mul(500 + i), 'magic').some(w => w.kind === 'tools')) shopT++;
  ok(shopT === 0, L('magic merchant has no tools when nothing can widen ' + shopT));
  let shopT2 = 0; for (let i = 0; i < 200; i++) if (E.makeShop(s2, mul(500 + i), 'magic').some(w => w.kind === 'tools')) shopT2++;
  ok(shopT2 > 0, L('magic merchant sells tools otherwise ' + shopT2));
  s.shop = { wares: [{ kind: 'tools', price: 100, sold: false }] }; s.gold = 999;
  ok(E.buy(s, 0, 0) === null && s.gold === 999 && !s.shop.wares[0].sold, L('buy tools refused on widened room (no gold spent)'));
  const s3 = E.newGame(mul(5)); s3.shop = { wares: [{ kind: 'tools', price: 100, sold: false }] }; s3.gold = 999; const m3 = s3.rooms[0].trapSlots;
  ok(E.buy(s3, 0, 0) && s3.rooms[0].trapSlots === m3 + 1 && s3.gold === 899, L('buy tools widens once'));
  // 広い床（はじめから+1）は数に入れない
  const s4 = E.newGame(mul(6), { slots: 1, rooms: 2 });
  ok(s4.rooms.every(rm => rm.trapSlots === 3 && E.canWiden(rm)), L('Spacious Floors does not use up the one widen'));
}
// ---- 画面 ----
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
    await p.click('[data-a=tNew]'); await p.waitForTimeout(300);
    const quiet = () => p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); TUT.on = false; clearInterval(TUT.timer); $('#tut-root').innerHTML = ''; });
    // 全部のヒントを見たことにしておき、1つずつ消して出るか確かめる
    const allSeen = () => p.evaluate(() => { const m = loadMeta(); m.tips = {}; TIPS.forEach(t => { m.tips[t.id] = 1; }); saveMeta(m); });
    const unsee = id => p.evaluate(id => { const m = loadMeta(); delete m.tips[id]; saveMeta(m); }, id);
    const waitTip = id => p.evaluate(id => new Promise(done => { const t0 = Date.now(); const f = () => (TUT.on && TUT.hint === id) ? done(true) : Date.now() - t0 > 6000 ? done(false) : setTimeout(f, 100); f(); }), id);
    await quiet(); await allSeen();
    // ---- 1. 大工道具：広げた部屋は選べない ----
    const shop = await p.evaluate(() => {
      while (G.rooms.length < 3) G.rooms.push({ traps: [], trapSlots: 2, mon: null, type: 'basic', noMon: false });
      E.widen(G.rooms[0]);
      G.gold = 9999; G.merchant = { here: true, key: `${G.cycle}-${G.day}`, type: 'magic' };
      G.shop = { key: `${G.cycle}-${G.day}`, wares: [{ kind: 'tools', price: 260, sold: false }] };
      flow.toolsIdx = 0; openSheet(shopSheet);
      const bs = [...document.querySelectorAll('#sheet-root [data-a=toolsRoom]')];
      return { dis: bs.map(x => x.disabled), t0: bs[0].innerText, t1: bs[1].innerText, sub: document.querySelector('#sheet-root .sub').innerText };
    });
    ok(shop.dis[0] && !shop.dis[1] && !shop.dis[2], lang + ' tools picker disables widened room ' + shop.dis);
    ok(lang === 'ja' ? /もう広げた/.test(shop.t0) && /1部屋に1回まで/.test(shop.sub) : /Already expanded/.test(shop.t0) && /once/.test(shop.sub), lang + ' tools picker text ' + shop.t0);
    await p.screenshot({ path: `${SHOT}/${lang}_tools.png` });
    // ---- 2. ごほうびの部屋選び ----
    const boon = await p.evaluate(() => {
      closeSheet(); flow.toolsIdx = null; G.boons = ['tools', 'purse', 'elixir']; flow.boonRoom = true; openSheet(expandSheet);
      return [...document.querySelectorAll('#sheet-root [data-a=boonRoom]')].map(x => x.disabled);
    });
    ok(boon[0] === true && boon[1] === false, lang + ' boon room picker disables widened room ' + boon);
    await p.screenshot({ path: `${SHOT}/${lang}_boon.png` });
    await p.evaluate(() => { flow.boonRoom = false; G.boons = null; closeSheet(); });
    // ---- 3. 壁の向こうの空洞：広げられる部屋がないと起きない／起きても広げた部屋は選ばない ----
    const sp = await p.evaluate(() => {
      const c1 = EVENTS.spring.cond();
      G.rooms.forEach(r => { if (E.canWiden(r)) E.widen(r); });
      const c2 = EVENTS.spring.cond(), before = G.rooms.map(r => r.trapSlots);
      for (let i = 0; i < 20; i++) EVENTS.spring.ch[0].f();
      return { c1, c2, same: JSON.stringify(before) === JSON.stringify(G.rooms.map(r => r.trapSlots)) };
    });
    ok(sp.c1 && !sp.c2 && sp.same, lang + ' spring event respects one widen per room ' + JSON.stringify(sp));
    // ---- 4. 古いセーブ：増やした分を数える ----
    const mig = await p.evaluate(() => {
      save(); const raw = JSON.parse(localStorage.getItem(SAVE_KEY));
      raw.rooms.forEach(r => delete r.up); raw.rooms[0].trapSlots = 4; raw.rooms[1].trapSlots = 2; raw.meta = {};
      localStorage.setItem(SAVE_KEY, JSON.stringify(raw));
      const s = load(); return s.rooms.map(r => r.up);
    });
    ok(mig[0] === 2 && mig[1] === 0, lang + ' old save migration ' + mig);
    await quiet();
    // ---- 5. ヒント ----
    const tipShot = async (id, setup) => {
      await quiet(); await unsee(id);
      await p.evaluate(setup);
      const got = await waitTip(id);
      ok(got, lang + ' tip shows: ' + id);
      if (got) {
        const txt = await p.evaluate(() => (document.querySelector('#tut-root') || {}).innerText || '');
        ok(txt.length > 20 && !/undefined|NaN/.test(txt), lang + ' tip text ' + id);
        await p.waitForTimeout(400); await p.screenshot({ path: `${SHOT}/${lang}_tip_${id}.png` });
      }
      await quiet(); await p.evaluate(id => { const m = loadMeta(); m.tips[id] = 1; saveMeta(m); }, id);
    };
    await tipShot('widened', () => { refreshHome(); });
    await tipShot('event', () => { G.day = 3; G.ev = { key: `${G.cycle}-${G.day}`, id: 'fortune', data: null }; refreshHome(); render(); });
    await p.evaluate(() => { G.ev = { key: `${G.cycle}-${G.day}`, id: null }; render(); });
    await tipShot('book', () => { E.addBook(G, Object.keys(E.BOOKS)[0]); refreshHome(); });
    await tipShot('legend', () => { G.forecast.legend = 'lsword'; refreshHome(); render(); });
    await p.evaluate(() => { delete G.forecast.legend; render(); });
    await tipShot('spell', () => { E.addSpell(G, Object.keys(E.SPELLS)[0]); G.day = 10; refreshHome(); render(); });
    await p.evaluate(() => { G.day = 3; render(); });
    // ---- 6. ゲームオーバー：前回引き継いだ子を自動で選ぶ ----
    await quiet(); await unsee('heir');
    const go = await p.evaluate(() => {
      const mk = (kind, type, heir) => { const it = { id: G.nextId++, kind, type, lv: 5, exp: 0, trait: kind === 'mon' ? 'tough' : null }; if (heir) it.heir = true; G.items.push(it); return it; };
      const a = mk('mon', 'slime', true), b = mk('trap', 'arrow', true), c = mk('mon', 'goblin', false);
      const m = loadMeta(); m.heir = []; m.lv.heirMon = 1; m.lv.heirTrap = 1; saveMeta(m);
      G.over = true; delete G.heirPrev; G.dpAwarded = null;
      openSheet(gameOverSheet);
      const m2 = loadMeta();
      return { ids: (m2.heir || []).map(h => h.id), a: a.id, b: b.id, c: c.id, note: !!document.querySelector('#sheet-root .heir-prev'), text: document.querySelector('#sheet-root').innerText, tags: document.querySelectorAll('#sheet-root .tag.prev').length };
    });
    ok(go.ids.includes(go.a) && go.ids.includes(go.b) && !go.ids.includes(go.c), lang + ' previous heirs auto-selected ' + JSON.stringify(go));
    ok(go.note && go.tags >= 2, lang + ' note and "last time" tags');
    ok(!/undefined|NaN/.test(go.text), lang + ' game over text ok');
    const gotHeirTip = await waitTip('heir');
    ok(gotHeirTip, lang + ' heir tip on game over');
    if (gotHeirTip) { await p.waitForTimeout(400); await p.screenshot({ path: `${SHOT}/${lang}_tip_heir.png` }); }
    await p.evaluate(() => { TUT.on = false; clearInterval(TUT.timer); $('#tut-root').innerHTML = ''; });
    await p.evaluate(() => { document.querySelector('#sheet-root .heir-block').scrollIntoView(); });
    await p.waitForTimeout(200); await p.screenshot({ path: `${SHOT}/${lang}_gameover_heir.png` });
    // 解除できる・開き直しても戻らない
    await p.click(`#sheet-root [data-hid="${go.a}"] [data-a=heir]`); await p.waitForTimeout(200);
    const un = await p.evaluate(a => { openSheet(gameOverSheet); return loadMeta().heir.map(h => h.id).includes(a); }, go.a);
    ok(!un, lang + ' can unselect and it stays unselected');
    // 次のゲームで、引き継いだ子にまた印がつく
    const nx = await p.evaluate(() => { closeSheet(); restart(); talkQ = []; renderTalk(); return G.items.filter(it => it.heir).map(it => it.type); });
    ok(nx.includes('arrow') && !nx.includes('slime'), lang + ' next game marks carried-over items ' + nx);
    ok(errs.length === 0, lang + ' no errors ' + errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  console.log(`ch87 ${pass}/${pass + fail}`);
  await b.close();
})();
