// ch64：英語の画面をもっと回る（チュートリアル・商人・イベント・図鑑の詳細・ゲームオーバー）
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
  const errs = [];
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push('PE ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await ctx.route(u => u.origin === 'http://localhost' && u.pathname === '/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.addInitScript(() => localStorage.setItem('impossible-dungeon-lang', 'en'));
  await p.goto('http://localhost/'); await p.waitForTimeout(1200);
  const JA = /[぀-ヿ一-鿿]/;
  const scan = async (name, shot) => {
    const l = await p.evaluate(src => { const re = new RegExp(src); return document.body.innerText.replace(/日本語/g, '').split('\n').filter(x => re.test(x)).slice(0, 3); }, JA.source);
    if (shot) await p.screenshot({ path: 'tour64/' + shot }); t(l.length === 0, name + ': ' + l.join(' | '));
  };
  // チュートリアル
  await p.click('[data-a=tNew]'); await p.waitForTimeout(700);
  await scan('tutorial intro', 'm_tut0.png');
  for (let i = 0; i < 8; i++) { const n = await p.$('[data-a=talkNext]'); if (!n) break; await n.click(); await p.waitForTimeout(80); }
  await p.waitForTimeout(500); await scan('tutorial step', 'm_tut1.png');
  await p.evaluate(() => { if (TUT.on) endTutorial ? endTutorial() : null; }).catch(() => {});
  await p.evaluate(() => { const s = document.querySelector('[data-a=tutSkip]'); if (s) s.click(); });
  await p.waitForTimeout(400);
  for (let i = 0; i < 20; i++) { const n = await p.$('[data-a=talkNext]'); if (!n) break; await n.click(); await p.waitForTimeout(50); }
  await p.evaluate(() => { closeSheet(); G.gold = 2000; G.day = 3; render(); });
  // 商人（4種類）
  for (const ty of ['monster', 'trap', 'explorer', 'wizard']) {
    const r = await p.evaluate(ty => { try { G.shop = null; G.merchant = { key: `${G.cycle}-${G.day}`, here: true, type: ty }; openSheet(shopSheet); return true; } catch (e) { return e.message; } }, ty);
    await p.waitForTimeout(300); if (r !== true) { t(false, 'shop ' + ty + ' ' + r); continue; }
    await scan('shop ' + ty, ty === 'explorer' ? 'm_shop.png' : null); await p.evaluate(() => closeSheet());
  }
  // イベント（全部）
  const ids = await p.evaluate(() => Object.keys(EVENTS));
  for (const id of ids) {
    const r = await p.evaluate(id => { try { G.ev = { key: 'x', id, data: EVENTS[id].setup ? EVENTS[id].setup() : null }; openSheet(eventSheet); return true; } catch (e) { return e.message; } }, id);
    await p.waitForTimeout(150); if (r !== true) { t(false, 'event ' + id + ' ' + r); continue; }
    await scan('event ' + id, id === ids[0] ? 'm_event.png' : null);
    const clicked = await p.evaluate(() => { const o = [...document.querySelectorAll('#sheet-root button[data-a]')].find(b => b.dataset.a === 'evPick' && !b.disabled); if (o) { o.click(); return o.dataset.a; } return null; });
    if (clicked) { await p.waitForTimeout(250); await scan('event result ' + id + ' (' + clicked + ')'); }
    await p.evaluate(() => closeSheet());
  }
  // 詳細
  const r2 = await p.evaluate(() => { const it = G.items[0]; flow.detailId = it.id; openSheet(itemSheet); return it.type; });
  await p.waitForTimeout(300); await scan('item detail ' + r2, 'm_item.png'); await p.evaluate(() => closeSheet());
  // ゲームオーバー
  const r3 = await p.evaluate(() => { try { G.over = true; openSheet(gameOverSheet); return true; } catch (e) { return e.message; } });
  await p.waitForTimeout(400); t(r3 === true, 'gameover ' + r3); await scan('gameover', 'm_over.png');
  // 「scene」のエラーは、テストで画面を無理に切り替えたときに出る（英語対応の前の版でも同じ）
  const real = errs.filter(e => !/reading 'scene'/.test(e));
  t(real.length === 0, 'errors ' + real.slice(0, 4).join(' / '));
  console.log('events', ids.length, 'ok', ok, 'ng', bad); await b.close();
})();
