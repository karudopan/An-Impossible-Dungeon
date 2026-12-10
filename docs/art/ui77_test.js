// ch77 探索先の背景を「1枚の絵」に描き直したことのテスト
// node ui77_test.js [index.html] [前の版の index.html]
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const OLD = process.argv[3] || __dirname + '/old77.html';
const res = {}; const ok = (k, v) => { res[k] = !!v; };
const imgs = f => { const s = fs.readFileSync(f, 'utf8'); const a = s.indexOf('const AREA_IMG = {'), b = s.indexOf('};', a); const o = {}; for (const m of s.slice(a, b).matchAll(/ {2}(\w+): '([^']+)'/g)) o[m[1]] = m[2]; return o; };
(async () => {
  const NEW = imgs(FILE), PREV = fs.existsSync(OLD) ? imgs(OLD) : null;
  ok('13 areas', Object.keys(NEW).length === 13);
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 1100 } }); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } }, lang);
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync(FILE, 'utf8');
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(700);
    const L = lang + ' ';
    if (lang === 'ja') {
      const st = await p.evaluate(async (prev) => {
        const load = src => new Promise(res => { const im = new Image(); im.onload = () => res(im); im.src = src; });
        const px = async (src, f = 'none') => { const im = await load(src); const c = document.createElement('canvas'); c.width = c.height = 48; const x = c.getContext('2d'); x.filter = f; x.drawImage(im, 0, 0); return [im.width, im.height, x.getImageData(0, 0, 48, 48).data]; };
        const out = {};
        for (const id of Object.keys(AREA_IMG)) {
          const [w, h, d] = await px(AREA_IMG[id]);
          const cols = new Set(); let ol = 0;
          for (let i = 0; i < d.length; i += 4) { cols.add(d[i] << 16 | d[i + 1] << 8 | d[i + 2]); if (Math.abs(d[i] - 0x1a) + Math.abs(d[i + 1] - 0x1c) + Math.abs(d[i + 2] - 0x2c) < 6) ol++; }
          let diff = 0, olPrev = null;
          if (prev && prev[id]) {
            const [, , e] = await px(prev[id]); olPrev = 0;
            for (let i = 0; i < d.length; i += 4) { if (Math.abs(d[i] - e[i]) + Math.abs(d[i + 1] - e[i + 1]) + Math.abs(d[i + 2] - e[i + 2]) > 24) diff++; if (Math.abs(e[i] - 0x1a) + Math.abs(e[i + 1] - 0x1c) + Math.abs(e[i + 2] - 0x2c) < 6) olPrev++; }
          }
          const k = getComputedStyle(Object.assign(document.body.appendChild(document.createElement('span')), { className: 'abg-' + id })).getPropertyValue('--bgk').trim();
          const [, , f] = await px(AREA_IMG[id], `contrast(.8) saturate(.4) brightness(${k})`);
          let s = 0, s2 = 0; for (let i = 0; i < f.length; i += 4) { const l = (0.2126 * f[i] + 0.7152 * f[i + 1] + 0.0722 * f[i + 2]) / 255; s += l; s2 += l * l; }
          const m = s / 2304;
          out[id] = { w, h, cols: cols.size, ol: ol / 2304, olPrev: olPrev == null ? null : olPrev / 2304, diff: diff / 2304, k: +k, mean: +m.toFixed(3), sd: +Math.sqrt(s2 / 2304 - m * m).toFixed(3) };
        }
        return out;
      }, PREV);
      for (const [id, v] of Object.entries(st)) {
        ok(`${id} 48x48`, v.w === 48 && v.h === 48);
        ok(`${id} colors <= 36 (${v.cols})`, v.cols <= 36);
        ok(`${id} no sprite outline color (${(v.ol * 100).toFixed(1)}%)`, v.ol <= 0.04);
        if (v.olPrev != null) {
          ok(`${id} redrawn (${(v.diff * 100).toFixed(0)}% px changed)`, v.diff > 0.5);
          ok(`${id} outline px fewer than before (${(v.olPrev * 100).toFixed(1)}% -> ${(v.ol * 100).toFixed(1)}%)`, v.ol <= v.olPrev || v.ol < 0.005);
        }
        ok(`${id} card bg dark enough (mean ${v.mean}, k ${v.k})`, v.mean >= 0.05 && v.mean <= 0.11);
        ok(`${id} card bg calm (sd ${v.sd})`, v.sd <= 0.06);
      }
      fs.writeFileSync(__dirname + '/ui77_stats.json', JSON.stringify(st, null, 1));
    }
    // 探索先を選ぶ画面と見つけたもののカードで、新しい絵が使われる
    await p.click('[data-a=tNew]'); await p.waitForTimeout(300);
    const used = await p.evaluate(() => {
      talkQ = []; renderTalk(); closeSheet();
      const keep = window.exploreOffer; window.exploreOffer = () => E.PLACES.map(p => Object.assign({}, p, { req: false }));
      openSheet(exploreSheet);
      const btn = [...document.querySelectorAll('.area .area-bg')].map(i => i.getAttribute('src'));
      window.exploreOffer = keep;
      const ids = E.PLACES.map(p => p.id);
      const cssOk = ids.every(id => { const s = document.createElement('span'); s.className = 'abg-' + id; document.body.appendChild(s); const bi = getComputedStyle(s).backgroundImage; s.remove(); return bi.includes(AREA_IMG[id].slice(30, 90)); });
      return { n: btn.length, all: ids.every((id, i) => btn[i] === AREA_IMG[id]), cssOk };
    });
    ok(L + 'explore sheet shows 13 new area images', used.n === 13 && used.all);
    ok(L + 'card/bestiary bg classes use new images', used.cssOk);
    await p.evaluate(() => closeSheet()); await p.waitForTimeout(300);
    // 実際に探索して、カードが出る
    const flow = await p.evaluate(async () => {
      G.stones = Math.max(E.stonesOf(G), 2); if (typeof E.setStones === 'function') E.setStones(G, 2);
      openSheet(exploreSheet); await new Promise(r => setTimeout(r, 400));
      const go = document.querySelector('[data-a=go]'); if (!go) return { go: false };
      go.click(); await new Promise(r => setTimeout(r, 1500));
      const cd = document.querySelectorAll('.cd .cd-bg'); const bg = cd[0] ? getComputedStyle(cd[0]).backgroundImage : '';
      return { go: true, cards: cd.length, bg: bg.startsWith('url("data:image/png') };
    });
    ok(L + 'explore -> pick cards shown with bg', flow.go && flow.cards >= 1 && flow.bg);
    ok(L + 'no errors', errs.length === 0);
    if (errs.length) console.log(errs);
    await ctx.close();
  }
  await b.close();
  const bad = Object.entries(res).filter(([, v]) => !v);
  for (const [k] of bad) console.log('NG', k);
  console.log(`ui77 ${Object.keys(res).length - bad.length}/${Object.keys(res).length}`);
})();
