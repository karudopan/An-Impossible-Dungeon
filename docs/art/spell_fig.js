// ch58 図：呪文を唱える・魔法使い・イベント・予告
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1640, height: 900 }, deviceScaleFactor: 1 });
  const im = f => 'data:image/png;base64,' + fs.readFileSync('tour/' + f).toString('base64');
  const cols = [['s58_cast.png', '本番中に唱える（落雷）'], ['s58_shop.png', '新しい商人：魔法使い'], ['s58_event.png', 'イベント：旅の魔法使い'], ['s58_forecast.png', '予告で持ち数を確認']];
  await p.setContent(`<body style="margin:0;background:#141826;color:#f0e6c8;font-family:sans-serif"><div style="display:flex;gap:16px;padding:16px">${cols.map(([f, l]) => `<div style="text-align:center"><div style="font-size:20px;margin-bottom:8px">${l}</div><img src="${im(f)}" style="width:390px;border:2px solid #3a4260"></div>`).join('')}</div></body>`);
  await p.waitForTimeout(300); await p.screenshot({ path: 'spell58.png', fullPage: true }); await b.close();
})();
