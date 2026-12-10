// ★ごとの平均の強さ（同じLv・同じ費用）を比べる。usage: node rankgap.js a.html [b.html]
const fs = require('fs');
const load = f => new Function(fs.readFileSync(f, 'utf8').split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')();
const av = (a, f) => a.reduce((x, y) => x + f(y), 0) / a.length;
for (const f of process.argv.slice(2)) {
  const E = load(f), cost = (L, r) => { let g = 0; for (let l = 1; l < L; l++) g += E.upgradeCost(l, null, r); return g; };
  const mons = r => Object.keys(E.MONSTERS).filter(k => E.MONSTERS[k].rank === r && k !== 'mimic');
  const traps = r => Object.keys(E.TRAPS).filter(k => E.TRAPS[k].rank === r && !E.TRAPS[k].percent);
  const mp = (r, L) => av(mons(r), k => { const s = E.monStats(k, L); return Math.sqrt(s.hp * s.atk); });
  const tp = (r, L) => av(traps(r), k => E.trapDmg(k, L));
  console.log('==', f);
  console.log('同じLv1   モンスター ★:★★:★★★ =', [1, 2, 3].map(r => (mp(r, 1) / mp(1, 1)).toFixed(2)).join(' : '), '  罠', [1, 2, 3].map(r => (tp(r, 1) / tp(1, 1)).toFixed(2)).join(' : '));
  // 拾ったばかりの★★★(Lv1)・★★(Lv1)に、育てた★が並ぶLv
  for (const r of [2, 3]) { let L = 1; while (mp(1, L) < mp(r, 1)) L++; let T = 1; while (tp(1, T) < tp(r, 1)) T++; console.log(`  拾ったばかりの${'★'.repeat(r)}に並ぶ★のLv：モンスター${L}（${cost(L, 1)}G）・罠${T}（${cost(T, 1)}G）`); }
  // 同じ費用 1500G をかけたときの強さ
  const at = (r, G) => { let L = 1; while (cost(L + 1, r) <= G) L++; return L; };
  for (const G of [0, 600, 1500, 3000]) console.log(`  ${G}G使う： ` + [1, 2, 3].map(r => `${'★'.repeat(r)}Lv${at(r, G)}=${(mp(r, at(r, G)) / mp(1, 1)).toFixed(2)}`).join('  '));
}
