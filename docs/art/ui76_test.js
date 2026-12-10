// ch76 テスト：探索の候補カード・図鑑で背景が目立ちすぎない（暗く・淡く・コントラスト低め）、キャラのふちの明かり、名前がはみ出さない
// ch77: 森の係数は新しい背景で .18 → .19 になった（どちらも通す）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('NG', m); } };
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {} })); } }, lang);
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync(FILE, 'utf8');
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(700);
    await p.click('[data-a=tNew]'); await p.waitForTimeout(300); await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); });
    // 1) 背景の見え方：実際の背景の絵に今のフィルターをかけて、明るさの平均とばらつき（＝主張の強さ）を前と比べる
    const st = await p.evaluate(async () => {
      G.pick = { place: 'forest', cands: [{ kind: 'mon', type: 'slime' }, { kind: 'trap', type: 'spike' }, { kind: 'mon', type: 'goblin' }], key: `${G.cycle}-${G.day}` }; openSheet(pickSheet);
      await new Promise(r => setTimeout(r, 2600));
      const bg = document.querySelector('.cd-bg'), now = getComputedStyle(bg).filter, after = getComputedStyle(bg, '::after').backgroundImage, spr = getComputedStyle(document.querySelector('.cd-spr')).filter;
      const stat = (src, f) => new Promise(res => { const im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = c.height = 48; const x = c.getContext('2d'); x.filter = f; x.drawImage(im, 0, 0); const d = x.getImageData(0, 0, 48, 48).data; let s = 0, s2 = 0, n = 0; for (let i = 0; i < d.length; i += 4) { const l = (0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]) / 255; s += l; s2 += l * l; n++; } const m = s / n; res([m, Math.sqrt(s2 / n - m * m)]); }; im.src = src; });
      const out = [];
      for (const p of E.PLACES) { const t = document.createElement('span'); t.className = 'cd-bg abg-' + p.id; document.body.appendChild(t); const f = getComputedStyle(t).filter; t.remove(); out.push([p.id, await stat(areaBG(p.id), 'brightness(.5) saturate(.85)'), await stat(areaBG(p.id), f)]); }
      return { now, after, spr, out };
    });
    ok(/contrast\(0\.8\)/.test(st.now) && /brightness\(0\.1[89]\)/.test(st.now) && /saturate\(0\.4\)/.test(st.now), lang + ' card bg filter ' + st.now);
    ok(/radial-gradient/.test(st.after), lang + ' dark plate and floor shadow behind the sprite');
    ok((st.spr.match(/drop-shadow/g) || []).length === 4, lang + ' sprite rim light ' + st.spr);
    if (lang === 'ja') console.log(st.out.map(([id, a, c]) => id + ' ' + a.map(v => v.toFixed(3)) + ' → ' + c.map(v => v.toFixed(3))).join('\n'));
    for (const [id, [m0, s0], [m1, s1]] of st.out) {
      ok(m1 < Math.max(m0 * 0.85, 0.07), lang + ' ' + id + ' background darker (dark places stay dark) ' + m0.toFixed(3) + '→' + m1.toFixed(3));
      ok(s1 < s0 * 0.6, lang + ' ' + id + ' background calmer (spread) ' + s0.toFixed(3) + '→' + s1.toFixed(3));
      ok(m1 < 0.1 && s1 < 0.06, lang + ' ' + id + ' background stays in the shadows ' + m1.toFixed(3) + ' ' + s1.toFixed(3));
    }
    // 2) 全種の名前がカードからはみ出さず、1行の名前はキャラを隠さない
    const fit = await p.evaluate(() => {
      const all = Object.keys(E.MONSTERS).map(t => ({ kind: 'mon', type: t })).concat(Object.keys(E.TRAPS).map(t => ({ kind: 'trap', type: t }))), out = [];
      for (let i = 0; i < all.length; i += 3) {
        G.pick = { place: 'cave', cands: all.slice(i, i + 3), key: `${G.cycle}-${G.day}` }; openSheet(pickSheet);
        document.querySelector('.scrim').classList.remove('enter');
        document.querySelectorAll('.cd').forEach((cd, k) => {
          const nm = cd.querySelector('.cd-name'), sp = cd.querySelector('.cd-spr'), a = nm.getBoundingClientRect(), s = sp.getBoundingClientRect(), fs = parseFloat(getComputedStyle(nm).fontSize);
          out.push({ t: all[i + k].type, over: nm.scrollWidth > nm.clientWidth + 1, lines: Math.round((nm.clientHeight - 7) / (fs * 1.15)), cover: s.bottom - a.top, fs });
        });
      }
      return out;
    });
    ok(fit.length === 224, lang + ' measured all species ' + fit.length);
    ok(fit.every(x => !x.over), lang + ' no name overflows ' + fit.filter(x => x.over).map(x => x.t).join(','));
    ok(fit.every(x => x.lines <= 2), lang + ' names at most 2 lines ' + fit.filter(x => x.lines > 2).map(x => x.t).join(','));
    ok(fit.filter(x => x.lines === 1).length >= 220, lang + ' almost all names on one line ' + fit.filter(x => x.lines === 1).length);
    ok(fit.filter(x => x.lines === 1).every(x => x.cover <= 8), lang + ' one-line names leave the sprite visible ' + fit.filter(x => x.lines === 1 && x.cover > 8).map(x => x.t + ':' + Math.round(x.cover)).join(','));
    ok(fit.every(x => x.fs >= 9), lang + ' font size at least 9px');
    // 3) 図鑑：同じ見せ方。未発見はふちの明かりなし
    const zk = await p.evaluate(async () => {
      closeSheet(); const m = zkMeta(); for (const id of Object.keys(zkDefs('mon')).slice(0, 5)) m.seen['mon:' + id] = 1; saveMeta(m); flow.zkKind = 'mon'; openSheet(zukanSheet);
      await new Promise(r => setTimeout(r, 400));
      const seen = document.querySelector('.zk2:not(.no)'), no = document.querySelector('.zk2.no');
      const r = { bg: getComputedStyle(seen.querySelector('.zk2-bg')).filter, rim: getComputedStyle(seen.querySelector('.zk2-spr')).filter, noRim: getComputedStyle(no.querySelector('.zk2-spr')).filter, noBg: getComputedStyle(no.querySelector('.zk2-bg')).filter };
      seen.click(); await new Promise(r => setTimeout(r, 300));
      const hero = document.querySelector('.zk-hero'); r.hero = hero ? getComputedStyle(hero, '::before').backgroundImage + ' ' + getComputedStyle(hero, '::before').backgroundColor : ''; r.heroImg = hero ? getComputedStyle(hero.querySelector('img')).filter : '';
      return r;
    });
    ok(/brightness\(0\.\d+\)/.test(zk.bg) && /contrast\(0\.8\)/.test(zk.bg) && /drop-shadow/.test(zk.rim), lang + ' bestiary tile ' + zk.bg);
    ok(!/255, 246, 220/.test(zk.noRim) && /brightness\(0\.1[89]\)/.test(zk.noBg), lang + ' undiscovered tile stays a silhouette (no warm rim) ' + zk.noRim);
    ok(/rgba\(11, 12, 20, 0\.(6|7)\d*\)/.test(zk.hero) && /drop-shadow/.test(zk.heroImg), lang + ' bestiary detail dimmed + rim ' + zk.hero.slice(-60) + ' / ' + zk.heroImg.slice(0, 40));
    // 4) 探索の流れはそのまま動く（行く→選ぶ→結果）
    const flowOk = await p.evaluate(async () => {
      closeSheet(); flow.zkSel = null; G.stones = 5; const before = G.items.length;
      openSheet(exploreSheet); await new Promise(r => setTimeout(r, 300));
      document.querySelector('[data-a=go]').click(); await new Promise(r => setTimeout(r, 2600));
      const card = document.querySelector('.cd:not(:disabled)'); card.click(); await new Promise(r => setTimeout(r, 300));
      return { got: G.items.length > before || !!document.querySelector('.gain'), res: !!document.querySelector('.gain') };
    });
    ok(flowOk.got && flowOk.res, lang + ' explore → pick → result works');
    ok(errs.length === 0, lang + ' no errors ' + errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  console.log(`ui76 ${pass}/${pass + fail}`);
  await b.close();
})();
