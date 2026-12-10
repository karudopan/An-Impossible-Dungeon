// ch60 図：20日ごとの本番・3つの物語・本番前の会話・部屋→ごほうび
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2080, height: 900 }, deviceScaleFactor: 1 });
  const im = f => 'data:image/png;base64,' + fs.readFileSync('tour/' + f).toString('base64');
  const arcs = [['人間の冒険者', '#73eff7', [20, 40, 60, 80], '勇者'], ['魔王軍', '#b13e53', [120, 140, 160, 180], '魔王'], ['人間の討伐隊', '#a7f070', [220, 240, 260, 280], '覚醒勇者']];
  const tl = arcs.map(([n, c, ds, last], i) => `<div style="flex:1;border-top:4px solid ${c};padding-top:6px"><div style="font-size:15px;color:${c}">${i * 100 + 1}〜${i * 100 + 100}日：${n}</div>
    <div style="display:flex;gap:6px;margin-top:6px">${ds.map(d => `<span style="background:#29366f;padding:3px 7px;font-size:13px">${d}日</span>`).join('')}<span style="background:${c};color:#141826;padding:3px 7px;font-size:13px;font-weight:bold">${i * 100 + 100}日 ${last}</span></div></div>`).join('');
  const cols = [['c60_track.png', '本番まで20日（2段の目盛り）'], ['c60_scene.png', '20日目：本番前の会話'], ['c60_army.png', '120日目：魔王軍 先遣隊'], ['c60_maou.png', '200日目：魔王'], ['c60_boon.png', '勝つと 部屋 → ごほうび']];
  await p.setContent(`<body style="margin:0;background:#141826;color:#f0e6c8;font-family:sans-serif"><div style="padding:16px 16px 0;display:flex;gap:18px">${tl}</div>
    <div style="display:flex;gap:16px;padding:16px">${cols.map(([f, l]) => `<div style="text-align:center"><div style="font-size:20px;margin-bottom:8px">${l}</div><img src="${im(f)}" style="width:390px;border:2px solid #333c57"></div>`).join('')}</div></body>`);
  await p.waitForTimeout(300); await p.screenshot({ path: 'cyc60.png', fullPage: true }); await b.close();
})();
