# ch78 才能：画面側
import sys
P = sys.argv[1] if len(sys.argv) > 1 else '/home/user/An-Impossible-Dungeon/prototype/index.html'
s = open(P, encoding='utf8').read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a[:90], s.count(a)); s = s.replace(a, b)

# エンジン：自動配置の強さにも才能のダメージを入れる
rep("const trapValue = it => { const T = TRAPS[it.type], d = trapDmg(it.type, it.lv);", "const trapValue = it => { const T = trapDefOf(it), d = trapDmg(it.type, it.lv) * (1 + (T.dmgUp || 0));")

# 罠のダメージ表示は才能込み
rep("function itemDef(it) { return it.kind === 'trap' ? E.TRAPS[it.type] : E.MONSTERS[it.type]; }",
    "function itemDef(it) { return it.kind === 'trap' ? E.TRAPS[it.type] : E.MONSTERS[it.type]; }\n// ch78: 罠のダメージ（才能「鋭い仕掛け」などを含む）\nconst tDmg = (it, lv = it.lv) => E.trapDmgIt({ ...it, lv });")
n0 = s.count("E.trapDmg(it.type, it.lv + 1)"); s = s.replace("E.trapDmg(it.type, it.lv + 1)", "tDmg(it, it.lv + 1)")
n1 = s.count("E.trapDmg(it.type, it.lv)"); s = s.replace("E.trapDmg(it.type, it.lv)", "tDmg(it)")
n2 = s.count("E.trapDmg(x.type, x.lv)"); s = s.replace("E.trapDmg(x.type, x.lv)", "tDmg(x)")
n3 = s.count("E.trapDmg(cmpWith.type, cmpWith.lv)"); s = s.replace("E.trapDmg(cmpWith.type, cmpWith.lv)", "tDmg(cmpWith)")
print('dmg repl', n0, n1, n2, n3)
rep("${d.undetectable ? (EN ? 'Can\\'t detect' : '見破られない')", "${E.trapDefOf(it).undetectable ? (EN ? 'Can\\'t detect' : '見破られない')", 2)

# 一覧のタグ：特性＋才能＋「才能！」
rep("const traitTag = it => (it.kind === 'mon' && E.traitOf(it).name ? ` <span class=\"trait\">${E.traitOf(it).name}</span>` : '');",
    """const talTag = it => (it.tal || []).filter(Boolean).map(k => ` <span class="tal">${(E.talentDef(it, k) || {}).name}</span>`).join('') + (E.talPending(it) ? ` <span class="tag tal-new">${EN ? 'Talent!' : '才能！'}</span>` : '');
const traitTag = it => (it.kind === 'mon' && E.traitOf(it).name ? ` <span class="trait">${E.traitOf(it).name}</span>` : '') + talTag(it);""")

# ホームの強化ボタン：才能を選べるものがあれば印
rep("""<button class="pb sq up" data-a="upgrade" aria-label="Upgrade">${ico('i_up', 'm')}</button>""",
    """<button class="pb sq up" data-a="upgrade" aria-label="Upgrade">${ico('i_up', 'm')}${talCount() ? `<i class="tal-dot">${talCount()}</i>` : ''}</button>""")
rep("""<button class="pb sq up" data-a="upgrade" aria-label="強化">${ico('i_up', 'm')}</button>""",
    """<button class="pb sq up" data-a="upgrade" aria-label="強化">${ico('i_up', 'm')}${talCount() ? `<i class="tal-dot">${talCount()}</i>` : ''}</button>""")
rep("function homeTop() {", "const talCount = () => G.items.filter(E.talPending).length;\nfunction homeTop() {")

# 強化画面：選べる才能があれば上に案内
rep("""  return `<h2>${ico('i_up', 'm')}${EN ? 'Upgrade' : '強化'}</h2>
    ${head}""", """  const tp = G.items.filter(E.talPending);
  const talNote = tp.length ? `<div class="tal-note"><b>${EN ? `${tp.length} can learn a Talent!` : `${tp.length}つが才能を選べる！`}</b><div class="tal-go">${tp.slice(0, 6).map(it => `<button class="pb gold" data-a="talOpen" data-id="${it.id}">${ico(itemKey(it))}<span>${itemDef(it).name}</span></button>`).join('')}</div></div>` : '';
  return `<h2>${ico('i_up', 'm')}${EN ? 'Upgrade' : '強化'}</h2>
    ${head}${talNote}""")

