process.argv[3] = '/dev/null';
const src = require('fs').readFileSync('balance.js', 'utf8').split("const which = process.env.ONLY")[0];
eval(src + `
const PN = ['戦士1人', '戦士+盗賊', '魔法使い2+盗賊', '戦士+魔法使い+僧侶', '盗賊2+戦士+僧侶', '5人組', '勇者+僧侶'];
const res = {};
for (const [kind, D, metric] of [['mon', E.MONSTERS, monMetric], ['trap', E.TRAPS, trapMetric]]) {
  const ids = Object.keys(D).filter(k => k !== '__ref');
  for (const rank of [1, 2, 3]) {
    const g = ids.filter(id => D[id].rank === rank);
    const prof = {}; g.forEach(id => { prof[id] = metric(id, true); });
    const avg = PN.map((_, i) => g.reduce((a, id) => a + prof[id][i], 0) / g.length);
    for (const id of g) {
      const rel = prof[id].map((v, i) => v / (avg[i] || 1e-9));
      const order = rel.map((v, i) => [v, i]).sort((a, b) => b[0] - a[0]);
      res[id] = { kind, rank, name: D[id].name, best: PN[order[0][1]], bestRel: +order[0][0].toFixed(2), worst: PN[order[order.length - 1][1]], worstRel: +order[order.length - 1][0].toFixed(2), desc: D[id].desc };
    }
  }
}
require('fs').writeFileSync('niche.json', JSON.stringify(res, null, 1));
const cnt = {}; Object.values(res).forEach(r => { const k = r.kind + ':' + r.best; cnt[k] = (cnt[k] || 0) + 1; });
console.log(cnt);
const spread = Object.values(res).map(r => r.bestRel / r.worstRel); spread.sort((a, b) => a - b);
console.log('得意/苦手の差（中央値）', spread[Math.floor(spread.length / 2)].toFixed(2), '最小', spread[0].toFixed(2));
`);
