// ch56の比較画像：★ごとの強さ（前→後）と、詳細画面の強化費用
const { chromium } = require('playwright');
const fs = require('fs');
const load = f => new Function(fs.readFileSync(f, 'utf8').split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')();
const data = ['before56.html', '/home/user/An-Impossible-Dungeon/prototype/index.html'].map(f => {
  const E = load(f), av = (a, g) => a.reduce((x, y) => x + g(y), 0) / a.length;
  const mp = (r, L) => av(Object.keys(E.MONSTERS).filter(k => E.MONSTERS[k].rank === r && k !== 'mimic'), k => { const s = E.monStats(k, L); return Math.sqrt(s.hp * s.atk); });
  const cost = (L, r) => { let g = 0; for (let l = 1; l < L; l++) g += E.upgradeCost(l, null, r); return g; };
  const at = (r, G) => { let L = 1; while (cost(L + 1, r) <= G) L++; return L; };
  const base = mp(1, 1);
  return { lv1: [1, 2, 3].map(r => mp(r, 1) / base), g1500: [1, 2, 3].map(r => ({ lv: at(r, 1500), v: mp(r, at(r, 1500)) / base })), cross: (() => { let L = 1; while (mp(1, L) < mp(3, 1)) L++; return { L, g: cost(L, 1) }; })() };
});
const img = f => 'data:image/png;base64,' + fs.readFileSync(f).toString('base64');
const bars = (vals, max, lbl) => vals.map((v, i) => `<div class="b"><span class="k r${i + 1}">${'★'.repeat(i + 1)}</span><div class="bar"><i class="r${i + 1}" style="width:${(v.v ?? v) / max * 100}%"></i></div><b>${lbl(v, i)}</b></div>`).join('');
const html = `<!doctype html><meta charset="utf-8"><style>
body{margin:0;background:#15121f;color:#eee;font-family:'Noto Sans CJK JP','Noto Sans JP',sans-serif;width:900px;padding:22px;box-sizing:border-box}
h1{font-size:22px;margin:0 0 14px}h2{font-size:15px;margin:0 0 8px;color:#cfc4ff}
.row{display:flex;gap:16px}.card{flex:1;background:#221d33;border-radius:12px;padding:14px}
.b{display:flex;align-items:center;gap:8px;margin:6px 0;font-size:14px}.k{width:44px;color:#ffd75e}.bar{flex:1;height:16px;background:#2f2946;border-radius:8px;overflow:hidden}
.bar i{display:block;height:100%}.r1{background:#9aa3b5}.r2{background:#5ea8ff}.r3{background:#ff7bc8}.k.r1,.k.r2,.k.r3{background:none}.k.r2{color:#7fc0ff}.k.r3{color:#ff9bd6}
b{width:92px;text-align:right;font-variant-numeric:tabular-nums}.sub{font-size:12px;color:#aaa;margin:4px 0 10px}.tag{display:inline-block;background:#3b3360;border-radius:6px;padding:1px 7px;font-size:12px;margin-bottom:6px}
.shots{display:flex;gap:16px;margin-top:16px}.shots div{flex:1;text-align:center;font-size:14px}.shots img{width:100%;border-radius:10px;margin-top:6px;object-fit:cover;object-position:bottom;height:520px}
</style><h1>★・★★・★★★ の強さの差（モンスター平均）</h1>
<div class="row">
<div class="card"><h2>同じLv1のとき</h2><div class="tag">前</div>${bars(data[0].lv1, 3, v => '×' + v.toFixed(2))}<div class="tag">後</div>${bars(data[1].lv1, 3, v => '×' + v.toFixed(2))}
<div class="sub">拾ったばかりの★★★に並ぶ★：前 Lv${data[0].cross.L}（${data[0].cross.g}G）→ 後 Lv${data[1].cross.L}（${data[1].cross.g}G）</div></div>
<div class="card"><h2>強化に1500Gかけたとき</h2><div class="tag">前</div>${bars(data[0].g1500, 10, v => 'Lv' + v.lv + ' ×' + v.v.toFixed(1))}<div class="tag">後（★は強化が安い）</div>${bars(data[1].g1500, 10, v => 'Lv' + v.lv + ' ×' + v.v.toFixed(1))}
<div class="sub">強化費用・必要経験値：★×0.6　★★×0.8　★★★×1</div></div>
</div>
<div class="shots"><div>★ スライム Lv4（強化120G）<img src="${img('tour/r56_one.png')}"></div><div>★★★ クリスタルゴーレム Lv1（強化50G）<img src="${img('tour/r56_three.png')}"></div></div>`;
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 600 }, deviceScaleFactor: 2 }); await p.setContent(html); await p.waitForTimeout(300); await p.screenshot({ path: 'rank56.png', fullPage: true }); await b.close(); console.log(JSON.stringify(data)); })();
