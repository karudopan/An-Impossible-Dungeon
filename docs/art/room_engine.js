// 30種の部屋：全部の種類で戦闘が通るか・効果が出ているか（基準部屋との被害比較）
const fs = require('fs');
const html = fs.readFileSync(process.argv[2], 'utf8');
const E = new Function(html.split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')();
function mulberry(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const ids = Object.keys(E.ROOMS);
console.log('rooms', ids.length);
const mons = Object.keys(E.MONSTERS).filter(k => E.MONSTERS[k].rank === 1), traps = Object.keys(E.TRAPS).filter(k => E.TRAPS[k].rank === 1);
const party = [['warrior', 'thief', 'mage', 'priest'], ['warrior', 'priest'], ['thief', 'mage', 'mage']];
function run(type, seed) {
  const rng = mulberry(seed);
  const s = E.newGame(rng, {}, []); s.items = []; s.nextId = 1; s.rooms = [];
  const add = (kind, t) => { const it = { id: s.nextId++, kind, type: t, lv: 6, exp: 0, trait: null }; s.items.push(it); return it.id; };
  for (let i = 0; i < 3; i++) { const R = E.newRoomPublic ? null : null; }
  const mk = (ty) => { const R = E.ROOMS[ty]; const room = { traps: [], trapSlots: R.traps, mon: null, type: ty, noMon: !R.mon };
    for (let k = 0; k < R.traps; k++) room.traps.push(add('trap', traps[(seed + k) % traps.length]));
    if (R.mon) room.mon = add('mon', mons[seed % mons.length]); return room; };
  s.rooms.push(mk('basic')); s.rooms.push(mk(type)); s.rooms.push(mk('basic'));
  const p = party[seed % 3].map(c => ({ cls: c, lv: 9 }));
  const res = E.battle(s, p, rng, false);
  const set = E.settle(s, res, false);
  let tot = 0, d = 0; res.party.forEach(a => { tot += a.maxhp; d += a.maxhp - Math.max(0, a.hp); });
  return { frac: d / tot, gold: set.gold, exp: set.exp.reduce((a, e) => a + e.amt, 0) };
}
const N = 300, base = {};
const out = [];
for (const id of ids) {
  let f = 0, g = 0, x = 0;
  for (let i = 0; i < N; i++) { const r = run(id, i + 1); f += r.frac; g += r.gold; x += r.exp; }
  out.push([id, E.ROOMS[id].name, (f / N).toFixed(3), (g / N).toFixed(0), (x / N).toFixed(0)]);
}
out.sort((a, b) => b[2] - a[2]).forEach(r => console.log(r.join('\t')));
// expand 位置
const s = E.newGame(mulberry(3), {}, []);
E.expand(s, 'room', 'lastwall'); E.expand(s, 'room', 'fog'); E.expand(s, 'room', 'gate'); E.expand(s, 'room', 'corridor'); E.expand(s, 'room', 'gate');
console.log('order', s.rooms.map(r => r.type).join(','));
const c = E.drawCards(mulberry(9)); console.log('cards', c, new Set(c).size === 3);
