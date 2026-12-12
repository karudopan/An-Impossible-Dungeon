// ストアページ用の画像（itch.io・ふりーむ！）。公開用ビルド release/web から撮る
//   node store_shots.js  →  release/store/
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const DIR = '/home/user/An-Impossible-Dungeon/release/web', OUT = '/home/user/An-Impossible-Dungeon/release/store';
fs.mkdirSync(OUT, { recursive: true });
const TYPES = { html: 'text/html', js: 'application/javascript', woff2: 'font/woff2' };
const serve = ctx => ctx.route('**/*', r => { const u = new URL(r.request().url()); if (u.host !== 'game.test') return r.abort(); const f = path.join(DIR, u.pathname === '/' ? 'index.html' : u.pathname); return fs.existsSync(f) ? r.fulfill({ path: f, contentType: TYPES[f.split('.').pop()] }) : r.fulfill({ status: 404 }); });
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    // カバー（630x500 の2倍）と正方形：タイトルの絵とロゴだけ
    for (const [nm, w, h] of [['cover', 630, 500], ['square', 512, 512]]) {
      const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2 }); await serve(ctx);
      const p = await ctx.newPage(); await p.addInitScript(l => localStorage.setItem('impossible-dungeon-lang', l), lang);
      await p.goto('http://game.test/'); await p.waitForTimeout(300);
      await p.addStyleTag({ content: '.title-menu,.title-opts{display:none!important}.title{flex-direction:column!important;justify-content:center!important}.title-top{flex:0 0 auto!important}' + (nm === 'cover' ? '.title-stage{position:absolute!important;left:0;top:0;height:64%!important}.title-top{position:absolute!important;left:0;right:0;top:' + (lang === 'ja' ? 34 : 40) + 'px;padding:0!important}' + (lang === 'ja' ? '.tl-big{font-size:54px!important}.tl-xl{font-size:68px!important}.tl-rib{font-size:24px!important}' : '.tl-big{font-size:58px!important}.tl-xl{font-size:72px!important}.tl-rib{font-size:22px!important}') : '') });
      await p.evaluate(() => { TA.key = ''; taStart(); }); await p.waitForTimeout(2600);
      await p.screenshot({ path: `${OUT}/${nm}_${lang}.png` }); await ctx.close();
    }
    // スマホ縦の画面
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); await serve(ctx);
    const p = await ctx.newPage(); await p.addInitScript(l => localStorage.setItem('impossible-dungeon-lang', l), lang);
    const quiet = () => p.evaluate(() => { talkQ = []; renderTalk(); if (TUT.on) { TUT.on = false; clearInterval(TUT.timer); document.querySelector('#tut-root').innerHTML = ''; } document.querySelectorAll('.toast').forEach(t => t.remove()); });
    await p.goto('http://game.test/'); await p.waitForTimeout(2500);
    await p.screenshot({ path: `${OUT}/shot1_title_${lang}.png` });
    await p.click('[data-a=tNew]'); await p.waitForTimeout(500); await quiet();
    await p.evaluate(() => {
      const m = loadMeta(); m.tutorial = true; m.goalsDone = true; saveMeta(m); G.goalOn = false;
      G.cycle = 6; G.day = 4; G.gold = 2480; G.bossesBeaten = 5;
      for (let i = G.rooms.length; i < 4; i++) G.rooms.push(JSON.parse(JSON.stringify(G.rooms[0])));
      G.rooms.forEach((r, i) => { r.trapSlots = 2; if (i) { r.traps = []; r.tpos = {}; r.mon = null; } });
      ['golem', 'harpy', 'mimic', 'wraith', 'gargoyle', 'drake'].forEach(t => { if (E.MONSTERS[t]) E.acquire(G, 'mon', t, rng); });
      ['arrow', 'pit', 'flame', 'blade', 'poison', 'ice'].forEach(t => { if (E.TRAPS[t]) E.acquire(G, 'trap', t, rng); });
      E.autoPlace(G, G.forecast.members, 20, []);
      G.items.forEach(it => { it.isNew = false; if (E.roomOf(G, it.id) >= 0) it.lv = 18 + (it.id % 7); });
      G.stones = 4; save(); closeSheet(); goHome();
    });
    await p.waitForTimeout(1200); await quiet(); await p.waitForTimeout(300);
    await p.screenshot({ path: `${OUT}/shot2_dungeon_${lang}.png` });
    await p.click('[data-a=raid]'); await p.waitForTimeout(400); await quiet();
    await p.waitForTimeout(3200); await quiet();
    await p.screenshot({ path: `${OUT}/shot3_battle_${lang}.png` });
    await p.evaluate(() => { if (typeof skipBattle === 'function') skipBattle(); }); await p.waitForTimeout(1500); await quiet();
    await p.evaluate(() => { closeSheet(); G.day = 5; G.pick = null; save(); goHome(); }); await p.waitForTimeout(600); await quiet();
    await p.click('[data-a=explore]'); await p.waitForTimeout(500);
    await p.click('#sheet-root [data-a=go]'); await p.waitForTimeout(3000); await quiet();
    await p.screenshot({ path: `${OUT}/shot4_explore_${lang}.png` });
    await ctx.close();
  }
  await b.close();
  for (const f of fs.readdirSync(OUT).sort()) console.log(f);
})();
