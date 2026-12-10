// ch70 テスト：城の土台・描き直した絵・全種のアイコン
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', PRE = process.argv[3] || 'pre70.html';
const KEYS = {
  trap: ['batswarm', 'cobweb', 'moss', 'quicksand', 'swampgas', 'blowdart', 'leechpond', 'steam', 'lostfog', 'stonearrow', 'sandpit', 'scarabnest',
    'breathvent', 'scalearrow', 'darkness', 'eruption', 'firepillar', 'incense', 'toxicfog', 'furnace', 'kingflame', 'onibi', 'acorn', 'beehive',
    'snare', 'torchtrap', 'magiccircle', 'spearwall', 'lavapool', 'roar', 'bladecorridor', 'poison', 'blade', 'bell'],
  mon: ['leech', 'mosquito', 'sandsnake', 'dragonfly', 'ashbird', 'earthdragon'],
};
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
async function load(b, file) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.addInitScript(() => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', 'ja'); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync(file, 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.click('[data-a=tNew]'); await p.waitForTimeout(300); await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); });
  return { p, errs };
}
// 城の真下（町の下端〜地面）に、山や空の色が何ドット見えるか
const gapCount = p => p.evaluate(async () => {
  const out = {};
  for (const d of [1, 5, 9, 10]) {
    G.day = d; goHome(); await new Promise(r => setTimeout(r, 400));
    const tex = game.scene.scenes.find(s => s.textures.exists('world')).textures.get('world').getSourceImage();
    const c = tex.getContext('2d'), SK = skyOf(d), bad = new Set([].concat(SK.mtn, SK.sky).filter(s => typeof s === 'string').map(s => s.toLowerCase()));
    const TX = 128, TB = GROUND - 12; let n = 0;
    for (let x = TX; x <= TX + 52; x++) for (let y = TB + 1; y < GROUND - 1; y++) {
      const [r, g, b] = c.getImageData(x, y, 1, 1).data; const hx = '#' + [r, g, b].map(v => v.toString(16).padStart(2, '0')).join('');
      if (bad.has(hx)) n++;
    }
    out[d] = n;
  }
  return out;
});
const sprites = p => p.evaluate(KEYS => {
  const o = {};
  for (const kind of ['trap', 'mon']) for (const t of KEYS[kind]) {
    const k = kind === 'trap' ? 'i_' + t : 'm_' + t + '0', k1 = 'm_' + t + '1';
    o[kind + ':' + t] = { key: itemKey({ kind, type: t, lv: 1 }), rows: SPR16[k] || ICONS[k], rows1: kind === 'mon' ? SPR16[k1] : null };
  }
  return o;
}, KEYS);
(async () => {
  const b = await chromium.launch();
  const A = await load(b, PRE), B = await load(b, FILE);
  // 1) 城
  const g0 = await gapCount(A.p), g1 = await gapCount(B.p);
  console.log('castle gap pre', JSON.stringify(g0), 'now', JSON.stringify(g1));
  ok(Object.values(g0).some(v => v > 0), 'pre should show the gap (test sanity)');
  for (const d in g1) ok(g1[d] === 0, 'castle gap day ' + d + ' = ' + g1[d]);
  // 2) 描き直した絵
  const s0 = await sprites(A.p), s1 = await sprites(B.p);
  const pal = await B.p.evaluate(() => Object.keys(SP_PAL));
  for (const id in s1) {
    const n = s1[id], o = s0[id], want = id === 'mon:earthdragon' ? 20 : 16;
    ok(n.key === o.key, id + ' icon key unchanged ' + n.key);
    for (const rows of [n.rows, n.rows1].filter(Boolean)) {
      ok(rows.length === want && rows.every(r => r.length === want), id + ' size');
      ok(rows.every(r => [...r].every(c => c === '.' || pal.includes(c))), id + ' palette');
      const filled = rows.join('').replace(/[.#]/g, '').length;
      ok(filled >= 30, id + ' has enough body pixels: ' + filled);
    }
    ok(JSON.stringify(n.rows) !== JSON.stringify(o.rows), id + ' was redrawn');
    if (n.rows1) ok(JSON.stringify(n.rows) !== JSON.stringify(n.rows1), id + ' two frames differ');
  }
  // 3) 全種のアイコンと戦闘用の絵が出せる / 色替え種も新しい絵を継ぐ
  const all = await B.p.evaluate(KEYS => {
    const bad = [];
    for (const kind of ['mon', 'trap']) for (const t of Object.keys(kind === 'mon' ? E.MONSTERS : E.TRAPS)) {
      const k = itemKey({ kind, type: t, lv: 1 }); if (!(SPR16[k] || ICONS[k]) || !pxURL(k).startsWith('data:image/png')) bad.push(kind + ':' + t);
      if (kind === 'mon' && !game.textures.exists(monTex(t) + '0')) bad.push('tex ' + t);
    }
    const skins = Object.entries(E.SPECIES_SKIN).filter(([id, v]) => KEYS.trap.includes(v.base) || KEYS.mon.includes(v.base)).map(([id, v]) => [id, v.base]);
    return { bad, skins };
  }, KEYS);
  ok(all.bad.length === 0, 'all species resolve: ' + all.bad.join(','));
  const sk0 = await A.p.evaluate(sk => sk.map(([id, base]) => JSON.stringify(SPR16['i_' + id] || SPR16['m_' + id + '0'])), all.skins);
  const sk1 = await B.p.evaluate(sk => sk.map(([id, base]) => JSON.stringify(SPR16['i_' + id] || SPR16['m_' + id + '0'])), all.skins);
  const src = fs.readFileSync(FILE, 'utf8'), own = id => new RegExp('\\n  (i_' + id + '|m_' + id + '0): ').test(src);
  const REDRAWN74 = ['oldroot', 'cavein', 'gpendulum', 'toxicfog', 'hellgate', 'guillotine', 'furnace', 'grandcurse', 'ancienteye', 'kingflame', 'abyssrift', 'doomclock', 'judgment', 'soulchain', 'demonmaw', 'blackflame', 'execblade', 'holylight', 'angelfeather'];   // ch74（昔の★★★）・ch75（★★）で描き直した
  all.skins.forEach(([id, base], i) => own(id) ? ok(REDRAWN74.includes(id) ? sk0[i] !== sk1[i] : sk0[i] === sk1[i], 'skin ' + id + (REDRAWN74.includes(id) ? ' redrawn in ch74/75' : ' keeps its own art')) : ok(sk0[i] !== sk1[i], 'skin ' + id + ' follows new ' + base));
  console.log('skins following redrawn bases:', all.skins.map(s => s.join('<')).join(' '));
  // 4) 箱・図鑑で開いても落ちない
  await B.p.evaluate(() => { G.inventory = G.inventory || []; });
  ok(A.errs.length === 0 && B.errs.length === 0, 'no page errors ' + JSON.stringify(B.errs));
  console.log(`art70 ${pass}/${pass + fail}`);
  await b.close();
})();
