// 日本語の文字列を全部取り出す（位置・種類・使われ方つき）
const acorn = require('acorn'), walk = require('acorn-walk'), fs = require('fs');
const html = fs.readFileSync(process.argv[2], 'utf8');
const s0 = html.indexOf('<script>\n// ENGINE START') + 8, s1 = html.lastIndexOf('</script>');
const src = html.slice(s0, s1);
const ast = acorn.parse(src, { ecmaVersion: 'latest', ranges: true });
const JP = /[぀-ヿ一-鿿！-～「」『』・ー…〜]/;
const units = [];
const engEnd = src.indexOf('// ENGINE END');
walk.fullAncestor(ast, (node, state, anc) => {
  let has = false;
  if (node.type === 'Literal' && typeof node.value === 'string' && JP.test(node.value)) has = true;
  if (node.type === 'TemplateLiteral' && node.quasis.some(q => JP.test(q.value.cooked || ''))) has = true;
  if (node.type === 'Literal' && node.regex && JP.test(node.regex.pattern)) { units.push({ s: node.start, e: node.end, kind: 'regex', raw: src.slice(node.start, node.end) }); return; }
  if (!has) return;
  const par = anc[anc.length - 2], gp = anc[anc.length - 3];
  let use = 'text';
  if (par.type === 'Property' && par.key === node && !par.computed) use = 'key';
  else if (par.type === 'MemberExpression' && par.property === node) use = 'member';
  else if (par.type === 'BinaryExpression' && /^[!=]==?$/.test(par.operator)) use = 'cmp';
  else if (par.type === 'SwitchCase') use = 'case';
  else if (par.type === 'CallExpression' && par.callee.type === 'MemberExpression' && par.callee.property.name && /^(includes|indexOf|startsWith|endsWith|split|replace|test|match|has|get|lastIndexOf|search)$/.test(par.callee.property.name) && par.arguments.includes(node)) use = 'call:' + par.callee.property.name;
  else if (par.type === 'ImportExpression') use = 'x';
  if (par.type === 'TaggedTemplateExpression') use = 'tag';
  units.push({ s: node.start, e: node.end, kind: node.type === 'Literal' ? 'lit' : 'tpl', use, eng: node.start < engEnd, raw: src.slice(node.start, node.end) });
});
units.sort((a, b) => a.s - b.s);
// 入れ子（テンプレートの中のテンプレート）
units.forEach(u => { u.parent = null; });
for (const u of units) for (const v of units) if (v !== u && v.s <= u.s && v.e >= u.e && (!u.parent || v.s > u.parent.s)) u.parent = v;
units.forEach((u, i) => u.id = i);
const out = units.map(u => ({ id: u.id, kind: u.kind, use: u.use, eng: u.eng, parent: u.parent ? u.parent.id : null, s: u.s, e: u.e, line: src.slice(0, u.s).split('\n').length + html.slice(0, s0).split('\n').length - 1, raw: u.raw }));
fs.writeFileSync(process.argv[3], JSON.stringify(out, null, 0));
const by = {}; out.forEach(u => { const k = u.kind + ':' + u.use; by[k] = (by[k] || 0) + 1; });
console.log(out.length, by, 'nested', out.filter(u => u.parent != null).length);
