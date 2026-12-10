// ch57の画像：ピコの前後と、ゲーム内の画面（イベント発生・地図の探検家）
const { chromium } = require('playwright');
const fs = require('fs');
const U = JSON.parse(fs.readFileSync('pico_urls.json', 'utf8'));
const img = f => 'data:image/png;base64,' + fs.readFileSync(f).toString('base64');
const keys = ['pico_normal', 'pico_happy', 'pico_worried', 'pico_surprised'], lab = ['ふつう', 'よろこび', 'こまった', 'おどろき'];
const row = (S, tag) => `<div class="row"><b class="tag">${tag}</b>${keys.map((k, i) => `<div class="c"><img src="${S[k]}" style="width:192px"><span>${lab[i]}</span></div>`).join('')}<div class="c"><img src="${S.pico0}" style="width:${S === U.old ? 128 : 160}px"><span>ちびピコ</span></div></div>`;
const html = `<!doctype html><meta charset="utf-8"><style>
body{margin:0;background:#15121f;color:#eee;font-family:'Noto Sans CJK JP',sans-serif;width:1240px;padding:20px;box-sizing:border-box}
h1{font-size:22px;margin:0 0 12px;color:#ffc0da}.row{display:flex;gap:12px;align-items:flex-end;margin-bottom:10px}
.tag{width:30px;font-size:18px;align-self:center}.c{background:#2a2440;border-radius:10px;padding:10px;display:flex;flex-direction:column;align-items:center;gap:4px;min-width:200px;min-height:226px;justify-content:flex-end}
.c img{image-rendering:pixelated}.c span{font-size:13px;color:#aaa}.shots{display:flex;gap:10px;margin-top:14px}.shots img{width:290px;border-radius:8px}
</style><h1>ピコの描き直し（会話の顔 32×32 → 48×48・ちびピコ 16×16 → 20×20）と「イベント発生」</h1>
${row(U.old, '前')}${row(U.new, '後')}
<div class="shots">${['e57_talk', 'e57_banner', 'e57_event', 'e57_result'].map(f => `<img src="${img('tour/' + f + '.png')}">`).join('')}</div>`;
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1240, height: 800 }, deviceScaleFactor: 1 }); await p.setContent(html); await p.waitForTimeout(300); await p.screenshot({ path: 'pico57.png', fullPage: true }); await b.close(); })();
