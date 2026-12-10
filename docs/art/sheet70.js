// 全モンスター・全罠のアイコン一覧（見た目チェック用）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', TAG = process.argv[3] || 'now', ONLY = process.argv[4] || '';
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1400, height: 900 }, deviceScaleFactor: 1 }); const p = await ctx.newPage();
  await p.addInitScript(() => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', 'ja'); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync(FILE, 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(800);
  for (const kind of ['mon', 'trap']) {
    if (ONLY && ONLY !== kind) continue;
    const n = await p.evaluate(kind => {
      const D = kind === 'mon' ? E.MONSTERS : E.TRAPS;
      const keys = Object.keys(D).sort((a, b) => D[a].rank - D[b].rank);
      const cell = k => { const it = { kind, type: k, lv: 1 }; const src = (ico(itemKey(it), 'xl').match(/src="([^"]+)"/) || [])[1]; return `<div class="c r${D[k].rank}"><img src="${src}"><b>${D[k].name}</b><small>${k}</small></div>`; };
      document.body.innerHTML = `<style>body{background:#1a1c2c;margin:0;font:11px sans-serif;color:#f4f4f4}.g{display:grid;grid-template-columns:repeat(14,96px);gap:4px;padding:6px}.c{background:#333c57;display:flex;flex-direction:column;align-items:center;padding:4px 2px}.c img{width:72px;height:72px;image-rendering:pixelated;object-fit:contain;background:#262b44}.c b{font-weight:400;font-size:11px;text-align:center}.c small{color:#94b0c2;font-size:9px}.r2{box-shadow:inset 0 0 0 2px #41a6f6}.r3{box-shadow:inset 0 0 0 2px #ff8ad8}</style><div class="g">${keys.map(cell).join('')}</div>`;
      return keys.length;
    }, kind);
    await p.waitForTimeout(300);
    const h = await p.evaluate(() => document.body.scrollHeight);
    await p.setViewportSize({ width: 1400, height: h }); await p.screenshot({ path: `tour70/${TAG}_sheet_${kind}.png` });
    console.log(kind, n);
    await p.goto('http://localhost/'); await p.waitForTimeout(800);
  }
  await b.close();
})();
