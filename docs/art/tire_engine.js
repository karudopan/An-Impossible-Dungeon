// ch62：殴り合いが長引くとモンスターが疲れる（エンジン）
const fs = require('fs');
const load = f => { const html = fs.readFileSync(f, 'utf8'); return new Function(html.split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')(); };
const E = load(process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html'), O = load(process.argv[3] || 'pre62.html');
let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
const game = (E, m, lv) => { const s = E.newGame(E.seeded(1), {}, []); s.items = []; const it = { id: s.nextId++, kind: 'mon', type: m, lv, exp: 0 }; s.items.push(it); s.rooms = [{ traps: [], trapSlots: 1, mon: it.id, type: 'basic' }]; return s; };
const rounds = res => res.events.filter(e => e.type === 'matk' || e.type === 'rest').length;
// 1) 長期戦を探す（古いエンジンで30ラウンド以上続く組み合わせ）
const party = lv => [{ cls: 'warrior', lv }, { cls: 'priest', lv }, { cls: 'priest', lv }];
const stalls = [];
for (const m of Object.keys(O.MONSTERS)) for (const lv of [5, 15, 30]) {
  const r = O.battle(game(O, m, lv), party(lv), O.seeded(7), false, {});
  if (rounds(r) >= 30) stalls.push([m, lv, rounds(r)]);
}
console.log('old stalls', stalls.length, JSON.stringify(stalls.slice(0, 8)));
t(stalls.length > 0, 'found stalemates in old engine');
let worst = 0, sumOld = 0, sumNew = 0;
for (const [m, lv, ro] of stalls) {
  const r = E.battle(game(E, m, lv), party(lv), E.seeded(7), false, {});
  const rn = rounds(r); worst = Math.max(worst, rn); sumOld += ro; sumNew += rn;
}
console.log('rounds old avg', (sumOld / Math.max(1, stalls.length)).toFixed(1), 'new avg', (sumNew / Math.max(1, stalls.length)).toFixed(1), 'new worst', worst);
t(stalls.length === 0 || sumNew / stalls.length < 16, 'stalemates end much sooner');
// 2) 疲れの倍率と、文のお知らせ
t(E.tireMul(0) === 1 && E.tireMul(E.TIRE.from - 1) === 1 && E.tireMul(E.TIRE.from) === 1 + E.TIRE.step && E.tireMul(E.TIRE.from + 3) === 1 + 4 * E.TIRE.step, 'tire multiplier');
if (stalls.length) {
  const [m, lv] = stalls[0]; const r = E.battle(game(E, m, lv), party(lv), E.seeded(7), false, {});
  t(r.events.some(e => /疲れてきた/.test(e.text)), 'fatigue message');
  t(r.events.some(e => /疲れ×1\.35/.test(e.text)), 'counter shows multiplier');
}
// 3) 短い戦いは変わらない（最初の数ラウンドは同じ）
const s1 = game(E, 'slime', 3), s0 = game(O, 'slime', 3);
const a = E.battle(s1, party(10), E.seeded(3), false, {}), b = O.battle(s0, party(10), O.seeded(3), false, {});
t(a.events.map(e => e.text).join('|') === b.events.map(e => e.text).join('|'), 'short fight unchanged');
console.log('ok', ok, 'bad', bad);
