// ch88：ゲーム名を「クリアできないダンジョンを作ろう」に変える（タイトル・ロゴ・物語）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const OUT = process.argv[3] || 'name88';
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const html = fs.readFileSync(FILE, 'utf8');
  let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
  // 古い名前が残っていない（保存キーの impossible-dungeon だけは残す）
  t(!/クリア出来ない|Impossible Dungeon|IMPOSSIBLE/.test(html), 'old name gone');
  t((html.match(/impossible-dungeon-/g) || []).length >= 10, 'save keys kept');
  t(html.includes('<title>クリアできないダンジョンを作ろう</title>'), 'ja <title>');
  const b = await chromium.launch(); const errs = [];
  for (const lang of ['ja', 'en']) for (const vp of [{ width: 360, height: 640 }, { width: 390, height: 844 }, { width: 1280, height: 800 }]) {
    const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    p.on('pageerror', e => errs.push('PE ' + e.message));
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.addInitScript(l => { localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ runs: 4, dp: 300, bestDays: 120, clears: 1, tutorial: true, goalsDone: true, lv: {} })); }, lang);
    await p.goto('http://localhost/'); await p.waitForTimeout(1600);
    const r = await p.evaluate(() => {
      const lg = document.querySelector('.title-logo'); const sp = [...lg.querySelectorAll('.tl-rib, .tl-big')];
      return { title: document.title, label: lg.getAttribute('aria-label'), text: sp.map(e => e.firstChild.textContent).join('|'),
        // 文字ノードの行数（折り返すと行の上端が2種類以上になる）
        lines: sp.map(e => { const g = document.createRange(); g.selectNodeContents(e.firstChild); return new Set([...g.getClientRects()].map(q => Math.round(q.top))).size; }),
        over: sp.filter(e => { const q = e.getBoundingClientRect(); return q.left < 0 || q.right > innerWidth; }).length,
        sw: document.documentElement.scrollWidth, menu: !!document.querySelector('.title-menu [data-a=tNew]') };
    });
    const tag = lang + ' ' + vp.width;
    if (lang === 'ja') { t(r.title === 'クリアできないダンジョンを作ろう', tag + ' title ' + r.title); t(r.label === 'クリアできないダンジョンを作ろう', tag + ' label'); t(r.text === 'クリアできない|ダンジョンを|作ろう！', tag + ' logo ' + r.text); }
    else { t(r.title === 'Build an Unclearable Dungeon', tag + ' title ' + r.title); t(r.label === 'Build an Unclearable Dungeon', tag + ' label'); t(r.text === 'Build an|UNCLEARABLE|DUNGEON', tag + ' logo ' + r.text); }
    // どの段も1行に収まる（折り返していない）
    t(r.lines.every(n => n === 1), tag + ' one line each ' + r.lines);
    t(r.over === 0, tag + ' logo inside screen');
    t(r.sw <= vp.width, tag + ' no h-scroll ' + r.sw);
    t(r.menu, tag + ' menu');
    await p.screenshot({ path: `${OUT}/t88_${lang}_${vp.width}.png` });
    await ctx.close();
  }
  t(errs.length === 0, 'errors ' + errs.join(' / '));
  console.log('ok', ok, 'ng', bad); await b.close();
})();
