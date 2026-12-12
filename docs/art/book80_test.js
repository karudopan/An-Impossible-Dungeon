// ch79 才能の書（職業ごとに3冊・撃退で落とす・1つに1冊・いつでも外せる）＋ ch80 持ち越し・低いドロップ率のテスト
// node book80_test.js [index.html]   ※ scratchpad（ph/package/dist/phaser.min.js がある場所）で実行
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const SHOT = process.env.SHOT || __dirname;
const res = {}; const ok = (k, v) => { res[k] = !!v; };
const html = fs.readFileSync(FILE, 'utf8');
const mul = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

// ---------- エンジン ----------
{
  const E = new Function(html.split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')();
  const cls = Object.keys(E.CLASSES); // ch83: 伝説の冒険者にも3冊ずつ
  ok(`every class has 3 books (${cls.length} classes)`, cls.every(c => (E.BOOK_CLS[c] || []).length === 3));
  ok(`${cls.length * 3} books, all different`, Object.keys(E.BOOKS).length === cls.length * 3);
  ok('every book has a talent (name/desc/add)', Object.keys(E.BOOKS).every(k => { const t = E.bookDef(k); return t && t.name && t.desc && t.add; }));
  ok('no leftover talents without a book', [...Object.keys(E.TRAP_TAL), ...Object.keys(E.MON_TAL)].every(k => E.BOOKS[k]));
  ok('both monster and trap books', Object.values(E.BOOKS).some(b => b.kind === 'mon') && Object.values(E.BOOKS).some(b => b.kind === 'trap'));
  const cost = t => t.dmgUp < 0 || t.spotUp > 0 || t.atk < 0 || t.hp < 0;
  ok('every book carries a cost (except targeting)', Object.keys(E.BOOKS).every(k => cost(E.bookDef(k).add) || (E.bookDef(k).add.set && E.bookDef(k).add.set.ai)));
  const names = Object.keys(E.BOOKS).map(k => E.bookDef(k).name);
  ok('book names unique', new Set(names).size === names.length);
  ok('book names differ from traits', names.every(n => !Object.values(E.TRAITS).some(t => t.name === n)));
  ok('book name format', E.bookName('brawn') === E.bookDef('brawn').name + 'の書');
  ok('ch78 level talents removed', !E.TAL_LV && !E.talentOffer && !E.chooseTalent && !E.talPending);
  // 使う・付け替え・外す
  const s = E.newGame(mul(3), {}, []);
  const m = s.items.find(i => i.kind === 'mon'), t = s.items.find(i => i.kind === 'trap');
  delete m.trait; // ch97: 特性はランダムで付き、書と合わないことがある（たまに落ちていた）
  ok('no book: cannot use', !E.useBook(s, m.id, 'brawn') && !m.book);
  E.addBook(s, 'brawn'); E.addBook(s, 'sharp', 2);
  ok('bookCount', E.bookCount(s) === 3);
  ok('monster book not for traps', !E.bookFits(t, 'brawn') && !E.useBook(s, t.id, 'brawn'));
  const st0 = E.itemStats(m);
  ok('use monster book', E.useBook(s, m.id, 'brawn') && m.book === 'brawn' && !s.books.brawn);
  const st1 = E.itemStats(m);
  ok('book changes stats (atk up, hp down)', st1.atk > st0.atk && st1.hp < st0.hp);
  const d0 = E.trapDmgIt(t);
  ok('use trap book', E.useBook(s, t.id, 'sharp') && t.book === 'sharp' && s.books.sharp === 1);
  ok('trap book raises damage', E.trapDmgIt(t) > d0 && E.trapDefOf(t).spotUp > 0);
  ok('same book again refused', !E.useBook(s, t.id, 'sharp') && s.books.sharp === 1);
  E.addBook(s, 'heavy');
  ok('switch: old book lost', E.useBook(s, t.id, 'heavy') && t.book === 'heavy' && s.books.sharp === 1 && !s.books.heavy);
  ok('remove: book not returned', E.removeBook(s, t.id) && !t.book && !s.books.heavy && E.trapDmgIt(t) === E.trapDmg(t.type, t.lv));
  ok('remove nothing', !E.removeBook(s, t.id));
  ok('asleep: cannot use', (() => { m.sleep = 1; E.addBook(s, 'stout'); const r = !E.useBook(s, m.id, 'stout'); delete m.sleep; return r; })());
  // 合わない書は使えない（全モンスター・全罠）
  let bad = [];
  for (const type of Object.keys(E.MONSTERS)) for (let rep = 0; rep < 4; rep++) {
    const it = { kind: 'mon', type, lv: 5, trait: E.rollTrait(type, mul(type.length * 31 + rep)) }, M = E.MONSTERS[type];
    for (const k of Object.keys(E.BOOKS)) {
      if (!E.bookFits(it, k)) continue;
      if (E.BOOKS[k].kind !== 'mon') bad.push(type + ':kind:' + k);
      const x = { ...it, book: k }, X = E.traitMix(x), D = E.monDef(x);
      const ais = [E.TRAITS[it.trait], E.MON_TAL[k].add].filter(q => q && q.set && q.set.ai).length;
      if (ais > 1 || (ais && M.ai === 'all') || (E.MON_TAL[k].add.set && E.MON_TAL[k].add.set.ai === M.ai)) bad.push(type + ':ai:' + k);
      if ((X.atk || 0) < -0.61 || (X.hp || 0) < -0.41) bad.push(type + ':neg:' + k);
      if ((D.evade || 0) > 0.7001 || (D.armor || 0) > 0.7001) bad.push(type + ':cap:' + k);
      const q = E.itemStats(x); if (!(q.hp > 0 && q.atk > 0)) bad.push(type + ':stat:' + k);
    }
  }
  for (const type of Object.keys(E.TRAPS)) for (const k of Object.keys(E.BOOKS)) {
    const it = { kind: 'trap', type, lv: 5 };
    if (!E.bookFits(it, k)) continue;
    if (E.BOOKS[k].kind !== 'trap') bad.push(type + ':kind:' + k);
    const ok2 = E.TRAP_TAL[k].ok; if (ok2 && !ok2(E.TRAPS[type])) bad.push(type + ':ok:' + k);
    if (!(E.trapDmgIt({ ...it, book: k }) > 0)) bad.push(type + ':dmg:' + k);
  }
  ok('fits: no invalid combos (all species × all books)', bad.length === 0);
  if (bad.length) console.log(bad.slice(0, 10));
  ok('every book fits some species', Object.keys(E.BOOKS).every(k => E.BOOKS[k].kind === 'trap' ? Object.keys(E.TRAPS).some(ty => E.bookFits({ kind: 'trap', type: ty, lv: 1 }, k)) : Object.keys(E.MONSTERS).some(ty => E.bookFits({ kind: 'mon', type: ty, lv: 1, trait: null }, k))));
  // ドロップ：撃退のときだけ、倒れた冒険者の職業の書
  const party = [{ cls: 'warrior', hp: 0 }, { cls: 'mage', hp: 5 }];
  const s2 = E.newGame(mul(5), {}, []);
  ok('no drop when breached', E.dropBook(s2, { breached: true, party }, false, () => 0) === null);
  const dr = E.dropBook(s2, { breached: false, party }, false, () => 0);
  ok('drop from fallen class', dr && dr.cls === 'warrior' && E.BOOK_CLS.warrior.includes(dr.k) && s2.books[dr.k] === 1);
  ok('no drop above chance', E.dropBook(s2, { breached: false, party }, false, () => 0.99) === null);
  ok('no drop if nobody fell', E.dropBook(s2, { breached: false, party: [{ cls: 'mage', hp: 3 }] }, false, () => 0) === null);
  ok('boss drop chance higher', E.BOOK_DROP.boss > E.BOOK_DROP.raid && E.BOOK_DROP.raid > 0);
  // 本当の撃退で落ちる率（襲来）
  { let n = 0, wins = 0; const r = mul(77);
    for (let i = 0; i < 3000; i++) { const g = E.newGame(r, {}, []); const res = E.battle(g, E.makeDailyParty(g, r), r); const st = E.settle(g, res, false, r); if (!res.breached && res.defeated) { wins++; if (st.book) n++; } }
    ok(`raid drop rate ~${E.BOOK_DROP.raid} (${n}/${wins})`, wins > 1000 && Math.abs(n / wins - E.BOOK_DROP.raid) < 0.015); }
  ok('ch80: drop rate lowered (raid <= 4%, boss <= 20%)', E.BOOK_DROP.raid <= 0.04 && E.BOOK_DROP.boss <= 0.2);
  // 戦闘：鋭い仕掛けの罠はダメージが増える
  const fight = book => {
    Math.random = mul(5); const g = E.newGame(mul(3), {}, []);
    for (const it of g.items) E.unplace(g, it.id);
    const tr = g.items.find(i => i.kind === 'trap'); tr.lv = 10; if (book) tr.book = book; E.place(g, tr.id, 0);
    Math.random = mul(11); const r = E.battle(g, [{ cls: 'warrior', lv: 40 }, { cls: 'warrior', lv: 40 }], mul(4));
    return Object.values(r.src).reduce((a, x) => a + x.dmg, 0);
  };
  ok('battle: sharp book trap deals more', fight('sharp') > fight(null));
  // 引き継ぎは書を持ち越さない
  { const g = E.newGame(mul(8), { heirLv: 3 }, [{ id: 1, kind: 'mon', type: 'goblin', trait: 'tough', book: 'brawn' }]);
    const h = g.items.find(i => i.heir); ok('ch80 heir: book kept', h && h.book === 'brawn'); }
  { const g = E.newGame(mul(8), {}, [{ id: 1, kind: 'mon', type: 'goblin', book: 'heavy' }, { id: 2, kind: 'trap', type: 'spike', book: 'brawn' }]);
    ok('ch80 heir: wrong-kind book dropped', g.items.filter(i => i.heir).every(i => !i.book)); }
  { const g = E.newGame(mul(8), {}, [{ id: 1, kind: 'mon', type: 'goblin', book: 'brawn' }, { id: 2, kind: 'mon', type: 'goblin', book: 'stout' }]);
    const h = g.items.filter(i => i.heir); ok('ch92 heir: twins stay separate, each keeps its book', h.length === 2 && h[0].book === 'brawn' && h[1].book === 'stout' && !E.booksOf(g).stout); }
  { const mr = Math.random; Math.random = mul(3); const g = E.newGame(mul(8), {}, [], { brawn: 2, sharp: 1, nope: 3 }); Math.random = mul(3); const g0 = E.newGame(mul(8), {}, []); Math.random = mr;
    ok('ch80 newGame carries unused books', E.booksOf(g).brawn === 2 && E.booksOf(g).sharp === 1 && !E.booksOf(g).nope && E.bookCount(g) === 3);
    ok('ch80 carrying books does not change the rest of the game', JSON.stringify(Object.assign({}, g, { books: undefined })) === JSON.stringify(Object.assign({}, g0, { books: undefined }))); }
  // 自動で使う
  { const g = E.newGame(mul(9), {}, []); E.addBook(g, 'brawn'); E.addBook(g, 'sharp'); const n = E.autoBooks(g, mul(2));
    ok('autoBooks uses books', n === 2 && !E.bookCount(g)); }
}

// ---------- 画面 ----------
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } }, lang);
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(700);
    const L = lang + ' ';
    await p.click('[data-a=tNew]'); await p.waitForTimeout(300);
    const st = await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); const m = G.items.find(i => i.kind === 'mon'); m.lv = 5; refreshHome(); return { id: m.id }; });
    await p.waitForTimeout(300);
    // 書なし：詳細に「才能の書」の欄（ボタンなし・落とす説明）
    await p.evaluate(id => openItem(id), st.id); await p.waitForTimeout(300);
    const e0 = await p.evaluate(() => ({ sec: !!document.querySelector('.it-sec.tal'), btn: !!document.querySelector('[data-a=bookOpen]') }));
    ok(L + 'detail: book section, no button without books', e0.sec && !e0.btn);
    // 書を持つ：使うボタン → 使う画面
    await p.evaluate(() => { E.addBook(G, 'brawn'); E.addBook(G, 'sharp'); renderSheet(); }); await p.waitForTimeout(200);
    ok(L + 'detail: use button with count', await p.$('[data-a=bookOpen]'));
    await p.click('[data-a=bookOpen]'); await p.waitForTimeout(350);
    const sh = await p.evaluate(() => ({ on: [...document.querySelectorAll('.tal-card[data-a=bookPick]')].map(e => e.dataset.k), off: document.querySelectorAll('.tal-card.off').length, fit: document.documentElement.scrollWidth <= innerWidth }));
    ok(L + 'book sheet: usable + unusable listed', sh.on.includes('brawn') && !sh.on.includes('sharp') && sh.off === 1 && sh.fit);
    if (lang === 'ja') await p.screenshot({ path: SHOT + '/book79_pick.png' });
    await p.click('.tal-card[data-k="brawn"]'); await p.waitForTimeout(350);
    const a1 = await p.evaluate(id => { const it = E.getItem(G, id); return { book: it.book, left: E.booksOf(G).brawn || 0, now: (document.querySelector('.bk-now') || {}).textContent || '', tag: traitTag(it) }; }, st.id);
    ok(L + 'use applies, back to detail', a1.book === 'brawn' && !a1.left && a1.now.length > 4);
    ok(L + 'row tag shows book', a1.tag.includes('class="tal"'));
    if (lang === 'ja') await p.screenshot({ path: SHOT + '/book79_detail.png' });
    // 外す（確認つき・書は戻らない）
    await p.click('[data-a=bookOffAsk]'); await p.waitForTimeout(200);
    ok(L + 'remove asks first', await p.$('[data-a=bookOff]'));
    await p.click('[data-a=bookOff]'); await p.waitForTimeout(300);
    const a2 = await p.evaluate(id => ({ book: E.getItem(G, id).book, n: E.bookCount(G) }), st.id);
    ok(L + 'removed, not returned', !a2.book && a2.n === 1);
    // ch80 ゲームオーバー → 書は持ち越し・引き継いだ子は書つき
    const go = await p.evaluate(() => { closeSheet(); E.addBook(G, 'stout'); G.over = true; openSheet(gameOverSheet); const t = document.querySelector('#sheet-root').innerHTML; closeSheet(); $('#app').classList.remove('dim'); return /tal-n/.test(t); });
    ok(L + 'game over shows books kept', go);
    const rs = await p.evaluate(id => { const it = E.getItem(G, id); it.book = 'brawn'; const m = loadMeta(); m.heir = [{ id: it.id, kind: it.kind, type: it.type, trait: null, book: it.book }]; saveMeta(m); const before = E.bookCount(G); restart(); talkQ = []; renderTalk(); closeSheet();
      const h = G.items.find(i => i.heir && i.type === it.type); return { before, after: E.bookCount(G), sharp: E.booksOf(G).sharp, hb: h && h.book, day: G.day, over: !!G.over }; }, st.id);
    ok(L + 'restart keeps unused books', rs.before === 2 && rs.after === 2 && rs.sharp === 1 && rs.day === 1 && !rs.over);
    ok(L + 'restart: legacy item keeps its book', rs.hb === 'brawn');
    // 手持ちタブに書の一覧
    const bag = await p.evaluate(() => { closeSheet(); flow.bagTab = 'bag'; openSheet(bagSheet); return document.querySelectorAll('#sheet-root .bk-row').length; });
    ok(L + 'bag lists books', bag === 2);
    // 結果画面に落とした書
    const rn = await p.evaluate(() => { const t = bookNote({ book: { k: 'brawn', cls: 'warrior' } }); return t.includes(E.bookName('brawn')) && t.includes(E.CLASSES.warrior.name); });
    ok(L + 'result note names book and class', rn);
    // 遊び方
    const hp = await p.evaluate(() => { closeSheet(); openSheet(helpSheet); const t = document.querySelector('#sheet-root').innerHTML; return { h: /<h3>(才能の書|Talent Books)<\/h3>/.test(t), n: (t.match(/class="tal"/g) || []).length }; });
    ok(L + 'help explains books + lists all', hp.h && hp.n >= 69);
    // 罠の詳細：書で盗賊の欄が変わる
    const sp = await p.evaluate(() => { closeSheet(); const t = G.items.find(i => i.kind === 'trap'); t.book = 'heavy'; return spotTxt(t); });
    ok(L + 'trap detail shows harder to detect', /にくい|Harder/.test(sp));
    ok(L + 'no errors', errs.length === 0);
    if (errs.length) console.log(errs);
    await ctx.close();
  }
  await b.close();
  const bad = Object.entries(res).filter(([, v]) => !v);
  for (const [k] of bad) console.log('NG', k);
  console.log(`book80 ${Object.keys(res).length - bad.length}/${Object.keys(res).length}`);
})();
