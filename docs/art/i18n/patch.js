// 英語化の手直し（文の組み立てなど、機械的に置き換えられない所）
const fs = require('fs');
const f = process.argv[2]; let h = fs.readFileSync(f, 'utf8');
const rep = (a, b, n = 1) => { const c = h.split(a).length - 1; if (c !== n) throw new Error(`count ${c} != ${n}: ${a.slice(0, 80)}`); h = h.split(a).join(b); };
// 戦闘ログの補足：「%」に名前を入れる
rep("map(([t, ns]) => `。${ns.join((EN ? ', ' : '・'))}${t}`).join('')",
  "map(([t, ns]) => EN ? '. ' + (t.includes('%') ? t.replace('%', ns.join(', ')) : ns.join(', ') + ' ' + t).replace(/^./, c => c.toUpperCase()) : `。${ns.join('・')}${t}`).join('')");
// 新種の説明：補足を得意の前に差し込む
rep("n.desc = b.desc.replace(/（得意：/, `。${note}（得意：`);\n    if (n.desc === b.desc) n.desc = b.desc + '。' + note;",
  "n.desc = EN ? b.desc.replace(/ \\(Best: /, ` ${note}. (Best: `) : b.desc.replace(/（得意：/, `。${note}（得意：`);\n    if (n.desc === b.desc) n.desc = EN ? b.desc + ' ' + note + '.' : b.desc + '。' + note;");
// 説明文を効果と得意に分ける（英語の形も）
rep("const m = /^(.*?)（得意：(.+)）$/.exec(d);", "const m = /^(.*?)（得意：(.+)）$/.exec(d) || /^(.*?) \\(Best: (.+)\\)$/.exec(d);");
rep("/仲間/.test(splitDesc(itemDef(it).desc)[1])", "/仲間|all(y|ies)/.test(splitDesc(itemDef(it).desc)[1])");
rep("Synergy (stronger together)", "Best With (stronger together)", 2);
rep("<p class=\"zk-good\">Synergy: ${good}</p>", "<p class=\"zk-good\">Best: ${good}</p>", 4);
// 状態異常
rep("凍: '凍結', 眠: (EN ? 'Sleep'", "凍: (EN ? 'Frozen' : '凍結'), 眠: (EN ? 'Sleep'");
rep("const stTok = st =>", "const ST_AB = { 乱: 'Dz', 毒: 'Ps', 火: 'Bn', 氷: 'Ch', 凍: 'Fz', 眠: 'Zz', 弱: 'Wk', 脆: 'Br', 血: 'Bl' };\nconst stTok = st =>");
rep("${n ? (EN ? ` ×${n}` : ` ${n}重ね`) : ''}\">${c}${n ? `<b>${n}</b>` : ''}</i>", "${n ? (EN ? ` ×${n}` : ` ${n}重ね`) : ''}\">${EN ? ST_AB[c] || c : c}${n ? `<b>${n}</b>` : ''}</i>");
// ページの題名
rep("const E = Engine;", "const E = Engine;\nif (EN) { document.title = 'An Impossible Dungeon'; document.documentElement.lang = 'en'; }");

