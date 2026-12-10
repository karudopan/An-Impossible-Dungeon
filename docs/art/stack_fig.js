// ch59 図：重ねの表示・遊び方・オーラ・作戦ごとの強さ（旧／新）
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1660, height: 900 }, deviceScaleFactor: 1 });
  const im = f => 'data:image/png;base64,' + fs.readFileSync('tour/' + f).toString('base64');
  const S = JSON.parse(fs.readFileSync('strat59.json', 'utf8'));
  const bars = S.map(r => `<div style="margin:10px 0"><div style="font-size:14px;margin-bottom:4px">${r.n}</div>
    <div style="display:flex;align-items:center;gap:6px"><span style="width:22px;font-size:12px;color:#94b0c2">旧</span><div style="height:12px;width:${r.old * 3}px;background:#566c86"></div><span style="font-size:12px">${r.old}%</span></div>
    <div style="display:flex;align-items:center;gap:6px"><span style="width:22px;font-size:12px;color:#ffcd75">新</span><div style="height:12px;width:${r.now * 3}px;background:#ef7d57"></div><span style="font-size:12px">${r.now}%</span></div></div>`).join('');
  const cols = [['s59_battle.png', '印に重ねた数（毒3・脆2）'], ['s59_help.png', '遊び方：重ねとオーラ'], ['s59_detail.png', 'オーラを持つヒドラ']];
  await p.setContent(`<body style="margin:0;background:#141826;color:#f0e6c8;font-family:sans-serif"><div style="display:flex;gap:16px;padding:16px">${cols.map(([f, l]) => `<div style="text-align:center"><div style="font-size:20px;margin-bottom:8px">${l}</div><img src="${im(f)}" style="width:390px;border:2px solid #3a4260"></div>`).join('')}
  <div style="width:400px"><div style="font-size:20px;margin-bottom:8px;text-align:center">作戦ごとの強さ</div><div style="font-size:12px;color:#94b0c2">冒険者に与えたダメージの割合（Lv22の冒険者・Lv5の罠とモンスター、200戦の平均）</div>${bars}</div></div></body>`);
  await p.waitForTimeout(300); await p.screenshot({ path: 'stack59.png', fullPage: true }); await b.close();
})();
