# ch79 才能の書：職業ごとに3冊、撃退で落とす。1つに1冊・いつでも外せる（書はなくなる）
import sys
P = sys.argv[1] if len(sys.argv) > 1 else '/home/user/An-Impossible-Dungeon/prototype/index.html'
s = open(P, encoding='utf8').read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a[:90], s.count(a)); s = s.replace(a, b)
J = lambda en, ja: f"(EN ? '{en}' : '{ja}')"
def tt(k, en, ja, den, dja, add, ok=None):
    o = f"    {k}: {{ name: {J(en, ja)}, desc: {J(den, dja)}, add: {add}"
    if ok: o += f", ok: {ok}"
    return o + " },\n"
# 見出し
a = s.index('  // ---- ch78 才能'); b = s.index('  // 罠の性能（才能を足したもの）', a)
blk = s[a:b]
i0 = blk.index('  const TRAP_TAL = {')
blk = ("  // ---- ch79 才能の書（ch78 の「Lv3・6・10で選ぶ才能」から変更）----\n"
       "  //   冒険者の職業ごとに3冊。撃退すると、倒した冒険者がときどき落とす。モンスター・罠1つに1冊まで使え、詳細画面でいつでも外せる（使った書は戻らない）。\n"
       "  //   書の中身は「何かを伸ばす代わりに何かが下がる」才能（このゲームは数字の上乗せに敏感なので、強さを足すのではなく働き方を変える）。\n"
       "  // 罠の才能（罠の性能に足す。dmgUp はダメージの増減、spotUp は盗賊に見破られる確率の増減）\n") + blk[i0:]
blk = blk.replace(", ok: T => !T.undetectable && !T.spotUp }", ", ok: T => !T.undetectable }")
for g in (" g: 'coat',", " g: 'claw',"): blk = blk.replace(g, '')
# 罠に2つ足す
NT = [('seal', 'Healing Seal', '癒やし封じ', 'Hits weaken Priest healing. Damage -15%.', '当たると僧侶の回復を弱める。ダメージ-15%', '{ healcut: true, dmgUp: -0.15 }', 'T => !T.healcut'),
      ('spin', 'Scrambler', '攪乱の仕掛け', 'Hits scramble the adventurers\\\' order. Damage -20%.', '当たると冒険者の並びをばらばらにする。ダメージ-20%', '{ shuffle: true, dmgUp: -0.2 }', 'T => !T.swap && !T.pull && !T.shuffle')]