// ---------- 言語選択・タイトルの音 ----------
const LANG_KEY = "'impossible-dungeon-lang'";
// CSS
rep(".title-foot { font-size: 10px;", `.title-logo.en small { letter-spacing: .2em; }
.title-logo.en .tl-big { font-size: clamp(34px, 10.4vw, 64px); letter-spacing: .04em; }
.title-logo.en .tl-xl { font-size: clamp(42px, 12.8vw, 78px); }
.title-logo.en .tl-rib { letter-spacing: .12em; padding-left: 24px; padding-right: 22px; }
.title-opts { position: absolute !important; top: calc(8px + env(safe-area-inset-top, 0px)); right: max(8px, env(safe-area-inset-right, 0px)); display: flex; gap: 6px; z-index: 3 !important; }
.title-opts .pb { padding: 5px 9px; font-size: 12px; background: rgba(38,43,68,.9); }
.title-opts .snd.off { color: #94b0c2; }
.title-opts .snd.ask { color: #ffcd75; animation: sndAsk 2.6s ease-in-out infinite; }
@keyframes sndAsk { 50% { box-shadow: inset 0 0 0 2px var(--ink), inset 0 0 0 4px var(--gold), 0 3px 0 var(--ink); } }
.lang-pick { position: fixed; inset: 0; z-index: 70; display: flex; align-items: center; justify-content: center; padding: 16px; background: rgba(7,8,26,.86); animation: fadeIn .4s both; }
.lang-pick .lp-box { width: min(340px, 100%); display: flex; flex-direction: column; gap: 12px; padding: 22px 18px; text-align: center; background: var(--ink); box-shadow: inset 0 0 0 2px #333c57, 0 0 0 2px #07081a; }
.lang-pick p { margin: 0 0 4px; font-size: 16px; color: var(--white); line-height: 1.5; }
.lang-pick p small { font-size: 13px; color: #94b0c2; }
.lang-pick .pb { font-size: 18px; padding: 14px 12px; }
.lang-pick.tap { cursor: pointer; background: rgba(7,8,26,.45); }
.lang-pick.tap p { font-size: 18px; letter-spacing: .16em; color: #ffcd75; animation: blinkSoft 2.4s ease-in-out infinite; }
@keyframes blinkSoft { 50% { opacity: .45; } }
@keyframes fadeIn { from { opacity: 0; } }
.title-foot { font-size: 10px;`);
// タイトルの右上：音と言語のボタン
rep('<div class="title" role="dialog" aria-label="Title">${art}', '<div class="title" role="dialog" aria-label="Title">${art}${titleOpts()}');
rep('<div class="title" role="dialog" aria-label="タイトル">${art}\n', '<div class="title" role="dialog" aria-label="タイトル">${art}${titleOpts()}\n');
rep("function showTitle() {", `function titleOpts() {
  const on = OPT.bgm !== false, ask = on && !BGM.unlocked;
  return \`<div class="title-opts"><button class="pb snd \${on ? '' : 'off'} \${ask ? 'ask' : ''}" data-a="tSound" aria-label="BGM">\${on ? '♪ ON' : '♪ OFF'}</button><button class="pb" data-a="tLang" lang="\${EN ? 'ja' : 'en'}">\${EN ? '日本語' : 'English'}</button></div>\`;
}
// 言語を切り替える（表の文字は読み込み時に作るので、ページを読み直す）
function setLang(l) { try { if (G) save(); localStorage.setItem(${LANG_KEY}, l); } catch (e) {} location.reload(); }
// 初めての起動：言語を選ぶ（このタップで音も鳴らせるようになる）
function langPick() {
  const d = document.createElement('div');
  d.className = 'lang-pick'; d.setAttribute('role', 'dialog');
  d.innerHTML = '<div class="lp-box"><p>言語を選んでください<br><small lang="en">Choose your language</small></p><button class="pb gold wide" data-lang="ja" lang="ja">日本語</button><button class="pb gold wide" data-lang="en" lang="en">English</button></div>';
  d.addEventListener('click', ev => {
    const b = ev.target.closest('[data-lang]'); if (!b) return;
    SFX.play('click');
    if (b.dataset.lang === 'en') { try { sessionStorage.setItem('impossible-dungeon-tap', '1'); } catch (e) {} setLang('en'); return; }
    try { localStorage.setItem(${LANG_KEY}, 'ja'); } catch (e) {}
    d.remove(); showTitle();
  });
  document.body.appendChild(d);
}
// 読み直した直後など：タップで始める（このタップで音が鳴る）
function tapStart() {
  const d = document.createElement('div');
  d.className = 'lang-pick tap';
  d.innerHTML = \`<p>\${EN ? 'TAP TO START' : 'タップしてはじめる'}</p>\`;
  d.addEventListener('click', () => { d.remove(); showTitle(); });
  document.body.appendChild(d);
}
function showTitle() {`);
// 音のボタン・言語のボタン
rep("    case 'tMeta': flow.titlePanel = 'meta'; showTitle(); break;", `    case 'tMeta': flow.titlePanel = 'meta'; showTitle(); break;
    case 'tSound': {
      // このタップで初めて音が出せるようになったときは、切り替えずに鳴らすだけ
      if (!(OPT.bgm !== false && Date.now() - BGM.unlockedAt < 700)) { OPT.bgm = OPT.bgm === false; saveOpt(); BGM.refreshVolume(); }
      syncBGM(); showTitle(); break;
    }
    case 'tLang': setLang(EN ? 'ja' : 'en'); break;`);
