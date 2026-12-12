// X（旧Twitter）用の画像と動画。公開用ビルド release/web から撮る
//   node x_assets.js <DotGothic16.ttf>  →  release/x/
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const { execSync } = require('child_process');
const DIR = '/home/user/An-Impossible-Dungeon/release/web', STORE = '/home/user/An-Impossible-Dungeon/release/store', OUT = '/home/user/An-Impossible-Dungeon/release/x';
const FONT = process.argv[2];
fs.mkdirSync(OUT, { recursive: true });
const TYPES = { html: 'text/html', js: 'application/javascript', woff2: 'font/woff2' };
const serve = ctx => ctx.route('**/*', r => { const u = new URL(r.request().url()); if (u.host !== 'game.test') return r.abort(); const f = path.join(DIR, u.pathname === '/' ? 'index.html' : u.pathname); return fs.existsSync(f) ? r.fulfill({ path: f, contentType: TYPES[f.split('.').pop()] }) : r.fulfill({ status: 404 }); });
const b64 = f => 'data:image/png;base64,' + fs.readFileSync(f).toString('base64');
// 遊べるダンジョンを用意（store_shots と同じ）
const setup = p => p.evaluate(() => {
  startHint = () => {}; startTutorial = () => {}; // 撮影中はヒントを出さない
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
(async () => {
  const b = await chromium.launch();
  const font = `@font-face{font-family:DG;src:url(data:font/ttf;base64,${fs.readFileSync(FONT).toString('base64')})}`;
  // 1) 告知画像 1600x900（16:9：X のタイムラインで切れずに出る）
  for (const lang of ['ja', 'en']) {
    const T = lang === 'ja'
      ? { a: 'ダンジョン防衛シミュレーション', b: 'モンスターと罠で 冒険者を迎え撃て', c: 'スマホ・PCのブラウザで 無料' }
      : { a: 'A dungeon defense sim', b: 'Place monsters and traps. Stop every adventurer.', c: 'Free · plays in your phone or PC browser' };
    const ctx = await b.newContext({ viewport: { width: 1600, height: 900 } }); const p = await ctx.newPage();
    await p.setContent(`<style>${font}*{margin:0;box-sizing:border-box}body{width:1600px;height:900px;background:radial-gradient(circle at 30% 40%,#2a2550,#0d0b1a 70%);font-family:DG;color:#eee;display:flex;align-items:center;gap:40px;padding:0 50px;overflow:hidden}
      .l{width:600px;display:flex;flex-direction:column;align-items:center;gap:18px}.l img{width:600px;border-radius:16px;box-shadow:0 10px 40px #000a}
      .l .a{font-size:26px;color:#c9b8ff}.l .b{font-size:${lang === 'ja' ? 34 : 27}px;color:#fff;text-align:center}.l .c{font-size:24px;color:#f5c542;border:2px solid #f5c542;border-radius:10px;padding:6px 18px}
      .r{display:flex;gap:22px}.r img{width:282px;border-radius:22px;border:4px solid #3a3560;box-shadow:0 10px 30px #000a}.r img:nth-child(2){transform:translateY(-26px)}</style>
      <div class="l"><img src="${b64(`${STORE}/cover_${lang}.png`)}"><div class="a">${T.a}</div><div class="b">${T.b}</div><div class="c">${T.c}</div></div>
      <div class="r"><img src="${b64(`${STORE}/shot2_dungeon_${lang}.png`)}"><img src="${b64(`${STORE}/shot3_battle_${lang}.png`)}"><img src="${b64(`${STORE}/shot4_explore_${lang}.png`)}"></div>`);
    await p.waitForTimeout(500); await p.screenshot({ path: `${OUT}/x_main_${lang}.png` }); await ctx.close();
  }
  // 2) 遊んでいる動画（スマホ縦 720x1560：X ではスマホでいっぱいに出る）
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 360, height: 780 }, deviceScaleFactor: 2 }); await serve(ctx);
    const p = await ctx.newPage();
    // ブラウザの画面配信（CDP screencast）で高解像度のコマを集め、時刻どおりに並べて動画にする
    const FR = OUT + '/tmp/' + lang; fs.mkdirSync(FR, { recursive: true }); const frames = [];
    const cdp = await ctx.newCDPSession(p);
    cdp.on('Page.screencastFrame', async f => { const n = `${FR}/f${String(frames.length).padStart(5, '0')}.jpg`; fs.writeFileSync(n, Buffer.from(f.data, 'base64')); frames.push([n, f.metadata.timestamp]); cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => {}); }); await p.addInitScript(l => localStorage.setItem('impossible-dungeon-lang', l), lang);
    const quiet = () => p.evaluate(() => { talkQ = []; renderTalk(); if (TUT.on) { TUT.on = false; clearInterval(TUT.timer); document.querySelector('#tut-root').innerHTML = ''; } document.querySelectorAll('.toast').forEach(t => t.remove()); });
    await p.goto('http://game.test/'); await p.waitForTimeout(1000);
    await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 92, maxWidth: 720, maxHeight: 1560, everyNthFrame: 1 });
    await p.waitForTimeout(2200);
    await p.click('[data-a=tNew]'); await p.waitForTimeout(200); await quiet(); await setup(p); await p.waitForTimeout(600); await quiet();
    await p.waitForTimeout(2000);
    await p.click('[data-a=raid]'); await p.waitForTimeout(300); await quiet();
    for (let i = 0; i < 60; i++) { await p.waitForTimeout(250); await quiet(); if (await p.evaluate(() => !(bt && bt.mode === 'battle'))) break; }
    await p.waitForTimeout(1800);
    await cdp.send('Page.stopScreencast'); await p.waitForTimeout(300); await ctx.close();
    const lines = []; for (let i = 0; i < frames.length; i++) { const d = i + 1 < frames.length ? frames[i + 1][1] - frames[i][1] : 0.5; lines.push(`file '${frames[i][0]}'`, `duration ${d.toFixed(4)}`); }
    lines.push(`file '${frames[frames.length - 1][0]}'`);
    fs.writeFileSync(FR + '/list.txt', lines.join('\n'));
    execSync(`ffmpeg -y -loglevel error -f concat -safe 0 -i ${FR}/list.txt -vf "scale=720:1560:flags=lanczos,fps=30" -c:v libx264 -pix_fmt yuv420p -profile:v high -crf 20 -movflags +faststart -an ${OUT}/x_play_${lang}.mp4`);
  }
  fs.rmSync(OUT + '/tmp', { recursive: true, force: true });
  await b.close();
  for (const f of fs.readdirSync(OUT).sort()) console.log(f, Math.round(fs.statSync(`${OUT}/${f}`).size / 1024) + 'KB');
})();
