const U = require('./units2.json'), fs = require('fs');
const ids = new Set(require('./desc_ids.json'));
const split = t => { const out = []; let d = 0, cur = ''; for (const ch of t) { if (ch === '（') d++; if (ch === '）') d--; if (ch === '。' && d === 0) { if (cur) out.push(cur); cur = ''; } else cur += ch; } if (cur) out.push(cur); return out; };
const norm = c => c.replace(/\d+(\.\d+)?/g, '#');
const cl = new Map();
for (const u of U) if (ids.has(u.id) && !u.dup) {
  const m = u.text.match(/^(.*?)（得意：(.+)）$/); const main = m ? m[1] : u.text, best = m ? m[2] : '';
  split(main).forEach(c => { const k = norm(c); cl.set(k, (cl.get(k) || 0) + 1); });
  best.split('、').filter(Boolean).forEach(c => { const k = '得意:' + norm(c); cl.set(k, (cl.get(k) || 0) + 1); });
}
console.log(cl.size);
fs.writeFileSync('clauses.txt', [...cl.keys()].sort().join('\n'));