j = blk.index('  };\n  // モンスターの才能')
blk = blk[:j] + ''.join(tt(*t) for t in NT) + blk[j:]
NM = [('hush', 'Stealth Arts', '隠密の心得', 'Thieves can\\\'t detect traps in this room. Attack -25%.', 'この部屋の罠が盗賊に見破られない・攻撃-25%', '{ stealth: true, atk: -0.25 }'),
      ('shield', 'Shield Arts', '盾の心得', 'Halves the first counterattack\\\'s damage. Attack -10%.', '最初の反撃のダメージ半分・攻撃-10%', '{ guard: true, atk: -0.1 }'),
      ('song', 'Sleep Song', '眠りの歌', 'On meeting, puts 1 adventurer to sleep. Attack -20%.', '出会った瞬間、1人を眠らせる・攻撃-20%', '{ lullaby: true, atk: -0.2 }'),
      ('tale', 'Storyteller', '語り部', 'All monsters gain +20% EXP. Attack -15%.', 'ダンジョン全体で、モンスターの得る経験値+20%・攻撃-15%', '{ mentor: true, atk: -0.15 }'),
      ('eye', 'Appraiser', '目利き', 'Gold from winning battles +20%. Attack -15%.', '戦いに勝つと、お金+20%・攻撃-15%', '{ collector: true, atk: -0.15 }'),
      ('trade', 'Merchant Spirit', '商魂', 'Winning battles earns more gold per adventurer it defeats. Attack -10%.', '戦いに勝つと、倒した数に応じてお金が増える・攻撃-10%', '{ greedy: true, atk: -0.1 }'),
      ('plate', 'Heavy Armor', '重装', 'HP +20%, takes 15% less damage. Attack -25%.', 'HP+20%・受けるダメージ-15%・攻撃-25%', '{ hp: 0.2, armor: 0.15, atk: -0.25 }'),
      ('fever', 'Exaltation', '高揚', 'Attack +15% every turn. HP -20%.', 'ターンごとに攻撃+15%・HP-20%', '{ frenzy: true, hp: -0.2 }'),
      ('brew', 'Poison Brew', '毒の調合', 'Deals 4 turns of Poison at once to poisoned targets (Poison is used up). Attack -15%.', '毒の相手には毒4回分を一気に与える（毒は消える）・攻撃-15%', '{ detonate: true, atk: -0.15 }'),
      ('veil', 'Bewitching Dance', '惑わしの舞', 'On meeting, scrambles the adventurers\\\' order. Attack -15%.', '出会った瞬間、冒険者の並びをばらばらにする・攻撃-15%', '{ jumble: true, atk: -0.15 }'),
      ('bind', 'Binding Dance', '金縛りの舞', 'Blocks the adventurers\\\' first counterattack. HP -15%.', '冒険者の最初の反撃を封じる・HP-15%', '{ stare: true, hp: -0.15 }'),
      ('palm', 'Palm Strike', '掌底', 'Knocks its target to the back of the line. Attack -15%.', '攻撃した相手を最後尾へ吹き飛ばす・攻撃-15%', '{ knock: true, atk: -0.15 }'),
      ('fate', 'Thread of Fate', '運命の糸', 'On meeting, drags the last adventurer to the front. Attack -15%.', '出会った瞬間、最後尾の冒険者を先頭へ引きずり出す・攻撃-15%', '{ drag: true, atk: -0.15 }'),
      ('pact', 'Undying Pact', '不死の契約', 'Rises once after being defeated. HP -30%.', '倒されても1度だけ起き上がる・HP-30%', '{ set: { revive: true }, hp: -0.3 }'),
      ('fume', 'Miasma Cloak', '瘴気の衣', 'On meeting, gives everyone 2 Poison. Attack -20%.', '出会った瞬間、全員に毒を2重ね・攻撃-20%', '{ miasma: true, atk: -0.2 }'),
      ('rite', 'Dark Rite', '闇の儀式', 'Ailments stack ×2 in this room. Attack -30%.', 'この部屋では状態異常が2倍重なる・攻撃-30%', '{ amp: true, atk: -0.3 }'),
      ('dawn', 'Awakening Light', '覚醒の光', 'Once below half HP, recovers 40% once. Attack -10%.', 'HPが半分を切ると1度だけ40%回復・攻撃-10%', '{ mend: true, atk: -0.1 }'),
      ('pyre', 'Inferno Blade', '業火の剣', 'Deals 4 turns of Burn at once to burning targets (Burn is used up). Attack -15%.', 'やけどの相手にはやけど4回分を一気に与える（やけどは消える）・攻撃-15%', '{ ignite: true, atk: -0.15 }'),
      ('rime', 'Frozen Aura', '凍てつく覇気', 'On meeting, chills everyone. Attack -20%.', '出会った瞬間、全員を凍えさせる・攻撃-20%', '{ frost: true, atk: -0.2 }')]
j = blk.rindex('  };\n')
blk = blk[:j] + ''.join(tt(*t) for t in NM) + blk[j:]
blk += r'''  // 職業ごとの3冊（書の中身は上の才能。罠用とモンスター用がある）
  const BOOK_CLS = {
    warrior: ['brawn', 'stout', 'sharp'], thief: ['hidden', 'rear', 'hush'], mage: ['powder', 'frost', 'fclaw'], priest: ['regrow', 'tenac', 'seal'],
    hero: ['axe', 'finisher', 'reap'], archer: ['vital', 'stalk', 'duel'], paladin: ['shell', 'shield', 'gate'], ninja: ['agile', 'lurk', 'barbs'],
    bard: ['dust', 'song', 'tale'], merchant: ['study', 'eye', 'trade'], knight: ['spikes', 'heavy', 'plate'], berserker: ['rage', 'flurry', 'fever'],
    herbalist: ['venom', 'ptooth', 'brew'], dancer: ['veil', 'spin', 'bind'], monk: ['crush', 'palm', 'wounded'], sage: ['cclaw', 'hexmark', 'acid'],
    sapper: ['depth', 'crowd', 'trapwise'], samurai: ['quick', 'fresh', 'bclaw'], seer: ['glare', 'fate', 'torment'], maou: ['leech', 'sadist', 'grudge'],
    blackknight: ['pact', 'snare', 'point'], darkmage: ['ifang', 'fume', 'rite'], ahero: ['dawn', 'pyre', 'rime'],
  };
  const BOOKS = {};
  for (const cls in BOOK_CLS) for (const k of BOOK_CLS[cls]) BOOKS[k] = { cls, kind: TRAP_TAL[k] ? 'trap' : 'mon' };
  const bookDef = k => TRAP_TAL[k] || MON_TAL[k];
  const bookName = k => (bookDef(k) ? (EN ? `Book of ${bookDef(k).name}` : `${bookDef(k).name}の書`) : '');
  const talOf = it => (it && it.book && BOOKS[it.book] ? [it.book] : []);
  // 撃退したとき、倒した冒険者の誰かが書を落とす確率
  const BOOK_DROP = { raid: 0.12, boss: 0.5 };
'''
s = s[:a] + blk + s[b:]
# trapDefOf / traitMix は書を見る
rep("    if (!it.tal || !it.tal.length) return T0;\n    const T = { ...T0 };\n    for (const k of it.tal) {",
    "    const tal = talOf(it);\n    if (!tal.length) return T0;\n    const T = { ...T0 };\n    for (const k of tal) {")
