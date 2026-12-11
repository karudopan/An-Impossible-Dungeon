# ch79 才能の書：画面側
import sys, re
P = sys.argv[1] if len(sys.argv) > 1 else '/home/user/An-Impossible-Dungeon/prototype/index.html'
s = open(P, encoding='utf8').read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a[:90], s.count(a)); s = s.replace(a, b)
def cut_line(start):
    global s
    i = s.index(start); j = s.index('\n', i); s = s[:i] + s[j + 1:]
# タグ
i = s.index("const talTag = it =>"); j = s.index('\n', i)
s = s[:i] + "// ch79: 使っている才能の書の札（特性のピンクの札と並ぶ水色の札）\nconst talTag = it => (it.book && E.bookDef(it.book) ? ` <span class=\"tal\">${E.bookDef(it.book).name}</span>` : '');" + s[j:]
rep("// ch78: 罠のダメージ（才能「鋭い仕掛け」などを含む）", "// ch78/79: 罠のダメージ（才能の書「鋭い仕掛け」などを含む）")
# ホームの印をやめる
rep("${talCount() ? `<i class=\"tal-dot\">${talCount()}</i>` : ''}", "", 2)
cut_line("const talCount = () =>")
# 強化画面の案内をやめる
cut_line("  const tp = G.items.filter(E.talPending);")
cut_line("  const talNote = tp.length ?")
rep("    ${head}${talNote}", "    ${head}")
# はじめての知らせをやめる
cut_line("  // ch78: はじめて才能を選べるようになったら知らせる")
cut_line("  if (!G.talHint && G.items.some(E.talPending))")
# 結果画面：開花 → 書のドロップ
rep(" + (it && E.talPending(it) ? (EN ? ' A Talent blossomed!' : '才能が開花！') : '')", "")
rep("    ${set.stones ? (EN ? `<div class=\"note good stone-got\">", "    ${bookNote(set)}${set.stones ? (EN ? `<div class=\"note good stone-got\">", 2)
# 詳細の欄と使う画面
rep("${talSec(it)}", "${bookSec(it)}", 2)
a = s.index("// ch78: 才能の欄（Lv3・6・10で1つずつ選ぶ）"); b = s.index("// 持っている魔王の呪文（本番の戦闘中に使える）")
s = s[:a] + r'''// ch79: 才能の書（詳細画面の欄・使う画面・手持ちの一覧・撃退で落としたとき）
const bkIco = () => '<i class="bk-ico" aria-hidden="true"></i>';
const clsName = c => (E.CLASSES[c] || {}).name || '';
const fitBooks = it => Object.keys(E.booksOf(G)).filter(k => E.bookFits(it, k) && it.book !== k);
function bookSec(it) {
  const k = it.book, B = k && E.bookDef(k), fits = it.sleep ? [] : fitBooks(it), own = E.bookCount(G);
  const off = !k ? '' : flow.bookOff === it.id
    ? `<button class="pb red" data-a="bookOff" data-id="${it.id}"><span>${EN ? 'Remove (the book is lost)' : '外す（書はなくなる）'}</span></button>`
    : `<button class="pb" data-a="bookOffAsk" data-id="${it.id}"><span>${EN ? 'Remove' : '外す'}</span></button>`;
  const use = fits.length ? `<button class="pb gold" data-a="bookOpen" data-id="${it.id}"><span>${k ? (EN ? 'Switch' : '付け替える') : (EN ? 'Use a Talent Book' : '才能の書を使う')} <small class="num">${fits.length}</small></span></button>` : '';
  const body = B ? `<p class="bk-now"><b>${bkIco()}${E.bookName(k)}</b>${B.desc}</p>`
    : `<p class="sub">${own ? (EN ? (fits.length ? 'You have Talent Books it can use.' : 'None of your books suit this one.') : (fits.length ? '使える才能の書を持っている。' : '持っている書は、この子には使えない。')) : (EN ? 'Adventurers you repel sometimes drop Talent Books (3 per class).' : '撃退した冒険者がときどき落とす（職業ごとに3種類）。')}</p>`;
  return `<div class="it-sec tal"><h4>${EN ? 'Talent Book' : '才能の書'}</h4>${body}${use || off ? `<div class="bk-acts">${use}${off}</div>` : ''}</div>`;
}
function openBooks(id) { if (sheetFn !== bookSheet) flow.bookBack = sheetFn; flow.bookId = id; openSheet(bookSheet); }
function bookSheet() {
  const it = E.getItem(G, flow.bookId);
  const back = `<button class="pb wide" data-a="bookBack"><span>${ui('back')}${EN ? 'Back' : '戻る'}</span></button>`;
  if (!it) return `<h2>${EN ? 'Talent Books' : '才能の書'}</h2>${back}`;
  const d = itemDef(it), own = E.booksOf(G), ks = Object.keys(own);
  const ok = ks.filter(k => E.bookFits(it, k) && it.book !== k), ng = ks.filter(k => !ok.includes(k));
  const card = (k, on) => { const B = E.bookDef(k); return `<button class="tal-card ${on ? '' : 'off'}" ${on ? `data-a="bookPick" data-k="${k}"` : 'disabled'}><b>${bkIco()}${E.bookName(k)} <small class="num">×${own[k]}</small></b><span>${B.desc}</span><small class="bk-src">${EN ? `Dropped by ${clsName(E.BOOKS[k].cls)} · for ${E.BOOKS[k].kind === 'trap' ? 'traps' : 'monsters'}` : `${clsName(E.BOOKS[k].cls)}が落とす・${E.BOOKS[k].kind === 'trap' ? '罠' : 'モンスター'}用`}${on ? '' : (EN ? ' · can\'t use on this one' : '・この子には使えない')}</small></button>`; };
  const now = it.book ? `<p class="note">${EN ? `Using a new book replaces "${E.bookName(it.book)}" (it will be lost).` : `新しい書を使うと、今の「${E.bookName(it.book)}」はなくなる。`}</p>` : '';
  return `<h2>${EN ? 'Use a Talent Book' : '才能の書を使う'}</h2>
    <div class="tal-hero">${ico(itemKey(it), 'l')}<div><b>${stars(d.rank)} ${d.name} <span class="lv">Lv${it.lv}</span></b><small>${EN ? '1 book per monster/trap. You can remove it anytime, but the book is lost.' : 'モンスター・罠1つに1冊。いつでも外せるが、使った書は戻らない。'}</small></div></div>
    ${now}<div class="tal-cards">${ok.map(k => card(k, true)).join('') || `<p class="sub">${EN ? 'No book this one can use.' : 'この子に使える書がない。'}</p>`}${ng.map(k => card(k, false)).join('')}</div>
    ${back}`;
}
function bookBlock() {
  const own = E.booksOf(G), ks = Object.keys(own);
  if (!ks.length) return '';
  return `<h3>${EN ? 'Talent Books' : '才能の書'} <span class="sub num">${E.bookCount(G)}</span></h3><div class="list">${ks.map(k => `<div class="row bk-row">${bkIco()}<div class="row-main"><b>${E.bookName(k)} <span class="num lv">×${own[k]}</span> <span class="tag">${E.BOOKS[k].kind === 'trap' ? (EN ? 'Traps' : '罠用') : (EN ? 'Monsters' : 'モンスター用')}</span></b><span>${E.bookDef(k).desc}</span></div></div>`).join('')}</div><p class="sub">${EN ? 'Use them from a monster\'s or trap\'s details.' : 'モンスター・罠の詳細画面から使う。'}</p>`;
}
const bookNote = set => (set && set.book ? `<div class="note good bk-got">${bkIco()}<span>${EN ? `The ${clsName(set.book.cls)} dropped a Talent Book: <b>${E.bookName(set.book.k)}</b>!` : `${clsName(set.book.cls)}が才能の書「<b>${E.bookName(set.book.k)}</b>」を落とした！`}<small>${E.bookDef(set.book.k).desc}（${E.BOOKS[set.book.k].kind === 'trap' ? (EN ? 'for traps' : '罠用') : (EN ? 'for monsters' : 'モンスター用')}）</small></span></div>` : '');
''' + s[b:]
# 手持ちタブの下に書の一覧
rep("    }).join('') || (EN ? '<p class=\"sub\">Everything is placed.</p>' : '<p class=\"sub\">すべて配置済み。</p>')}</div>`;",
    "    }).join('') || (EN ? '<p class=\"sub\">Everything is placed.</p>' : '<p class=\"sub\">すべて配置済み。</p>')}</div>` + bookBlock();")
