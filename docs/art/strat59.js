// ch59：作戦ごとの強さ（冒険者に与えたダメージの割合、200戦の平均）を旧版と比べる
const fs = require('fs');
const load = f => { const h = fs.readFileSync(f, 'utf8'); return new Function(h.split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')(); };
const OLD = load(process.argv[2] || 'pre59.html'), NEW = load(process.argv[3] || '/home/user/An-Impossible-Dungeon/prototype/index.html');
function mul(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
function run(E, rooms, party, seed) {
  const s = { cycle: 1, day: 10, gold: 0, nextId: 1, items: [], rooms: [], meta: {} };
  for (const r of rooms) { const room = { traps: [], trapSlots: 3, mon: null, type: r.type || 'basic' };
    for (const t of r.traps || []) { const it = { id: s.nextId++, kind: 'trap', type: t, lv: 5, exp: 0 }; s.items.push(it); room.traps.push(it.id); }
    if (r.mon) { const it = { id: s.nextId++, kind: 'mon', type: r.mon, lv: 5, exp: 0, trait: r.trait || null }; s.items.push(it); room.mon = it.id; }
    s.rooms.push(room); }
  const res = E.battle(s, party.map(c => ({ cls: c, lv: +(process.env.LV || 22) })), mul(seed), false);
  const tot = res.party.reduce((a, p) => a + p.maxhp, 0), d = res.party.reduce((a, p) => a + p.maxhp - Math.max(0, p.hp), 0);
  return d / tot;
}
const P = [['warrior', 'thief', 'mage', 'priest'], ['warrior', 'mage', 'priest'], ['hero', 'priest'], ['warrior', 'warrior', 'mage', 'priest', 'thief']];
const avg = (E, rooms) => { let s = 0; for (let i = 0; i < 200; i++) s += run(E, rooms, P[i % 4], i + 1); return s / 200 * 100; };
const cases = [
  ['ふつう（状態異常なし）', [{ traps: ['spike', 'spike'], mon: 'slime' }, { traps: ['rock'], mon: 'mole' }]],
  ['毒をかけて、毒の相手1.8倍', [{ traps: ['swampgas'], mon: 'slime' }, { traps: ['acorn'], mon: 'croc' }]],
  ['毒を深く重ねる（沼ガス×2・吹き矢）', [{ traps: ['swampgas', 'swampgas', 'blowdart'], mon: 'slime' }, { traps: ['acorn'], mon: 'croc' }]],
  ['＋オーラ（毒の重ねがけ）', [{ traps: ['swampgas', 'swampgas', 'blowdart'], mon: 'slime', trait: 'mpoison' }, { traps: ['acorn'], mon: 'croc' }]],
  ['毒を重ねて毒爆ぜ', [{ traps: ['swampgas', 'swampgas'], mon: 'slime' }, { traps: ['toxicfog'], mon: 'swampsnake' }]],
  ['種類を増やす（毒・もろさ・弱体→なぶり）', [{ traps: ['swampgas', 'acid', 'moss'], mon: 'slime' }, { traps: ['gpendulum'], mon: 'witch' }]],
  ['やけどを重ねて引火', [{ traps: ['fire', 'torchtrap'], mon: 'salamander' }, { traps: ['barrel'], mon: 'lavagolem' }]],
];
const out = [];
for (const [n, rooms] of cases) { const o = avg(OLD, rooms), w = avg(NEW, rooms); out.push({ n, old: +o.toFixed(1), now: +w.toFixed(1) }); console.log(n.padEnd(24, '　'), '旧', o.toFixed(1) + '%', '新', w.toFixed(1) + '%'); }
fs.writeFileSync('strat59.json', JSON.stringify(out));
