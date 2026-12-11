// ch89 のテスト：説明文の見直し（短く・分かりやすく）と、詳細画面・図鑑の「用語」欄
// node ch89_test.js [index.html]   （scratchpad から実行：ph/package/dist/phaser.min.js を使う）
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html';
const SHOT = process.env.SHOT || 'tour89';
fs.mkdirSync(SHOT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const html = fs.readFileSync(FILE, 'utf8');
// ---- 説明文（エンジンのデータ）----
const BAD_JA = ['（攻撃を受けるたびに追加ダメージ）', '（部屋に入るたびダメージ）', '1重ねずつ減る', '（1重ねにつき反撃-10%）', '（1重ねにつき受けるダメージ+10%）',
  '（2回で凍りつ', '（モンスターに殴られるまで', '重ねるずつ', 'を刺すを刺す', 'たびにに', 'オーラ：', '一気に与える', '重ねた数ごと', '動かされた相手', '1つにつき+', '（重ねるごとに+20%）', 'クリア出来'];
const BAD_EN = ['(extra damage whenever hit)', '(damage on entering each room)', '(counterattack -10% per stack)', '(+10% damage taken per stack)', '(freezes solid after 2', '(no counterattacks until', 'Aura:'];
for (const lang of ['ja', 'en']) {
  const E = new Function('localStorage', html.slice(html.indexOf('// ENGINE START'), html.indexOf('// ENGINE END')) + '\nreturn Engine;')({ getItem: () => lang });
  const L = s => lang + ' ' + s;
  const all = [];
  for (const [k, d] of Object.entries(E.TRAPS)) all.push(['trap ' + k, d.desc]);
  for (const [k, d] of Object.entries(E.MONSTERS)) all.push(['mon ' + k, d.desc]);
  for (const [k, d] of Object.entries(E.TRAITS)) all.push(['trait ' + k, d.desc]);
  for (const k of Object.keys(E.BOOKS)) all.push(['book ' + k, E.bookDef(k).desc]);
  for (const [k, d] of Object.entries(E.CLASSES)) all.push(['class ' + k, d.desc]);
  for (const [k, d] of Object.entries(E.ROOMS)) all.push(['room ' + k, d.desc]);
  for (const [k, d] of Object.entries(E.SPELLS)) all.push(['spell ' + k, d.desc]);
  ok(all.length > 480, L('collected descs ' + all.length));
  const bad = all.filter(([, d]) => typeof d !== 'string' || !d || /undefined|NaN/.test(d) || (lang === 'ja' ? BAD_JA : BAD_EN).some(b => d.includes(b)));
  ok(bad.length === 0, L('no old/broken phrasing: ' + bad.slice(0, 5).map(x => x.join(' = ')).join(' / ')));
  if (lang === 'ja') {
    // 「〜の相手に1.6倍」は「〜の相手に1.6倍のダメージ」
    const noDmg = all.filter(([, d]) => /相手に\d(?:\.\d)?倍(?!のダメージ|、)/.test(d));
    ok(noDmg.length === 0, L('every "×N vs" says damage: ' + noDmg.slice(0, 3).map(x => x.join(' = ')).join(' / ')));
    const sp = [...Object.values(E.TRAPS), ...Object.values(E.MONSTERS)].map(d => d.desc.replace(/（得意：.+）$/, '').length);
    const avg = sp.reduce((a, b) => a + b, 0) / sp.length;
    ok(avg < 40, L('species effect text is short (avg ' + avg.toFixed(1) + ' chars, was 42.4)'));
    ok(Math.max(...sp) <= 95, L('longest species effect ' + Math.max(...sp)));
  }
}
// ---- 画面 ----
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
    await p.click('[data-a=tNew]'); await p.waitForTimeout(300);
    await p.evaluate(() => { talkQ = []; renderTalk(); closeSheet(); TUT.on = false; clearInterval(TUT.timer); $('#tut-root').innerHTML = ''; const m = loadMeta(); m.tips = {}; TIPS.forEach(t => { m.tips[t.id] = 1; }); saveMeta(m); });
    // 全部の罠・モンスターの詳細画面：変な文字がなく、状態異常が出てくるなら用語欄がある
    const det = await p.evaluate(() => {
      const out = { n: 0, bad: [], noGloss: [], gl: 0 };
      const ST = /毒|やけど|出血|弱体|もろ|凍|眠|Poison|Burn|Bleed|Weak|Brittle|Chill|Frozen|[Ss]leep/;
      for (const kind of ['trap', 'mon']) for (const type of Object.keys(kind === 'mon' ? E.MONSTERS : E.TRAPS)) {
        const it = { id: G.nextId++, kind, type, lv: 3, exp: 0, trait: kind === 'mon' ? 'venom' : null }; G.items.push(it);
        flow.detailId = it.id; openSheet(itemSheet);
        const root = document.querySelector('#sheet-root'), txt = root.innerText, eff = (root.querySelector('.it-sec p') || {}).innerText || '';
        out.n++; if (/undefined|NaN|\$\{/.test(txt)) out.bad.push(type);
        const gl = root.querySelector('.it-sec.gloss'); if (gl) out.gl++;
        if (ST.test(eff + ' ' + E.traitOf(it).desc) && !gl) out.noGloss.push(type);
        G.items.pop(); closeSheet();
      }
      return out;
    });
    ok(det.n > 220 && det.bad.length === 0, lang + ' all detail sheets render cleanly ' + det.n + ' ' + det.bad.slice(0, 5));
    ok(det.noGloss.length === 0 && det.gl > 180, lang + ' terms box shown whenever an ailment is mentioned ' + det.gl + ' ' + det.noGloss.slice(0, 5));
    // 例：毒の罠（毒の用語）と、凍えさせるモンスター
    const one = await p.evaluate(() => {
      const it = { id: G.nextId++, kind: 'mon', type: 'arachne', lv: 5, exp: 0, trait: 'shatter' }; G.items.push(it);
      flow.detailId = it.id; openSheet(itemSheet);
      const g = document.querySelector('#sheet-root .it-sec.gloss');
      return { id: it.id, gloss: g ? g.innerText : '' };
    });
    ok(lang === 'ja' ? /毒：/.test(one.gloss) && /弱体：/.test(one.gloss) && /凍え：/.test(one.gloss) && /反撃：/.test(one.gloss) : /Poison:/.test(one.gloss) && /Weak:/.test(one.gloss) && /Chill:/.test(one.gloss), lang + ' terms box lists poison/weak/chill ' + one.gloss.replace(/\n/g, ' / '));
    ok(lang === 'ja' ? /反撃-12%/.test(one.gloss) : /-12%/.test(one.gloss), lang + ' weak value from the engine (12%, old text said 10%)');
    await p.evaluate(() => { const s = document.querySelector('#sheet-root .sheet, #sheet-root'); });
    await p.screenshot({ path: `${SHOT}/${lang}_detail.png` });
    await p.evaluate(() => { const g = document.querySelector('#sheet-root .it-sec.gloss'); if (g) g.scrollIntoView({ block: 'end' }); });
    await p.waitForTimeout(200); await p.screenshot({ path: `${SHOT}/${lang}_detail_terms.png` });
    await p.evaluate(() => { G.items.pop(); closeSheet(); });
    // 図鑑：見つけた種類の詳細に用語欄
    const zk = await p.evaluate(() => {
      const m = zkMeta(); m.seen['trap:frozenlake'] = 1; m.zkv['trap:frozenlake'] = 1; saveMeta(m); flow.zkKind = 'trap'; flow.zkSel = 'frozenlake'; openSheet(zukanSheet);
      const g = document.querySelector('#sheet-root .it-sec.gloss'); return { gloss: g ? g.innerText : '', txt: document.querySelector('#sheet-root').innerText };
    });
    ok(/凍え|Chill/.test(zk.gloss) && !/undefined/.test(zk.txt), lang + ' compendium shows terms ' + zk.gloss.replace(/\n/g, ' / '));
    await p.screenshot({ path: `${SHOT}/${lang}_zukan.png` });
    await p.evaluate(() => { flow.zkSel = null; closeSheet(); });
    // 遊び方：古い数（イベント11種類・部屋カード34種）や長い列挙がない
    const help = await p.evaluate(() => { openSheet(helpSheet); return document.querySelector('#sheet-root').innerText; });
    ok(!/undefined|NaN/.test(help), lang + ' help renders');
    const stale = help.match(lang === 'ja' ? /11種類|34種|151〜241日目|落雷・崩落/ : /There are 11 kinds|deck of 34|151–241|Lightning, Collapse/);
    ok(!stale, lang + ' help: stale counts and long lists removed ' + (stale ? stale[0] : ''));
    ok(lang === 'ja' ? /3つまで/.test(help) && /反撃-12%/.test(help) : /up to 3/.test(help), lang + ' help: stacks explained with engine values');
    await p.screenshot({ path: `${SHOT}/${lang}_help.png` });
    await p.evaluate(() => closeSheet());
    ok(errs.length === 0, lang + ' no page errors ' + errs.slice(0, 3).join(' / '));
    await ctx.close();
  }
  await b.close();
  console.log(`ch89: ${pass} passed, ${fail} failed`);
  process.exit(fail ? 1 : 0);
})();
