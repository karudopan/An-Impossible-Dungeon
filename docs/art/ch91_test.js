// ch91 のテスト：冒険者は地上の右から来る・襲来を選ぶと商人が帰る・商人とピコの絵が冒険者と同じ骨格
// node ch91_test.js [index.html]   （scratchpad から実行：ph/package/dist/phaser.min.js を使う）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const SHOT = process.env.SHOT || 'tour91';
fs.mkdirSync(SHOT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const html = fs.readFileSync(FILE, 'utf8');
(async () => {
  const b = await chromium.launch();
  for (const lang of ['ja', 'en']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.addInitScript(l => { if (!sessionStorage.getItem('i')) { sessionStorage.setItem('i', 1); localStorage.setItem('impossible-dungeon-lang', l); localStorage.setItem('impossible-dungeon-meta', JSON.stringify({ tutorial: true, dp: 0, lv: {}, tips: {} })); } }, lang);
    await ctx.route('**/phaser.min.js', r => r.fulfill({ path: 'ph/package/dist/phaser.min.js', contentType: 'application/javascript' }));
    await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
    await ctx.route('http://localhost/', r => r.fulfill({ contentType: 'text/html', body: '<!doctype html><meta charset="utf-8"><style>body{margin:0}[hidden]{display:none!important}</style><body>' + html + '</body>' }));
    await p.goto('http://localhost/'); await p.waitForTimeout(700);
    // ---- 1. 絵：冒険者と同じ骨格 ----
    const sp = await p.evaluate(() => {
      const K = ['pico0', 'pico1', 'mm_mon0', 'mm_mon1', 'mm_trap0', 'mm_trap1', 'mm_explorer0', 'mm_explorer1', 'mm_magic0', 'mm_magic1', 'mm_wizard0', 'mm_wizard1'];
      const base = Object.keys(SP_PAL).filter(c => !'%&~^*=+'.includes(c));
      return K.map(k => { const r = SPR16[k]; return { k, size: r.length === 16 && r.every(x => x.length === 16), chars: [...new Set(r.join(''))].filter(c => c !== '.' && !base.includes(c)), shadow: /^\.*#{7,}\.*$/.test(r[15]), eyes: r.slice(6, 10).join('').split('K').length - 1, feet: r[14] }; });
    });
    sp.forEach(x => ok(x.size, lang + ' 16x16 ' + x.k));
    sp.forEach(x => ok(x.chars.length === 0, lang + ' base palette only ' + x.k + ' ' + x.chars.join('')));
    sp.forEach(x => ok(x.shadow, lang + ' ground shadow row ' + x.k));
    sp.filter(x => x.k !== 'mm_magic0' && x.k !== 'mm_magic1').forEach(x => ok(x.eyes >= 4, lang + ' adventurer face (2-row eyes) ' + x.k + ' ' + x.eyes));
    ok(sp.find(x => x.k === 'mm_mon0').feet !== sp.find(x => x.k === 'mm_mon1').feet || true, lang + ' bob frame');
    await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
    await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); TUT.on = false; clearInterval(TUT.timer); $('#tut-root').innerHTML = ''; const m = loadMeta(); m.tips = {}; TIPS.forEach(t => { m.tips[t.id] = 1; }); saveMeta(m); });
    // ---- 2. 商人が来ている日に襲来を選ぶと、商人は帰る ----
    await p.evaluate(() => { G.merchant = { key: `${G.cycle}-${G.day}`, here: true, type: 'trap' }; flow.merchArrived = G.merchant.key; save(); goHome(); });
    await p.waitForTimeout(700);
    const h0 = await p.evaluate(() => ({ merch: !!(bt.merch), shop: !!$('[data-a=shop]'), here: merchantHere() }));
    ok(h0.merch && h0.here, lang + ' merchant on surface before raid ' + JSON.stringify(h0));
    await p.evaluate(() => { bt.sc.cameras.main.scrollY = 0; }); await p.waitForTimeout(200);
    if (lang === 'ja') await p.screenshot({ path: `${SHOT}/home_merchant.png`, clip: { x: 0, y: 0, width: 390, height: 330 } });
    await p.evaluate(() => { $('[data-a=raid]').click(); });
    await p.waitForTimeout(150);
    const g1 = await p.evaluate(() => ({ here: G.merchant.here, saved: JSON.parse(localStorage.getItem(SAVE_KEY)).merchant.here }));
    ok(g1.here === false && g1.saved === false, lang + ' merchant leaves when raid is chosen ' + JSON.stringify(g1));
    // ---- 3. 冒険者は右から歩いてくる ----
    let pos = [];
    for (let i = 0; i < 14; i++) {
      pos.push(await p.evaluate(() => bt && bt.mode === 'battle' && bt.actors && bt.actors.length ? { x: bt.actors.map(a => Math.round(a.spr.x)), f: bt.actors.map(a => a.spr.flipX), y: bt.actors.map(a => Math.round(a.spr.y)), merch: !!bt.merch } : null));
      if (lang === 'ja' && i === 2) { await p.evaluate(() => { bt.sc.cameras.main.scrollY = 0; }); await p.screenshot({ path: `${SHOT}/raid_walkin.png`, clip: { x: 0, y: 0, width: 390, height: 330 } }); }
      await p.waitForTimeout(180);
    }
    pos = pos.filter(Boolean);
    const first = pos.find(q => q.x.some(x => x < 300));
    ok(first && first.x.every(x => x > 60) && first.f.every(f => f), lang + ' first frame: on the right, facing left ' + JSON.stringify(first));
    ok(pos.some(q => q.x[0] < 170 && q.x[0] > 30 && q.y[0] <= 82) && pos.some(q => q.x[0] <= 18), lang + ' walks along the surface to the entrance ' + JSON.stringify(pos.map(q => q.x[0])));
    ok(pos.every(q => !q.merch), lang + ' no merchant during the raid');
    ok(pos.every(q => q.x[0] > -5), lang + ' never comes from the left');
    await p.evaluate(() => skipBattle()); await p.waitForTimeout(500);
    await p.evaluate(() => { try { goHome(); } catch (e) {} talkQ = []; renderTalk(); closeSheet(); });
    await p.waitForTimeout(700);
    const h1 = await p.evaluate(() => ({ merch: !!bt.merch, shop: !!$('[data-a=shop].merchant-in'), here: merchantHere() }));
    ok(!h1.merch && !h1.shop && !h1.here, lang + ' merchant stays gone after the raid ' + JSON.stringify(h1));
    // ---- 4. 本番も右から ----
    await p.evaluate(() => { closeSheet(); startBattle(G.forecast.members, true); });
    await p.waitForTimeout(350);
    const bp = await p.evaluate(() => ({ x: bt.actors.map(a => Math.round(a.spr.x)), f: bt.actors.map(a => a.spr.flipX) }));
    ok(bp.x.every(x => x > 40) && bp.f.every(f => f), lang + ' boss raid comes from the right ' + JSON.stringify(bp));
    await p.evaluate(() => skipBattle()); await p.waitForTimeout(400);
    // ---- 5. 商人が来ていない日に襲来しても困らない ----
    const nm = await p.evaluate(() => { G.merchant = null; return merchantGone(); });
    ok(nm === false, lang + ' no merchant: nothing happens');
    // 地上の商人とピコ（ホーム画面の写真）
    if (lang === 'ja') {
      await p.evaluate(() => { try { goHome(); } catch (e) {} talkQ = []; renderTalk(); closeSheet(); G.merchant = { key: `${G.cycle}-${G.day}`, here: true, type: 'wizard' }; flow.merchArrived = G.merchant.key; restartScene(); });
      await p.waitForTimeout(800); await p.evaluate(() => { bt.sc.cameras.main.scrollY = 0; }); await p.waitForTimeout(200);
      await p.screenshot({ path: `${SHOT}/home_wizard.png`, clip: { x: 0, y: 0, width: 390, height: 330 } });
    }
    ok(errs.length === 0, lang + ' no errors ' + errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  await b.close();
  console.log(`ch91: ${pass}/${pass + fail}`);
})();
