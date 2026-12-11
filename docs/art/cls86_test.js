// ch86 エンジンのテスト：新しい10職（効果・定義・書・絵）
const fs = require('fs'); const h = fs.readFileSync(process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
const load = lang => new Function('localStorage', h.split('// ENGINE START')[1].split('// ENGINE END')[0] + '\nreturn Engine;')({ getItem: () => lang });
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const mul = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const NEW = ['alchemist', 'warder', 'gladiator', 'tamer', 'guardian', 'hexer', 'spellblade', 'assassin', 'miko', 'jester'];
for (const lang of ['ja', 'en']) {
  const E = load(lang), jp = lang === 'ja';
  // ---- 定義 ----
  NEW.forEach((k, i) => {
    const c = E.CLASSES[k];
    ok(c && c.from === 16 + i && !c.boss && !c.legend, k + ' defined, from cycle ' + (16 + i));
    ok(jp ? /[ぁ-んァ-ン一-龥]/.test(c.name + c.desc) : !/[ぁ-んァ-ン一-龥]/.test(c.name + c.desc), lang + ' text ' + k);
    ok(E.ADV_ORDER.includes(k), k + ' in ADV_ORDER');
    ok(!E.classPool(c.from - 1).includes(k) && E.classPool(c.from).includes(k), k + ' appears at cycle ' + c.from);
    ok(h.includes(`\n  ${k}0: [`) && h.includes(`\n  ${k}1: [`), k + ' sprites');
    ok(E.BOOK_CLS[k] && E.BOOK_CLS[k].length === 3, k + ' has 3 books');
  });
  ok(new Set(NEW.map(k => E.CLASSES[k].ch)).size === 10 && new Set(NEW.map(k => E.CLASSES[k].name)).size === 10, 'unique ch / names');
  ok(NEW.every(k => E.classPool(30).includes(k)), 'all new classes in pool by cycle 30');
  ok(E.classPool(15).length === E.classPool(15).filter(k => !NEW.includes(k)).length, 'pool before cycle 16 unchanged');
  // 書：30冊すべて新しく、名前も別々
  const nb = NEW.flatMap(k => E.BOOK_CLS[k]); const allNames = Object.keys(E.BOOKS).map(k => E.bookName(k));
  ok(nb.length === 30 && new Set(nb).size === 30 && nb.every(k => E.BOOKS[k] && (E.TRAP_TAL[k] || E.MON_TAL[k])), '30 new books');
  ok(new Set(allNames).size === allNames.length, 'all book names unique (' + allNames.length + ')');
  ok(NEW.every(k => E.BOOK_CLS[k].some(b => E.BOOKS[b].kind === 'trap') && E.BOOK_CLS[k].some(b => E.BOOKS[b].kind === 'mon')), 'each class has trap and monster books');
  // ---- 戦闘 ----
  const base = () => { const g = E.newGame(mul(3), {}, []); g.items = []; g.nextId = 1; g.rooms = []; return g; };
  const addRoom = (g, traps, mon, type = 'basic', tlv = 5, mlv = 5, book) => { const rm = { traps: [], trapSlots: 3, mon: null, type, noMon: false }; for (const t of traps) { const it = { id: g.nextId++, kind: 'trap', type: t, lv: tlv, exp: 0 }; g.items.push(it); rm.traps.push(it.id); } if (mon) { const m = { id: g.nextId++, kind: 'mon', type: mon, lv: mlv, exp: 0, trait: null }; if (book) m.book = book; g.items.push(m); rm.mon = m.id; } g.rooms.push(rm); return rm; };
  const find = (res, re) => res.events.filter(e => re.test(e.text));
  const T = E.TRAPS, M = E.MONSTERS;
  const trapWith = f => Object.keys(T).find(k => f(T[k]));
  // 錬金術師：弱体・もろさを1重ねずつ消す
  { const wk = trapWith(t => t.weaken && t.target === 'all' && !t.percent && !t.undetectable);
    const g = base(); addRoom(g, [wk], null, 'basic', 1); addRoom(g, [], null); addRoom(g, [], null);
    const res = E.battle(g, [{ cls: 'warrior', lv: 30 }, { cls: 'alchemist', lv: 30 }], mul(1), false, {});
    const f = find(res, jp ? /解呪の薬/ : /cleansing tonic/);
    ok(f.length >= 1 && f[0].type === 'heal' && f[0].healed.length === 2, 'alchemist cleanses everyone (' + wk + ') ' + f.length);
    const after = res.events[res.events.indexOf(f[0])].st; ok(after.every(st => !/弱[2-9]/.test(st)), 'weak reduced ' + after); }
  // 結界師：部屋の仕掛けを最初の2部屋まで封じる
  { const g = base(); addRoom(g, [], null, 'swamp'); addRoom(g, [], null, 'swamp'); addRoom(g, [], null, 'swamp');
    const a = E.battle(g, [{ cls: 'warrior', lv: 30 }, { cls: 'warder', lv: 30 }], mul(2), false, {}), b = E.battle(g, [{ cls: 'warrior', lv: 30 }, { cls: 'mage', lv: 30 }], mul(2), false, {});
    const sealed = find(a, jp ? /結界を張り/ : /put up a ward/), bog = r => r.events.filter(e => e.type === 'room').length;
    ok(sealed.length === 2 && bog(a) === 1 && bog(b) === 3, 'warder seals 2 rooms: sealed ' + sealed.length + ' bog ' + bog(a) + '/' + bog(b));
    const g2 = base(); addRoom(g2, [], null); ok(find(E.battle(g2, [{ cls: 'warder', lv: 10 }], mul(1), false, {}), /結界を張り|put up a ward/).length === 0, 'no ward in basic rooms'); }
  // 剣闘士：モンスターを倒すと回復・攻撃アップ
  { const g = base(); addRoom(g, ['spike'], 'slime', 'basic', 5, 1); addRoom(g, [], 'slime', 'basic', 1, 1);
    const res = E.battle(g, [{ cls: 'gladiator', lv: 30 }], mul(3), false, {});
    const f = find(res, jp ? /勝ちどき/ : /roars in triumph/); ok(f.length === 2 && f.every(e => e.type === 'heal'), 'gladiator triumph x2 ' + f.length);
    ok(res.party[0].atk === Math.round(Math.round(E.makeAdv('gladiator', 30, 0).atk * 1.15) * 1.15), 'gladiator atk stacks ' + res.party[0].atk); }
  // 猛獣使い：最初のターンの攻撃を止める（不意打ちも）
  { const amb = Object.keys(M).find(k => M[k].surprise && !M[k].place) || 'mimic';
    const g = base(); addRoom(g, [], amb, 'basic', 1, 10);
    const a = E.battle(g, [{ cls: 'warrior', lv: 30 }, { cls: 'tamer', lv: 30 }], mul(4), false, {}), b = E.battle(g, [{ cls: 'warrior', lv: 30 }, { cls: 'mage', lv: 30 }], mul(4), false, {});
    const ta = find(a, jp ? /なだめた/ : /calmed/);
    ok(ta.length === 1 && ta[0].type === 'rest', 'tamer calms (' + amb + ')');
    const i0 = a.events.indexOf(ta[0]), firstAtk = a.events.findIndex(e => e.type === 'matk');
    ok(firstAtk > i0 && a.events.filter(e => e.type === 'patk').length >= 1, 'monster attacks only after');
    ok(!find(a, jp ? /不意打ち/ : /ambush/).length && find(b, jp ? /不意打ち/ : /ambush/).length === 1, 'no ambush with tamer'); }
  // 守護者：何人もねらう罠のダメージ-30%
  { const all = trapWith(t => t.target === 'all' && !t.percent && !t.undetectable && !t.poison && !t.burn && !t.bleed && !t.chill && !t.sleep && !t.perKill && !t.crowd && !t.lone && !t.entry && !t.deep && !t.chain && !t.payAny && !t.pay);
    const one = trapWith(t => t.target === 'front' && !t.percent && !t.undetectable && !t.perKill && !t.fresh && !t.wounded && !t.entry && !t.deep);
    const g = base(); addRoom(g, [all], null, 'basic', 10);
    const dmg = p => { const res = E.battle(g, p, mul(5), false, {}); return res.party[0].maxhp - res.party[0].hp; };
    const a = dmg([{ cls: 'warrior', lv: 30 }, { cls: 'guardian', lv: 30 }]), b = dmg([{ cls: 'warrior', lv: 30 }, { cls: 'mage', lv: 30 }]);
    ok(Math.abs(a - Math.round(b * 0.7)) <= 1, 'guardian -30% on all-target trap (' + all + ') ' + a + ' vs ' + b);
    ok(find(E.battle(g, [{ cls: 'warrior', lv: 30 }, { cls: 'guardian', lv: 30 }], mul(5), false, {}), jp ? /大盾/ : /great shield/).length === 1, 'guardian message');
    const g2 = base(); addRoom(g2, [one], null, 'basic', 10);
    ok(find(E.battle(g2, [{ cls: 'warrior', lv: 30 }, { cls: 'guardian', lv: 30 }], mul(5), false, {}), /大盾|great shield/).length === 0, 'guardian ignores single-target traps (' + one + ')'); }
  // 呪術師：モンスターの攻撃-20%
  { const g = base(); addRoom(g, [], 'golem', 'basic', 1, 10);
    const first = p => +E.battle(g, p, mul(6), false, {}).events.find(e => e.type === 'matk').text.match(/(\d+)/g).slice(-1)[0];
    const atkOf = p => { const ev = E.battle(g, p, mul(6), false, {}).events.find(e => e.type === 'matk'); return ev.text; };
    const tx = atkOf([{ cls: 'warrior', lv: 30 }, { cls: 'hexer', lv: 30 }]), tb = atkOf([{ cls: 'warrior', lv: 30 }, { cls: 'mage', lv: 30 }]);
    const g3 = base(); addRoom(g3, [], 'golem', 'basic', 1, 10);
    const hpLoss = p => { const r = E.battle(g3, p, mul(6), false, {}); const e = r.events.find(x => x.type === 'matk'); const prev = r.events[r.events.indexOf(e) - 1]; return prev.hp.reduce((a, b) => a + b, 0) - e.hp.reduce((a, b) => a + b, 0); };
    const a = hpLoss([{ cls: 'warrior', lv: 30 }, { cls: 'hexer', lv: 30 }]), b = hpLoss([{ cls: 'warrior', lv: 30 }, { cls: 'mage', lv: 30 }]);
    ok(a > 0 && Math.abs(a - Math.round(b * 0.8)) <= 1, 'hexer -20% monster damage ' + a + ' vs ' + b); }
  // 魔法剣士：装甲と守りの構えを無視
  { const arm = 'golem';
    const g = base(); addRoom(g, [], arm, 'basic', 1, 10);
    const cnt = p => { const r = E.battle(g, p, mul(7), false, {}); const e = r.events.find(x => x.type === 'patk' && /反撃|counterattack/.test(x.text)); return e; };
    const a = cnt([{ cls: 'spellblade', lv: 30 }]), b = cnt([{ cls: 'warrior', lv: 30 }]);
    ok(a && /魔法剣が守りを貫いた|pierced its defenses/.test(a.text) && !/ダメージ軽減|damage reduced/.test(a.text), 'spellblade pierces armor (' + arm + ')');
    ok(b && /ダメージ軽減|damage reduced/.test(b.text), 'armor without spellblade'); }
  // 暗殺者：弱ったモンスターにとどめ／根性には負ける
  { const g = base(); addRoom(g, [], 'golem', 'basic', 1, 5);
    const r = mul(8); let n = 0; for (let i = 0; i < 30; i++) n += find(E.battle(g, [{ cls: 'guardian', lv: 20 }, { cls: 'assassin', lv: 20 }], r, false, {}), jp ? /急所を突いた/ : /struck a vital spot/).length;
    ok(n >= 10, 'assassin finishes ' + n);
    const res = E.battle(g, [{ cls: 'guardian', lv: 20 }, { cls: 'assassin', lv: 20 }], mul(8), false, {});
    ok(res.events.every(e => !e.mon || e.mon.hp >= 0), 'monster hp >= 0'); }
  // 巫女：倒れた仲間を1人だけ起こす
  { const fr = trapWith(t => t.target === 'front' && !t.percent && !t.undetectable && !t.swap && !t.pull); const g = base(); addRoom(g, [fr, fr], null, 'basic', 20); addRoom(g, [], null); addRoom(g, [fr, fr], null, 'basic', 20); addRoom(g, [], null);
    const res = E.battle(g, [{ cls: 'mage', lv: 1 }, { cls: 'miko', lv: 40 }, { cls: 'guardian', lv: 40 }], mul(9), false, {});
    const f = find(res, jp ? /の祈り！/ : /'s prayer!/);
    ok(f.length === 1 && f[0].type === 'heal' && f[0].revive != null, 'miko revives once ' + f.length);
    if (f.length) { const k = f[0].revive, i = res.events.indexOf(f[0]); ok(res.events[i - 1].hp[k] <= 0 && f[0].hp[k] > 0, 'revived hp > 0'); } }
  // 道化師：隊列が動かない
  { const sw = trapWith(t => t.swap && !t.undetectable) || trapWith(t => t.pull && !t.undetectable);
    const g = base(); addRoom(g, [sw], null, 'basic', 1);
    const a = E.battle(g, [{ cls: 'warrior', lv: 30 }, { cls: 'jester', lv: 30 }, { cls: 'mage', lv: 30 }], mul(10), false, {}), b = E.battle(g, [{ cls: 'warrior', lv: 30 }, { cls: 'thief', lv: 30 }, { cls: 'mage', lv: 30 }], mul(10), false, {});
    ok(a.events.every(e => e.type !== 'form') && find(a, jp ? /隊列は乱れなかった/ : /kept the party in line/).length === 1, 'jester stops reform (' + sw + ')');
    ok(b.events.some(e => e.type === 'form') || b.detects > 0, 'reform without jester'); }
  // 全職まぜた戦い：エラー・undefined・NaN なし
  { const g = E.newGame(mul(12), {}, []); const mons = Object.keys(M), traps = Object.keys(T); g.items = []; g.nextId = 1; g.rooms = [];
    const types = ['basic', 'fog', 'hoard', 'ice', 'swamp', 'chapel', 'heavy', 'basic'];
    for (let r = 0; r < 8; r++) addRoom(g, [0, 1, 2].map(k => traps[(r * 7 + k * 13) % traps.length]), mons[(r * 11) % mons.length], E.ROOMS[types[r]] ? types[r] : 'basic', 8, 8);
    const r = mul(13); let err = null, bad = 0;
    try { for (let i = 0; i < 400; i++) { const p = [0, 1, 2, 3, 4].map(() => ({ cls: NEW[Math.floor(r() * NEW.length)], lv: 25 })); const res = E.battle(g, p, r, i % 2 === 0, { traits: Object.keys(E.PARTY_TRAITS).filter(() => r() < 0.3) }); bad += res.events.filter(e => /undefined|NaN/.test(e.text) || e.hp.some(x => isNaN(x))).length; } } catch (e) { err = e.stack; }
    ok(!err && !bad, 'random battles ok ' + err + ' bad ' + bad); }
}
console.log(`cls86 ${pass}/${pass + fail}`);