rep("const list = [TRAITS[it.trait], ...((it.tal || []).map(k => MON_TAL[k] && MON_TAL[k].add))].filter(Boolean);",
    "const list = [TRAITS[it.trait], ...talOf(it).map(k => MON_TAL[k] && MON_TAL[k].add)].filter(Boolean);")
# 選ぶ仕組み → 書の仕組み
a = s.index("  const talSlots = it => TAL_LV"); b = s.index("  // 生まれつき持てる能力（特性と同じ効果）")
s = s[:a] + r'''  // この書をこの子に使えるか（罠用・モンスター用、もう持っている働き・合わない組み合わせは使えない）
  function bookFits(it, k) {
    const B = BOOKS[k];
    if (!it || !B || B.kind !== it.kind) return false;
    if (it.kind === 'trap') { const ok = TRAP_TAL[k].ok; return !ok || ok(TRAPS[it.type]); }
    const M = MONSTERS[it.type], X = TRAITS[it.trait] || {}, inn = innateOf(M), t = MON_TAL[k].add;
    for (const f in t) {
      if (f === 'set') { for (const g in t.set) if (g === 'ai' ? (M.ai === t.set.ai || M.ai === 'all' || (X.set && X.set.ai)) : (M[g] || (X.set && X.set[g]))) return false; }
      else if (f === 'hp' || f === 'atk') continue;
      else if (f === 'hits') { if (X.hits || (M.hits || 1) > 1) return false; }
      else if (X[f] || inn[f] || (typeof t[f] === 'boolean' && M[f])) return false;
    }
    if ((X.atk || 0) + (t.atk || 0) < -0.6 || (X.hp || 0) + (t.hp || 0) < -0.4) return false;
    return true;
  }
  const booksOf = s => s.books || (s.books = {});
  const bookCount = s => Object.values(s.books || {}).reduce((a, n) => a + n, 0);
  function addBook(s, k, n = 1) { if (!BOOKS[k]) return false; const b = booksOf(s); b[k] = (b[k] || 0) + n; return true; }
  // 使う（今の書があれば、それはなくなる）
  function useBook(s, id, k) {
    const it = getItem(s, id), b = booksOf(s);
    if (!it || it.sleep || !(b[k] > 0) || !bookFits(it, k) || it.book === k) return false;
    it.book = k; b[k]--; if (!b[k]) delete b[k];
    return true;
  }
  // 外す（書は戻らない）
  function removeBook(s, id) { const it = getItem(s, id); if (!it || !it.book) return false; delete it.book; return true; }
  // 撃退したとき：倒れた冒険者のだれかが、その職業の3冊のうち1冊を落とすことがある
  function dropBook(s, res, isBoss, rng) {
    if (res.breached) return null;
    const r = rng || Math.random;
    if (r() >= BOOK_DROP[isBoss ? 'boss' : 'raid']) return null;
    const fallen = (res.party || []).filter(a => a.hp <= 0 && BOOK_CLS[a.cls]);
    if (!fallen.length) return null;
    const a = fallen[Math.floor(r() * fallen.length)], ks = BOOK_CLS[a.cls], k = ks[Math.floor(r() * ks.length)];
    addBook(s, k);
    return { k, cls: a.cls };
  }
  // 自動で使う（自動プレイ用）：持っている書を、使える子（書なし・Lvが高い順、配置中を優先）に
  function autoBooks(s, rng) {
    let n = 0;
    for (const k of Object.keys(booksOf(s))) while (s.books[k] > 0) {
      const c = s.items.filter(it => !it.book && !it.sleep && bookFits(it, k)).sort((x, y) => (roomOf(s, y.id) >= 0) - (roomOf(s, x.id) >= 0) || y.lv - x.lv)[0];
      if (!c || !useBook(s, c.id, k)) break; n++;
    }
    return n;
  }
''' + s[b:]
# 撃退のドロップ
rep("    return { gold, exp, stones };\n  }", "    const book = dropBook(s, res, isBoss, rng);\n    return { gold, exp, stones, book };\n  }")
rep("TAL_LV, TRAP_TAL, MON_TAL, trapDefOf, trapDmgIt, traitMix, talSlots, talPending, talentDef, talentPool, talentOffer, chooseTalent, autoTalents,",
    "TRAP_TAL, MON_TAL, BOOK_CLS, BOOKS, BOOK_DROP, bookDef, bookName, talOf, trapDefOf, trapDmgIt, traitMix, bookFits, booksOf, bookCount, addBook, useBook, removeBook, dropBook, autoBooks,")
open(P, 'w', encoding='utf8').write(s)
print('ok')
