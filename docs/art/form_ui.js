// 状態異常コンボのUI確認：バトル中の印・コンボ表示・説明文
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  const errs = [];
  p.on('pageerror', e => errs.push('PE ' + e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.evaluate(() => { const m = loadMeta(); m.tutorial = true; m.runs = 1; m.tips = { noStone: 1, m_mon: 1, m_trap: 1, m_explorer: 1, m_magic: 1, bagFull: 1, cards: 1, zkClaim: 1 }; saveMeta(m); OPT.tips = false; });
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  let n = 0; while (await p.$('[data-a=talkNext]') && n < 40) { await p.click('[data-a=talkNext]'); n++; await p.waitForTimeout(50); }
  await p.evaluate(() => {
    G.items = []; G.rooms = [];
    const mk = (type, traps, mon, lv) => { const R = E.ROOMS[type]; const room = { traps: [], trapSlots: R.traps, mon: null, type, noMon: !R.mon }; G.rooms.push(room);
      traps.forEach(t => { const it = { id: G.nextId++, kind: 'trap', type: t, lv, exp: 0 }; G.items.push(it); room.traps.push(it.id); });
      if (mon) { const it = { id: G.nextId++, kind: 'mon', type: mon, lv, exp: 0, trait: 'tough' }; G.items.push(it); room.mon = it.id; } };
    mk('basic', ['minecart', 'stalag'], 'mole', 3);
    mk('turntable', ['gempile', 'saw'], 'lizardman', 3);
    mk('linkage', ['arrow', 'bladecorridor', 'saw'], null, 3);
    mk('basic', ['scythe', 'crossbow'], 'wolf', 3);
    save(); goHome();
  });
  await p.waitForTimeout(500);
  await p.evaluate(() => { startBattle([{ cls: 'warrior', lv: 20 }, { cls: 'paladin', lv: 18 }, { cls: 'mage', lv: 18 }, { cls: 'priest', lv: 19 }], false); setSpeed(1); });
  let shots = 0, seen = 0;
  for (let t = 0; t < 600 && shots < 4; t++) {
    await p.waitForTimeout(100);
    const st = await p.evaluate(() => ({ combo: !!document.querySelector('.combo-pop') || /並び：/.test((document.querySelector('#caption') || {}).textContent || ''), sts: document.querySelectorAll('.pty .sts i').length, done: bt && bt.done }));
    if (st.done) break;
    if ((st.combo && shots < 3) || (st.sts >= 4 && shots === 0 && t > 30 && seen === 0)) {
      if (!st.combo) seen = 1;
      await p.screenshot({ path: `form_bt${shots}.png` }); shots++;
      await p.waitForTimeout(1200);
    }
  }
  await p.waitForFunction(() => bt && bt.done, null, { timeout: 90000 }).catch(() => {});
  const log = await p.evaluate(() => bt.res ? bt.res.events.map(e => e.type + (e.combo ? "*" : "") + " " + e.text).slice(0, 40) : ["nores"]); console.log("shots", shots);
  console.log(JSON.stringify(log, null, 1));
  // 図鑑・ヘルプ
  await p.evaluate(() => { closeSheet && closeSheet(); });
  await p.goto('http://localhost/'); await p.waitForTimeout(700);
  await p.click('[data-a=tContinue]').catch(() => {}); await p.waitForTimeout(600);
  const html2 = await p.evaluate(() => { const T = E.TRAPS.acorn, M = E.MONSTERS.swampsnake; return [T.desc, M.desc]; });
  console.log(html2);
  await p.evaluate(() => { const m = loadMeta(); m.zk = m.zk || {}; m.zkv = m.zkv || {}; m.zlv = m.zlv || {}; ['trap:toxicfog', 'mon:swampsnake'].forEach(k => { m.zk[k] = 1; }); saveMeta(m); });
  await p.evaluate(() => { const m = loadMeta(); m.seen = m.seen || {}; m.zkv = m.zkv || {}; ['trap:toxicfog', 'mon:swampsnake'].forEach(k => { m.seen[k] = 1; m.zkv[k] = 1; }); saveMeta(m); flow.zkKind = 'trap'; flow.zkSel = 'toxicfog'; openSheet(zukanSheet); });
  await p.waitForTimeout(500); await p.screenshot({ path: 'form_zk.png' });
  await p.evaluate(() => { closeSheet(); G.pick = { place: 'mine', cands: [{ kind: 'trap', type: 'minecart' }, { kind: 'trap', type: 'saw' }, { kind: 'mon', type: 'wolf' }] }; openSheet(pickSheet); });
  await p.waitForTimeout(2200); await p.screenshot({ path: 'form_pick.png' });
  await p.evaluate(() => { pickSheet.locked = false; closeSheet(); G.pick = null; });
  await p.evaluate(() => { const s = (typeof helpSheet !== 'undefined') ? helpSheet : null; if (s) openSheet(s); });
  await p.waitForTimeout(400);
  await p.evaluate(() => { const h = [...document.querySelectorAll('.sheet h3')].find(x => x.textContent.includes('ほかの作戦')); if (h) h.scrollIntoView(); });
  await p.waitForTimeout(300);
  await p.screenshot({ path: 'form_help.png' });
  console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
