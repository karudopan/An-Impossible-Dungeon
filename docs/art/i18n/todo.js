// 手で訳す単位（説明文と1文字の ch を除く）
const fs = require('fs');
const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
const s0 = html.indexOf('<script>\n// ENGINE START') + 8, src = html.slice(s0);
const U = require('./units2.json'), desc = new Set(require('./desc_ids.json'));
const isCh = u => u.kind === 'lit' && /["']?ch["']?\s*:\s*$/.test(src.slice(u.s - 8, u.s));
const seen = new Map(); const canon = {};
for (const u of U) { if (u.kind === 'regex' || desc.has(u.id) || isCh(u)) continue; const k = u.kind + '|' + u.text; if (!seen.has(k)) seen.set(k, u.id); canon[u.id] = seen.get(k); }
fs.writeFileSync('canon.json', JSON.stringify(canon));
fs.writeFileSync('chids.json', JSON.stringify(U.filter(isCh).map(u => u.id)));
const todo = U.filter(u => canon[u.id] === u.id);
fs.writeFileSync('todo.json', JSON.stringify(todo.map(u => u.id)));
console.log('todo', todo.length, todo.reduce((a, u) => a + u.text.length, 0));
const [a, n] = [+process.argv[2] || 0, +process.argv[3] || 0];
todo.slice(a, a + n).forEach(u => {
  const ctx = u.text.length <= 8 && !/["']?name["']?\s*:\s*$/.test(src.slice(u.s - 10, u.s)) ? '   «' + src.slice(Math.max(0, u.s - 50), u.s).replace(/\s+/g, ' ').slice(-50) + '»' : '';
  console.log(`${u.id}${u.kind === 'tpl' ? 'T' : ''}: ${u.text.replace(/\n/g, '⏎')}${ctx}`);
});