# 詳細画面：才能の欄
TALSEC = """${talSec(it)}
    <div class="it-where">${where}</div>"""
rep("""    <div class="it-where">${where}</div>""", TALSEC, 2)
rep("// 持っている魔王の呪文（本番の戦闘中に使える）", r"""// ch78: 才能の欄（Lv3・6・10で1つずつ選ぶ）
function talSec(it) {
  const have = (it.tal || []).filter(Boolean), nx = E.TAL_LV.find(l => l > it.lv), pend = E.talPending(it);
  const lis = have.map(k => { const t = E.talentDef(it, k) || {}; return `<li><b>${t.name}</b>${t.desc}</li>`; }).join('');
  const foot = pend ? `<button class="pb gold wide tal-btn" data-a="talOpen" data-id="${it.id}"><span>${EN ? `Choose a Talent (Lv${E.TAL_LV[(it.tal || []).length]})` : `才能を選ぶ（Lv${E.TAL_LV[(it.tal || []).length]}）`}</span></button>`
    : nx ? `<p class="sub">${EN ? `Next Talent at Lv${nx}` : `次の才能はLv${nx}で選べる`}</p>` : '';
  const intro = have.length ? '' : `<p class="sub">${EN ? 'At Lv3, Lv6 and Lv10, pick 1 of 3 Talents to shape how it grows.' : 'Lv3・Lv6・Lv10で、3つの候補から1つ才能を選んで育て方を決められる。'}</p>`;
  return `<div class="it-sec tal"><h4>${EN ? 'Talents' : '才能'} <span class="num">${have.length}/${E.TAL_LV.length}</span></h4>${lis ? `<ul class="tal-list">${lis}</ul>` : ''}${intro}${foot}</div>`;
}
function openTalent(id) { if (sheetFn !== talentSheet) flow.talBack = sheetFn; flow.talId = id; openSheet(talentSheet); }
function talentSheet() {
  const it = E.getItem(G, flow.talId), o = it && E.talentOffer(it);
  const back = `<button class="pb wide" data-a="talBack"><span>${ui('back')}${EN ? 'Later' : 'あとで'}</span></button>`;
  if (!o) return `<h2>${EN ? 'Talents' : '才能'}</h2><p class="sub">${EN ? 'No Talent to choose right now.' : 'いま選べる才能はない。'}</p>${back}`;
  const d = itemDef(it), have = (it.tal || []).filter(Boolean);
  const cards = o.ids.map(k => { const t = E.talentDef(it, k); return `<button class="tal-card" data-a="talPick" data-k="${k}"><b>${t.name}</b><span>${t.desc}</span></button>`; }).join('')
    || `<p class="sub">${EN ? 'Nothing left to learn.' : 'もう覚えられる才能がない。'}</p>`;
  const now = [it.kind === 'mon' && E.traitOf(it).name ? `<span class="trait">${E.traitOf(it).name}</span>` : '', ...have.map(k => `<span class="tal">${E.talentDef(it, k).name}</span>`)].filter(Boolean).join(' ');
  return `<h2>${EN ? 'Choose a Talent' : '才能を選ぶ'}</h2>
    <div class="tal-hero">${ico(itemKey(it), 'l')}<div><b>${stars(d.rank)} ${d.name} <span class="lv">Lv${it.lv}</span></b><small>${EN ? `Lv${o.lv} Talent · pick 1 of ${o.ids.length}` : `Lv${o.lv}の才能・${o.ids.length}つから1つ`}</small>${now ? `<div class="tal-now">${now}</div>` : ''}</div></div>
    <div class="tal-cards">${cards}</div>
    <p class="sub">${EN ? 'Once chosen it can\'t be changed. The choices stay the same until you pick.' : '一度選ぶと変えられない。候補は選ぶまで変わらない。'}</p>
    ${back}`;
}
// 持っている魔王の呪文（本番の戦闘中に使える）""")