# 操作
a = s.index("    case 'talOpen':"); b = s.index('\n', s.index("    case 'talPick':"))
s = s[:a] + r'''    case 'bookOpen': flow.bookOff = null; openBooks(+el.dataset.id); break;
    case 'bookBack': { const b = flow.bookBack; flow.bookBack = null; if (b) openSheet(b); else closeSheet(); break; }
    case 'bookPick': { const it = E.getItem(G, flow.bookId), k = el.dataset.k; if (it && E.useBook(G, it.id, k)) { SFX.play('levelup'); refreshHome(); toast(EN ? `${itemDef(it).name} learned "${E.bookDef(k).name}"!` : `${itemDef(it).name}が「${E.bookDef(k).name}」を身につけた！`); const b = flow.bookBack; flow.bookBack = null; if (b) openSheet(b); else closeSheet(); } break; }
    case 'bookOffAsk': flow.bookOff = +el.dataset.id; renderSheet(); break;
    case 'bookOff': { const it = E.getItem(G, +el.dataset.id); flow.bookOff = null; if (it && E.removeBook(G, it.id)) { refreshHome(); renderSheet(); toast(EN ? 'Removed the Talent Book.' : '才能の書を外した（書はなくなった）'); } break; }''' + s[b:]
# 遊び方
a = s.index("    <h3>Talents</h3>"); b = s.index("    <h3>Rank</h3>")
s = s[:a] + r'''    <h3>Talent Books</h3>
    <p>When you repel adventurers, a defeated one sometimes drops a <span class="tal">Talent Book</span> (${Math.round(E.BOOK_DROP.raid * 100)}% per repelled raid, ${Math.round(E.BOOK_DROP.boss * 100)}% per Boss Raid). Each class has 3 books, some for monsters and some for traps. Use 1 book per monster or trap from its details. A book boosts something <span class="lv">at a cost</span> elsewhere, so the same kind can play a different role. You can remove it anytime, but a used book is lost. Legacy items don't keep their book.</p>
    <details class="fold"><summary>All Talent Books (${Object.keys(E.BOOKS).length})</summary>
      <div class="trait-list">${Object.entries(E.BOOK_CLS).map(([c, ks]) => `<div><b>${E.CLASSES[c].name}</b></div>` + ks.map(k => `<div><span class="tal">${E.bookDef(k).name}</span> ${E.BOOKS[k].kind === 'trap' ? '(Trap) ' : ''}${E.bookDef(k).desc}</div>`).join('')).join('')}</div></details>
''' + s[b:]
a = s.index("    <h3>才能</h3>"); b = s.index("    <h3>ランク</h3>")
s = s[:a] + r'''    <h3>才能の書</h3>
    <p>冒険者を撃退すると、倒した冒険者がときどき<span class="tal">才能の書</span>を落とす（襲来の撃退で${Math.round(E.BOOK_DROP.raid * 100)}%・本番で${Math.round(E.BOOK_DROP.boss * 100)}%）。書は職業ごとに3種類あり、モンスター用と罠用がある。モンスター・罠の詳細画面から1つに1冊使える。書は何かを伸ばす<span class="lv">代わりに何かが下がる</span>ので、同じ種類でも違う役割に育てられる。いつでも外せるが、使った書は戻らない。引き継ぎでは書は残らない。</p>
    <details class="fold"><summary>才能の書の一覧（${Object.keys(E.BOOKS).length}種）</summary>
      <div class="trait-list">${Object.entries(E.BOOK_CLS).map(([c, ks]) => `<div><b>${E.CLASSES[c].name}</b></div>` + ks.map(k => `<div><span class="tal">${E.bookDef(k).name}</span> ${E.BOOKS[k].kind === 'trap' ? '（罠）' : ''}${E.bookDef(k).desc}</div>`).join('')).join('')}</div></details>
''' + s[b:]
# CSS
a = s.index("/* ch78 才能 */")
rep("/* ch78 才能 */", "/* ch78/79 才能の書 */")
for cls in [".tag.tal-new", ".up i.tal-dot", ".pb.sq.up { position: relative; }", ".tal-note {", ".tal-note b", ".tal-go {", ".tal-go .pb", ".tal-list {", ".tal-list li {", ".tal-list li b", ".tal-btn"]:
    i = s.index(cls, a); j = s.index('\n', i); s = s[:i] + s[j + 1:]
