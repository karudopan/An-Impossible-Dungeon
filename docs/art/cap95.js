// ch95 図の素材：タイトル画面の「入口へ歩く冒険者」を時間を止めて少しずつ描き、その部分を書き出す（変更前・変更後）
// node cap95.js <変更前 index.html> <変更後 index.html> <out dir>   （scratchpad から実行）
const { chromium } = require('playwright'); const fs = require('fs');
const [PRE, POST, OUT] = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch();
  for (const [tag, f] of [['pre', PRE], ['post', POST]]) {
    const html = fs.readFileSync(f, 'utf8');
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
    await p.addInitScript(() => { localStorage.setItem('impossible-dungeon-lang', 'ja'); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {}, tips: {} })); });
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(1200);
    const urls = await p.evaluate(() => {
      cancelAnimationFrame(TA.raf); TA.raf = 0; const out = [], gy = TA.L.gy;
      for (let k = 0; k < 8; k++) {
        taFrame(TA.t0 + 5200 + k * 110);
        const c = document.createElement('canvas'); c.width = 70; c.height = 22;
        c.getContext('2d').drawImage(TA.cv, 6, gy - 19, 70, 22, 0, 0, 70, 22); out.push(c.toDataURL());
      }
      return out;
    });
    urls.forEach((u, k) => fs.writeFileSync(`${OUT}/${tag}_${k}.png`, Buffer.from(u.split(',')[1], 'base64')));
    await ctx.close();
  }
  await b.close(); console.log('ok');
})();
