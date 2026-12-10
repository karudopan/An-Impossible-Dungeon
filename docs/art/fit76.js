// ch76 全種の名前がカードの中に1行（長い名前は2行まで）で収まるか、日本語・英語で測る
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
(async () => {
  const b = await chromium.launch(); let bad = [], n = 0;
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } }, lang);
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync(FILE, 'utf8');
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(700);
    await p.click('[data-a=tNew]'); await p.waitForTimeout(300); await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); });
    const r = await p.evaluate(() => {
      const all = Object.keys(E.MONSTERS).map(t => ({ kind: 'mon', type: t })).concat(Object.keys(E.TRAPS).map(t => ({ kind: 'trap', type: t }))), out = [];
      for (let i = 0; i < all.length; i += 3) {
        G.pick = { place: 'forest', cands: all.slice(i, i + 3), key: `${G.cycle}-${G.day}` }; openSheet(pickSheet);
        document.querySelectorAll('.cd').forEach((cd, k) => {
          const nm = cd.querySelector('.cd-name'), sp = cd.querySelector('.cd-spr'), c = cd.getBoundingClientRect(), a = nm.getBoundingClientRect(), s = sp.getBoundingClientRect();
          const lines = Math.round(nm.clientHeight / parseFloat(getComputedStyle(nm).lineHeight));
          out.push({ t: all[i + k].type, over: nm.scrollWidth > nm.clientWidth + 1, lines: (nm.clientHeight - 7) / (parseFloat(getComputedStyle(nm).fontSize) * 1.15), cover: Math.max(0, s.bottom - a.top - 4) });
        });
      }
      return out;
    });
    n += r.length;
    r.forEach(x => { if (x.over || x.lines > 2.2) bad.push(lang + ':' + x.t + (x.over ? ' overflow' : ' lines ' + x.lines.toFixed(1))); });
    const covered = r.filter(x => x.lines < 1.3 && x.cover > 6).map(x => x.t);
    console.log(lang, 'cards', r.length, 'one line', r.filter(x => x.lines < 1.3).length, 'sprite hidden >6px (one-line names)', covered.length, covered.slice(0, 8).join(','));
    await ctx.close();
  }
  console.log('fit76', n, 'bad', bad.length, bad.slice(0, 20).join(' | '));
  await b.close();
})();
