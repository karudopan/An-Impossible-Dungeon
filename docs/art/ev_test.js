const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  await p.addInitScript(() => { try { const m = JSON.parse(localStorage.getItem('impossible-dungeon-meta') || '{}'); if (!m.tutorial) { m.tutorial = true; localStorage.setItem('impossible-dungeon-meta', JSON.stringify(m)); } } catch (e) {} });
  const errs = [];
  p.on('pageerror', e => errs.push('PE ' + e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await p.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await p.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  const out = {};
  await p.goto('http://localhost/'); await p.waitForTimeout(600);
  await p.click('[data-a=tNew]'); await p.waitForTimeout(300);
  await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); OPT.tips = false; });
  // 抽選率：2〜9日目 × 2000回
  out.rate = await p.evaluate(() => { const sv = JSON.stringify(G); let n = 0, t = 0; for (let c = 0; c < 250; c++) { G.cycle = c + 1; G.evUsed = null; for (let d = 2; d <= 9; d++) { G.day = d; G.ev = null; t++; if (eventToday()) n++; } } G = JSON.parse(sv); return +(n / t).toFixed(3); });
  const ids = await p.evaluate(() => Object.keys(EVENTS));
  out.res = {};
  let shot = 0;
  for (const id of ids) {
    const nCh = await p.evaluate(id => EVENTS[id].ch.length, id);
    for (let i = 0; i < nCh; i++) {
      await p.evaluate(id => { G.day = 3; G.gold = 500; G.forecast.revealed = false; G.curse = 0; G.charm = 0; G.ev = { key: `${G.cycle}-${G.day}`, id, data: EVENTS[id].setup ? EVENTS[id].setup() : null }; closeSheet(); render(); }, id);
      await p.waitForTimeout(120);
      if (i === 0) { if (shot++ === 0) await p.screenshot({ path: 'ev0_home.png' }); }
      await p.click('[data-a=event]'); await p.waitForTimeout(250);
      if (i === 0) await p.screenshot({ path: `ev_${id}_a.png` });
      const dis = await p.$eval(`[data-a=evPick][data-i="${i}"]`, e => e.disabled).catch(() => 'hidden');
      if (dis === true || dis === 'hidden') { out.res[id + i] = 'skip:' + dis; continue; }
      const g0 = await p.evaluate(() => G.gold);
      await p.click(`[data-a=evPick][data-i="${i}"]`); await p.waitForTimeout(250);
      if (i === 0) await p.screenshot({ path: `ev_${id}_b.png` });
      out.res[id + i] = await p.evaluate(g0 => ({ say: G.ev.res.say.slice(0, 18), gains: G.ev.res.gains.map(g => g.t.replace(/<[^>]+>/g, '').slice(0, 30)), dg: G.gold - g0, banner: !!document.querySelector('[data-a=event]') }), g0);
      await p.click('#sheet-root [data-a=close]'); await p.waitForTimeout(150);
    }
  }
  out.noMerch = await p.evaluate(() => { G.noMerch = G.cycle; let n = 0; for (let d = 2; d <= 9; d++) { G.day = d; G.merchant = null; G.shop = null; if (merchantHere()) n++; } return n; });
  out.dp = await p.evaluate(() => { G.dpExtra = 0; const a = E.dpointOf(G); G.dpExtra = 10; return E.dpointOf(G) - a; });
  console.log(JSON.stringify(out, null, 1)); console.log('errors:', JSON.stringify(errs));
  await b.close();
})();
