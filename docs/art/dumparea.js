const fs = require('fs'); const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
const src = html.slice(html.indexOf('// ENGINE START'), html.indexOf('// ENGINE END'));
const E = new Function('localStorage', src + '\nreturn Engine;')({ getItem: () => 'ja' });
for (const p of E.PLACES) {
  console.log(`\n## ${p.id} ${p.name} tier${p.tier} — ${p.desc}`);
  for (const [k, t, w] of p.table) { if (k === 'gold') continue; const D = (k === 'trap' ? E.TRAPS : E.MONSTERS)[t]; console.log(`  ${k} ★${D.rank} ${D.name}: ${D.desc.replace(/（得意：.*$/, '')}`); }
}
