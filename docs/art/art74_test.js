// ch74 テスト：昔の★★★罠13種の描き直し（絵の形式・前と違う・ほかの絵は同じ・発動中の絵に切りかわって戻る）
const fs = require('fs'); const { chromium } = require('playwright');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', OLD = process.argv[3] || 'old74.html';
const h = fs.readFileSync(FILE, 'utf8'), ho = fs.readFileSync(OLD, 'utf8');
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('NG', m); } };
const E = new Function('localStorage', h.split('// ENGINE START')[1].split('// ENGINE END')[0] + '\nreturn Engine;')({ getItem: () => 'ja' });
const sprites = src => { const o = {}; const a = src.indexOf('const SPR16 = {'), b = src.indexOf('\n};', a); for (const m of src.slice(a, b).matchAll(/\n  (\w+): (\[[^\n]*\]),/g)) o[m[1]] = JSON.parse(m[2].replace(/'/g, '"')); return o; };
const S = sprites(h), SO = sprites(ho);
const PALK = new Set(h.match(/const SP_PAL = \{([\s\S]*?)\n\};/)[1].match(/'(.)':/g).map(s => s[1]));
const OLD3 = ['oldroot', 'cavein', 'gpendulum', 'toxicfog', 'hellgate', 'guillotine', 'furnace', 'grandcurse', 'ancienteye', 'kingflame', 'abyssrift', 'doomclock', 'judgment'];
const GLOW = ['oldroot', 'toxicfog', 'hellgate', 'furnace', 'grandcurse', 'ancienteye', 'kingflame', 'abyssrift', 'judgment'];
// 1) 13種は昔の★★★
ok(OLD3.every(k => E.TRAPS[k] && E.TRAPS[k].rank === 3), 'all old rank-3 traps');
ok(Object.keys(E.TRAPS).filter(k => E.TRAPS[k].rank === 3).length === 26, '26 rank-3 traps');
// 2) 絵の形式
const valid = r => Array.isArray(r) && r.length && r.every(row => row.length === r[0].length && [...row].every(c => c === '.' || PALK.has(c)));
const fill = r => r.join('').replace(/\./g, '').length / r.join('').length;
for (const k of OLD3) {
  const t = S['t_' + k], i = S['i_' + k], on = S['t_' + k + '_on'];
  ok(valid(t) && valid(i), k + ' valid palette/shape');
  ok(i && i.length === 16 && i[0].length === 16, k + ' icon 16x16');
  ok(t && t[0].length <= 18 && t.length <= (E.TRAPS[k].vis === 'blade' ? 26 : 20), k + ' room sprite fits slot ' + (t && t[0].length + 'x' + t.length));
  ok(t && fill(t) > 0.3 && fill(i) > 0.25, k + ' filled ' + (t && fill(t).toFixed(2)) + ' ' + (i && fill(i).toFixed(2)));
  ok(t && t.join('').includes('#') && i.join('').includes('#'), k + ' outlined');
  ok(JSON.stringify(t) !== JSON.stringify(SO['t_' + k]), k + ' room sprite redrawn');
  ok(JSON.stringify(i) !== JSON.stringify(SO['i_' + k]), k + ' icon redrawn');
  ok(new Set(t.join('').replace(/[.#]/g, '')).size >= 6, k + ' at least 6 colours');
  if (GLOW.includes(k)) ok(on && valid(on) && on.length === t.length && on[0].length === t[0].length && JSON.stringify(on) !== JSON.stringify(t), k + ' glow frame');
  else ok(!on, k + ' no glow frame');
  // 天井から吊るす罠は上の端が天井につく
  if (E.TRAPS[k].vis === 'blade' || E.TRAPS[k].vis === 'rock' || E.TRAPS[k].vis === 'bolt') ok(t[0].replace(/\./g, '').length >= 3, k + ' hangs from ceiling');
  else ok(t[t.length - 1].replace(/\./g, '').length >= 6 || E.TRAPS[k].vis === 'mirror', k + ' stands on floor');
}
// 3) ほかの絵は変わっていない・エンジンも同じ
const R2 = Object.keys(E.TRAPS).filter(k => E.TRAPS[k].rank === 2);   // ch75 で★★の罠も描き直した
const changed = Object.keys(S).filter(k => !OLD3.concat(R2).some(o => k === 't_' + o || k === 'i_' + o || k === 't_' + o + '_on') && JSON.stringify(S[k]) !== JSON.stringify(SO[k]));
// ch96: 「ほかが変わっていない」は描き直した当時だけの確認（その後の章で絵もエンジンも変わる）。CHECK_DIFF=1 のときだけ見る
if (process.env.CHECK_DIFF) ok(changed.length === 0, 'other sprites unchanged ' + changed.slice(0, 5));
ok(Object.keys(SO).every(k => k in S), 'no sprite removed');
if (process.env.CHECK_DIFF) ok(h.split('// ENGINE START')[1].split('// ENGINE END')[0] === ho.split('// ENGINE START')[1].split('// ENGINE END')[0], 'engine unchanged');
// 4) 画面：自分の絵が使われ、戦闘で発動中の絵に切りかわって元に戻る
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 }); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } }, lang);
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + h + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(700);
    await p.click('[data-a=tNew]'); await p.waitForTimeout(300); await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); });
    const icons = await p.evaluate(K => K.map(k => [k, trapIcon(k)]), OLD3);
    icons.forEach(([k, t]) => ok(t === 'i_' + k, lang + ' icon used ' + k + ' ' + t));
    for (const [slow, set] of [[false, 0], [false, 1], [true, 0], [true, 1]]) {
      const KS = set ? OLD3.slice(7) : OLD3.slice(0, 7);
      const r = await p.evaluate(async ([K, slow]) => {
        closeSheet();
        while (G.rooms.length < 5) G.rooms.push({ traps: [], trapSlots: 3, mon: null, type: 'basic' });
        G.rooms.forEach(rm => { [...rm.traps].forEach(id => E.unplace(G, id)); if (rm.mon != null) E.unplace(G, rm.mon); rm.trapSlots = 3; rm.type = 'basic'; });
        const mk = type => { const it = { id: G.nextId++, kind: 'trap', type, lv: 1, exp: 0, trait: null }; G.items.push(it); return it.id; };
        K.forEach((k, i) => E.place(G, mk(k), Math.floor(i / 3)));
        const TX = []; const P = Phaser.GameObjects.Image.prototype, o = P.setTexture;
        P.setTexture = function (k, f) { TX.push(k); return o.call(this, k, f); };
        startBattle([{ cls: 'hero', lv: 90 }, { cls: 'priest', lv: 90 }, { cls: 'warrior', lv: 90 }, { cls: 'paladin', lv: 90 }], false);
        bt.speed = 2; bt.skipping = !slow;
        await new Promise(done => { const t0 = Date.now(); const f = () => (!bt || bt.done || Date.now() - t0 > 120000) ? done() : setTimeout(f, 100); f(); });
        P.setTexture = o;
        const used = [...new Set(bt.res.events.filter(e => e.type === 'trap').map(e => E.getItem(G, e.trapId).type))];
        const back = Object.values(bt.traps).map(t => [t.type, t.spr.texture.key, t.tex, t.on]);
        const txt = bt.res.events.map(e => JSON.stringify(e)).join('');
        return { done: !!bt.done, used, TX: [...new Set(TX)], back, bad: /undefined|NaN/.test(document.body.innerText) };
      }, [KS, slow]);
      const tag = lang + (slow ? ' slow' : ' skip') + set;
      ok(r.done, tag + ' battle done');
      ok(KS.every(k => r.used.includes(k)), tag + ' all triggered ' + KS.filter(k => !r.used.includes(k)));
      for (const k of KS) {
        const bk = r.back.find(x => x[0] === k);
        ok(bk && bk[2] === 't_' + k, tag + ' room uses own sprite ' + k);
        ok(bk && bk[1] === bk[2], tag + ' sprite back to normal ' + k + ' ' + (bk && bk[1]));
        if (GLOW.includes(k)) ok(bk[3] === 't_' + k + '_on' && r.TX.includes('t_' + k + '_on'), tag + ' glow shown ' + k);
      }
      ok(!r.bad, tag + ' no undefined/NaN on screen');
      await p.evaluate(() => { try { closeSheet(); } catch (e) {} if (typeof goHome === 'function') goHome(); }); await p.waitForTimeout(400);
    }
    ok(errs.length === 0, lang + ' no errors ' + errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  console.log(`art74 ${pass}/${pass + fail}`);
  await b.close();
})();
