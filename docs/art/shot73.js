// ch73 新しい★★★をダンジョンに置いた画面
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', SET = +(process.argv[3] || 0);
const MON = ['forestlord', 'centipede', 'arachne', 'toadking', 'dullahan', 'puppetmaster', 'firegiant', 'archwitch', 'jackal', 'frostwyrm', 'succubus', 'deathknight', 'thunderbird'];
const TRP = ['fairyring', 'drill', 'frozenlake', 'bogmaw', 'cursedgrave', 'ironmaiden', 'lavageyser', 'lunarcircle', 'sandvortex', 'scalestorm', 'hellfire', 'blacklightning', 'skyhammer'];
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
    const ms = MON.slice(SET * 5, SET * 5 + 5), ts = TRP.slice(SET * 5, SET * 5 + 5);
    G.rooms.forEach((rm, r) => { if (ms[r]) E.place(G, mk('mon', ms[r]), r); if (ts[r]) E.place(G, mk('trap', ts[r]), r); if (ts[r + 1]) E.place(G, mk('trap', ts[(r + 1) % ts.length]), r); });
    refreshHome(); restartScene();
  }, [MON, TRP, SET]);
  await p.waitForTimeout(1200);
  await p.evaluate(() => { const c = bt.sc.cameras.main; c.scrollY = 120; });
  await p.waitForTimeout(300);
  await p.screenshot({ path: `tour73/home_${SET}.png` });
  console.log('errors', errs);
  await b.close();
})();