rep(".tal-card:active { transform: translateY(2px); }", r""".tal-card:active { transform: translateY(2px); }
.tal-card.off { opacity: .45; cursor: default; }
.tal-card.off:active { transform: none; }
.tal-card .bk-src { font-size: 11px; color: #8fa8c0; }
.tal-card b small { font-size: 12px; color: var(--silver); }
.bk-ico { display: inline-block; width: 12px; height: 14px; margin: 0 6px -2px 0; background: linear-gradient(90deg, #2b6f86 0 3px, #4fb4d0 3px 10px, #e8f4f8 10px); box-shadow: 0 0 0 2px var(--ink), inset 0 -2px 0 #1b4656; vertical-align: baseline; flex: none; }
.bk-row .bk-ico { width: 18px; height: 22px; margin: 0 4px; align-self: center; }
.bk-now { margin: 0; font-size: 13px; line-height: 1.5; }
.bk-now b { display: block; font-weight: 400; color: #b8f0ff; font-size: 14px; }
.bk-acts { display: flex; gap: 8px; margin-top: 8px; flex-wrap: wrap; }
.bk-acts .pb { flex: 1; }
.bk-got small { display: block; font-size: 12px; color: var(--silver); }""")
open(P, 'w', encoding='utf8').write(s)
print('ok')
