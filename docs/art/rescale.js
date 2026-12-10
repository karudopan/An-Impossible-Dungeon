// ランク差の圧縮：焼き込み済みの罠・モンスターの数値に、★ごとの倍率を掛ける
// usage: node rescale.js in.html out.html  (env: M1,M2,M3,T1,T2,T3)
const fs = require('fs');
const [,, inp, outp] = process.argv;
const M = { 1: +(process.env.M1 || 1.15), 2: +(process.env.M2 || 0.86), 3: +(process.env.M3 || 0.68) };
const T = { 1: +(process.env.T1 || 1.1), 2: +(process.env.T2 || 0.84), 3: +(process.env.T3 || 0.98) };
const lines = fs.readFileSync(inp, 'utf8').split('\n');
let mode = null, n = 0;
const r1 = x => Math.round(x * 10) / 10;
for (let i = 0; i < lines.length; i++) {
  const L = lines[i];
  if (/^  const TRAPS = \{$/.test(L)) { mode = 'trap'; continue; }
  if (/^  const MONSTERS = \{$/.test(L)) { mode = 'mon'; continue; }
  if (mode && /^  \};$/.test(L)) { mode = null; continue; }
  if (!mode) continue;
  const m = L.match(/^(\s+\w+: )(\{.*\}),$/); if (!m) continue;
  const d = JSON.parse(m[2]);
  if (mode === 'mon') { const k = M[d.rank]; d.hp = Math.max(1, r1(d.hp * k)); d.atk = Math.max(1, r1(d.atk * k)); }
  else if (d.percent) { const k = 1 + (T[d.rank] - 1) * 0.5; d.base = Math.max(1, r1(d.base * k)); }
  else { const k = T[d.rank]; d.base = Math.max(1, r1(d.base * k)); d.grow = Math.max(0.3, r1(d.grow * k)); }
  lines[i] = m[1] + JSON.stringify(d).replace(/":/g, '": ').replace(/,"/g, ', "') + ',';
  n++;
}
fs.writeFileSync(outp, lines.join('\n'));
console.log('rescaled', n);
