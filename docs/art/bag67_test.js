// ch67: 手持ち上限なし・「大きな袋」のD・POINT返却・掘り出し物で手に入ったものの表示
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
(async () => {
  const b = await chromium.launch(); const out = {}, fails = [];
  const ok = (k, v) => { out[k] = v; if (!v) fails.push(k); };
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 10, lv: { bag: 2, stones: 1 } })); } }, lang);
    const errs = []; p.on('pageerror', e => errs.push('PE ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    const html = fs.readFileSync(FILE, 'utf8');
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(600);
    // 返却：大きな袋 Lv2 = 30+60 = 90DP
    const m = await p.evaluate(() => loadMeta());
    ok(lang + ' refund dp 100', m.dp === 100); ok(lang + ' lv.bag removed', !('bag' in m.lv)); ok(lang + ' other lv kept', m.lv.stones === 1);
    ok(lang + ' refund once', (await p.evaluate(() => loadMeta().dp)) === 100);
    ok(lang + ' no META.bag', await p.evaluate(() => !E.META.bag));
    await p.click('[data-a=tNew]'); await p.waitForTimeout(300); await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); });
    // 上限なし：40個持っても、まだ新しい種類を持てる
    const n = await p.evaluate(() => { const ks = Object.keys(E.MONSTERS); for (let i = 0; i < 40; i++) E.acquire(G, 'mon', ks[i % ks.length], rng, false); return bagCount(); });
    ok(lang + ' bag 40+', n >= 40);
    ok(lang + ' canTake new', await p.evaluate(() => E.canTake(G, 'trap', Object.keys(E.TRAPS)[30], false)));
    ok(lang + ' bagCap Infinity', await p.evaluate(() => E.bagCap(G) === Infinity));
    await p.evaluate(() => { flow.bagTab = 'bag'; openSheet(bagSheet); }); await p.waitForTimeout(300);
    const tab = await p.evaluate(() => document.querySelector('[data-a=bagTab][data-v=bag]').textContent);
    ok(lang + ' tab no slash', !tab.includes('/') && !tab.includes('Infinity') && /\d/.test(tab));
    // 探索の持ち帰り：上限の注意が出ず、全部選べる
    await p.evaluate(() => { closeSheet(); G.pick = { place: E.PLACES[0].id, cands: [{ kind: 'mon', type: Object.keys(E.MONSTERS)[1] }, { kind: 'trap', type: Object.keys(E.TRAPS)[3] }, { kind: 'mon', type: Object.keys(E.MONSTERS)[20] }] }; openSheet(pickSheet); });
    await p.waitForTimeout(300);
    ok(lang + ' pick all enabled', await p.evaluate(() => [...document.querySelectorAll('[data-a=take]')].every(x => !x.disabled) && !document.querySelector('.cd-full')));
    const sub = await p.evaluate(() => document.querySelector('#sheet-root .sub').textContent);
    ok(lang + ' pick sub no slash', !sub.includes('/') && !sub.includes('Infinity'));
    await p.evaluate(() => { G.pick = null; closeSheet(); });
    // 掘り出し物：本番の報酬で選ぶと、手に入ったものが画面に出る
    for (const merged of [false, true]) {
      const before = await p.evaluate(m => { G.day = 10; G.boons = ['egg', 'purse', 'elixir']; flow = {}; if (m) { const r = Math.random; } openSheet(expandSheet); return G.cycle; }, merged);
      await p.waitForTimeout(300);
      // 1回目は新しい種類（手持ちにない罠）、2回目は手持ちと同じ種類が出るようにして、両方の表示を見る
      await p.evaluate(m => { const o = window.__o || E.applyBoon; window.__o = o; E.applyBoon = (s, id, a, rr, mg) => {
        if (id !== 'egg') return o(s, id, a, rr, mg);
        if (m) { const t = E.inventory(s).find(i => i.kind === 'trap'); return E.acquire(s, 'trap', t.type, rr, true); }
        const t = Object.keys(E.TRAPS).filter(k => E.TRAPS[k].rank === 2 && !s.items.some(i => i.type === k))[0]; return E.acquire(s, 'trap', t, rr, true); }; }, merged);
      await p.evaluate(() => document.querySelector('[data-a=boonPick][data-i="0"]').click()); await p.waitForTimeout(900);
      const got = await p.evaluate(() => ({ fn: sheetFn && sheetFn.name, h: (document.querySelector('#sheet-root h2') || {}).textContent, sub: (document.querySelector('#sheet-root .sub') || {}).textContent, info: (document.querySelector('.got-info') || {}).textContent, card: !!document.querySelector('.cards.solo .cd'), cyc: G.cycle }));
      ok(`${lang} egg${merged ? ' merged' : ''} sheet`, got.fn === 'boonGotSheet' && got.card && !!got.info);
      ok(`${lang} egg${merged ? ' merged' : ''} title`, got.h.includes(lang === 'en' ? 'Bargain Find' : '掘り出し物'));
      ok(`${lang} egg${merged ? ' merged' : ''} text`, merged ? /Lv\d+→\d+/.test(got.sub) : (lang === 'en' ? /You got/.test(got.sub) : /手に入れた/.test(got.sub)));
      ok(`${lang} egg${merged ? ' merged' : ''} cycle waits`, got.cyc === before);
      // 外をタップしても閉じない
      await p.evaluate(() => { const s = document.querySelector('#sheet-root .scrim'); s && s.dispatchEvent(new MouseEvent('click', { bubbles: true })); }); await p.waitForTimeout(300);
      ok(`${lang} egg${merged ? ' merged' : ''} locked`, await p.evaluate(() => sheetFn === boonGotSheet));
      await p.screenshot({ path: `tour/bag67_${lang}_egg${merged ? '_merged' : ''}.png` });
      await p.evaluate(() => document.querySelector('[data-a=boonDone]').click()); await p.waitForTimeout(700);
      ok(`${lang} egg${merged ? ' merged' : ''} next cycle`, await p.evaluate(b => G.cycle === b + 1 && G.day === 1, before));
      await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); if (window.__o) E.applyBoon = window.__o; });
    }
    // ほかのごほうびは、これまで通り（トーストで終わる）
    await p.evaluate(() => { G.day = 10; G.boons = ['purse', 'elixir', 'egg']; flow = {}; openSheet(expandSheet); }); await p.waitForTimeout(300);
    const c0 = await p.evaluate(() => G.cycle);
    await p.evaluate(() => document.querySelector('[data-a=boonPick][data-i="0"]').click()); await p.waitForTimeout(600);
    ok(lang + ' gold boon direct', await p.evaluate(c => G.cycle === c + 1 && sheetFn !== boonGotSheet, c0));
    ok(lang + ' no errors', errs.length === 0); if (errs.length) console.log(errs);
    await ctx.close();
  }
  console.log(JSON.stringify(out));
  console.log(fails.length ? 'FAIL ' + fails.join(', ') : `ok ${Object.keys(out).length}/${Object.keys(out).length}`);
  await b.close();
})();
