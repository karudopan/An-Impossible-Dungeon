// ch72 エンジンのテスト：罠の枠の位置・新しい10職
const fs = require('fs'); const h = fs.readFileSync(process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
const load = lang => new Function('localStorage', h.split('// ENGINE START')[1].split('// ENGINE END')[0] + '\nreturn Engine;')({ getItem: () => lang });
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const mul = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const NEW = ['merchant', 'knight', 'berserker', 'herbalist', 'dancer', 'monk', 'sage', 'sapper', 'samurai', 'seer'];
for (const lang of ['ja', 'en']) {
  const E = load(lang), jp = lang === 'ja';
  // ---- 罠の枠 ----
  const s = E.newGame(mul(1), {}, []);
  const room = s.rooms[0]; room.traps = []; room.trapSlots = 3; delete room.tpos;
  const mk = type => { const it = { id: s.nextId++, kind: 'trap', type, lv: 1, exp: 0 }; s.items.push(it); return it.id; };
  const t1 = mk('spike'), t2 = mk('arrow'), t3 = mk('rock');
  ok(E.place(s, t1, 0) !== false && E.place(s, t2, 0) !== false, 'place 2');
  ok(JSON.stringify(E.trapLayout(room)) === JSON.stringify([t1, t2, null]), 'layout [1,2,_] ' + JSON.stringify(E.trapLayout(room)));
  E.unplace(s, t1);
  ok(JSON.stringify(E.trapLayout(room)) === JSON.stringify([null, t2, null]), 'remove trap 1 → trap 2 stays in slot 2 ' + JSON.stringify(E.trapLayout(room)));
  ok(JSON.stringify(room.traps) === JSON.stringify([t2]), 'room.traps dense');
  E.place(s, t3, 0);
  ok(JSON.stringify(E.trapLayout(room)) === JSON.stringify([t3, t2, null]), 'next trap fills slot 1 ' + JSON.stringify(E.trapLayout(room)));
  ok(JSON.stringify(room.traps) === JSON.stringify([t3, t2]), 'battle order follows slots');
  E.unplace(s, t2); E.place(s, t1, 0);
  ok(JSON.stringify(E.trapLayout(room)) === JSON.stringify([t3, t1, null]), 'refill slot 2');
  E.unplace(s, t3); E.unplace(s, t1);
  ok(room.traps.length === 0 && E.trapLayout(room).every(x => x == null), 'empty');
  // 位置のない古いセーブ
  room.traps = [t1, t2]; delete room.tpos;
  ok(JSON.stringify(E.trapLayout(room)) === JSON.stringify([t1, t2, null]), 'old save without positions');
  E.unplace(s, t1);
  ok(JSON.stringify(E.trapLayout(room)) === JSON.stringify([t2, null, null]) || JSON.stringify(E.trapLayout(room)) === JSON.stringify([null, t2, null]), 'old save unplace ok');
  ok(E.place(s, t1, 0) !== false && E.place(s, t3, 0) !== false && E.place(s, mk('saw'), 0) === false, 'slot limit');
  // ---- 職 ----
  for (const k of NEW) {
    const c = E.CLASSES[k];
    ok(c && c.from >= 3 && c.from <= 15 && !c.boss, k + ' defined');
    ok(jp ? /[ぁ-んァ-ン一-龥]/.test(c.name + c.desc) : !/[ぁ-んァ-ン一-龥]/.test(c.name + c.desc), lang + ' text ' + k);
    ok(E.ADV_ORDER.includes(k), k + ' in ADV_ORDER');
    ok(!E.classPool(c.from - 1).includes(k) && E.classPool(c.from).includes(k), k + ' appears at cycle ' + c.from);
    ok(h.includes(`\n  ${k}0: [`) && h.includes(`\n  ${k}1: [`), k + ' sprites');
  }
  ok(new Set(NEW.map(k => E.CLASSES[k].ch)).size === 10, 'unique ch');
  // 戦闘：決まった部屋で各職の効果
  const base = () => { const g = E.newGame(mul(3), {}, []); g.items = []; g.nextId = 1; g.rooms = []; return g; };
  const addRoom = (g, traps, mon, type = 'basic', tlv = 5, mlv = 5) => { const rm = { traps: [], trapSlots: 3, mon: null, type, noMon: false }; for (const t of traps) { const it = { id: g.nextId++, kind: 'trap', type: t, lv: tlv, exp: 0 }; g.items.push(it); rm.traps.push(it.id); } if (mon) { const m = { id: g.nextId++, kind: 'mon', type: mon, lv: mlv, exp: 0, trait: null }; g.items.push(m); rm.mon = m.id; } g.rooms.push(rm); return rm; };
  const find = (res, re) => res.events.filter(e => re.test(e.text));
  const runN = (g, party, n, f) => { const r = mul(7); let c = 0; for (let i = 0; i < n; i++) { const res = E.battle(g, party, r, false, {}); if (f(res)) c++; } return c; };
  // 商人：倒すとお金が増える
  { const g = base(); g.cycle = 5; const pt = [{ id: 0, cls: 'merchant', hp: 0, purse: 0.4 }, { id: 1, cls: 'warrior', hp: 0 }];
    const a = E.raidGoldOf(g, { defeated: 2, party: pt }), b = E.raidGoldOf(g, { defeated: 2, party: [{ hp: 0 }, { hp: 0 }] });
    ok(a - b === Math.round((20 + 50) * 0.4), 'merchant purse gold ' + a + ' vs ' + b); }
  // 騎士：最初の2回の罠を防ぐ
  { const g = base(); addRoom(g, ['spike', 'spike', 'spike'], null); addRoom(g, ['spike'], null);
    const res = E.battle(g, [{ cls: 'knight', lv: 10 }], mul(1), false, {});
    const bl = find(res, jp ? /盾で防いだ/ : /blocked it with a shield/); ok(bl.length === 2, 'knight blocks 2 traps: ' + bl.length);
    ok(find(res, jp ? /盾で防いだ/ : /shield/).every(e => e.type === 'trap'), 'knight ev type'); }
  // 狂戦士：HPが半分以下で反撃1.8倍
  { const g = base(); addRoom(g, [], 'golem', 'basic', 1, 10);
    const one = (hpFrac) => { const res = E.battle(g, [{ cls: 'berserker', lv: 10 }], mul(2), false, { }); return res; };
    const res = one(); const pa = find(res, jp ? /怒り狂っている/ : /enraged/); ok(pa.length > 0, 'berserker rage fires when hurt'); }
  // 薬師：毒を治す
  { const g = base(); addRoom(g, ['poison'], null, 'basic', 3); addRoom(g, [], null); addRoom(g, [], null);
    const res = E.battle(g, [{ cls: 'warrior', lv: 10 }, { cls: 'herbalist', lv: 10 }], mul(4), false, {});
    const c = find(res, jp ? /薬草で/ : /treated .* with herbs/); ok(c.length >= 1 && c[0].type === 'heal', 'herbalist cures ' + c.length);
    const res2 = E.battle(g, [{ cls: 'warrior', lv: 10 }, { cls: 'priest', lv: 10 }], mul(4), false, {});
    ok(find(res2, /毒が回る|poison spreads/i).length >= find(res, /毒が回る|poison spreads/i).length, 'fewer poison ticks with herbalist'); }
  // 踊り子：仲間がかわす
  { const g = base(); addRoom(g, [], 'golem', 'basic', 1, 30);
    const dodge = p => { const r = mul(5); let d = 0; for (let i = 0; i < 200; i++) d += find(E.battle(g, p, r, false, {}), jp ? /ひらりとかわされた/ : /Dodged!/).length; return d; };
    const a = dodge([{ cls: 'warrior', lv: 30 }, { cls: 'dancer', lv: 30 }]), b = dodge([{ cls: 'warrior', lv: 30 }, { cls: 'mage', lv: 30 }]);
    ok(a > 20 && b === 0, 'dancer grace dodges ' + a + ' vs ' + b); }
  // 武闘家：受けたダメージを返す
  { const g = base(); addRoom(g, [], 'golem', 'basic', 1, 10);
    const res = E.battle(g, [{ cls: 'monk', lv: 10 }], mul(6), false, {});
    const f = find(res, jp ? /拳で\d+返した/ : /struck back for \d+/); ok(f.length > 0 && f.every(e => e.type === 'matk'), 'monk reflect ' + f.length);
    ok(res.events.every(e => !e.mon || e.mon.hp >= 0), 'monster hp >= 0'); }
  // 賢者：全員を回復
  { const g = base(); addRoom(g, ['arrow', 'arrow'], null, 'basic', 5); addRoom(g, [], null);
    const res = E.battle(g, [{ cls: 'warrior', lv: 10 }, { cls: 'mage', lv: 10 }, { cls: 'sage', lv: 10 }], mul(8), false, {});
    const f = find(res, jp ? /癒しの光/ : /healing light/); ok(f.length >= 1 && f[0].healed.length >= 1, 'sage group heal'); }
  // 工兵：見破られない罠も見破る
  { const g = base(); const und = Object.keys(E.TRAPS).find(k => E.TRAPS[k].undetectable); addRoom(g, [und, und, und], null, 'basic', 1); addRoom(g, ['spike', 'spike', 'spike'], null, 'fog', 1);
    const r = mul(9); let sap = 0, thief = 0; for (let i = 0; i < 200; i++) { sap += E.battle(g, [{ cls: 'sapper', lv: 40 }], r, false, {}).detects; thief += E.battle(g, [{ cls: 'thief', lv: 40 }], r, false, {}).detects; }
    ok(sap > 50 && thief === 0, 'sapper sees undetectable/fog traps ' + sap + ' vs thief ' + thief + ' (' + und + ')'); }
  // 侍：最初の反撃が2.5倍
  { const g = base(); addRoom(g, [], 'golem', 'basic', 1, 10);
    const res = E.battle(g, [{ cls: 'samurai', lv: 10 }], mul(10), false, {});
    const pa = res.events.filter(e => e.type === 'patk' && /反撃|counterattack/.test(e.text));
    ok(pa.length >= 2 && /居合斬り|quick-draw/.test(pa[0].text) && !/居合斬り|quick-draw/.test(pa[1].text), 'samurai first counter only');
    const n0 = +pa[0].text.match(/(\d+)/)[1], n1 = +pa[1].text.match(/(\d+)/)[1]; ok(n0 > n1 * 1.8, 'iai bigger ' + n0 + ' vs ' + n1); }
  // 占い師：出会った瞬間の技を防ぐ
  { const scr = Object.keys(E.MONSTERS).find(k => E.MONSTERS[k].scream && !E.MONSTERS[k].place);
    const g = base(); addRoom(g, [], scr || 'banshee', 'basic', 1, 5);
    const a = E.battle(g, [{ cls: 'warrior', lv: 20 }, { cls: 'seer', lv: 20 }], mul(11), false, {}), b = E.battle(g, [{ cls: 'warrior', lv: 20 }, { cls: 'mage', lv: 20 }], mul(11), false, {});
    ok(find(a, jp ? /占いで見抜いた/ : /foresaw/).length === 1 && a.events.every(e => e.type !== 'scream'), 'seer stops scream (' + scr + ')');
    ok(b.events.some(e => e.type === 'scream'), 'scream without seer');
    const g2 = base(); addRoom(g2, [], 'golem', 'basic', 1, 5);
    ok(find(E.battle(g2, [{ cls: 'seer', lv: 20 }], mul(1), false, {}), /占いで見抜いた|foresaw/).length === 0, 'no seer msg when nothing to stop'); }
  // 職がいないときは前と同じ乱数（罠と戦い）：全職でエラーなし
  { const g = E.newGame(mul(12), {}, []); const mons = Object.keys(E.MONSTERS), traps = Object.keys(E.TRAPS); g.items = []; g.nextId = 1; g.rooms = [];
    const types = ['basic', 'fog', 'hoard', 'ice', 'swamp', 'chapel', 'heavy', 'basic'];
    for (let r = 0; r < 8; r++) addRoom(g, [0, 1, 2].map(k => traps[(r * 7 + k * 13) % traps.length]), mons[(r * 11) % mons.length], E.ROOMS[types[r]] ? types[r] : 'basic', 8, 8);
    const all = Object.keys(E.CLASSES); const r = mul(13); let err = null, n = 0;
    try { for (let i = 0; i < 400; i++) { const p = [0, 1, 2, 3, 4].map(() => ({ cls: all[Math.floor(r() * all.length)], lv: 25 })); const res = E.battle(g, p, r, i % 2 === 0, { traits: Object.keys(E.PARTY_TRAITS).filter(() => r() < 0.3) }); n += res.events.length; if (res.events.some(e => /undefined|NaN/.test(e.text))) { err = res.events.find(e => /undefined|NaN/.test(e.text)).text; break; } } } catch (e) { err = e.stack; }
    ok(!err, 'random battles ok ' + err); }
}
console.log(`${pass}/${pass + fail}`);
