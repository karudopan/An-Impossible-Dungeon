// ch90 のテスト：冒険者図鑑・冒険者風のピコ・探索先の背景と同じ描き方の地上
// node ch90_test.js [index.html]   （scratchpad から実行：ph/package/dist/phaser.min.js を使う）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const SHOT = process.env.SHOT || 'tour90';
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
    // ---- 1. 地上の絵（11枚）とピコ ----
    const sf = await p.evaluate(() => ({ keys: Object.keys(SURF_IMG), pix: Object.entries(SURF_PIX).map(([k, v]) => [k, v.w, v.h]), map: [1, 5, 9, 10, 12, 'calm', 'boss'].map(surfKey), pico: [SPR16.pico0, SPR16.pico1] }));
    ok(sf.keys.join() === '1,2,3,4,5,6,7,8,9,10,calm', lang + ' 11 surface pictures ' + sf.keys);
    ok(sf.pix.length === 11 && sf.pix.every(([, w, h]) => w === 180 && h === 90), lang + ' decoded 180x90 ' + JSON.stringify(sf.pix.slice(0, 2)));
    ok(sf.map.join() === '1,5,9,10,10,calm,10', lang + ' surfKey ' + sf.map);
    ok(sf.pico.every(r => r.length === 16 && r.every(x => x.length === 16)), lang + ' pico is 16x16 like adventurers');
    ok(sf.pico[0].join() !== sf.pico[1].join(), lang + ' pico has 2 frames');
    await p.click('[data-a=tNew]'); await p.waitForTimeout(400);
    await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); TUT.on = false; clearInterval(TUT.timer); $('#tut-root').innerHTML = ''; const m = loadMeta(); m.tips = {}; TIPS.forEach(t => { m.tips[t.id] = 1; }); saveMeta(m); });
    const surf = [];
    for (const d of [1, 4, 7, 9, 10]) {
      await p.evaluate(d => { E.cycDay = () => d; restartScene(); }, d);
      await p.waitForTimeout(600);
      surf.push(await p.evaluate(d => {
        const src = bt.sc.textures.get('world').getSourceImage(), c = src.getContext ? src : null, k = surfKey(d), S = SURF_PIX[k];
        const x = c.getContext('2d').getImageData(0, 0, 180, 90).data;
        let same = 0, n = 0;
        for (let y = 0; y < 60; y++) for (let xx = 40; xx < 180; xx++) { const i = (y * 180 + xx) * 4; n++; if (x[i] === S.d[i] && x[i + 1] === S.d[i + 1] && x[i + 2] === S.d[i + 2]) same++; }
        const pico = bt.sc.children.list.find(o => o.texture && (o.texture.key === 'pico0' || o.texture.key === 'pico1'));
        return { d, k, same: same / n, miss: drawWorld.miss, pico: pico ? [pico.x, pico.y, pico.width, pico.height] : null };
      }, d));
      await p.evaluate(() => { bt.sc.cameras.main.scrollY = 0; }); await p.waitForTimeout(250);
      if (lang === 'ja') await p.screenshot({ path: `${SHOT}/top_${d}.png`, clip: { x: 0, y: 0, width: 390, height: 330 } });
    }
    surf.forEach(s => ok(s.same > 0.99 && !s.miss, lang + ' world uses surface picture ' + JSON.stringify(s)));
    surf.forEach(s => ok(s.pico && s.pico[2] === 16 && s.pico[3] === 16 && s.pico[0] === 56, lang + ' pico on surface ' + JSON.stringify(s.pico)));
    // 地上の絵がまだないとき（読みこみ前）は、前の描き方で描ける
    const fb = await p.evaluate(() => { window.__keep = Object.assign({}, SURF_PIX); for (const k in SURF_PIX) delete SURF_PIX[k]; let err = null; try { restartScene(); } catch (e) { err = e.message; } return { err }; });
    await p.waitForTimeout(500);
    const fb2 = await p.evaluate(() => ({ miss: drawWorld.miss, has: bt.sc.textures.exists('world') }));
    ok(!fb.err && fb2.has && fb2.miss, lang + ' fallback drawing without picture ' + JSON.stringify([fb, fb2]));
    await p.evaluate(() => { Object.assign(SURF_PIX, window.__keep); restartScene(); talkQ = []; renderTalk(); closeSheet(); });
    await p.waitForTimeout(500);
    // ---- 2. 遊び方：職業の一覧がなくなり、冒険者図鑑への案内がある ----
    await p.evaluate(() => { openSheet(helpSheet); });
    await p.waitForTimeout(200);
    const help = await p.evaluate(() => ({ t: document.querySelector('.sheet').innerText, h3: [...document.querySelectorAll('.sheet h3')].map(h => h.innerText), html: document.querySelector('.sheet').innerHTML }));
    ok(!help.h3.some(h => /冒険者の職業|Adventurer Classes/.test(h)), lang + ' no class heading in help ' + help.h3.join('|'));
    ok(!/（\d+周目から）|\(from cycle \d+\)/.test(help.t), lang + ' no class list lines in help');
    ok(!help.html.includes('trait-list" style="margin:0"'), lang + ' class list block removed');
    ok(lang === 'ja' ? help.t.includes('冒険者図鑑') : help.t.includes('Adventurer Records'), lang + ' help points to adventurer records');
    ok(/性質|Traits/.test(help.t), lang + ' party traits fold kept');
    // ---- 3. 冒険者図鑑：はじめは全部影。戦うと載る ----
    await p.evaluate(() => { closeSheet(); const m = loadMeta(); delete m.adv; delete m.advLv; delete m.advv; m.runs = 0; saveMeta(m); try { localStorage.setItem('impossible-dungeon-best', JSON.stringify({ cycle: 0, beaten: 0 })); } catch (e) {} });
    const c0 = await p.evaluate(() => advCount());
    ok(c0.all === Object.keys(await p.evaluate(() => E.CLASSES)).length && c0.all >= 38, lang + ' all classes counted ' + JSON.stringify(c0));
    ok(c0.seen === 0, lang + ' new player has met none ' + JSON.stringify(c0));
    await p.evaluate(() => { openSheet(menuSheet); });
    await p.waitForTimeout(200);
    ok(await p.evaluate(() => !!document.querySelector('.sheet [data-a=zukan][data-v=adv]')), lang + ' menu has adventurer records');
    await p.click('.sheet [data-a=zukan][data-v=adv]'); await p.waitForTimeout(250);
    const z0 = await p.evaluate(() => ({ tabs: [...document.querySelectorAll('.sheet .zk-tabs .tab')].map(t => t.dataset.v), on: (document.querySelector('.sheet .zk-tabs .tab.on') || {}).dataset, secs: document.querySelectorAll('.sheet .zk-sec').length, tiles: document.querySelectorAll('.sheet .zk2').length, no: document.querySelectorAll('.sheet .zk2.no').length }));
    ok(z0.tabs.join() === 'mon,trap,adv' && z0.on && z0.on.v === 'adv', lang + ' three tabs ' + JSON.stringify(z0.tabs));
    ok(z0.secs === 3 && z0.tiles >= 38, lang + ' 3 groups, all tiles ' + JSON.stringify(z0));
    await p.screenshot({ path: `${SHOT}/${lang}_adv_empty.png` });
    // 襲来で戦う
    const met = await p.evaluate(() => { closeSheet(); const sp = [{ cls: 'warrior', lv: 3 }, { cls: 'knight', lv: 7 }, { cls: 'knight', lv: 9 }]; startBattle(sp, false); return advMeta(); });
    await p.waitForTimeout(500);
    ok(met.adv.warrior === 1 && met.adv.knight === 2 && met.advLv.knight === 9, lang + ' met recorded ' + JSON.stringify([met.adv, met.advLv]));
    ok(!met.advv.knight, lang + ' new until viewed');
    await p.evaluate(() => { skipBattle(); });
    await p.waitForTimeout(400);
    await p.evaluate(() => { try { goHome(); } catch (e) {} talkQ = []; renderTalk(); closeSheet(); flow.zkKind = 'adv'; flow.zkSel = null; openSheet(zukanSheet); });
    await p.waitForTimeout(300);
    const z1 = await p.evaluate(() => { const t = [...document.querySelectorAll('.sheet .zk2')].filter(x => !x.classList.contains('no')); return { open: t.map(x => x.dataset.v), fresh: t.filter(x => x.querySelector('.zk2-new')).map(x => x.dataset.v), dot: (document.querySelector('.sheet .zk-tabs .tab.on .zk-dot') || {}).innerText }; });
    ok(z1.open.includes('warrior') && z1.open.includes('knight'), lang + ' tiles open after battle ' + z1.open);
    ok(z1.fresh.includes('knight') && z1.dot >= 1, lang + ' NEW badge ' + JSON.stringify(z1));
    await p.screenshot({ path: `${SHOT}/${lang}_adv_list.png` });
    await p.click('.sheet .zk2[data-v=knight]'); await p.waitForTimeout(250);
    const d1 = await p.evaluate(() => { const s = document.querySelector('.sheet'); return { t: s.innerText, imgs: s.querySelectorAll('.zk-hero img').length, anim: s.querySelector('.zk-hero').classList.contains('anim'), rows: s.querySelectorAll('.zk-tb tr').length, gloss: !!s.querySelector('.it-sec.gloss'), viewed: advMeta().advv.knight, desc: E.CLASSES.knight.desc, name: E.CLASSES.knight.name }; });
    ok(d1.t.includes(d1.name) && d1.t.includes(d1.desc), lang + ' detail shows name and desc');
    ok(d1.imgs === 2 && d1.anim, lang + ' detail 2-frame sprite');
    ok(d1.rows === 4, lang + ' stats table Lv1/10/30');
    ok(lang === 'ja' ? /5周目（41日目）から/.test(d1.t) && /2回/.test(d1.t) && /Lv9/.test(d1.t) : /From cycle 5 \(day 41\)/.test(d1.t) && /Lv9/.test(d1.t), lang + ' appearance, times met, highest Lv');
    ok(d1.viewed === 1, lang + ' viewing clears NEW');
    ok(!/undefined|NaN|\$\{/.test(d1.t), lang + ' no broken text');
    await p.screenshot({ path: `${SHOT}/${lang}_adv_detail.png` });
    // 用語欄（状態異常が出てくる職業）
    const gl = await p.evaluate(() => { const m = advMeta(); m.adv.hexer = 1; saveMeta(m); flow.zkSel = 'hexer'; renderSheet(); const s = document.querySelector('.sheet'); return { gloss: !!s.querySelector('.it-sec.gloss'), desc: E.CLASSES.hexer.desc }; });
    ok(gl.gloss === /弱体|もろ|毒|Weak|Brittle|Poison|恐怖|Terror|怯/.test(gl.desc) || gl.gloss, lang + ' glossary for hexer ' + gl.desc);
    // 前後の移動・未遭遇の詳細
    const nav = await p.evaluate(() => { flow.zkSel = 'knight'; renderSheet(); document.querySelector('.sheet .zk-nav [data-a=zkSel]:last-child').click(); const a = flow.zkSel; const t = document.querySelector('.sheet').innerText; return { a, t, ok: a in advMeta().adv }; });
    ok(nav.a && nav.a !== 'knight', lang + ' next button ' + nav.a);
    if (!nav.ok) ok(/？？？|\?\?\?/.test(nav.t) && /まだ出会っていない|Not met yet/.test(nav.t), lang + ' unknown detail hides name');
    // 本番（魔王軍）も載る
    await p.evaluate(() => { closeSheet(); startBattle([{ cls: 'blackknight', lv: 60 }, { cls: 'darkmage', lv: 60 }], true); });
    await p.waitForTimeout(400);
    const bm = await p.evaluate(() => { skipBattle(); const m = advMeta(); return [m.adv.blackknight, m.adv.darkmage]; });
    ok(bm[0] === 1 && bm[1] === 1, lang + ' boss foes recorded ' + bm);
    await p.waitForTimeout(300);
    await p.evaluate(() => { try { goHome(); } catch (e) {} talkQ = []; renderTalk(); closeSheet(); flow.zkKind = 'adv'; flow.zkSel = 'darkmage'; openSheet(zukanSheet); });
    await p.waitForTimeout(250);
    const d2 = await p.evaluate(() => document.querySelector('.sheet').innerText);
    ok(lang === 'ja' ? d2.includes('110〜190日目の本番') : d2.includes('Boss Raids on days 110–190'), lang + ' boss appearance text');
    await p.screenshot({ path: `${SHOT}/${lang}_adv_boss.png` });
    // ---- 4. 前のセーブ：もう出会っているはずの職業が載る ----
    const bf = await p.evaluate(() => { const m = loadMeta(); delete m.adv; delete m.advLv; delete m.advv; m.runs = 4; saveMeta(m); localStorage.setItem('impossible-dungeon-best', JSON.stringify({ cycle: 12, beaten: 11 })); const a = advMeta(); return { adv: a.adv, c: advCount() }; });
    ok('warrior' in bf.adv && 'priest' in bf.adv && 'knight' in bf.adv && 'tamer' in bf.adv === false || 'tamer' in bf.adv === (19 <= 12), lang + ' backfill humans ' + Object.keys(bf.adv));
    ok('hero' in bf.adv && 'blackknight' in bf.adv && !('maou' in bf.adv) && !('ahero' in bf.adv) && !('lsword' in bf.adv), lang + ' backfill bosses ' + Object.keys(bf.adv));
    ok(bf.adv.warrior === 0 && bf.c.fresh === 0, lang + ' backfill count unknown, not NEW');
    // タイトルの図鑑から
    await p.evaluate(() => { closeSheet(); flow.titlePanel = 'zk'; flow.zkKind = 'adv'; flow.zkSel = null; showTitle(); });
    await p.waitForTimeout(300);
    const tz = await p.evaluate(() => { const r = document.querySelector('#title-root .title-panel'); return r ? { n: r.querySelectorAll('.zk2').length, tabs: r.querySelectorAll('.zk-tabs .tab').length } : null; });
    ok(tz && tz.n >= 38 && tz.tabs === 3, lang + ' title panel adventurer records ' + JSON.stringify(tz));
    ok(errs.length === 0, lang + ' no errors ' + errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  await b.close();
  console.log(`ch90: ${pass}/${pass + fail}`);
})();
