// ch75 描き直した★★の罠をダンジョンに置いた画面（1回に15種）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', SET = +(process.argv[3] || 0);
const MON = ['treant', 'crystalgolem', 'basilisk', 'hydra', 'lich', 'darkknight', 'phoenix', 'nightmare', 'titan', 'dragonking', 'archdemon', 'demongeneral', 'seraph'];
const TRP = ['sleepshroom','fallentree','whipvine','pit','saw','barrel','blade','spikewall','darkness','flower','vine','acid','mirror','scythe','bell','bolt','tchest','cannon','eruption','firepillar','magmarain','incense','thundercloud','shadowhand','laser','bladecorridor','crushceiling','dragontail','goldslide','roar','soulchain','demonmaw','blackflame','execblade','holylight','angelfeather'];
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
  await p.evaluate(([MON, TRP, SET]) => {
    talkQ = []; renderTalk(); closeSheet();
    while (G.rooms.length < 5) G.rooms.push({ traps: [], trapSlots: 3, mon: null, type: 'basic' });
    G.rooms.forEach(rm => { [...rm.traps].forEach(id => E.unplace(G, id)); if (rm.mon != null) E.unplace(G, rm.mon); rm.trapSlots = 3; });
    const mk = (kind, type) => { const it = { id: G.nextId++, kind, type, lv: 3, exp: 0, trait: null }; G.items.push(it); return it.id; };
    const ms = [], ts = TRP.slice(SET * 15, SET * 15 + 15);
    ts.forEach((k, i) => E.place(G, mk('trap', k), Math.floor(i / 3)));
    refreshHome(); restartScene();
  }, [MON, TRP, SET]);
  await p.waitForTimeout(1200);
  await p.evaluate(Y => { const c = bt.sc.cameras.main; c.scrollY = Y; }, +(process.env.SCROLLY || 120));
  await p.waitForTimeout(300);
  await p.screenshot({ path: `tour75/home_${SET}.png` });
  console.log('errors', errs);
  await b.close();
})();
