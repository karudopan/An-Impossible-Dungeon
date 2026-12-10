// 指定した種のアイコン（と罠は床の絵）を大きく並べる。node zoom70.js file tag kind:type,kind:type...
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2], TAG = process.argv[3], LIST = process.argv[4].split(',');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1400, height: 900 }, deviceScaleFactor: 1 }); const p = await ctx.newPage();
  await p.addInitScript(() => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', 'ja'); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } });
  await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync(FILE, 'utf8');
  await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(800);
  await p.evaluate(LIST => {
    const big = (k) => { if (!(SPR16[k] || ICONS[k])) return ''; const r = SPR16[k] || ICONS[k]; return `<img src="${pxURL(k)}" style="width:${r[0].length * 7}px;height:${r.length * 7}px">`; };
    const cell = s => { const [kind, type] = s.split(':'); const D = kind === 'mon' ? E.MONSTERS : E.TRAPS; const main = itemKey({ kind, type, lv: 1 });
      const ex = kind === 'mon' ? big('m_' + type + '1') : big('t_' + type) + big('t_' + type + '_on');
      return `<div class="c"><div class="row">${big(main)}${ex}</div><b>${D[type].name} <small>${type}</small></b></div>`; };
    document.body.innerHTML = `<style>body{background:#1a1c2c;margin:0;font:13px sans-serif;color:#f4f4f4}.g{display:flex;flex-wrap:wrap;gap:8px;padding:8px;width:1380px}.c{background:#333c57;padding:6px}.row{display:flex;gap:6px;align-items:flex-end}.row img{image-rendering:pixelated;background:#262b44}small{color:#94b0c2}</style><div class="g">${LIST.map(cell).join('')}</div>`;
  }, LIST);
  await p.waitForTimeout(300);
  const h = await p.evaluate(() => document.body.scrollHeight);
  await p.setViewportSize({ width: 1400, height: h }); await p.screenshot({ path: `tour70/${TAG}_zoom.png` });
  await b.close();
})();
