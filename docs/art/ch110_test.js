// ch110: 引き継ぎ枠は最大300（罠・モンスター）、値段は最大100、強化の進み具合は前と同じ数え方
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  NG', m); } };
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.route('**/phaser*.js', r => r.fulfill({ path: path.resolve(__dirname, 'ph/package/dist/phaser.min.js') }));
    await p.route('http://x/**', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html }));
    await p.addInitScript(l => localStorage.setItem('impossible-dungeon-lang', l), lang);
    await p.goto('http://x/'); await p.waitForTimeout(700);
    const r = await p.evaluate(() => {
      const M = E.META; let tot = 0; for (let l = 0; l < 299; l++) tot += M.heirMon.cost(l);
      return { mMax: M.heirMon.max, tMax: M.heirTrap.max, c0: M.heirMon.cost(0), c5: M.heirTrap.cost(5), c298: M.heirMon.cost(298), tot };
    });
    ok(r.mMax === 299 && r.tMax === 299, lang + ' 300 slots each ' + JSON.stringify(r));
    ok(r.c0 === 30 && r.c5 === 100 && r.c298 === 100 && r.tot === 300 + 294 * 100, lang + ' costs');
    // 強化の画面：進み具合の分母は前と同じ（240）。買い切ったら最大表示
    await p.evaluate(() => { const m = loadMeta(); m.dp = 99999; m.lv.heirMon = 298; saveMeta(m); });
    await p.click('[data-a=tMeta]'); await p.waitForTimeout(600);
    const prog = await p.evaluate(() => document.querySelector('.mprog .sub').textContent);
    ok(/\/240/.test(prog), lang + ' progress total stays 240 ' + prog);
    const before = await p.evaluate(() => loadMeta().lv.heirMon);
    await p.evaluate(() => { buyMeta('heirMon', 1); });
    const after = await p.evaluate(() => ({ lv: loadMeta().lv.heirMon, max: heirMax('mon'), more: buyMeta('heirMon', 1) }));
    ok(before === 298 && after.lv === 299 && after.max === 300 && !after.more, lang + ' buy to 300 then stop ' + JSON.stringify(after));
    ok(errs.length === 0, lang + ' errors ' + errs.join('|'));
  }
  await b.close(); console.log(`ch110: ${pass} pass, ${fail} fail`);
})();
