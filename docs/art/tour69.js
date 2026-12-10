// ch69 前後の見た目：部屋・一覧・強化
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', TAG = process.argv[3] || 'now', LANG = process.argv[4] || 'ja';
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
  await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } }, LANG);
  const errs = []; p.on('pageerror', e => errs.push('PE ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync(FILE, 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(600);
  await p.click('[data-a=tNew]'); await p.waitForTimeout(300);
  await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); G.gold = 3000;
    const mk = Object.keys(E.MONSTERS), tk = Object.keys(E.TRAPS);
    for (let i = 0; i < 3; i++) { G.rooms.push(JSON.parse(JSON.stringify(G.rooms[0]))); G.rooms[i + 1].traps = []; G.rooms[i + 1].mon = null; }
    for (let i = 0; i < 14; i++) E.acquire(G, 'mon', mk[(i * 7) % mk.length], rng, false);
    for (let i = 0; i < 16; i++) E.acquire(G, 'trap', tk[(i * 5) % tk.length], rng, false);
    doAutoPlace(); refreshHome(); });
  await p.waitForTimeout(300);
  const shot = async n => { await p.waitForTimeout(450); await p.screenshot({ path: `tour69/${TAG}_${LANG}_${n}.png` }); };
  await p.evaluate(() => openSheet(roomSheet(0))); await shot('room');
  await p.evaluate(() => { const sh = document.querySelector('#sheet-root .sheet'); if (sh) sh.scrollTop = 9999; }); await shot('room2');
  await p.evaluate(() => { closeSheet(); pkInit('mon', null); openSheet(pickerSheet); }); await shot('pkmon');
  await p.evaluate(() => { const it = G.items.find(i => i.kind === 'mon'); flow.pk.sel = it.id; renderSheet(); }); await shot('pkmonsel');
  await p.evaluate(() => { flow.pk.sel = null; flow.pk.multi = true; flow.pk.picked = G.items.filter(i => i.kind === 'mon').slice(2, 5).map(i => i.id); renderSheet(); }); await shot('pkmulti');
  await p.evaluate(() => { flow.pk.multi = false; renderSheet(); });
  await p.evaluate(() => { closeSheet(); openSheet(upgradeSheet); }); await shot('up');
  await p.evaluate(() => { const sh = document.querySelector('#sheet-root .sheet'); if (sh) sh.scrollTop = 700; }); await shot('up2');
  console.log('errors', JSON.stringify(errs));
  await b.close();
})();
