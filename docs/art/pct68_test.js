// ch68: 割合の罠を弱めた（Lvごとの伸びを小さく・小数第1位まで）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const html = fs.readFileSync(FILE, 'utf8');
const E = new Function(html.split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')();
const out = {}, fails = []; const ok = (k, v) => { out[k] = v; if (!v) fails.push(k); };
const PCT = ['mirror', 'hellgate', 'abyssrift', 'laser', 'holylight'];
ok('5 percent traps', JSON.stringify(Object.keys(E.TRAPS).filter(k => E.TRAPS[k].percent).sort()) === JSON.stringify([...PCT].sort()));
ok('mirror lv1 12', E.trapDmg('mirror', 1) === 12); ok('mirror lv10 24.6', E.trapDmg('mirror', 10) === 24.6);
ok('laser lv10 47.4', E.trapDmg('laser', 10) === 47.4);
ok('all-target lv22 <= 45%', ['mirror', 'hellgate', 'abyssrift'].every(k => E.trapDmg(k, 22) <= 45));
ok('single lv22 <= 80%', ['laser', 'holylight'].every(k => E.trapDmg(k, 22) <= 80));
ok('every lv grows', PCT.every(k => [...Array(30)].every((_, i) => E.trapDmg(k, i + 2) > E.trapDmg(k, i + 1))));
ok('flat traps integer', Object.keys(E.TRAPS).filter(k => !E.TRAPS[k].percent).every(k => Number.isInteger(E.trapDmg(k, 7))));
// 戦闘：割合の罠のダメージは最大HP×割合（切り上げ）、記録に小数の割合が出る
function mul(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
{
  const s = E.newGame(mul(1), {}); for (const it of [...s.items]) E.unplace(s, it.id); s.items = [];
  const r = E.acquire(s, 'trap', 'mirror', mul(2), false); r.item.lv = 10; E.place(s, r.item.id, 0);
  const res = E.battle(s, [{ cls: 'warrior', lv: 20 }, { cls: 'mage', lv: 20 }], mul(3), true, {});
  const txt = JSON.stringify(res.events);
  ok('battle log 24.6%', txt.includes('24.6%'));
  const w = res.party[0]; ok('battle dmg = ceil(maxhp*24.6%)', w.maxhp - w.hp === Math.ceil(w.maxhp * 0.246) || w.hp <= 0);
}
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } }, lang);
    const errs = []; p.on('pageerror', e => errs.push('PE ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(600);
    await p.click('[data-a=tNew]'); await p.waitForTimeout(300); await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); G.gold = 99999; });
    const id = await p.evaluate(() => { const r = E.acquire(G, 'trap', 'mirror', rng, false); r.item.lv = 10; return r.item.id; });
    await p.evaluate(id => { flow.detailId = id; openSheet(itemSheet); }, id); await p.waitForTimeout(400);
    const t = await p.evaluate(() => document.querySelector('#sheet-root').innerText);
    ok(lang + ' detail 24.6% → 26%', t.includes('24.6%') && t.includes('26%'));
    await p.screenshot({ path: `tour/pct68_${lang}_detail.png` });
    await p.evaluate(() => { closeSheet(); pkInit('trap', null); openSheet(pickerSheet); }); await p.waitForTimeout(300);
    ok(lang + ' picker ok', await p.evaluate(() => !!document.querySelector('.pk-card')));
    ok(lang + ' no errors', errs.length === 0); if (errs.length) console.log(errs);
    await ctx.close();
  }
  console.log(JSON.stringify(out));
  console.log(fails.length ? 'FAIL ' + fails.join(', ') : `ok ${Object.keys(out).length}/${Object.keys(out).length}`);
  await b.close();
})();
