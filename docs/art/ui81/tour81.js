// 全画面ツアー：node g81/tour.js <html> <outdir> [lang]
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2], OUT = process.argv[3], LANG = process.argv[4] || 'ja';
fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 1 }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, goalsDone: true, dp: 260, runs: 3, bestDays: 47, lv: { heirMon: 1, gold: 1 } })); } }, LANG);
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync(FILE, 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(1200);
  const shot = async (n, wait = 700) => { await p.waitForTimeout(wait); await p.screenshot({ path: `${OUT}/${n}.png` }); };
  await shot('01_title', 300);
  await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
  await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet();
    G.gold = 1240; G.day = 6; G.rooms.push(E.newRoom ? E.newRoom() : JSON.parse(JSON.stringify(G.rooms[0])));
    const r = Math.random; Math.random = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
    for (const [k, t] of [['mon', 'goblin'], ['mon', 'bat'], ['trap', 'thorn'], ['trap', 'log'], ['mon', 'wolf'], ['mon', 'kinoko']]) { try { const r = E.acquire(G, k, t, Math.random, false); const it = r.item || r; it.lv = 4; } catch (e) { console.log(e.message); } }
    G.items[0].book = 'brawn'; E.addBook(G, 'heavy'); E.addBook(G, 'stout', 2);
    if (G.rooms[1]) { G.rooms[1].traps = []; G.rooms[1].mon = null; }
    save(); refreshHome(); });
  await shot('02_home', 900);
  const open = async (n, js, wait) => { try { await p.evaluate(js); await shot(n, wait); } catch (e) { console.log('ERR', n, e.message.slice(0, 160)); } };
  await open('03_menu', () => openSheet(menuSheet));
  await open('04_bag_rooms', () => { closeSheet(); flow.bagTab = 'rooms'; openSheet(bagSheet); });
  await open('05_bag_bag', () => { closeSheet(); flow.bagTab = 'bag'; openSheet(bagSheet); });
  await open('06_bag_all', () => { closeSheet(); flow.bagTab = 'all'; openSheet(bagSheet); });
  await open('07_room', () => { closeSheet(); openSheet(roomSheet(0)); });
  await open('08_item', () => { closeSheet(); openItem(G.items[0].id); });
  await open('09_books', () => { openBooks(G.items[0].id); });
  await open('10_upgrade', () => { closeSheet(); openSheet(upgradeSheet); });
  await open('11_explore', () => { closeSheet(); G.stones = 3; openSheet(exploreSheet); });
  try { await p.click('#sheet-root [data-a=go]', { timeout: 1500 }); await shot('12_pick', 1200); } catch (e) { console.log('ERR pick', e.message.slice(0, 120)); }
  try { await p.click('#sheet-root [data-a=take]', { timeout: 1500 }); await shot('13_explore_res', 1200); } catch (e) { console.log('ERR take', e.message.slice(0, 120)); }
  await open('14_shop', () => { closeSheet(); G.merchant = { key: `${G.cycle}-${G.day}`, here: true, type: 'wizard' }; flow.shopBought = 0; flow.toolsIdx = null; openSheet(shopSheet); });
  await open('15_shop2', () => { closeSheet(); G.merchant = { key: `${G.cycle}-${G.day}`, here: true, type: E.MERCHANT_KINDS[0] }; flow.shopBought = 0; openSheet(shopSheet); });
  await open('16_event', () => { closeSheet(); const id = Object.keys(EVENTS)[0]; G.ev = { key: `${G.cycle}-${G.day}`, id }; openSheet(eventSheet); });
  await open('17_forecast', () => { closeSheet(); openSheet(forecastSheet); });
  await open('18_help', () => { closeSheet(); openSheet(helpSheet); });
  await open('19_meta', () => { closeSheet(); openSheet(metaSheet); });
  await open('20_zukan', () => { closeSheet(); flow.zkKind = 'mon'; flow.zkSel = null; flow.zkRank = 0; openSheet(zukanSheet); });
  await open('21_goals', () => { closeSheet(); openSheet(goalsSheet); });
  await open('22_bosscheck', () => { closeSheet(); openSheet(bossCheckSheet); });
  await open('23_result', () => { closeSheet(); const res = E.battle(G, E.makeDailyParty(G, Math.random), Math.random); const set = E.settle(G, res, false, Math.random); set.book = { k: 'brawn', cls: 'warrior' }; flow.res = res; flow.set = set; flow.isBoss = false; openSheet(resultSheet); }, 1800);
  await open('24_talk', () => { closeSheet(); talk([['happy', 'ようこそ、ダンジョンマスター！ここがあなたのダンジョンだよ。']]); }, 900);
  await p.evaluate(() => { talkQ = []; renderTalk(); });
  try { await p.click('[data-a=raid]', { timeout: 2000 }); await shot('25_battle', 2600); } catch (e) { console.log('ERR raid', e.message.slice(0, 120)); }
  await open('26_gameover', () => { closeSheet(); G.over = true; openSheet(gameOverSheet); }, 1400);
  await open('27_wipe', () => { closeSheet(); $('#app').classList.remove('dim'); openSheet(wipeSheet); });
  await p.evaluate(() => { closeSheet(); $('#app').classList.remove('dim'); G.over = false; });
  try { await p.evaluate(() => openSheet(roomSheet(0))); await p.waitForTimeout(400); await p.click('#sheet-root [data-a=pkOpen]', { timeout: 1500 }); await shot('28_picker', 900);
    await p.click('#sheet-root .pk-card', { timeout: 1500 }); await shot('29_picker_sel', 700); } catch (e) { console.log('ERR picker', e.message.slice(0, 120)); }
  try { await p.evaluate(() => { closeSheet(); flow.zkKind = 'mon'; flow.zkSel = null; openSheet(zukanSheet); }); await p.waitForTimeout(400); await p.click('#sheet-root .zk2:not(.no)', { timeout: 1500 }); await shot('30_zukan_sel', 900); } catch (e) { console.log('ERR zk', e.message.slice(0, 120)); }
  await open('31_boongot', () => { closeSheet(); flow.boonGot = { boon: 'egg', id: G.items[1].id, merged: false }; openSheet(boonGotSheet); });
  await open('32_backup', () => { closeSheet(); openSheet(backupSheet); });
  console.log('errors', errs.length, errs.slice(0, 5));
  await b.close();
})();
