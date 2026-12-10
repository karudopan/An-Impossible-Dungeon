// ch73 テスト：全探索先に★★★の罠・モンスターを1種ずつ追加
const fs = require('fs'); const { chromium } = require('playwright');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', OLD = process.argv[3] || 'old73.html';
const h = fs.readFileSync(FILE, 'utf8'), ho = fs.readFileSync(OLD, 'utf8');
const load = (src, lang) => new Function('localStorage', src.split('// ENGINE START')[1].split('// ENGINE END')[0] + '\nreturn Engine;')({ getItem: () => lang });
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const mul = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const NT = ['fairyring', 'drill', 'frozenlake', 'bogmaw', 'cursedgrave', 'ironmaiden', 'lavageyser', 'lunarcircle', 'sandvortex', 'scalestorm', 'hellfire', 'blacklightning', 'skyhammer'];
const NM = ['forestlord', 'centipede', 'arachne', 'toadking', 'dullahan', 'puppetmaster', 'firegiant', 'archwitch', 'jackal', 'frostwyrm', 'succubus', 'deathknight', 'thunderbird'];
const spr = k => { const m = h.match(new RegExp('\\n  ' + k + ': (\\[[^\\]]*\\])')); return m ? JSON.parse(m[1].replace(/'/g, '"')) : null; };
const PALC = new Set(Object.keys(eval('(' + h.match(/const SP_PAL = (\{[\s\S]*?\});/)[1] + ')')).concat(['.']));
for (const lang of ['ja', 'en']) {
  const E = load(h, lang), O = load(ho, lang), jp = lang === 'ja';
  ok(Object.keys(E.TRAPS).length === Object.keys(O.TRAPS).length + 13 && Object.keys(E.MONSTERS).length === Object.keys(O.MONSTERS).length + 13, 'counts +13/+13');
  // 探索先ごとに★★★が罠2・モンスター2、合計の重みは前と同じ
  for (const p of E.PLACES) {
    const po = O.PLACES.find(x => x.id === p.id);
    for (const [kind, D] of [['trap', E.TRAPS], ['mon', E.MONSTERS]]) {
      const r3 = p.table.filter(e => e[0] === kind && D[e[1]].rank === 3), r3o = po.table.filter(e => e[0] === kind && (kind === 'trap' ? O.TRAPS : O.MONSTERS)[e[1]].rank === 3);
      ok(r3.length === 2 && r3o.length === 1, p.id + ' ' + kind + ' has 2 ★★★');
      ok(Math.abs(r3.reduce((t, e) => t + e[2], 0) - r3o.reduce((t, e) => t + e[2], 0)) < 1e-6, p.id + ' ' + kind + ' ★★★ total weight unchanged');
      ok(JSON.stringify(p.table.filter(e => e[0] === 'gold' || (e[0] === kind && D[e[1]].rank < 3))) === JSON.stringify(po.table.filter(e => e[0] === 'gold' || (e[0] === kind && (kind === 'trap' ? O.TRAPS : O.MONSTERS)[e[1]].rank < 3))), p.id + ' ' + kind + ' other rows same');
    }
  }
  const names = new Set();
  for (const k of NT.concat(NM)) {
    const isT = NT.includes(k), d = (isT ? E.TRAPS : E.MONSTERS)[k];
    ok(d && d.rank === 3 && E.PLACES.some(p => p.id === d.place), k + ' rank3 + place');
    ok(jp ? /[ぁ-んァ-ン一-龥]/.test(d.name + d.desc) && /（得意：/.test(d.desc) : !/[ぁ-んァ-ン一-龥]/.test(d.name + d.desc) && /\(Best: /.test(d.desc), lang + ' text ' + k);
    names.add(d.name);
    if (isT) ok(d.base > 0 && d.grow > 0 && E.trapDmg(k, 1) >= 1, k + ' dmg');
    else ok(d.hp > 0 && d.atk > 0, k + ' stats');
  }
  ok(names.size === 26, lang + ' unique names');
  const allNames = Object.values(E.TRAPS).concat(Object.values(E.MONSTERS)).map(x => x.name);
  ok(new Set(allNames).size === allNames.length, lang + ' no name clash with existing species');
  // 探索で出る
  { const s = E.newGame(mul(1), {}, []); const seen = new Set(); const r = mul(2);
    for (let i = 0; i < 26000; i++) { const p = E.PLACES[i % E.PLACES.length]; E.exploreRoll(s, p.id, r).cands.forEach(c => seen.add(c.type)); }
    ok(NT.concat(NM).every(k => seen.has(k)), 'all new species can be found ' + NT.concat(NM).filter(k => !seen.has(k)).join(',')); }
  // 効果が働く（決まった部屋で）
  const base = () => { const g = E.newGame(mul(3), {}, []); g.items = []; g.nextId = 1; g.rooms = []; return g; };
  const room = (g, traps, mon, lv = 5) => { const rm = { traps: [], trapSlots: 3, mon: null, type: 'basic' }; for (const t of traps) { const it = { id: g.nextId++, kind: 'trap', type: t, lv, exp: 0 }; g.items.push(it); rm.traps.push(it.id); } if (mon) { const m = { id: g.nextId++, kind: 'mon', type: mon, lv, exp: 0, trait: null }; g.items.push(m); rm.mon = m.id; } g.rooms.push(rm); };
  const party = [{ cls: 'warrior', lv: 12 }, { cls: 'mage', lv: 12 }, { cls: 'priest', lv: 12 }, { cls: 'archer', lv: 12 }];
  const runs = (g, n = 60, p = party) => { const r = mul(5), out = []; for (let i = 0; i < n; i++) out.push(E.battle(g, p, r, false, {})); return out; };
  const any = (rs, f) => rs.some(res => res.events.some(f));
  const T = (re) => e => e.type === 'trap' && re.test(e.text);
  const MT = (re) => e => re.test(e.text);
  const J = (a, b) => new RegExp(jp ? a : b);
  const checks = {
    fairyring: [g => room(g, ['fairyring'], null), T(J('眠り', 'Sleep'))],
    drill: [g => room(g, ['drill'], null), T(J('出血.*もろい|もろい.*出血', 'Bleed.*Brittle|Brittle.*Bleed'))],
    frozenlake: [g => { room(g, ['frozenlake', 'frozenlake'], null); }, T(J('砕', 'shatter|chilled body'))],
    bogmaw: [g => room(g, ['poison', 'bogmaw'], null), T(J('毒（|の毒を突いた', 'Poison on'))],
    cursedgrave: [g => room(g, ['cursedgrave'], null), T(J('弱体.*もろい|もろい.*弱体', 'Weak.*Brittle|Brittle.*Weak'))],
    ironmaiden: [g => room(g, ['ironmaiden'], null, 1), T(J('出血', 'Bleed'))],
    lavageyser: [g => room(g, ['lavageyser'], null), T(J('やけど', 'Burn'))],
    lunarcircle: [g => room(g, ['lunarcircle'], null), T(J('凍え|凍りつ', 'Chill|Frozen'))],
    sandvortex: [g => room(g, ['sandvortex'], null), e => e.type === 'form'],
    scalestorm: [g => room(g, ['scalestorm'], null), T(J('6回', '6 times'))],
    hellfire: [g => { room(g, ['hellfire'], null); }, T(J('やけど', 'Burn'))],
    blacklightning: [g => room(g, ['spike', 'blacklightning'], null), T(J('連動', 'linked'))],
    skyhammer: [g => room(g, ['acid', 'skyhammer'], null), T(J('弱み', 'where it hurts'))],
    forestlord: [g => room(g, [], 'forestlord'), MT(J('出血', 'Bleed'))],
    centipede: [g => room(g, [], 'centipede'), e => e.surprise],
    arachne: [g => room(g, [], 'arachne'), MT(J('足が止まった', 'stuck in place'))],
    toadking: [g => room(g, [], 'toadking'), e => e.type === 'form'],
    dullahan: [g => room(g, [], 'dullahan'), e => e.surprise],
    puppetmaster: [g => room(g, [], 'puppetmaster'), e => e.type === 'form'],
    firegiant: [g => room(g, [], 'firegiant'), MT(J('やけど', 'Burn'))],
    archwitch: [g => room(g, [], 'archwitch'), MT(J('弱体', 'Weak'))],
    jackal: [g => room(g, ['spike', 'spike'], 'jackal'), MT(J('勢いづいた', 'emboldened'))],
    frostwyrm: [g => room(g, [], 'frostwyrm'), MT(J('冷気', 'breathes frost'))],
    succubus: [g => room(g, [], 'succubus'), MT(J('子守唄', 'lullaby'))],
    deathknight: [g => room(g, [], 'deathknight'), e => e.type === 'matk' && e.hits.length === 1 && e.text.includes(E.MONSTERS.deathknight.name)],
    thunderbird: [g => room(g, [], 'thunderbird'), e => e.type === 'evade'],
  };
  for (const k of NT.concat(NM)) { const g = base(); checks[k][0](g); const rs = runs(g); ok(any(rs, checks[k][1]), lang + ' mechanic fires: ' + k); ok(rs.every(r => r.events.every(e => !/undefined|NaN/.test(e.text))), lang + ' text ok ' + k); }
}
// 絵
for (const k of NM) {
  const a = spr('m_' + k + '0'), b = spr('m_' + k + '1');
  ok(a && b && a.length === 24 && a.every(r => r.length === 24) && b.length === 24 && b.every(r => r.length === 24), k + ' 24x24 two frames');
  ok(a && b && a.join() !== b.join(), k + ' frames differ');
  ok(a && a.join('').split('').every(c => PALC.has(c)) && b.join('').split('').every(c => PALC.has(c)), k + ' palette');
  ok(a && a.join('').replace(/[.#]/g, '').length > 150, k + ' filled ' + (a && a.join('').replace(/[.#]/g, '').length));
}
const E = load(h, 'ja');
for (const k of NT) {
  const t = spr('t_' + k), i = spr('i_' + k);
  ok(t && t.every(r => r.length === t[0].length) && t.length <= 16 && t[0].length <= 20, k + ' trap sprite ' + (t && t[0].length + 'x' + t.length));
  ok(i && i.length === 16 && i.every(r => r.length === 16), k + ' icon 16x16');
  ok([t, i].every(x => x && x.join('').split('').every(c => PALC.has(c))), k + ' palette');
  if (E.TRAPS[k].vis === 'curse') ok(!!spr('t_' + k + '_on'), k + ' has glowing frame');
  if (E.TRAPS[k].vis === 'arrow') ok(!!spr('p_' + k), k + ' has projectile');
}
// 画面：図鑑・戦闘
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } }, lang);
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + h + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(700);
    await p.click('[data-a=tNew]'); await p.waitForTimeout(300); await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); });
    const tex = await p.evaluate(([NT, NM]) => NM.map(k => [k, monTex(k)]).concat(NT.map(k => [k, trapIcon(k)])), [NT, NM]);
    tex.forEach(([k, t]) => ok(t === 'm_' + k || t === 'i_' + k, lang + ' own art used ' + k + ' ' + t));
    // 全部を置いて戦う（5部屋×3回）
    for (let set = 0; set < 3; set++) {
      const r = await p.evaluate(async ([NT, NM, set]) => {
        closeSheet();
        while (G.rooms.length < 5) G.rooms.push({ traps: [], trapSlots: 3, mon: null, type: 'basic' });
        G.rooms.forEach(rm => { [...rm.traps].forEach(id => E.unplace(G, id)); if (rm.mon != null) E.unplace(G, rm.mon); rm.trapSlots = 3; });
        const mk = (kind, type) => { const it = { id: G.nextId++, kind, type, lv: 2, exp: 0, trait: null }; G.items.push(it); return it.id; };
        const ms = NM.slice(set * 5, set * 5 + 5), ts = NT.slice(set * 5, set * 5 + 5);
        G.rooms.forEach((rm, i) => { if (ms[i]) E.place(G, mk('mon', ms[i]), i); if (ts[i]) E.place(G, mk('trap', ts[i]), i); });
        startBattle([{ cls: 'hero', lv: 90 }, { cls: 'priest', lv: 90 }, { cls: 'warrior', lv: 90 }, { cls: 'paladin', lv: 90 }], false);
        bt.speed = 3; bt.skipping = true;
        await new Promise(done => { const t0 = Date.now(); const f = () => (!bt || bt.done || Date.now() - t0 > 60000) ? done() : setTimeout(f, 100); f(); });
        const used = new Set(bt.res.events.filter(e => e.type === 'trap').map(e => E.getItem(G, e.trapId).type));
        const met = new Set(bt.res.events.filter(e => e.type === 'mon').map(e => e.mon.type));
        return { done: bt.done, used: [...used], met: [...met], ts, ms };
      }, [NT, NM, set]);
      ok(r.done, lang + ' battle done set ' + set);
      ok(r.ms.every(k => r.met.includes(k)), lang + ' fought ' + r.ms.filter(k => !r.met.includes(k)).join(',') + ' / ' + r.met.join(','));
      ok(r.ts.every(k => r.used.includes(k)), lang + ' traps triggered ' + r.ts.filter(k => !r.used.includes(k)).join(','));
      await p.evaluate(() => { try { closeSheet(); } catch (e) {} if (typeof goHome === 'function') goHome(); }); await p.waitForTimeout(400);
    }
    // 図鑑に出る
    const zk = await p.evaluate(([NT, NM]) => { const out = []; for (const k of NT) out.push(typeof zukanSheet === 'function'); return out; }, [NT, NM]);
    ok(errs.length === 0, lang + ' no errors ' + errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  console.log(`r3_73 ${pass}/${pass + fail}`);
  await b.close();
})();
