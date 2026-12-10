// 説明文を言い回しの組み合わせで英訳する
const fs = require('fs');
const D = new Map(fs.readFileSync(__dirname + '/clauses_en.tsv', 'utf8').trim().split('\n').map(l => l.split('\t')));
const split = t => { const out = []; let d = 0, cur = ''; for (const ch of t) { if (ch === '（') d++; if (ch === '）') d--; if (ch === '。' && d === 0) { if (cur) out.push(cur); cur = ''; } else cur += ch; } if (cur) out.push(cur); return out; };
const plural = w => w.replace(/(\w+)$/, m => (/(ch|s)$/.test(m) ? m + 'es' : m + 's'));
function fill(en, nums) {
  let seq = 0;
  return en.replace(/#([1-9])?(x|\{[^}]+\}|\?\{[^}]+\}|a\{[^}]+\})?/g, (m, idx, mod) => {
    const n = idx ? nums[+idx - 1] : nums[seq++];
    if (n == null) throw new Error('missing number: ' + en + ' ' + nums);
    const v = +n;
    if (!mod) return n;
    if (mod === 'x') return v === 1 ? 'once' : v === 2 ? 'twice' : n + ' times';
    const w = mod.replace(/^[?a]?\{|\}$/g, '');
    if (mod[0] === '{') return n + ' ' + (v === 1 ? w : plural(w));
    if (mod[0] === '?') return v === 1 ? w : n + ' ' + plural(w);
    if (mod[0] === 'a') return v === 1 ? (/^[aeiou]/i.test(w) ? 'an ' : 'a ') + w : n + ' ' + plural(w);
  });
}
function clause(c) {
  const nums = c.match(/\d+(\.\d+)?/g) || [];
  const k = c.replace(/\d+(\.\d+)?/g, '#');
  if (!D.has(k)) throw new Error('no clause: ' + c);
  return fill(D.get(k), nums);
}
function descEn(t) {
  const m = t.match(/^(.*?)（得意：(.+)）$/), main = m ? m[1] : t, best = m ? m[2] : '';
  let s = split(main).map(clause).join('. ');
  if (s && !/[.!?]$/.test(s)) s += '.';
  if (best) s += ' (Best: ' + best.split('、').map(b => clause('得意:' + b)).join(', ') + ')';
  return s;
}
module.exports = { descEn };
if (require.main === module) {
  const U = require('./units2.json'), ids = new Set(require('./desc_ids.json'));
  let n = 0; for (const u of U) if (ids.has(u.id) && !u.dup) { const e = descEn(u.text); if (n++ < +(process.argv[2] || 30)) console.log(u.text + '\n  → ' + e); }
  console.log('all ok', n);
}
