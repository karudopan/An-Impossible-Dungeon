// ch76 探索先ごとの背景の明るさの係数を求める（フィルター後の明るさの平均を約0.09にそろえる）
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const p = await (await b.newContext()).newPage();
  await p.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
  await p.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  const html = fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
  await p.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><body>' + html + '</body>' }));
  await p.goto('http://localhost/'); await p.waitForTimeout(800);
  const r = await p.evaluate(async () => {
    const stat = (src, f) => new Promise(res => { const im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = c.height = 48; const x = c.getContext('2d'); x.filter = f; x.drawImage(im, 0, 0); const d = x.getImageData(0, 0, 48, 48).data; let s = 0, s2 = 0, n = 0; for (let i = 0; i < d.length; i += 4) { const l = (0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]) / 255; s += l; s2 += l * l; n++; } const m = s / n; res([m, Math.sqrt(s2 / n - m * m)]); }; im.src = src; });
    const out = {};
    for (const id of Object.keys(AREA_IMG)) {
      let lo = 0.12, hi = 0.36;
      for (let i = 0; i < 14; i++) { const k = (lo + hi) / 2; const [m] = await stat(AREA_IMG[id], `contrast(.8) saturate(.4) brightness(${k})`); if (m > 0.09) hi = k; else lo = k; }
      const k = Math.round(Math.min(0.34, lo) * 100) / 100; out[id] = [k, (await stat(AREA_IMG[id], `contrast(.8) saturate(.4) brightness(${k})`)).map(v => +v.toFixed(3))];
    }
    return out;
  });
  console.log(JSON.stringify(r));
  await b.close();
})();
