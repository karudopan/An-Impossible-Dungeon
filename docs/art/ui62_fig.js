// ch62 図：D・POINT強化の画面（前・新）、倍速ボタン、疲れの文
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const META = { runs: 6, dp: 640, bestDays: 214, clears: 1, tutorial: true, goalsDone: true, lv: { gold: 10, raidGold: 2, smith: 3, train: 3, heirMon: 4 } };
  const shot = async (file, out) => {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync(file, 'utf8');
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.addInitScript(m => localStorage.setItem('impossible-dungeon-meta', JSON.stringify(m)), META);
    await p.goto('http://localhost/'); await p.waitForTimeout(1200);
    await p.click('[data-a=tMeta]'); await p.waitForTimeout(400);
    await p.evaluate(() => { flow.metaCat = '資金'; metaRefresh(); }); await p.waitForTimeout(400);
    await p.screenshot({ path: out }); await ctx.close();
  };
  await shot('pre62.html', 'tour/u62_meta_old.png');
  await shot('/home/user/An-Impossible-Dungeon/prototype/index.html', 'tour/u62_meta_new.png');
  const p = await b.newPage({ viewport: { width: 1660, height: 760 } });
  const im = f => 'data:image/png;base64,' + fs.readFileSync('tour/' + f).toString('base64');
  const col = (f, l, w) => `<div style="text-align:center"><div style="font-size:19px;margin-bottom:8px">${l}</div><img src="${im(f)}" style="width:${w}px;border:2px solid #333c57"></div>`;
  await p.setContent(`<body style="margin:0;background:#141826;color:#f0e6c8;font-family:sans-serif"><div style="display:flex;gap:16px;padding:16px;align-items:flex-start">
    ${col('u62_meta_old.png', 'D・POINT強化：前', 330)}${col('u62_meta_new.png', 'D・POINT強化：新', 330)}${col('u62_meta_boss.png', '「本番」のタブ（鍵つき）', 330)}
    <div style="display:flex;flex-direction:column;gap:14px">${col('u62_speed_locked.png', '100日目まで：×1・×2（×4は鍵）', 520)}${col('u62_speed_open.png', '100日目を越えたあと：×4', 520)}
    <div style="width:520px;font-size:15px;line-height:1.6;background:#1d2136;padding:10px 14px;border:2px solid #333c57">ナメクジと僧侶2人の殴り合い（自動の確認）<br>前：40ラウンド続いて決着なし<br>新：5ラウンド目から「疲れ」で受けるダメージ ×1.35、×1.7…と増え、14ラウンドで決着</div></div></div></body>`);
  await p.waitForTimeout(300); await p.screenshot({ path: 'ui62.png', fullPage: true }); await b.close();
})();
