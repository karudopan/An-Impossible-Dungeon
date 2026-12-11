// ch82 伝説の冒険者（301日目より先の本番だけ・低い確率・5種・来る10日前に予告）＋ ch83 伝説の書（専用3冊・ふつうの確率で落とす）・冒険者の絵の画風の統一 のテスト
// node legend83_test.js [index.html] [old.html]   ※ scratchpad（ph/package/dist/phaser.min.js がある場所）で実行
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const OLD = process.argv[3] || '';
const SHOT = process.env.SHOT || __dirname;
const res = {}; const ok = (k, v) => { res[k] = !!v; };
const html = fs.readFileSync(FILE, 'utf8');
const mul = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const load = h => new Function(h.split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')();
globalThis.EN = false;
const E = load(html);
const LEG = E.LEGENDS;
let legendFc = null;

// ---------- エンジン ----------
{
  ok('5 legends', LEG.length === 5 && new Set(LEG).size === 5);
  ok('legends are boss-only classes with name/desc/ch', LEG.every(k => { const c = E.CLASSES[k]; return c && c.legend && c.boss && c.name && c.desc && c.ch && !c.from; }));
  ok('legend names unique and differ from other classes', new Set(Object.values(E.CLASSES).map(c => c.name)).size === Object.keys(E.CLASSES).length);
  ok('each legend has its own name', LEG.every(k => E.LEGEND_NAMES[k]) && new Set(LEG.map(k => E.LEGEND_NAMES[k])).size === 5);
  ok('legends in party order', LEG.every(k => E.ADV_ORDER.includes(k)));
  ok('dragoon stands at the front (guards)', E.ADV_ORDER[0] === 'ldragoon');
  // それぞれ違う能力の組み合わせ
  const sig = k => { const c = E.CLASSES[k]; return ['iai', 'dodge', 'brave', 'mend', 'detect', 'sap', 'heal', 'cure', 'grace', 'aura', 'shield', 'cover', 'reflect', 'terror', 'foresee'].filter(f => c[f]).join(','); };
  ok('5 different ability sets', new Set(LEG.map(sig)).size === 5);
  ok('stronger than base classes', LEG.every(k => { const a = E.makeAdv(k, 300, 1), w = E.makeAdv('warrior', 300, 2), m = E.makeAdv('mage', 300, 3); return a.hp + a.atk * 6 > Math.min(w.hp + w.atk * 6, m.hp + m.atk * 6); }));
  // 300日目までは出ない／乱数の流れも前と同じ
  let early = 0, same = true;
  const O = OLD ? load(fs.readFileSync(OLD, 'utf8')) : null;
  for (let seed = 1; seed <= 300; seed++) for (let cy = 1; cy <= 30; cy++) {
    const f = E.makeForecast(cy, mul(seed * 97 + cy));
    if (f.legend || f.members.some(m => LEG.includes(m.cls))) early++;
    if (O && O.makeForecast && JSON.stringify(f) !== JSON.stringify(O.makeForecast(cy, mul(seed * 97 + cy)))) same = false;
  }
  ok('never before day 301 (cycles 1-30)', early === 0);
  if (O && O.makeForecast) ok('forecasts up to day 300 unchanged from before', same);
  // 301日目より先：低い確率
  let n = 0, hit = 0; const kinds = {};
  for (let seed = 1; seed <= 3000; seed++) for (const cy of [31, 32, 37, 44, 60]) {
    const f = E.makeForecast(cy, mul(seed * 131 + cy)); n++;
    const L = f.members.filter(m => LEG.includes(m.cls));
    if (f.legend) { hit++; kinds[f.legend] = (kinds[f.legend] || 0) + 1; }
    if (L.length !== (f.legend ? 1 : 0)) early = -1;
    if (f.legend && !legendFc && cy === 33 - 1) legendFc = f;
    if (f.legend) {
      const m = L[0], others = f.members.filter(x => !LEG.includes(x.cls));
      if (m.cls !== f.legend || m.lv !== f.lv + E.LEGEND_LV || f.members.length !== f.n || f.name !== E.legendTitle(f.legend) || m.nm !== E.LEGEND_NAMES[f.legend]) early = -2;
      if (others.some(x => Math.abs(x.lv - f.lv) > 1)) early = -3;
    }
  }
  const rate = hit / n;
  console.log('legend rate', rate.toFixed(3), kinds);
  ok(`low chance after day 300 (${(rate * 100).toFixed(1)}%)`, rate > 0.08 && rate < 0.16);
  ok('all 5 legends appear', LEG.every(k => kinds[k] > 100));
  ok('exactly one legend, Lv+6, party size unchanged, titled', early === 0);
  ok('legendTitle format', E.legendTitle('lsword') === '伝説の剣聖ムラクモ');
  // 本番だけ：襲来には来ない
  let raid = 0;
  for (let seed = 1; seed <= 400; seed++) {
    const s = E.newGame(mul(seed), {}, []); s.cycle = 31 + (seed % 20); s.day = 1 + (seed % 9);
    if (E.makeDailyParty(s, mul(seed + 7)).some(m => LEG.includes(m.cls))) raid++;
  }
  ok('never in daily raids', raid === 0);
  ok('not in the class pool', [31, 40, 80].every(c => E.classPool ? !E.classPool(c).some(k => LEG.includes(k)) : true));
  // 予告は本番の10日前（前の本番のすぐあとに次の顔ぶれが決まる）
  {
    const s = E.newGame(mul(5), {}, []); s.cycle = 30; s.day = 10;
    let got = null;
    for (let seed = 1; seed < 400 && !got; seed++) { const c = JSON.parse(JSON.stringify(s)); E.startNextCycle(c, mul(seed)); if (c.forecast.legend) got = c; }
    ok('flag set when the cycle starts: 10 days before the Boss Raid', got && got.cycle === 31 && got.day === 1 && E.daysToBoss(got) === 9 && E.totalDays(got) === 301);
  }
  // 戦い：伝説の冒険者が入っても回る
  {
    const s = E.newGame(mul(8), {}, []); s.cycle = 33; s.day = 10; s.forecast = legendFc;
    let fine = true;
    for (const k of LEG) {
      const sp = legendFc.members.map(m => (LEG.includes(m.cls) ? { ...m, cls: k } : m));
      try { const r = E.battle(JSON.parse(JSON.stringify(s)), sp, mul(k.length), true, { traits: legendFc.traits }); if (!r.party.some(a => a.cls === k)) fine = false; } catch (e) { console.log(k, e); fine = false; }
    }
    ok('battle runs with each legend', fine);
  }
  // ch83 伝説の書：それぞれ専用の3冊（罠用・モンスター用）。落ちる確率はほかの冒険者と同じ
  {
    ok('each legend has 3 books of its own', LEG.every(k => (E.BOOK_CLS[k] || []).length === 3 && E.BOOK_CLS[k].every(b => E.BOOKS[b] && E.BOOKS[b].cls === k)));
    ok('15 legend books, all new', new Set(LEG.flatMap(k => E.BOOK_CLS[k])).size === 15);
    ok('legend books mix trap and monster', LEG.every(k => E.BOOK_CLS[k].some(b => E.BOOKS[b].kind === 'mon')) && LEG.flatMap(k => E.BOOK_CLS[k]).some(b => E.BOOKS[b].kind === 'trap'));
    ok('legend books have two effects each', LEG.flatMap(k => E.BOOK_CLS[k]).every(b => { const a = E.bookDef(b).add; return Object.keys(a).filter(f => !['dmgUp', 'spotUp', 'atk', 'hp'].includes(f) || (f === 'hp' && a.hp > 0) || (f === 'dmgUp' && a.dmgUp > 0)).reduce((n, f) => n + (f === 'set' ? Object.keys(a.set).length : 1), 0) >= 2; }));
    // 使えて、戦いで働く（どのモンスター・罠に付けても能力が正しく出る）
    let fits = 0, bad = [];
    for (const b of LEG.flatMap(k => E.BOOK_CLS[k])) {
      const kind = E.BOOKS[b].kind, D = kind === 'mon' ? E.MONSTERS : E.TRAPS; let n = 0;
      for (const type of Object.keys(D)) { const it = { kind, type, lv: 8, trait: kind === 'mon' ? null : undefined }; if (E.bookFits(it, b)) { n++; const x = { ...it, book: b }; if (kind === 'mon') { const q = E.itemStats(x); if (!(q.hp > 0 && q.atk > 0)) bad.push(b + type); } else if (!(E.trapDmgIt(x) > 0)) bad.push(b + type); } }
      if (n >= 5) fits++; else bad.push(b + ':fits' + n);
    }
    ok('every legend book fits many species, stats sane', fits === 15 && !bad.length);
    if (bad.length) console.log(bad.slice(0, 10));
    let drops = 0, own = true; const N = 4000;
    for (let seed = 1; seed <= N; seed++) {
      const s = E.newGame(mul(seed), {}, []); const lg = LEG[seed % 5];
      const b = E.dropBook(s, { breached: false, party: [{ cls: lg, hp: 0 }] }, true, mul(seed * 7));
      if (b) { drops++; if (b.cls !== lg || !E.BOOK_CLS[lg].includes(b.k)) own = false; }
    }
    ok(`legend books drop at the normal boss rate (${(drops / N * 100).toFixed(1)}%)`, Math.abs(drops / N - E.BOOK_DROP.boss) < 0.025);
    ok('a dropped book is that legend\'s own', own);
    const s = E.newGame(mul(1), {}, []);
    ok('no book if they break through', !E.dropBook(s, { breached: true, party: [{ cls: 'lsword', hp: 0 }] }, true, mul(1)));
    ok('ordinary drop rate unchanged', E.BOOK_DROP.raid === 0.03 && E.BOOK_DROP.boss === 0.15);
    const s2 = E.newGame(mul(2), {}, []); s2.cycle = 33; s2.day = 10; s2.forecast = legendFc;
    const d0 = E.dpointOf(s2);
    const fake = { breached: false, participants: [], src: {}, defeated: 6, party: legendFc.members.map(m => ({ cls: m.cls, hp: 0 })) };
    const st = E.settle(s2, fake, true, mul(3));
    ok('settle records the legend', st.legend === legendFc.legend && s2.legendsBeaten === 1);
    ok('+50 D-POINTS per legend', Math.round((E.dpointOf(s2) - d0) / (1 + 0.1 * E.metaLv(s2, 'dpBonus'))) === E.LEGEND_DP);
    const s3 = E.newGame(mul(2), {}, []);
    const st3 = E.settle(s3, { breached: false, participants: [], src: {}, defeated: 3, party: [{ cls: 'warrior', hp: 0 }] }, true, mul(3));
    ok('no legend record otherwise', !st3.legend && !s3.legendsBeaten);
  }
}

// ---------- ch83 冒険者の絵：勇者・僧侶・戦士と同じ体つき ----------
{
  const SP = {}; for (const l of html.split('\n')) { const m = l.match(/^  (\w+?)([01]): (\[.*\]),$/); if (m && E.CLASSES[m[1]]) (SP[m[1]] = SP[m[1]] || [])[+m[2]] = JSON.parse(m[3].replace(/'/g, '"')); }
  const cls = Object.keys(E.CLASSES);
  ok('every class has 2 frames of 16x16', cls.every(k => SP[k] && [0, 1].every(f => SP[k][f] && SP[k][f].length === 16 && SP[k][f].every(r => r.length === 16))));
  ok('frame 2: bobbed down one row, feet squashed (same as the hero)', cls.every(k => SP[k][1][0] === '.'.repeat(16) && SP[k][1].slice(1, 15).join() === SP[k][0].slice(0, 14).join() && /#{6,}/.test(SP[k][1][15])));
  // 顔（目）の高さと、足元（影の行）の位置がそろっている
  const eyeRow = a => a.findIndex(r => /SKSK|KSKS|xRxR|wRwR|K3KK3|R#R/.test(r));
  const rows = cls.map(k => [k, eyeRow(SP[k][0])]);
  ok('eyes on rows 6-8 for every class (' + rows.filter(([, r]) => r < 6 || r > 8).map(([k, r]) => k + ':' + r).join(',') + ')', rows.every(([, r]) => r >= 6 && r <= 8));
  // ch84 占い師と魔王の描き直し
  const has = (k, re) => SP[k][0].some(r => re.test(r));
  ok('ch84 seer: turban jewel (Y) on the head and a crystal ball (C) in the right hand', /Y/.test(SP.seer[0].slice(2, 7).join()) && SP.seer[0].slice(7, 12).some(r => /C/.test(r.slice(11))));
  ok('ch84 seer: starry robe (v + Y on the body rows)', SP.seer[0].slice(10, 14).every(r => /v/.test(r)) && SP.seer[0].slice(10, 14).some(r => /Y/.test(r)));
  // ch85 魔王をもう一度描き直し：角＋冠・白い顔に赤い目・左に赤いマント・右手に紫の炎
  ok('ch85 maou: curved horns (e/E) on both sides of a gold crown (3 points, red gem)', [1, 2, 3].every(y => /[eE]/.test(SP.maou[0][y].slice(0, 3)) && /[eE]/.test(SP.maou[0][y].slice(10, 13))) && (SP.maou[0][2].match(/Y/g) || []).length === 3 && /yYrYy/.test(SP.maou[0][3]));
  ok('ch85 maou: pale face with red eyes, hair shadowing the brow (unlike the dark mage)', /xwRwRx/.test(SP.maou[0][7]) && /xwrwrx/.test(SP.maou[0][8]) && /U/.test(SP.maou[0][6]) && !SP.darkmage[0].some(r => /xwRwRx/.test(r)));
  ok('ch85 maou: red cape on the left, purple flame over the right palm', SP.maou[0].slice(9, 14).every(r => /[rq]/.test(r.slice(0, 3))) && SP.maou[0].slice(5, 8).every(r => /[pPuW]/.test(r.slice(12))) && /W/.test(SP.maou[0][6].slice(12)));
  ok('feet on the bottom rows for every class', cls.every(k => /#/.test(SP[k][0][15]) && SP[k][0][15].replace(/\./g, '').length >= 6));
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
    await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); const st = document.createElement('style'); st.textContent = '#tut-root{display:none!important}'; document.head.appendChild(st); });
    ok(L + 'sprites: 2 frames of 16x16 for each legend', await p.evaluate(ks => ks.every(k => [0, 1].every(f => { const r = SPR16[k + f]; return r && r.length === 16 && r.every(x => x.length === 16 && /^[^\s]+$/.test(x) && [...x].every(ch => ch === '.' || SP_PAL[ch])); })), LEG));
    // 前の本番が終わる → 次の周が始まる（=本番の10日前）に予告とピコの会話
    const fc0 = await p.evaluate(() => { G.cycle = 32; G.day = 10; G.bossesBeaten = 31; G.milestone = 300; G.clear300 = true;
      for (let seed = 1; seed < 2000; seed++) { const f = E.makeForecast(33, E.seeded(seed)); if (f.legend === 'lsword') { window.__fc = f; break; } }
      const orig = E.startNextCycle; E.startNextCycle = s => { s.cycle++; s.day = 1; s.forecast = JSON.parse(JSON.stringify(window.__fc)); }; finishCycle(); E.startNextCycle = orig; return G.forecast; });
    await p.waitForTimeout(700);
    const tk = await p.evaluate(() => ({ t: (document.querySelector('#talk-root') || {}).textContent || '', q: JSON.stringify(talkQ || []) }));
    ok(L + 'Pico announces the legend 10 days ahead', fc0.legend === 'lsword' && (tk.t + tk.q).includes(lang === 'ja' ? '伝説の剣聖' : 'Legendary Sword Saint') && (tk.t + tk.q).includes('330'));
    if (lang === 'ja') await p.screenshot({ path: SHOT + '/legend83_talk.png' });
    // 会話の2つめは本人のせりふ
    await p.evaluate(() => { const q = document.querySelector('#talk-root .talk'); if (q) q.click(); }); await p.waitForTimeout(900);
    await p.evaluate(() => { const q = document.querySelector('#talk-root .talk'); if (q) q.click(); }); await p.waitForTimeout(900);
    const tk2 = await p.evaluate(() => (document.querySelector('#talk-root') || {}).textContent || '');
    ok(L + 'the legend speaks', tk2.includes(lang === 'ja' ? 'ムラクモ' : 'Murakumo'));
    if (lang === 'ja') await p.screenshot({ path: SHOT + '/legend83_talk2.png' });
    await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); refreshHome(); }); await p.waitForTimeout(400);
    // 予告欄：正体がわかる前でも伝説の冒険者は見えている
    const fw = await p.evaluate(() => { const f = document.querySelector('.fc'); const imgs = [...f.querySelectorAll('.fc-mem img')].map(i => i.getAttribute('src'));
      const k = G.forecast.legend, i = G.forecast.members.findIndex(m => m.cls === k);
      return { top: (f.querySelector('.fc-t') || {}).textContent || '', legend: f.classList.contains('legend'), flag: (f.querySelector('.lg-flag') || {}).textContent || '', shown: imgs[i] === ico(advKey(k), 'm').match(/src="([^"]+)"/)[1], others: imgs.filter((s, j) => j !== i).every((s, j) => s !== ico(advKey(G.forecast.members.filter(m => m.cls !== k)[j].cls), 'm').match(/src="([^"]+)"/)[1]), revealed: revealed(), fit: (() => { const r = f.getBoundingClientRect(); return [...f.querySelectorAll('*')].every(k => { const q = k.getBoundingClientRect(); return !q.width || (q.bottom <= r.bottom - 5 && q.right <= r.right - 5 && q.top >= r.top + 5); }); })() && document.documentElement.scrollWidth <= innerWidth }; });
    ok(L + 'forecast window flagged gold with countdown', fw.legend && /9/.test(fw.top) && fw.flag.includes(lang === 'ja' ? '伝説の剣聖が来る' : 'Legendary Sword Saint coming'));
    ok(L + 'legend visible before reveal, others still hidden', !fw.revealed && fw.shown && fw.others);
    ok(L + 'forecast window fits', fw.fit);
    if (lang === 'ja') await p.screenshot({ path: SHOT + '/legend83_home.png' });
    if (lang === 'en') await p.screenshot({ path: SHOT + '/legend83_home_en.png' });
    // 予告シート
    await p.click('.fc'); await p.waitForTimeout(400);
    const fs1 = await p.evaluate(() => { const r = document.querySelector('#sheet-root'); return { card: !!r.querySelector('.lg-card'), row: r.querySelectorAll('.row.lg-row').length, hidden: [...r.querySelectorAll('.row')].filter(x => /？？？|\?\?\?/.test(x.textContent)).length, t: r.textContent, fit: document.documentElement.scrollWidth <= innerWidth }; });
    ok(L + 'forecast sheet: legend card + row, rest hidden', fs1.card && fs1.row === 1 && fs1.hidden === 5 && fs1.fit);
    ok(L + 'forecast sheet tells the reward', fs1.t.includes(lang === 'ja' ? '伝説の書（居合の極意・剣聖の見切り・斬滅の刃）' : 'Legend Books (Iai Mastery, Sword Saint\'s Eye, Annihilating Edge)'));
    if (lang === 'ja') await p.screenshot({ path: SHOT + '/legend83_sheet.png' });
    // 本番の日：ボタン・ピコ・カットイン
    await p.evaluate(() => { closeSheet(); G.day = 9; nextDay(); }); await p.waitForTimeout(2200);
    const bd = await p.evaluate(() => ({ btn: (document.querySelector('[data-a=boss]') || {}).textContent || '', t: ((document.querySelector('#talk-root') || {}).textContent || '') + JSON.stringify(talkQ || []), flag: (document.querySelector('.lg-flag') || {}).textContent || '' }));
    ok(L + 'boss button names the legend', bd.btn.includes(lang === 'ja' ? '伝説の剣聖ムラクモ' : 'Legendary Sword Saint Murakumo'));
    ok(L + 'boss-day talk with the legend', bd.t.includes(lang === 'ja' ? 'ムラクモ' : 'Murakumo'));
    ok(L + 'boss-day flag', bd.flag.includes(lang === 'ja' ? '伝説の剣聖襲来！' : 'Legendary Sword Saint is here'));
    if (lang === 'ja') await p.screenshot({ path: SHOT + '/legend83_bossday.png' });
    await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); });
    const ci = await p.evaluate(() => { cutIn(G.forecast.members, true, () => {}); const c = document.querySelector('.cutin'); return { leg: c && c.classList.contains('legend'), t: c ? c.textContent : '' }; });
    await p.waitForTimeout(700);
    ok(L + 'gold cut-in with the legend name', ci.leg && ci.t.includes(lang === 'ja' ? '伝説の剣聖' : 'Legendary Sword Saint'));
    if (lang === 'ja') await p.screenshot({ path: SHOT + '/legend83_cutin.png' });
    await p.waitForTimeout(1500);
    // 戦い（画面）：伝説の冒険者入りの本番が最後まで回る
    await p.evaluate(() => { startBattle(G.forecast.members, true); }); await p.waitForTimeout(1200);
    if (lang === 'ja') await p.screenshot({ path: SHOT + '/legend83_battle.png' });
    await p.evaluate(() => { if (bt && bt.mode === 'battle') skipBattle(); }); await p.waitForTimeout(1500);
    ok(L + 'battle with the legend: no errors', errs.length === 0);
    // 結果画面のメモ
    const rn = await p.evaluate(() => { const t = bookNote({ legend: 'lsword', book: { k: 'iaido', cls: 'lsword' } }); return t; });
    ok(L + 'result note: legend repelled + legend drops book', rn.includes('lg-got') && rn.includes(lang === 'ja' ? '伝説の剣聖</b>を撃退' : 'Legendary Sword Saint</b>') && rn.includes(lang === 'ja' ? '伝説の剣聖が才能の書「<b>居合の極意の書' : 'The Legendary Sword Saint dropped a Talent Book: <b>Book of Iai Mastery'));
    ok(L + 'result note without legend unchanged', !(await p.evaluate(() => bookNote({ book: { k: 'brawn', cls: 'warrior' } }))).includes('lg-got'));
    // 結果画面（本物）
    const rs = await p.evaluate(() => { closeSheet(); talkQ = []; renderTalk(); const res = E.battle(JSON.parse(JSON.stringify(G)), G.forecast.members, E.seeded(4), true, { traits: [] }); res.breached = false; res.party.forEach(a => { a.hp = 0; }); res.defeated = res.party.length; res.survivors = []; G.legendsBeaten = 0;
      const set = E.settle(G, res, true, E.seeded(4)); flow.res = res; flow.set = set; flow.isBoss = true; openSheet(resultSheet); const r = document.querySelector('#sheet-root'); return { lg: !!r.querySelector('.lg-got'), bk: !!r.querySelector('.bk-got'), n: G.legendsBeaten, fit: document.documentElement.scrollWidth <= innerWidth }; });
    ok(L + 'result sheet shows legend repelled', rs.lg && rs.n === 1 && rs.fit);
    if (lang === 'ja') await p.screenshot({ path: SHOT + '/legend83_result.png' });
    // ゲームオーバー：撃退した伝説の冒険者の数
    const go = await p.evaluate(() => { closeSheet(); G.over = true; G.dpAwarded = null; openSheet(gameOverSheet); const t = document.querySelector('#sheet-root').textContent; closeSheet(); $('#app').classList.remove('dim'); return t; });
    ok(L + 'game over lists legends repelled', go.includes(lang === 'ja' ? '撃退した伝説の冒険者' : 'Legends repelled') && go.includes('+50'));
    // 遊び方には決まりだけ。5人の伝説の冒険者は ch90 から冒険者図鑑の「伝説の冒険者」の段に載る
    const hp = await p.evaluate(() => { closeSheet(); openSheet(helpSheet); const t = document.querySelector('#sheet-root').innerHTML; closeSheet(); return t; });
    ok(L + 'help: legend rule', hp.includes(lang === 'ja' ? '伝説の冒険者' : 'legendary adventurer'));
    const zk = await p.evaluate(() => { const m = advMeta(); E.LEGENDS.forEach(k => { m.adv[k] = 1; m.advv[k] = 1; }); saveMeta(m); flow.zkKind = 'adv'; flow.zkSel = null; openSheet(zukanSheet); const sec = [...document.querySelectorAll('#sheet-root .zk-sec')].pop(); const t = sec ? sec.innerText : ''; flow.zkSel = E.LEGENDS[0]; renderSheet(); const d = document.querySelector('#sheet-root').innerText; closeSheet(); return { all: E.LEGENDS.every(k => t.includes(E.CLASSES[k].name)), t, d }; });
    ok(L + 'records: 5 legends listed', zk.all && /伝説の冒険者|Legendary Adventurers/.test(zk.t) && (lang === 'ja' ? zk.d.includes('301日目より先の本番に、まれに') : zk.d.includes('Boss Raids after day 300 (rarely)')));
    // 伝説なしの本番は今までどおり
    const nf = await p.evaluate(() => { G.forecast = E.makeForecast(34, E.seeded(1)); while (G.forecast.legend) G.forecast = E.makeForecast(34, E.seeded(Math.floor(Math.random() * 1e6))); G.day = 3; G.over = false; goHome(); refreshHome(); const f = document.querySelector('.fc'); return { leg: f.classList.contains('legend'), flag: !!f.querySelector('.lg-flag') }; });
    ok(L + 'no legend: plain forecast', !nf.leg && !nf.flag);
    ok(L + 'no errors', errs.length === 0);
    if (errs.length) console.log(errs);
    await ctx.close();
  }
  await b.close();
  const bad = Object.entries(res).filter(([, v]) => !v);
  for (const [k] of bad) console.log('NG', k);
  console.log(`legend83 ${Object.keys(res).length - bad.length}/${Object.keys(res).length}`);
})();
