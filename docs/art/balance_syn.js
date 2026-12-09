// 強さの自動調整：同じ★の中で、いろいろなパーティーに与える被害の平均がそろうように倍率を求める
// usage: node balance.js index.html out.json [report]
const fs = require('fs');
const html = fs.readFileSync(process.argv[2], 'utf8');
const code = html.split('// ENGINE START')[1].split('// ENGINE END')[0];
const E = new Function(code + ';return Engine;')();

function mulberry(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const PARTIES = [['warrior'], ['warrior', 'thief'], ['mage', 'mage', 'thief'], ['warrior', 'mage', 'priest'], ['thief', 'thief', 'warrior', 'priest'], ['warrior', 'warrior', 'mage', 'priest', 'thief'], ['hero', 'priest']];
const ADV_LV = { 1: 9, 2: 13, 3: 18 };
const RMUL = { 1: 1.0, 2: 1.25, 3: 1.55 };
const N = +(process.env.N || 16);
// 組み合わせの文脈：試す罠・モンスターの前に、状態異常をかける弱い罠を置く（なし×2＋7種）
const CTX = [null, null, 'poison', 'burn', 'chill', 'sleep', 'weak', 'vuln', 'bleed', 'pull', 'room'];
const CTX_FLAG = { poison: 'poison', burn: 'burn', chill: 'chill', sleep: 'sleep', weak: 'weaken', vuln: 'vuln', bleed: 'bleed', pull: 'pull', room: '_plain' };
function ctxTraps(s, c) {
  if (!c) return [];
  E.TRAPS.__ctx = { name: '文脈', ch: '文', rank: 1, target: 'all', base: 3, grow: 1.2, undetectable: true, [CTX_FLAG[c]]: true };
  const n = c === 'chill' ? 2 : 1, out = [];
  for (let i = 0; i < n; i++) out.push(addIt(s, 'trap', '__ctx').id);
  return out;
}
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
    for (let n = 0; n < N * CTX.length; n++) {
      const s = newState();
      const cx = ctxTraps(s, CTX[n % CTX.length]);
      const t = addIt(s, 'trap', 'spike'), m = addIt(s, 'mon', type), r = addIt(s, 'mon', '__ref');
      s.rooms.push({ traps: [...cx, t.id], trapSlots: 4, mon: m.id, special: null });
      s.rooms.push({ traps: [], trapSlots: 2, mon: r.id, special: null });
      const res = E.battle(s, cls.map(c => ({ cls: c, lv: ADV_LV[rank] + Math.floor(rng() * 7) - 3 })), rng, false);
      acc += damageFrac(res);
    }
    per.push(acc / N / CTX.length); sum += acc / N / CTX.length;
  });
  if (perScenario) return per;
  return sum / PARTIES.length;
}
// 罠：4部屋（各部屋に基準モンスター）のどこか1部屋に試す罠。罠なしとの差
const baseCache = {};
function trapDungeon(rng, type, pos, rank, cls, c) {
  const s = newState();
  for (let i = 0; i < 4; i++) {
    const r = addIt(s, 'mon', '__ref');
    const room = { traps: (c === 'room' ? i === pos : i === 0) ? ctxTraps(s, c) : [], trapSlots: 4, mon: r.id, special: null };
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
      if (baseCache[key] == null) { const rb = mulberry(5000 + pi * 131 + pos * 17); let b = 0; for (let n = 0; n < N * CTX.length; n++) b += trapDungeon(rb, null, pos, rank, cls, CTX[n % CTX.length]); baseCache[key] = b / N / CTX.length; }
      const rng = mulberry(5000 + pi * 131 + pos * 17);
      let a = 0; for (let n = 0; n < N * CTX.length; n++) a += trapDungeon(rng, type, pos, rank, cls, CTX[n % CTX.length]);
      acc += a / N / CTX.length - baseCache[key];
    }
    per.push(acc / 4); sum += acc / 4;
  });
  if (perScenario) return per;
  return sum / PARTIES.length;
}

function setMonScale(type, base, k) { E.MONSTERS[type].hp = Math.max(1, base.hp * k); E.MONSTERS[type].atk = Math.max(1, base.atk * k); }
function setTrapScale(type, base, k) { E.TRAPS[type].base = Math.max(0.5, base.base * k); E.TRAPS[type].grow = Math.max(0.3, base.grow * k); if (base.execute) E.TRAPS[type].execute = Math.min(0.5, Math.max(0.05, base.execute * k)); }

function solve(kind) {
  const D = kind === 'mon' ? E.MONSTERS : E.TRAPS, metric = kind === 'mon' ? monMetric : trapMetric;
  const ids = Object.keys(D).filter(k => k !== '__ref' && k !== '__ctx');
  const base = {}; ids.forEach(id => { base[id] = { ...D[id] }; });
  const m0 = {}; ids.forEach(id => { m0[id] = metric(id); });
  const out = {}, report = [];
  for (const rank of [1, 2, 3]) {
    const group = ids.filter(id => D[id].rank === rank);
    const vals = group.map(id => m0[id]).sort((a, b) => a - b);
    const target = vals[Math.floor(vals.length / 2)];
    for (const id of group) {
      let lo = Math.log(0.15), hi = Math.log(kind === 'trap' ? 20 : 4);
      const set = k => (kind === 'mon' ? setMonScale : setTrapScale)(id, base[id], k);
      for (let it = 0; it < 13; it++) {
        const mid = (lo + hi) / 2; set(Math.exp(mid));
        if (metric(id) < target) lo = mid; else hi = mid;
      }
      const k = Math.exp((lo + hi) / 2); set(k);
      out[id] = +k.toFixed(3);
      report.push({ id, rank, before: +m0[id].toFixed(3), after: +metric(id).toFixed(3), target: +target.toFixed(3), k: out[id] });
    }
  }
  return { out, report };
}

const which = process.env.ONLY || 'both';
const result = { mon: {}, trap: {} }, reports = {};
if (which !== 'trap') { const r = solve('mon'); result.mon = r.out; reports.mon = r.report; }
if (which !== 'mon') { const r = solve('trap'); result.trap = r.out; reports.trap = r.report; }
fs.writeFileSync(process.argv[3], JSON.stringify(result, null, 1));
if (process.argv[4]) fs.writeFileSync(process.argv[4], JSON.stringify(reports, null, 1));
const cv = (rep, rank, key) => { const v = rep.filter(r => r.rank === rank).map(r => r[key]); const m = v.reduce((a, b) => a + b, 0) / v.length; return (Math.sqrt(v.reduce((a, b) => a + (b - m) ** 2, 0) / v.length) / m * 100).toFixed(1) + '%'; };
for (const kind of Object.keys(reports)) for (const rank of [1, 2, 3]) console.log(kind, '★' + rank, 'ばらつき(CV) 前', cv(reports[kind], rank, 'before'), '→ 後', cv(reports[kind], rank, 'after'));