# 操作
rep("    case 'sellAsk': flow.sellAsk = +el.dataset.id; renderSheet(); break;",
    """    case 'sellAsk': flow.sellAsk = +el.dataset.id; renderSheet(); break;
    case 'talOpen': openTalent(+el.dataset.id); break;
    case 'talBack': { const b = flow.talBack; flow.talBack = null; if (b) openSheet(b); else closeSheet(); break; }
    case 'talPick': { const it = E.getItem(G, flow.talId); if (it && E.chooseTalent(it, el.dataset.k)) { SFX.play('levelup'); E.save && E.save(G); refreshHome(); toast(EN ? `${itemDef(it).name} learned "${E.talentDef(it, el.dataset.k).name}"!` : `${itemDef(it).name}が才能「${E.talentDef(it, el.dataset.k).name}」を身につけた！`); const b = flow.talBack; flow.talBack = null; if (b) openSheet(b); else closeSheet(); } break; }""")

# 結果画面：才能が開花
rep("const ups = set.exp.filter(e => e.ups > 0).map(e => { const it = E.getItem(G, e.id); return (EN ? `${itemDef(it).name} reached Lv${e.lv}!` : `${itemDef(it).name}がLv${e.lv}に上がった！`); });",
    "const ups = set.exp.filter(e => e.ups > 0).map(e => { const it = E.getItem(G, e.id); return (EN ? `${itemDef(it).name} reached Lv${e.lv}!` : `${itemDef(it).name}がLv${e.lv}に上がった！`) + (it && E.talPending(it) ? (EN ? ' A Talent blossomed!' : '才能が開花！') : ''); });")

# CSS
rep(".it-sec.trait { box-shadow: 0 0 0 2px var(--rim), inset 3px 0 0 #d9a3bf; }", """.it-sec.trait { box-shadow: 0 0 0 2px var(--rim), inset 3px 0 0 #d9a3bf; }
/* ch78 才能 */
.tal { font-size: 11px; padding: 0 5px; color: #b8f0ff; background: #12303c; box-shadow: inset 0 0 0 1px #4fb4d0; white-space: nowrap; }
.tag.tal-new { color: var(--ink); background: #ffd75e; box-shadow: none; animation: badge 1.4s ease-in-out infinite; }
.up i.tal-dot { position: absolute; right: -4px; top: -6px; font-style: normal; font-size: 11px; background: #ffd75e; color: var(--ink); padding: 0 4px; box-shadow: 0 0 0 2px var(--ink); animation: badge 1.4s ease-in-out infinite; }
.pb.sq.up { position: relative; }
.it-sec.tal { box-shadow: 0 0 0 2px var(--rim), inset 3px 0 0 #4fb4d0; }
.tal-list { margin: 2px 0 4px; padding: 0; list-style: none; font-size: 13px; line-height: 1.45; }
.tal-list li { margin: 2px 0; }
.tal-list li b { color: #b8f0ff; font-weight: 400; margin-right: 6px; }
.tal-btn { margin-top: 6px; }
.tal-hero { display: flex; gap: 12px; align-items: center; margin: 4px 2px 12px; padding: 8px 10px; background: #1a1d30; box-shadow: 0 0 0 2px var(--rim); }
.tal-hero b { display: block; font-weight: 400; }
.tal-hero small { color: var(--silver); font-size: 12px; }
.tal-now { margin-top: 4px; display: flex; flex-wrap: wrap; gap: 4px; }
.tal-cards { display: flex; flex-direction: column; gap: 10px; margin: 0 2px 10px; }
.tal-card { display: flex; flex-direction: column; gap: 3px; text-align: left; padding: 12px 14px; font: inherit; color: var(--white); background: linear-gradient(#1f3446, #152434); border: 0; box-shadow: 0 0 0 2px var(--ink), inset 0 0 0 2px #4fb4d0, inset 0 -4px 0 #0c1824; cursor: pointer; }
.tal-card b { font-weight: 400; font-size: 16px; color: #b8f0ff; }
.tal-card span { font-size: 13px; line-height: 1.45; color: var(--silver); }
.tal-card:active { transform: translateY(2px); }
.tal-note { margin: 8px 2px 4px; padding: 8px 10px; background: #2a2410; box-shadow: 0 0 0 2px var(--rim), inset 3px 0 0 #ffd75e; }
.tal-note b { font-weight: 400; color: #ffd75e; font-size: 13px; }
.tal-go { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 6px; }
.tal-go .pb { display: inline-flex; align-items: center; gap: 4px; padding: 2px 8px 2px 4px; font-size: 12px; }""")
open(P, 'w', encoding='utf8').write(s)
print('ok')
