// ch67: 画面の文字が見切れていないか（ellipsis / line-clamp / はみ出し）を調べる
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
(async () => {
  const b = await chromium.launch(); const res = {};
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 5000, lv: {} })); } }, lang);
    const errs = []; p.on('pageerror', e => errs.push('PE ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync(FILE, 'utf8');
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(600);
    await p.click('[data-a=tNew]'); await p.waitForTimeout(300); await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); G.gold = 9999; });
    const scan = async name => {
      await p.waitForTimeout(450);
      const bad = await p.evaluate(() => {
        const out = [];
        for (const el of document.querySelectorAll('#sheet-root *')) {
          if (!el.offsetParent || !el.textContent.trim()) continue;
          const cs = getComputedStyle(el);
          const clamp = cs.webkitLineClamp && cs.webkitLineClamp !== 'none';
          const ell = cs.textOverflow === 'ellipsis' && cs.overflowX !== 'visible' && el.scrollWidth > el.clientWidth + 1;
          const cl = clamp && el.scrollHeight > el.clientHeight + 1;
          if (ell || cl) out.push((el.className || el.tagName) + ': ' + el.textContent.trim().slice(0, 50));
        }
        for (const el of document.querySelectorAll('#sheet-root *')) for (const n of el.childNodes) if (n.nodeType === 3 && /[^.]\.\.(?!\.)/.test(n.textContent)) out.push('DOTS ' + n.textContent.trim().slice(0, 60));
        return out;
      });
      res[lang + ':' + name] = bad;
    };
    for (const t of ['mon', 'trap', 'explorer', 'magic', 'wizard']) {
      await p.evaluate(t => { G.day = 2; G.shop = null; G.merchant = { key: `${G.cycle}-${G.day}`, here: true, type: t }; openSheet(shopSheet); }, t);
      await scan('shop-' + t);
      if (t === 'explorer') await p.screenshot({ path: `tour/tr67_${lang}_shop.png`, fullPage: true });
    }
    await p.evaluate(() => closeSheet());
    for (const id of ['lostkid', 'chest', 'cart', 'star', 'wild', 'sweets', 'spy', 'bard', 'oldmap', 'wizard', 'spring']) {
      await p.evaluate(id => { G.ev = { key: `${G.cycle}-${G.day}`, id, data: EVENTS[id].setup ? EVENTS[id].setup() : null }; openSheet(eventSheet); }, id);
      await scan('ev-' + id);
    }
    await p.evaluate(() => { closeSheet(); for (let i = 0; i < 6; i++) E.acquire(G, i % 2 ? 'trap' : 'mon', Object.keys(i % 2 ? E.TRAPS : E.MONSTERS)[i + 3], rng, false); });
    await p.evaluate(() => { G.boons = Object.keys(E.BOONS).slice(0, 3); openSheet(expandSheet); }); await scan('boons');
    await p.evaluate(() => { G.boons = Object.keys(E.BOONS).slice(3, 6); renderSheet(); }); await scan('boons2');
    await p.evaluate(() => { G.boons = null; closeSheet(); openSheet(upgradeSheet); }); await scan('upgrade');
    await p.evaluate(() => { closeSheet(); openSheet(metaSheet); }); await scan('meta');
    await p.evaluate(() => { closeSheet(); openSheet(bagSheet); }); await scan('bag');
    await p.evaluate(() => { flow.bagTab = 'bag'; renderSheet(); }); await scan('bag-inv');
    await p.evaluate(() => { closeSheet(); G.pick = { place: E.PLACES[0].id, cands: E.PLACES[0] && [{ kind: 'mon', type: Object.keys(E.MONSTERS)[5] }, { kind: 'trap', type: Object.keys(E.TRAPS)[7] }, { kind: 'mon', type: Object.keys(E.MONSTERS)[9] }] }; openSheet(pickSheet); }); await scan('pick');
    await p.evaluate(() => { G.pick = null; closeSheet(); });
    await p.evaluate(() => { openSheet(exploreSheet); }); await scan('explore');
    await p.evaluate(() => { closeSheet(); openSheet(goalsSheet); }); await scan('goals');
    await p.evaluate(() => { closeSheet(); openSheet(zukanSheet); }); await scan('zukan');
    await p.evaluate(() => { closeSheet(); openSheet(helpSheet); }); await scan('help');
    await p.evaluate(() => { closeSheet(); flow.detailId = G.items[0].id; openSheet(itemSheet); }); await scan('item');
    await p.evaluate(() => { closeSheet(); pkInit('mon', null); openSheet(pickerSheet); }); await scan('picker-mon');
    await p.evaluate(() => { pkInit('trap', null); renderSheet(); }); await scan('picker-trap');
    for (const k of ['mon', 'trap']) for (const it of await p.evaluate(k => G.items.filter(i => i.kind === k).map(i => i.id), k)) {
      await p.evaluate(([k, id]) => { pkInit(k, null); flow.pk.sel = id; renderSheet(); }, [k, it]); await scan('picker-sel-' + it);
    }
    await p.screenshot({ path: `tour/tr67_${lang}_picker.png` });
    await p.evaluate(() => closeSheet());
    res[lang + ':errors'] = errs;
    await ctx.close();
  }
  for (const [k, v] of Object.entries(res)) if (v.length) console.log(k, JSON.stringify(v));
  console.log('DONE');
  await b.close();
})();
