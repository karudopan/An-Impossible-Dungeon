// ch57：「イベント発生」への改名・地図をくれる探検家・ピコの描き直し
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  const errs = []; let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
  p.on('pageerror', e => errs.push('PE ' + e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  t(!html.includes('今日の出来事'), 'no old name left');
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  // ピコの絵
  const spr = await p.evaluate(() => ({ face: ['normal', 'happy', 'worried', 'surprised'].map(e => SPR16['pico_' + e].length + 'x' + SPR16['pico_' + e][0].length), chibi: SPR16.pico0.length + 'x' + SPR16.pico0[0].length,
    unknown: [...new Set(['pico_normal', 'pico_happy', 'pico_worried', 'pico_surprised', 'pico0', 'pico1'].flatMap(k => SPR16[k].join('').split('')).filter(c => c !== '.' && !SP_PAL[c]))] }));
  t(spr.face.every(x => x === '48x48') && spr.chibi === '16x16' && !spr.unknown.length, 'pico sprites ' + JSON.stringify(spr));
  await p.screenshot({ path: 'tour/e57_title.png' });
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 2; m.goalsDone = true; m.tips = { combo: 1, cards: 1, boons: 1 }; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(500);
  // 会話（ピコの顔：96px）
  await p.evaluate(() => talk([['happy', 'マスター、今日もがんばりましょう！']]));
  await p.waitForTimeout(900);
  const fw = await p.evaluate(() => { const i = document.querySelector('.talk-face'); return i && Math.round(i.getBoundingClientRect().width); });
  t(fw === 96, 'talk face 96px ' + fw);
  await p.screenshot({ path: 'tour/e57_talk.png' });
  let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(40); }
  // 地図の候補
  const nm = await p.evaluate(() => ({ next: E.nextMap(G, Math.random), open: E.PLACES.filter(x => E.isOpen(G, x)).length }));
  t(!!nm.next, 'a map is available ' + JSON.stringify(nm));
  // 抽選：地図がもうないときは出ない
  const cond = await p.evaluate(() => { const sv = G.maps; G.maps = E.PLACES.map(x => x.id); const c = EVENTS.oldmap.cond(); G.maps = sv; return c; });
  t(cond === false, 'no map event when all maps owned');
  // イベントを起こす
  await p.evaluate(() => { G.day = 3; G.gold = 500; G.ev = { key: `${G.cycle}-${G.day}`, id: 'oldmap', data: EVENTS.oldmap.setup() }; closeSheet(); render(); });
  await p.waitForTimeout(300);
  const ban = await p.evaluate(() => document.querySelector('[data-a=event]').textContent);
  t(/イベント発生/.test(ban) && /迷子の探検家/.test(ban), 'banner ' + ban);
  await p.screenshot({ path: 'tour/e57_banner.png' });
  await p.click('[data-a=event]'); await p.waitForTimeout(500);
  const sh = await p.evaluate(() => ({ h: document.querySelector('#sheet-root h2').textContent, ch: [...document.querySelectorAll('#sheet-root [data-a=evPick]')].map(e => e.textContent) }));
  t(sh.h === 'イベント発生' && sh.ch.length === 3 && sh.ch[0].includes('地図「'), 'sheet ' + JSON.stringify(sh));
  await p.screenshot({ path: 'tour/e57_event.png' });
  const want = await p.evaluate(() => G.ev.data.place);
  await p.click('[data-a=evPick][data-i="0"]'); await p.waitForTimeout(500);
  const r = await p.evaluate(() => ({ maps: G.maps || [], open: E.PLACES.filter(x => E.isOpen(G, x)).length, gains: G.ev.res.gains.map(g => g.t) }));
  t(r.maps.includes(want) && r.open === nm.open + 1 && /地図「/.test(r.gains[0]), 'got map ' + JSON.stringify(r));
  await p.screenshot({ path: 'tour/e57_result.png' });
  await p.click('#sheet-root [data-a=close]'); await p.waitForTimeout(200);
  // 買い取る：地図＋転移石（同じ日にもう一度起こす。用意した場所がもう開いていたら別の場所）
  await p.evaluate(() => { G.gold = 500; G.ev = { key: `${G.cycle}-${G.day}`, id: 'oldmap', data: { place: G.maps[G.maps.length - 1] } }; render(); });
  await p.click('[data-a=event]'); await p.waitForTimeout(300);
  const before = await p.evaluate(() => ({ m: (G.maps || []).length, g: G.gold }));
  await p.click('[data-a=evPick][data-i="1"]'); await p.waitForTimeout(300);
  const r2 = await p.evaluate(() => ({ m: (G.maps || []).length, g: G.gold, gains: G.ev.res.gains.map(g => g.t.replace(/<[^>]+>/g, '')) }));
  t(r2.m === before.m + 1 && r2.g < before.g && r2.gains.some(x => /転移石/.test(x)), 'buy map: other place + stone ' + JSON.stringify(r2));
  await p.click('#sheet-root [data-a=close]'); await p.waitForTimeout(200);
  // 遊び方の説明
  const help = html.includes('イベント発生</span>：2〜9日目の朝') && html.includes('選択肢を選ぶ。日は使わない'); // ch89 で説明を短くした
  t(help, 'help text');
  // 地上のちびピコ（ホーム）
  await p.evaluate(() => { closeSheet(); }); await p.waitForTimeout(300);
  await p.screenshot({ path: 'tour/e57_home.png' });
  console.log('ok', ok, 'bad', bad); console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
