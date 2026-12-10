// 日本語の文字列を (EN ? 英語 : 日本語) に置き換える
const acorn = require('acorn'), fs = require('fs');
const { descEn } = require('./desc.js');
const [inp, outp] = process.argv.slice(2);
const html = fs.readFileSync(inp, 'utf8');
const s0 = html.indexOf('<script>\n// ENGINE START') + 8, s1 = html.lastIndexOf('</script>');
const src = html.slice(s0, s1);
const U = require('./units2.json'), canon = require('./canon.json'), tr = require('./tr.json');
const desc = new Set(require('./desc_ids.json')), chs = new Set(require('./chids.json'));
const kids = {}; U.forEach(u => { if (u.parent != null) (kids[u.parent] = kids[u.parent] || []).push(u); });
const stats = { wrap: 0, keep: 0, skip: 0 };
// 範囲 [a,b) の元のソースに、中の単位の置き換えを当てる
function sub(a, b, list) {
  let out = '', p = a;
  for (const k of list.filter(k => k.s >= a && k.e <= b).sort((x, y) => x.s - y.s)) { out += src.slice(p, k.s) + render(k); p = k.e; }
  return out + src.slice(p, b);
}
const escLit = (s, q) => q + s.replace(/\\/g, '\\\\').replace(new RegExp(q, 'g'), '\\' + q).replace(/\n/g, '\\n') + q;
function enOf(u) {
  if (u.kind === 'regex' || u.use !== 'text' || chs.has(u.id)) return null;
  if (desc.has(u.id)) return descEn(u.text);
  const t = tr[canon[u.id]];
  if (t == null) throw new Error('no tr ' + u.id);
  if (t === '=') return null;
  return t.replace(/⏎/g, '\n');
}
function render(u) {
  const en = enOf(u);
  const ch = kids[u.id] || [];
  if (u.kind !== 'tpl') {
    if (en == null) { stats.keep++; return src.slice(u.s, u.e); }
    stats.wrap++;
    const q = u.raw[0] === '"' ? '"' : "'";
    return `(EN ? ${escLit(en, q)} : ${u.raw})`;
  }
  const node = acorn.parseExpressionAt(u.raw, 0, { ecmaVersion: 'latest' });
  const ex = node.expressions.map(e => sub(u.s + e.start, u.s + e.end, ch));
  let ja = '`';
  node.quasis.forEach((q, i) => { ja += q.value.raw; if (i < ex.length) ja += '${' + ex[i] + '}'; });
  ja += '`';
  if (en == null) { stats.keep++; return ja; }
  stats.wrap++;
  if (/`/.test(en)) throw new Error('backtick ' + u.id);
  const enT = '`' + en.replace(/\$\{(\d+)\}/g, (m, i) => { if (ex[+i] == null) throw new Error('ph ' + u.id); return '${' + ex[+i] + '}'; }) + '`';
  return `(EN ? ${enT} : ${ja})`;
}
const top = U.filter(u => u.parent == null);
const newSrc = sub(0, src.length, top);
acorn.parse(newSrc, { ecmaVersion: 'latest' });
let out = html.slice(0, s0) + newSrc + html.slice(s1);
out = out.replace('// ENGINE START\n', "// ENGINE START\nconst EN = (() => { try { return localStorage.getItem('impossible-dungeon-lang') === 'en'; } catch (e) { return false; } })();\n");
fs.writeFileSync(outp, out);
console.log(stats, 'bytes', html.length, '->', out.length);
