// ch76 探索の候補カードの見え方（探索先ごと）。node shot76.js [file] [tag]
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', TAG = process.argv[3] || 'now';
const PL = ['forest', 'mine', 'cave', 'swamp', 'grave', 'castle', 'volcano', 'witchwood', 'ruins', 'dragonnest', 'abyssgate', 'demoncastle', 'skytemple'];
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.addInitScript(() => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', 'ja'); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync(FILE, 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.click('[data-a=tNew]'); await p.waitForTimeout(300);
  await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); });
  const shots = [];
  for (const [n, pl] of PL.entries()) {
    await p.evaluate(pl => {
      const P = E.PLACES.find(x => x.id === pl), tb = P.table.filter(e => e[0] !== 'gold');
      const pick = (r, kind) => tb.find(e => e[0] === kind && (kind === 'mon' ? E.MONSTERS : E.TRAPS)[e[1]].rank === r);
      const c = [pick(3, 'mon') || pick(2, 'mon'), pick(2, 'trap') || pick(1, 'trap'), pick(1, 'mon') || pick(2, 'mon')].filter(Boolean).map(e => ({ kind: e[0], type: e[1] }));
      G.pick = { place: pl, cands: c, key: `${G.cycle}-${G.day}` }; openSheet(pickSheet);
    }, pl);
    await p.waitForTimeout(2600);
    const el = await p.$('.cards, .cd-cell'); const box = await p.evaluate(() => { const r = document.querySelector('.cd-cell').parentElement.getBoundingClientRect(); return { x: r.x, y: r.y, width: r.width, height: r.height }; });
    const f = `tour76/${TAG}_${pl}.png`; await p.screenshot({ path: f, clip: { x: box.x, y: box.y, width: box.width, height: Math.min(box.height, 260) } }); shots.push(f);
  }
  await p.screenshot({ path: `tour76/${TAG}_full.png` });
  console.log('errors', errs, shots.length);
  await b.close();
})();
