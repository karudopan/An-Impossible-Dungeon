// 英語化：日本語のエンジン結果が変わらないこと、英語でも動くこと
const fs = require('fs');
const code = f => fs.readFileSync(f, 'utf8').split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;';
const load = (f, lang) => new Function('localStorage', code(f))(lang ? { getItem: () => lang } : undefined);
const NEW = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', OLD = process.argv[3] || 'pre64.html';
const A = load(OLD), B = load(NEW), C = load(NEW, 'en');
let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
function run(E, seed) {
  const r = E.seeded(seed); const s = E.newGame(E.seeded(seed), {}, []);
  const ms = Object.keys(E.MONSTERS), ts = Object.keys(E.TRAPS); s.items = []; s.rooms = [];
  for (let i = 0; i < 4; i++) {
    const m = { id: s.nextId++, kind: 'mon', type: ms[Math.floor(r() * ms.length)], lv: 5 + i * 5, exp: 0 };
    const tp = { id: s.nextId++, kind: 'trap', type: ts[Math.floor(r() * ts.length)], lv: 5 + i * 4, exp: 0 };
    s.items.push(m, tp); s.rooms.push({ traps: [tp.id], trapSlots: 1, mon: m.id, type: 'basic' });
  }
  const cl = Object.keys(E.CLASSES).filter(k => !E.CLASSES[k].boss);
  const party = [0, 1, 2].map(i => ({ cls: cl[Math.floor(r() * cl.length)], lv: 8 + seed % 20 }));
  return E.battle(s, party, E.seeded(seed + 1), false, {});
}
let same = 0, diff = 0, enJa = 0;
for (let sd = 1; sd <= 300; sd++) {
  const a = JSON.stringify(run(A, sd)), b = JSON.stringify(run(B, sd));
  if (a === b) same++; else { diff++; if (diff < 3) console.log('diff seed', sd); }
  const c = run(C, sd); const pa = JSON.parse(a);
  // 英語版：勝敗とダメージは同じ、文には日本語が残らない
  if (c.win !== pa.win || c.events.length !== pa.events.length) console.log('EN outcome differs', sd);
  const txt = JSON.stringify(c.events.map(e => e.text || e.msg || '').filter(Boolean));
  if (/[぀-ヿ一-鿿]/.test(txt.replace(/"(乱|毒|火|氷|凍|眠|弱|脆|血)\d*"/g, ''))) { enJa++; if (enJa < 4) console.log('JA left', sd, txt.match(/.{0,40}[぀-ヿ一-鿿].{0,40}/)[0]); }
}
t(diff === 0, 'ja engine unchanged ' + same + '/' + (same + diff));
t(enJa === 0, 'no japanese in EN battle text (' + enJa + ')');
t(C.MONSTERS[Object.keys(C.MONSTERS)[0]].name !== A.MONSTERS[Object.keys(A.MONSTERS)[0]].name, 'EN names differ');
const jaLeft = [];
for (const D of [C.MONSTERS, C.TRAPS, C.CLASSES]) for (const k in D) for (const f of ['name', 'desc']) if (typeof D[k][f] === 'string' && /[぀-ヿ一-鿿]/.test(D[k][f])) jaLeft.push(k + '.' + f + ':' + D[k][f]);
t(jaLeft.length === 0, 'EN data has no japanese ' + jaLeft.slice(0, 5).join(' | '));
console.log('sample', C.MONSTERS[Object.keys(C.MONSTERS)[3]].name, '-', C.MONSTERS[Object.keys(C.MONSTERS)[3]].desc);
console.log('ok', ok, 'ng', bad);
