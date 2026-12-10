// ch63の図：タイトル画面（前・新）
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1660, height: 900 } });
  const img = f => 'data:image/png;base64,' + fs.readFileSync(f).toString('base64');
  await p.setContent(`<body style="margin:0;background:#141625;color:#dfe6f2;font-family:sans-serif">
  <div style="display:flex;gap:18px;padding:16px;align-items:flex-start">
    <div style="text-align:center"><div style="font-size:18px;margin-bottom:8px">タイトル：前</div><img src="${img('tour/t61_pre63_phone.png')}" style="width:370px"></div>
    <div style="text-align:center"><div style="font-size:18px;margin-bottom:8px">タイトル：新</div><img src="${img('tour/t61_new63_phone.png')}" style="width:370px"></div>
    <div style="text-align:center"><div style="font-size:18px;margin-bottom:8px">広い画面：新</div><img src="${img('tour/t61_new63_wide.png')}" style="width:850px">
      <div style="text-align:left;font-size:15px;line-height:1.7;margin-top:12px;padding:10px 14px;border:2px solid #333c57;background:#1b1e33">
      ・またたく星 93 → 19、ロゴのうしろには星を置かない<br>・ロゴは浮かさない・きらめきなし・光の筋は11秒に1回<br>・メダルの点滅なし、メニューの下の絵は透けない<br>・月の光・赤い光を弱く、流れ星は16秒に1回、火の粉・ホタル・コウモリを減らした<br>・1秒間に変わる画素：2854 → 1195</div></div>
  </div></body>`);
  await p.waitForTimeout(300);
  const h = await p.evaluate(() => document.body.scrollHeight);
  await p.setViewportSize({ width: 1660, height: h }); await p.screenshot({ path: 'title63.png' });
  console.log('ok'); await b.close();
})();
