process.argv[3] = '/dev/null';
const src = require('fs').readFileSync('balance.js', 'utf8').split("const which = process.env.ONLY")[0];
eval(src + `
const out = {};
for (const [kind, D, metric] of [['mon', E.MONSTERS, monMetric], ['trap', E.TRAPS, trapMetric]]) {
  const ids = Object.keys(D).filter(k => k !== '__ref');
  for (const rank of [1, 2, 3]) {
    const v = ids.filter(id => D[id].rank === rank).map(id => [id, metric(id)]);
    const vals = v.map(x => x[1]), m = vals.reduce((a, b) => a + b, 0) / vals.length;
    const sd = Math.sqrt(vals.reduce((a, b) => a + (b - m) ** 2, 0) / vals.length);
    const mx = v.reduce((a, b) => b[1] > a[1] ? b : a), mn = v.reduce((a, b) => b[1] < a[1] ? b : a);
    console.log(kind, '★' + rank, '平均', m.toFixed(3), 'CV', (sd / m * 100).toFixed(1) + '%', '最大', mx[0], (mx[1] / m * 100 - 100).toFixed(0) + '%', '最小', mn[0], (mn[1] / m * 100 - 100).toFixed(0) + '%');
    out[kind + rank] = v;
  }
}
require('fs').writeFileSync('measure_out.json', JSON.stringify(out));
`);