// BGM：鳴らせるようになった時刻・自動で鳴らす試み
rep("  let ac = null, master = null, cur = null, want = null, unlocked = false, timer = null;", "  let ac = null, master = null, cur = null, want = null, unlocked = false, timer = null, unlockedAt = 0;");
rep("    unlocked = true;\n    master = ac.createGain();", "    unlocked = true; unlockedAt = Date.now();\n    { const b = document.querySelector('.title-opts .snd'); if (b) b.classList.remove('ask'); }\n    master = ac.createGain();");
rep("    get on() { return OPT.bgm !== false; },", `    get on() { return OPT.bgm !== false; },
    get unlocked() { return unlocked; },
    get unlockedAt() { return unlockedAt; },
    // 前に遊んだことがあるなど、ブラウザが許せばタップなしで鳴らす
    tryAuto() { if (unlocked) return; const a = SFX.audio(); if (!a) return; if (a.state === 'running') unlock(); else a.addEventListener('statechange', () => { if (a.state === 'running') unlock(); }); },`);
// 設定に言語
rep("      ${tg('bgm',", `      <button class="pb place" data-a="tLang"><span><b>\${EN ? 'Language' : '言語 / Language'}</b></span><span class="sw on">\${EN ? 'English' : '日本語'}</span></button>
      \${tg('bgm',`, 2);
// 起動
rep("G = load();\nif (!G) { G = E.newGame(rng); save(); }", `const firstRun = (() => { try { return !localStorage.getItem(${LANG_KEY}) && !localStorage.getItem(SAVE_KEY) && !localStorage.getItem(META_KEY); } catch (e) { return false; } })();
G = load();
if (!G) { G = E.newGame(rng); save(); }`);
rep("goHome();\nshowTitle();\n</script>", `goHome();
showTitle();
{
  // 自動テスト（webdriver）では言語選択を出さない。?langpick で必ず出す
  const qs = location.search;
  let tap = false; try { tap = sessionStorage.getItem('impossible-dungeon-tap') === '1'; sessionStorage.removeItem('impossible-dungeon-tap'); } catch (e) {}
  let hasLang = true; try { hasLang = !!localStorage.getItem(${LANG_KEY}); } catch (e) {}
  if ((firstRun && !navigator.webdriver) || (/langpick/.test(qs) && !hasLang)) langPick();
  else if (tap) tapStart();
  else BGM.tryAuto();
}
</script>`);

// 強化のカテゴリ：英語の名前でも引けるように
rep("function metaBody() {", `if (EN) { const K = { '資金': 'Funds', '育成': 'Training', '探索と商人': 'Explore & Merchants', 'ダンジョン': 'Dungeon', '本番': 'Boss Raid', '100日の先へ': 'Beyond Day 100', '引き継ぎ': 'Legacy' }; for (const k in K) if (META_CAT[k]) { META_CAT[K[k]] = META_CAT[k]; delete META_CAT[k]; } }
function metaBody() {`);
rep("data-v=\"${c}\">${ico(META_CAT[c] ? META_CAT[c][0] : 'i_up', 'm')}<span>${c}</span>", "data-v=\"${c}\">${ico(META_CAT[c] ? META_CAT[c][0] : 'i_up', 'm')}<span>${c === '買える' && EN ? 'Affordable' : c}</span>", 2);

rep(".join('、')", ".join((EN ? ', ' : '、'))", 2);

fs.writeFileSync(f, h); console.log('patched');
