// 呪文：計算し直しても、使う時までの流れが同じか／効果が出るか
const fs = require('fs');
const h = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
const E = new Function(h.split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')();
let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
const s = E.newGame(E.seeded(3), {}, []);
s.cycle = 3;
const add = (k, ty, lv) => { const it = { id: s.nextId++, kind: k, type: ty, lv, exp: 0 }; s.items.push(it); return it.id; };
s.rooms = [0, 1, 2].map(() => ({ traps: [], trapSlots: 2, mon: null, type: 'basic' }));
s.items = [];
s.rooms[0].traps.push(add('trap', 'spike', 6)); s.rooms[0].mon = add('mon', 'slime', 6);
s.rooms[1].traps.push(add('trap', 'arrow', 6)); s.rooms[1].mon = add('mon', 'goblin', 6);
s.rooms[2].mon = add('mon', 'orc', 6);
const spec = [{ cls: 'warrior', lv: 14 }, { cls: 'priest', lv: 14 }, { cls: 'mage', lv: 14 }];
const run = casts => E.battle(s, spec, E.seeded(77), true, { casts });
const base = run([]);
const maxHk = Math.max(...base.events.map(e => e.hk));
console.log('events', base.events.length, 'hooks', maxHk, 'breached', base.breached, 'defeated', base.defeated);
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
for (const id of Object.keys(E.SPELLS)) {
  for (const hk of [1, 2, Math.min(4, maxHk)]) {
    const r = run([{ id, hook: hk }]);
    const pre = e => e.hk < hk;
    const a = base.events.filter(pre), b = r.events.filter(pre);
    t(same(a, b), `${id}@${hk} prefix same`);
    const sp = r.events.find(e => e.type === 'spell');
    t(sp && sp.hk === hk && sp.spell === id, `${id}@${hk} spell event at hook ${sp && sp.hk}`);
  }
}
// 効果
const hpAfter = (res, id) => { const i = res.events.findIndex(e => e.type === 'spell'); return [res.events[i - 1].hp, res.events[i].hp]; };
{ const r = run([{ id: 'thunder', hook: 1 }]); const [a, b] = hpAfter(r); t(a.every((v, k) => b[k] < v), 'thunder hurts all ' + a + ' -> ' + b); t(r.src.Sthunder && r.src.Sthunder.dmg > 0, 'thunder credited'); }
{ const r = run([{ id: 'collapse', hook: 1 }]); const [a, b] = hpAfter(r); t(b[0] < a[0] && b[1] === a[1], 'collapse hits front only'); }
{ const r = run([{ id: 'silence', hook: 1 }]); const i = r.events.findIndex(e => e.type === 'spell'); t(!r.events.slice(i).some(e => e.type === 'heal'), 'silence: no heals after'); t(base.events.some(e => e.type === 'heal'), 'base had heals'); }
{ const r = run([{ id: 'rally', hook: 1 }]); t(r.events.some(e => e.type === 'trait' && /激励/.test(e.text)), 'rally at entry buffs next monster'); }
{ const hk = base.events.find(e => e.type === 'mon').hk + 1; const r = run([{ id: 'rally', hook: hk }]); const sp = r.events.find(e => e.type === 'spell'); t(sp && sp.mon && sp.mon.hp === sp.mon.maxhp, 'rally mid-fight heals monster'); }
// 平均の効き目：いろいろな乱数で、残りHPの合計が減る
const frac = res => res.party.reduce((a, x) => a + Math.max(0, x.hp), 0) / res.party.reduce((a, x) => a + x.maxhp, 0);
for (const id of Object.keys(E.SPELLS)) {
  let a = 0, b = 0; for (let k = 0; k < 150; k++) { a += frac(E.battle(s, spec, E.seeded(1000 + k), true, {})); b += frac(E.battle(s, spec, E.seeded(1000 + k), true, { casts: [{ id, hook: 2 }] })); }
  console.log(id, 'hp left', (a / 150).toFixed(3), '->', (b / 150).toFixed(3));
  t(b < a, id + ' helps on average');
}
// 全部使うと有利
const all = run(Object.keys(E.SPELLS).map((id, i) => ({ id, hook: 1 + i % 2 })));
t(all.defeated >= base.defeated, 'all spells help ' + all.defeated + ' vs ' + base.defeated);
// 持ち物
const s2 = { spells: {} };
t(E.addSpell(s2, 'thunder', 4) === 4 && E.addSpell(s2, 'bind', 4) === 2 && E.spellCount(s2) === 6, 'cap 6');
t(E.useSpell(s2, 'bind') && E.spellsOf(s2).bind === 1 && E.useSpell(s2, 'bind') && !('bind' in E.spellsOf(s2)) && !E.useSpell(s2, 'bind'), 'use spell');
console.log('ok', ok, 'bad', bad);
