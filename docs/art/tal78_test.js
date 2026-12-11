// ch78 才能（Lv3・Lv6・Lv10で3つの候補から1つ選ぶ）のテスト
// node tal78_test.js [index.html]   ※ scratchpad（ph/package/dist/phaser.min.js がある場所）で実行
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const SHOT = process.env.SHOT || __dirname;
const res = {}; const ok = (k, v) => { res[k] = !!v; };
const html = fs.readFileSync(FILE, 'utf8');
const mul = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

// ---------- エンジン ----------
{
  const E = new Function(html.split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')();
  const rng = mul(7);
  ok('TAL_LV', E.TAL_LV.length >= 2 && E.TAL_LV.every((l, i) => i === 0 || l > E.TAL_LV[i - 1]));
  const L = E.TAL_LV, top = L[L.length - 1];
  ok('trap talents >= 15', Object.keys(E.TRAP_TAL).length >= 15);
  ok('trap talents have JA name/desc', Object.values(E.TRAP_TAL).every(t => t.name && t.desc && t.add));
  ok('monster talents >= 20', Object.keys(E.MON_TAL).length >= 20 && Object.values(E.MON_TAL).every(t => t.name && t.desc && t.add));
  // 才能は「伸ばす代わりに削る」：狙う相手を変えるだけのもの以外は、必ず何かが下がる
  const cost = t => t.dmgUp < 0 || t.spotUp > 0 || t.atk < 0 || t.hp < 0;
  ok('trap talents carry a cost', Object.values(E.TRAP_TAL).every(t => cost(t.add)));
  ok('monster talents carry a cost (except targeting)', Object.values(E.MON_TAL).every(t => cost(t.add) || (t.add.set && t.add.set.ai)));
  ok('talent names unique', new Set([...Object.values(E.TRAP_TAL), ...Object.values(E.MON_TAL)].map(t => t.name)).size === Object.keys(E.TRAP_TAL).length + Object.keys(E.MON_TAL).length);
  ok('monster talent names differ from traits', Object.values(E.MON_TAL).every(t => !Object.values(E.TRAITS).some(x => x.name === t.name)));
  // 才能の枠
  const m0 = { kind: 'mon', type: 'goblin', lv: L[0] - 1, exp: 0, trait: 'tough' };
  ok('no slot below first Lv', E.talSlots(m0) === 0 && !E.talPending(m0) && E.talentOffer(m0, rng) === null);
  m0.lv = L[0]; ok('1 slot at first Lv', E.talSlots(m0) === 1 && E.talPending(m0));
  ok('asleep: not pending', !E.talPending({ ...m0, sleep: true }));
  // 候補は選ぶまで変わらない／候補にないものは選べない
  const o1 = E.talentOffer(m0, rng).ids.slice(), o2 = E.talentOffer(m0, mul(99)).ids;
  ok('offer persists', JSON.stringify(o1) === JSON.stringify(o2) && o1.length === 3);
  const notIn = Object.keys(E.MON_TAL).find(k => !o1.includes(k));
  ok('cannot choose outside offer', !E.chooseTalent(m0, notIn) && !(m0.tal || []).length);
  ok('choose from offer', E.chooseTalent(m0, o1[1]) && m0.tal[0] === o1[1] && !m0.offer && !E.talPending(m0));
  // 全モンスター・全罠で、最高Lvまで選んでも候補がおかしくならない
  let monBad = [], trapBad = [], monN = 0, trapN = 0, aiBad = 0, capBad = 0;
  for (const type of Object.keys(E.MONSTERS)) for (let rep = 0; rep < 6; rep++) {
    const r = mul(type.length * 131 + rep);
    const it = { kind: 'mon', type, lv: top, exp: 0, trait: E.rollTrait(type, r) };
    while (E.talPending(it)) {
      const o = E.talentOffer(it, r);
      if (!o.ids.length) { monBad.push(type + ':empty'); break; }
      if (new Set(o.ids).size !== o.ids.length) monBad.push(type + ':dup');
      if (o.ids.some(k => (it.tal || []).includes(k) || !E.MON_TAL[k])) monBad.push(type + ':owned');
      E.chooseTalent(it, o.ids[Math.floor(r() * o.ids.length)]); monN++;
    }
    const X = E.traitMix(it), M = E.MONSTERS[type], D = E.monDef(it);
    const ais = [E.TRAITS[it.trait], ...it.tal.map(k => E.MON_TAL[k].add)].filter(t => t && t.set && t.set.ai).length;
    if (ais > 1 || (ais && (M.ai === 'all'))) aiBad++;
    if ((X.atk || 0) < -0.61 || (X.hp || 0) < -0.41) monBad.push(type + ':neg');
    if ((D.evade || 0) > 0.7001 || (D.armor || 0) > 0.7001) capBad++;
    const st = E.itemStats(it); if (!(st.hp > 0 && st.atk > 0)) monBad.push(type + ':stat');
  }
  for (const type of Object.keys(E.TRAPS)) for (let rep = 0; rep < 4; rep++) {
    const r = mul(type.length * 71 + rep);
    const it = { kind: 'trap', type, lv: top, exp: 0 };
    while (E.talPending(it)) {
      const o = E.talentOffer(it, r);
      if (!o.ids.length) { trapBad.push(type + ':empty'); break; }
      if (new Set(o.ids).size !== o.ids.length) trapBad.push(type + ':dup');
      const T = E.trapDefOf(it);
      if (o.ids.some(k => (it.tal || []).includes(k) || (E.TRAP_TAL[k].ok && !E.TRAP_TAL[k].ok(T)))) trapBad.push(type + ':invalid');
      E.chooseTalent(it, o.ids[Math.floor(r() * o.ids.length)]); trapN++;
    }
    const T = E.trapDefOf(it);
    if (T.entry && T.deep) trapBad.push(type + ':entry+deep');
    if (!(E.trapDmgIt(it) > 0)) trapBad.push(type + ':dmg');
    if (E.TRAPS[type] === T && it.tal.length) trapBad.push(type + ':nomerge');
  }
  ok(`every monster gets valid offers up to Lv${top} (${monN} picks)`, monBad.length === 0);
  ok('one targeting rule per monster', aiBad === 0);
  ok('evade/armor caps hold with talents', capBad === 0);
  ok(`every trap gets valid offers up to Lv${top} (${trapN} picks)`, trapBad.length === 0);
  if (monBad.length || trapBad.length) console.log(monBad.slice(0, 10), trapBad.slice(0, 10));
  // traitMix：数値は足す・生まれつきの名前のまま
  const mx = { kind: 'mon', type: 'goblin', lv: top, trait: 'tough', tal: ['shell'] };
  const Tt = E.TRAITS.tough, Ti = E.MON_TAL.shell.add;
  ok('traitMix adds numbers', Math.abs((E.traitMix(mx).hp || 0) - ((Tt.hp || 0) + (Ti.hp || 0))) < 1e-9 && Math.abs((E.traitMix(mx).armor || 0) - ((Tt.armor || 0) + (Ti.armor || 0))) < 1e-9);
  ok('traitMix keeps birth name', E.traitMix(mx).name === Tt.name && E.traitOf(mx).name === Tt.name);
  ok('monster talent changes stats', JSON.stringify(E.monDef(mx)) !== JSON.stringify(E.monDef({ ...mx, tal: [] })));
  // 罠：才能が性能に入る
  const tr = { kind: 'trap', type: 'spike', lv: top, exp: 0, tal: ['sharp'] };
  ok('sharp raises shown damage', E.trapDmgIt(tr) > E.trapDmg('spike', top));
  const tv = { kind: 'trap', type: 'spike', lv: top, tal: ['venom', 'hidden'] };
  ok('venom/hidden merge into trap', E.trapDefOf(tv).poison === true && E.trapDefOf(tv).undetectable === true && !E.TRAPS.spike.poison && !E.TRAPS.spike.undetectable);
  // 戦闘：同じ乱数で、鋭い仕掛けの罠はダメージが増える
  const fight = tal => {
    Math.random = mul(5); const s = E.newGame(mul(3), {}, []);
    for (const it of s.items) E.unplace(s, it.id);
    const t = s.items.find(i => i.kind === 'trap'); t.lv = top; t.tal = tal; E.place(s, t.id, 0);
    Math.random = mul(11); const pt = [{ cls: 'warrior', lv: 40 }, { cls: 'warrior', lv: 40 }]; const r = E.battle(s, pt, mul(4));
    return Object.values(r.src).reduce((a, x) => a + x.dmg, 0);
  };
  const d0 = fight([]), d1 = fight(['sharp']);
  ok(`battle: sharp trap deals more (${d0} -> ${d1})`, d1 > d0);
  // 引き継ぎは才能を持ち越さない（Lvが上がれば選び直せる）
  { const s = E.newGame(mul(8), { heirLv: top }, [{ id: 1, kind: 'mon', type: 'goblin', trait: 'tough', tal: ['shell'] }]);
    const h = s.items.find(i => i.heir); ok('heir: talents re-earned', h && !(h.tal || []).length && E.talPending(h)); }
  // 自動選択
  { const s = E.newGame(mul(9), {}, []); s.items.forEach(i => { i.lv = top; }); const n = E.autoTalents(s, mul(2));
    ok('autoTalents fills all slots', n > 0 && s.items.every(i => !E.talPending(i))); }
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
    // 1つめのモンスターを最初の才能Lvに
    const st = await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet();
      const m = G.items.find(i => i.kind === 'mon'); m.lv = E.TAL_LV[0]; refreshHome();
      const dot = document.querySelector('[data-a=upgrade] .tal-dot');
      return { id: m.id, dot: dot ? dot.textContent : null };
    });
    ok(L + 'home upgrade button shows talent badge', st.dot === '1');
    await p.waitForTimeout(300);
    const up = await p.evaluate(id => { openSheet(upgradeSheet); const r = document.querySelector(`#sheet-root .row[data-row="${id}"]`);
      return { note: !!document.querySelector('.tal-note [data-a=talOpen]'), tag: !!(r && r.querySelector('.tal-new')) }; }, st.id);
    ok(L + 'upgrade sheet: talent note + row badge', up.note && up.tag);
    if (lang === 'ja') await p.screenshot({ path: SHOT + '/tal78_up.png' });
    // 詳細 → 才能を選ぶ
    await p.evaluate(id => openItem(id), st.id); await p.waitForTimeout(300);
    ok(L + 'detail: talent section with choose button', await p.$('.it-sec.tal [data-a=talOpen]'));
    await p.click('.it-sec.tal [data-a=talOpen]'); await p.waitForTimeout(300);
    const ids1 = await p.$$eval('.tal-card', a => a.map(e => e.dataset.k));
    ok(L + 'talent sheet: 3 cards', ids1.length === 3);
    if (lang === 'ja') await p.screenshot({ path: SHOT + '/tal78_pick.png' });
    const ov = await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth && [...document.querySelectorAll('.tal-card')].every(e => e.scrollWidth <= e.clientWidth + 1));
    ok(L + 'talent sheet fits width', ov);
    await p.click('[data-a=talBack]'); await p.waitForTimeout(250);
    ok(L + '"later" returns to detail', await p.$('.it-sec.tal'));
    await p.click('.it-sec.tal [data-a=talOpen]'); await p.waitForTimeout(250);
    const ids2 = await p.$$eval('.tal-card', a => a.map(e => e.dataset.k));
    ok(L + 'offer unchanged after reopening', JSON.stringify(ids1) === JSON.stringify(ids2));
    const saved = await p.evaluate(id => { const s = JSON.parse(localStorage.getItem(SAVE_KEY)); const it = s.items.find(i => i.id === id); return it && it.offer && it.offer.ids; }, st.id);
    ok(L + 'offer saved', JSON.stringify(saved) === JSON.stringify(ids1));
    await p.click(`.tal-card[data-k="${ids1[0]}"]`); await p.waitForTimeout(350);
    const after = await p.evaluate(id => { const it = E.getItem(G, id); return { tal: it.tal, li: document.querySelectorAll('.tal-list li').length, back: !!document.querySelector('.it-sec.tal'), dot: !!document.querySelector('[data-a=upgrade] .tal-dot'), toast: (document.querySelector('#toast-root') || {}).textContent || '' }; }, st.id);
    ok(L + 'choosing applies + back to detail', after.tal && after.tal[0] === ids1[0] && after.li === 1 && after.back);
    ok(L + 'badge gone after choosing', !after.dot);
    ok(L + 'toast names talent', after.toast.length > 4);
    if (lang === 'ja') await p.screenshot({ path: SHOT + '/tal78_detail.png' });
    // 罠：鋭い仕掛けでダメージ表示が増える
    const trap = await p.evaluate(() => { closeSheet(); const t = G.items.find(i => i.kind === 'trap'); t.lv = E.TAL_LV[0]; t.offer = { lv: E.TAL_LV[0], ids: ['sharp', 'venom', 'hidden'] };
      const before = tDmg(t); return { id: t.id, before }; });
    await p.waitForTimeout(300);
    await p.evaluate(id => openTalent(id), trap.id); await p.waitForTimeout(250);
    await p.click('.tal-card[data-k="sharp"]'); await p.waitForTimeout(300);
    const tr2 = await p.evaluate(id => { const t = E.getItem(G, id); return { tal: t.tal, after: tDmg(t), num: itemStat(t), tag: traitTag(t) }; }, trap.id);
    ok(L + 'trap talent: damage shown higher', tr2.after > trap.before && tr2.num.includes(String(tr2.after)));
    ok(L + 'trap row shows talent tag', tr2.tag.includes('class="tal"'));
    // 才能が3つ並んでも一覧が横にはみ出さない
    const wide = await p.evaluate(() => { closeSheet(); const m = G.items.find(i => i.kind === 'mon'); m.lv = E.TAL_LV[E.TAL_LV.length - 1]; E.autoTalents(G, Math.random); refreshHome(); openSheet(upgradeSheet);
      const r = document.querySelector(`#sheet-root .row[data-row="${m.id}"]`); return { n: (m.tal || []).filter(Boolean).length, fit: document.documentElement.scrollWidth <= innerWidth && r && r.scrollWidth <= r.clientWidth + 1 }; });
    ok(L + `row with ${E_TL()} talents fits`, wide.fit && wide.n >= 2);
    // 結果画面の「才能が開花」
    const bloom = await p.evaluate(() => { closeSheet(); const m = G.items.find(i => i.kind === 'trap'); m.tal = []; m.lv = E.TAL_LV[0];
      return E.talPending(m); });
    ok(L + 'pending check for results note', bloom);
    // 遊び方に才能の説明と一覧
    const hp = await p.evaluate(() => { closeSheet(); openSheet(helpSheet); const t = document.querySelector('#sheet-root').innerHTML; return { h: /<h3>(才能|Talents)<\/h3>/.test(t), n: (t.match(/class="tal"/g) || []).length }; });
    ok(L + 'help explains talents + lists all', hp.h && hp.n >= 40);
    // 罠の詳細：盗賊の欄に見破られやすさ
    const sp = await p.evaluate(() => { closeSheet(); const t = G.items.find(i => i.kind === 'trap'); t.tal = ['heavy']; return spotTxt(t); });
    ok(L + 'trap detail shows harder to detect', /にくい|Harder/.test(sp));
    ok(L + 'no errors', errs.length === 0);
    if (errs.length) console.log(errs);
    await ctx.close();
  }
  await b.close();
  const bad = Object.entries(res).filter(([, v]) => !v);
  for (const [k] of bad) console.log('NG', k);
  console.log(`tal78 ${Object.keys(res).length - bad.length}/${Object.keys(res).length}`);
})();
function E_TL() { return 'max'; }
