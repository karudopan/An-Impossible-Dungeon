// 強さの自動調整：同じ★の中で、いろいろなパーティーに与える被害の平均がそろうように倍率を求める
// usage: node balance.js index.html out.json [report]
const fs = require('fs');
const html = fs.readFileSync(process.argv[2], 'utf8');
const code = html.split('// ENGINE START')[1].split('// ENGINE END')[0];
const E = new Function('localStorage', code + '\nreturn Engine;')({ getItem: () => 'ja' });

function mulberry(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const PARTIES = [['warrior'], ['warrior', 'thief'], ['mage', 'mage', 'thief'], ['warrior', 'mage', 'priest'], ['thief', 'thief', 'warrior', 'priest'], ['warrior', 'warrior', 'mage', 'priest', 'thief'], ['hero', 'priest']];
const ADV_LV = { 1: 9, 2: 13, 3: 18 };
const RMUL = { 1: 1.0, 2: 1.25, 3: 1.55 };
const N = +(process.env.N || 40);
const LV = 5;

function refMon(rank) {
  E.MONSTERS.__ref = { name: '基準', ch: '基', rank, hp: Math.round(40 * RMUL[rank]), atk: Math.round(8 * RMUL[rank]), ai: 'random' };
}
function newState() { return { cycle: 1, day: 10, gold: 0, nextId: 1, items: [], rooms: [], bossesBeaten: 0, meta: {} }; }
function addIt(s, kind, type) { const it = { id: s.nextId++, kind, type, lv: LV, exp: 0, trait: null }; s.items.push(it); return it; }
function damageFrac(res) {
  let tot = 0, dmg = 0;
  for (const a of res.party) { tot += a.maxhp; dmg += a.maxhp - Math.max(0, a.hp); }
  return dmg / tot;
}

// モンスター：部屋1＝試すモンスター（＋トゲ床）、部屋2＝基準モンスター
function monMetric(type, perScenario) {
  const rank = E.MONSTERS[type].rank;
  refMon(rank);
  let sum = 0; const per = [];
  PARTIES.forEach((cls, pi) => {
    const rng = mulberry(1000 + pi * 7919);
    let acc = 0;
    for (let n = 0; n < N; n++) {
      const s = newState();
      const t = addIt(s, 'trap', 'spike'), m = addIt(s, 'mon', type), r = addIt(s, 'mon', '__ref');
      s.rooms.push({ traps: [t.id], trapSlots: 2, mon: m.id, special: null });
      s.rooms.push({ traps: [], trapSlots: 2, mon: r.id, special: null });
      const res = E.battle(s, cls.map(c => ({ cls: c, lv: ADV_LV[rank] + Math.floor(rng() * 7) - 3 })), rng, false);
      acc += damageFrac(res);
    }
    per.push(acc / N); sum += acc / N;
  });
  if (perScenario) return per;
  return sum / PARTIES.length;
}
// 罠：4部屋（各部屋に基準モンスター）のどこか1部屋に試す罠。罠なしとの差
const baseCache = {};
function trapDungeon(rng, type, pos, rank, cls) {
  const s = newState();
  for (let i = 0; i < 4; i++) {
    const r = addIt(s, 'mon', '__ref');
    const room = { traps: [], trapSlots: 2, mon: r.id, special: null };
    if (type && i === pos) room.traps.push(addIt(s, 'trap', type).id);
    s.rooms.push(room);
  }
  return damageFrac(E.battle(s, cls.map(c => ({ cls: c, lv: ADV_LV[rank] + Math.floor(rng() * 7) - 3 })), rng, false));
}
function trapMetric(type, perScenario) {
  const rank = E.TRAPS[type].rank;
  refMon(rank);
  let sum = 0; const per = [];
  PARTIES.forEach((cls, pi) => {
    let acc = 0;
    for (let pos = 0; pos < 4; pos++) {
      const key = rank + ':' + pi + ':' + pos;
      if (baseCache[key] == null) { const rb = mulberry(5000 + pi * 131 + pos * 17); let b = 0; for (let n = 0; n < N; n++) b += trapDungeon(rb, null, pos, rank, cls); baseCache[key] = b / N; }
      const rng = mulberry(5000 + pi * 131 + pos * 17);
      let a = 0; for (let n = 0; n < N; n++) a += trapDungeon(rng, type, pos, rank, cls);
      acc += a / N - baseCache[key];
    }
    per.push(acc / 4); sum += acc / 4;
  });
  if (perScenario) return per;
  return sum / PARTIES.length;
}

function setMonScale(type, base, k) { E.MONSTERS[type].hp = Math.max(1, base.hp * k); E.MONSTERS[type].atk = Math.max(1, base.atk * k); }
function setTrapScale(type, base, k) { E.TRAPS[type].base = Math.max(0.5, base.base * k); E.TRAPS[type].grow = Math.max(0.3, base.grow * k); if (base.execute) E.TRAPS[type].execute = Math.min(0.5, Math.max(0.05, base.execute * k)); }

// ch73: 新しい★★★だけを、既存の★★★の中央値にそろえる（hp/atk または base/grow に同じ倍率）
const NEW = { trap: ['fairyring','drill','frozenlake','bogmaw','cursedgrave','ironmaiden','lavageyser','lunarcircle','sandvortex','scalestorm','hellfire','blacklightning','skyhammer'],
  mon: ['forestlord','centipede','arachne','toadking','dullahan','puppetmaster','firegiant','archwitch','jackal','frostwyrm','succubus','deathknight','thunderbird'] };
function solve(kind) {
  const D = kind === 'mon' ? E.MONSTERS : E.TRAPS, metric = kind === 'mon' ? monMetric : trapMetric;
  const olds = Object.keys(D).filter(k => k !== '__ref' && D[k].rank === 3 && !NEW[kind].includes(k));
  const vals = olds.map(id => metric(id)).sort((a, b) => a - b);
  const target = vals[Math.floor(vals.length / 2)];
  const out = {}, report = [];
  for (const id of NEW[kind]) {
    const base = { ...D[id] }, m0 = metric(id);
    let lo = Math.log(0.2), hi = Math.log(kind === 'trap' ? 8 : 5);
    const set = k => (kind === 'mon' ? setMonScale : setTrapScale)(id, { ...base, execute: 0 }, k);
    for (let it = 0; it < 12; it++) { const mid = (lo + hi) / 2; set(Math.exp(mid)); if (metric(id) < target) lo = mid; else hi = mid; }
    const k = Math.exp((lo + hi) / 2); set(k);
    out[id] = kind === 'mon' ? [+D[id].hp.toFixed(1), +D[id].atk.toFixed(1)] : [+D[id].base.toFixed(1), +D[id].grow.toFixed(1)];
    report.push({ id, before: +m0.toFixed(3), after: +metric(id).toFixed(3), target: +target.toFixed(3), k: +k.toFixed(2) });
    console.log(kind, id, 'k', k.toFixed(2), 'before', m0.toFixed(3), 'after', metric(id).toFixed(3), 'target', target.toFixed(3), JSON.stringify(out[id]));
  }
  return { out, report, olds: vals };
}
const which = process.env.ONLY || 'both';
const res = {}; const rep = {};
for (const kind of ['trap', 'mon']) if (which === 'both' || which === kind) { const r = solve(kind); Object.assign(res, r.out); rep[kind] = r.report; }
fs.writeFileSync(process.argv[3], JSON.stringify(res, null, 1));
if (process.argv[4]) fs.writeFileSync(process.argv[4], JSON.stringify(rep, null, 1));
