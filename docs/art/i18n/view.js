// 訳す単位を読みやすく：テンプレートの式は ${0} ${1} … に置き換える
const acorn = require('acorn'), fs = require('fs');
const U = require('./units.json');
const pl = u => {
  if (u.kind !== 'tpl') return JSON.parse(u.raw[0] === "'" ? '"' + u.raw.slice(1, -1).replace(/\\'/g, "'").replace(/"/g, '\\"') + '"' : u.raw);
  const node = acorn.parseExpressionAt(u.raw, 0, { ecmaVersion: 'latest' });
  let out = '';
  node.quasis.forEach((q, i) => { out += q.value.raw; if (i < node.expressions.length) out += '${' + i + '}'; });
  return out;
};
const seen = new Map(), rows = [];
for (const u of U) {
  if (u.kind === 'regex') continue;
  const t = pl(u); u.text = t;
  const k = u.kind + '|' + t;
  if (seen.has(k)) { u.dup = seen.get(k); continue; }
  seen.set(k, u.id); rows.push(u);
}
fs.writeFileSync('units2.json', JSON.stringify(U));
console.log('unique', rows.length, 'chars', rows.reduce((a, u) => a + u.text.length, 0));
const [a, b] = [+process.argv[2] || 0, +process.argv[3] || 0];
if (b) rows.filter(u => u.id >= a && u.id < b).forEach(u => console.log(`${u.id}${u.kind === "tpl" ? "T" : ""}: ${u.text.replace(/\n/g, "⏎")}`));
