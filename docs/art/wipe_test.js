// 初期化：警告・理解のチェック・最後の確認・消える範囲
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  const errs = [], ok = [];
  const chk = (c, m) => { (c ? ok : errs).push(m); };
  p.on('pageerror', e => errs.push('PE ' + e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  const talkAll = async () => { for (let n = 0; n < 40 && await p.$('[data-a=talkNext]'); n++) { await p.click('[data-a=talkNext]'); await p.waitForTimeout(50); } };
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  // 遊びこんだ状態
  await p.evaluate(() => { const m = loadMeta(); Object.assign(m, { tutorial: true, dp: 540, runs: 4, bestDays: 87, clears: 0, goalsDone: true, tips: { m_mon: 1, m_trap: 1, m_explorer: 1, m_magic: 1, noStone: 1, combo: 1, reveal: 1, eve: 1, bossDay: 1 } }); m.lv = { gold: 3, trapPow: 5, heirMon: 2 }; m.seen = { 'trap:spike': 1, 'mon:slime': 1, 'trap:arrow': 1 }; m.heir = [{ id: 1, kind: 'mon', type: 'slime', trait: null }]; saveMeta(m); OPT.tips = false; OPT.bgm = false; saveOpt(); localStorage.setItem('impossible-dungeon-best', JSON.stringify({ cycle: 9, beaten: 8 })); });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400); await talkAll();
  await p.evaluate(() => { G.day = 6; G.cycle = 3; G.gold = 777; save(); render(); const m = loadMeta(); m.heir = [{ id: 1, kind: 'mon', type: 'slime', trait: null }]; saveMeta(m); });
  const open = async () => { await p.evaluate(() => openSheet(menuSheet)); await p.waitForTimeout(300); await p.click('[data-a=wipe]'); await p.waitForTimeout(400); };
  await open();
  chk(await p.evaluate(() => sheetFn === wipeSheet && !!$('.wp-warn') && $('[data-a=wipeAsk]').disabled), 'warning shown, button locked');
  const txt = await p.evaluate(() => $('.wp-list').textContent);
  chk(/540 DP/.test(txt) && /3\/\d+種/.test(txt) && /1体/.test(txt) && /4回/.test(txt), 'summary lists what is lost: ' + txt.replace(/\s+/g, ' ').slice(0, 160));
  await p.screenshot({ path: 'wipe_0.png' });
  // やめる → メニュー、何も消えない
  await p.click('.pb.wide[data-a=wipeCancel]'); await p.waitForTimeout(300);
  chk(await p.evaluate(() => sheetFn === menuSheet && loadMeta().dp === 540 && G.gold === 777), 'cancel keeps data');
  // チェック → 最後の確認 → やめる
  await open();
  await p.click('[data-a=wipeAck]'); await p.waitForTimeout(200);
  chk(await p.evaluate(() => !$('[data-a=wipeAsk]').disabled), 'ack unlocks');
  await p.click('[data-a=wipeAsk]'); await p.waitForTimeout(150);
  chk(await p.evaluate(() => !!$('.wp-final')), 'final confirm shown');
  await p.click('.wp-btns [data-a=wipeGo]'); // 早押しは無視
  chk(await p.evaluate(() => loadMeta().dp === 540), 'quick double tap ignored');
  await p.waitForTimeout(500); await p.screenshot({ path: 'wipe_1.png' });
  await p.click('.wp-btns [data-a=wipeCancel]'); await p.waitForTimeout(200);
  chk(await p.evaluate(() => !$('.wp-final') && loadMeta().dp === 540), 'final cancel');
  // 本当に消す
  await p.click('[data-a=wipeAsk]'); await p.waitForTimeout(800);
  await p.click('.wp-btns [data-a=wipeGo]'); await p.waitForTimeout(900);
  const after = await p.evaluate(() => { const m = loadMeta(); return { dp: m.dp, runs: m.runs, tut: !!m.tutorial, seen: Object.keys(m.seen || {}).length, arrow: !!(m.seen || {})['trap:arrow'], heir: (m.heir || []).length, lv: Object.keys(m.lv || {}).length, best: localStorage.getItem('impossible-dungeon-best'), day: G.day, cycle: G.cycle, gold: G.gold, goal: G.goalOn, title: !!$('#title-root .title'), bgm: OPT.bgm }; });
  chk(after.dp === 0 && after.runs === 0 && !after.tut && after.seen <= 2 && !after.arrow && after.heir === 0 && after.lv === 0 && !after.best, 'meta wiped ' + JSON.stringify(after));
  chk(after.day === 1 && after.cycle === 1 && after.gold === 100 && after.goal && after.title, 'fresh game + title');
  chk(after.bgm === false, 'settings kept by default');
  await p.screenshot({ path: 'wipe_2.png' });
  // 新しく始める → はじめてのチュートリアル
  await p.click('[data-a=tNew]'); await p.waitForTimeout(500); await talkAll(); await p.waitForTimeout(600);
  chk(await p.evaluate(() => TUT.on && !TUT.hint), 'tutorial starts again');
  // 読み込み直しても初期化のまま
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  chk(await p.evaluate(() => loadMeta().dp === 0 && OPT.bgm === false), 'persisted after reload');
  // 設定も消す
  await p.evaluate(() => { TUT.on = false; $('#tut-root').innerHTML = ''; hideTitle && hideTitle(); openSheet(menuSheet); }); await p.waitForTimeout(300);
  await p.click('[data-a=wipe]'); await p.waitForTimeout(300);
  await p.click('[data-a=wipeOpt]'); await p.click('[data-a=wipeAck]'); await p.click('[data-a=wipeAsk]'); await p.waitForTimeout(800); await p.click('.wp-btns [data-a=wipeGo]'); await p.waitForTimeout(600);
  chk(await p.evaluate(() => OPT.bgm === true && OPT.raidSkip === false && localStorage.getItem('impossible-dungeon-opt') === null), 'settings wiped when chosen');
  console.log('ok', ok.length, JSON.stringify(ok));
  console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
