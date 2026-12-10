# ch72: 新しい冒険者10職をエンジンに入れる
P = '/home/user/An-Impossible-Dungeon/prototype/index.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:80])
    s = s.replace(old, new)

NEWC = r"""    // ch72: 新しい10職（from の周から現れる）
    merchant: { name: (EN ? 'Merchant' : '商人'), ch: '商', hp: [20, 5.5], atk: [2, 0.7], purse: 0.5, from: 3, desc: (EN ? 'Weak, but carries a fat purse: defeating one earns extra gold.' : '弱いが財布が重い。倒すとお金が多くもらえる') },
    knight: { name: (EN ? 'Knight' : '騎士'), ch: '騎', hp: [36, 9.5], atk: [3.5, 1.4], shield: 2, from: 5, desc: (EN ? 'Blocks the first 2 traps that hit them with a shield (no damage, no ailments).' : '自分に当たった罠を、最初の2回まで盾で防ぐ（ダメージも状態異常も受けない）') },
    berserker: { name: (EN ? 'Berserker' : '狂戦士'), ch: '狂', hp: [30, 8], atk: [5, 1.9], rage: 1.8, from: 7, desc: (EN ? 'Below half HP, their counterattack is ×1.8.' : 'HPが半分を切ると、反撃が1.8倍になる') },
    herbalist: { name: (EN ? 'Herbalist' : '薬師'), ch: '薬', hp: [22, 6], atk: [2, 0.8], cure: true, from: 8, desc: (EN ? 'On entering each room, cures Poison, Burn and Bleed on the most afflicted ally.' : '部屋に入るたび、いちばん重い仲間の毒・やけど・出血を治す') },
    dancer: { name: (EN ? 'Dancer' : '踊り子'), ch: '踊', hp: [20, 5], atk: [2.5, 1], grace: 0.15, from: 9, desc: (EN ? 'While alive, allies dodge monster attacks 15% of the time.' : '生きている間、仲間がモンスターの攻撃を15%の確率でかわす') },
    monk: { name: (EN ? 'Monk' : '武闘家'), ch: '武', hp: [28, 7.5], atk: [4, 1.5], reflect: 0.25, from: 11, desc: (EN ? 'Returns 25% of the damage a monster deals them (can\'t land the killing blow).' : 'モンスターから受けたダメージの25%を拳で返す（倒しきれない）') },
    sage: { name: (EN ? 'Sage' : '賢者'), ch: '賢', hp: [22, 6], atk: [4, 1.5], mend: [3, 1.2], from: 12, desc: (EN ? 'On entering each room, heals every ally a little.' : '部屋に入るたび、仲間全員を少しずつ回復する') },
    sapper: { name: (EN ? 'Sapper' : '工兵'), ch: '工', hp: [24, 6.5], atk: [3, 1.2], detect: 0.25, sap: true, from: 13, desc: (EN ? 'Detects traps, even undetectable ones and those in Fog Rooms or Treasure Hoards.' : '罠を見破る。見破られない罠や、霧の部屋・宝の山の罠も見破れる') },
    samurai: { name: (EN ? 'Samurai' : '侍'), ch: '侍', hp: [26, 7], atk: [5, 1.8], iai: 2.5, from: 14, desc: (EN ? 'Their first counterattack against each monster is ×2.5 (quick-draw).' : 'モンスターごとに、最初の反撃が2.5倍（居合斬り）') },
    seer: { name: (EN ? 'Seer' : '占い師'), ch: '占', hp: [18, 5], atk: [3, 1.2], foresee: true, from: 15, desc: (EN ? 'While awake, sees through monsters\' on-meeting tricks (drag, scramble, intimidate, lullaby, miasma, frost, scream, ambush, paralyzing gaze).' : '起きている間、モンスターの出会った瞬間の技（引きずり出し・かく乱・威圧・子守唄・瘴気・冷気・叫び声・不意打ち・金縛り）を見抜いて防ぐ') },
    // 200日目の魔王軍"""
rep("    // 200日目の魔王軍", NEWC)

rep("""      terror: c.terror || 0, selfheal: c.selfheal || 0, aura: c.aura || 0,
    };""", """      terror: c.terror || 0, selfheal: c.selfheal || 0, aura: c.aura || 0,
      // ch72 の職
      purse: c.purse || 0, shield: c.shield || 0, rage: c.rage || 0, cure: !!c.cure, grace: c.grace || 0, reflect: c.reflect || 0,
      mend: c.mend ? Math.round(c.mend[0] + c.mend[1] * lv) : 0, sap: !!c.sap, iai: c.iai || 0, foresee: !!c.foresee,
    };""")

rep("const ADV_ORDER = ['paladin', 'blackknight', 'ahero', 'hero', 'maou', 'warrior', 'ninja', 'thief', 'mage', 'darkmage', 'bard', 'archer', 'priest'];",
    "const ADV_ORDER = ['paladin', 'knight', 'blackknight', 'ahero', 'hero', 'maou', 'warrior', 'berserker', 'samurai', 'monk', 'ninja', 'thief', 'sapper', 'dancer', 'mage', 'darkmage', 'bard', 'archer', 'merchant', 'herbalist', 'sage', 'priest', 'seer'];")

# 倒した商人の財布
rep("const raidGoldOf = (s, res) => Math.round(raidReward(s.cycle) * 2 * res.defeated / Math.max(1, (res.party || []).length));",
    "const raidGoldOf = (s, res) => Math.round(raidReward(s.cycle) * 2 * res.defeated / Math.max(1, (res.party || []).length))\n    + (res.party || []).filter(a => a.purse && a.hp <= 0).reduce((t, a) => t + Math.round(raidReward(s.cycle) * a.purse), 0); // ch72: 倒した商人の財布")

# 騎士は「戦士を狙う」に入る
W = "a.cls === 'warrior' || a.cls === 'hero' || a.cls === 'paladin'"
rep(W, W + " || a.cls === 'knight'", 3)

# 薬師：部屋に入ったら、毒の回る前に治す
rep("""      sleepers = new Set(alive().filter(a => a.asleep > 0).map(a => a.id));
      const jailed""", """      sleepers = new Set(alive().filter(a => a.asleep > 0).map(a => a.id));
      // ch72: 薬師が、毒・やけど・出血のいちばん重い仲間を治す（毒が回る前）
      for (const hb of alive().filter(a => a.cure && !silenced && !sleepers.has(a.id) && !(a.frozen > 0))) {
        const dots = a => (a.poison || 0) + (a.burn || 0) + (a.bleed || 0), tgt = alive().reduce((m, a) => dots(a) > dots(m) ? a : m);
        if (!dots(tgt)) break;
        tgt.poison = 0; tgt.burn = 0; tgt.bleed = 0;
        ev('heal', (EN ? `${hb.name} treated ${tgt.name} with herbs. Poison, Burn and Bleed cured` : `${hb.name}が薬草で${tgt.name}を手当てした。毒・やけど・出血が治った`), r, null, { who: hb.id, healed: [tgt.id] });
      }
      const jailed""")

# 賢者：部屋に入ったら全員を少し回復
rep("      if (r > 0) priestHeal(r, null, !!RR.healHalf);\n",
    "      if (r > 0) priestHeal(r, null, !!RR.healHalf);\n      if (r > 0) sageHeal(r, !!RR.healHalf);\n")
rep("    let healCut = false;\n", """    let healCut = false;
    // ch72: 賢者は部屋に入るたび、仲間全員を少しずつ回復する
    const sageHeal = (room, chapel) => {
      if (silenced) return;
      for (const p of alive().filter(a => a.mend && !sleepers.has(a.id) && !(a.frozen > 0))) {
        const amt = Math.round(p.mend * (chapel ? 0.5 : 1) * (healCut ? 0.6 : 1) * (PT.has('devout') ? 1.5 : 1)), got = [];
        for (const a of alive()) { const h = Math.min(a.maxhp - a.hp, amt); if (h > 0) { a.hp += h; heals += h; got.push(a.id); } }
        if (got.length) ev('heal', (EN ? `${p.name}'s healing light! Everyone regained up to ${amt} HP` : `${p.name}の癒しの光！ 全員のHPが最大${amt}回復した`), room, null, { who: p.id, healed: got });
      }
    };
""")

# 工兵：見破られない罠も見破る（工兵がいないときの乱数の使い方は前と同じ）
rep("""          if (!T.undetectable && !RR.undetect && !RR.hoard && !RT.stealth && !baitHit) {
            const thief = alive().find(a => a.detect > 0 && !sleepers.has(a.id) && !(a.frozen > 0) && rng() < Math.min(0.95, a.detect * (T.bait ? 2.5 : 1)));""",
"""          const stealthy = T.undetectable || RR.undetect || RR.hoard || RT.stealth;
          if (!baitHit && (!stealthy || alive().some(a => a.sap))) {
            const thief = alive().find(a => a.detect > 0 && (!stealthy || a.sap) && !sleepers.has(a.id) && !(a.frozen > 0) && rng() < Math.min(0.95, a.detect * (T.bait ? 2.5 : 1)));""")

# 騎士の盾（罠）
rep("""            if (a.dodge && !sleepers.has(a.id) && !(a.frozen > 0) && rng() < a.dodge) { dodged.push(a.name); continue; }
            const base = T.percent""", """            if (a.dodge && !sleepers.has(a.id) && !(a.frozen > 0) && rng() < a.dodge) { dodged.push(a.name); continue; }
            if (a.shield > 0 && !sleepers.has(a.id) && !(a.frozen > 0)) { a.shield--; blocked.push(a.name); continue; } // ch72: 騎士の盾
            const base = T.percent""")
rep("const dead = [], fell = [], dodged = [], notes = [], got = [];\n          for (const a of targets) {",
    "const dead = [], fell = [], dodged = [], blocked = [], notes = [], got = [];\n          for (const a of targets) {")
rep("if (targets.some(a => !dodged.includes(a.name))) trapHits++;", "if (targets.some(a => !dodged.includes(a.name) && !blocked.includes(a.name))) trapHits++;")
rep("""(dodged.length ? (EN ? `. ${dodged.join((EN ? ', ' : '・'))} nimbly dodged` : `。${dodged.join((EN ? ', ' : '・'))}はひらりとかわした`) : '') + noteText(notes) + (T.healcut""",
    """(dodged.length ? (EN ? `. ${dodged.join((EN ? ', ' : '・'))} nimbly dodged` : `。${dodged.join((EN ? ', ' : '・'))}はひらりとかわした`) : '') + (blocked.length ? (EN ? `. ${blocked.join(', ')} blocked it with a shield` : `。${blocked.join('・')}は盾で防いだ`) : '') + noteText(notes) + (T.healcut""")

# 踊り子（かわす）と武闘家（返す）
rep("""            if (atk && a.dodge && !sleepers.has(a.id) && !(a.frozen > 0) && rng() < a.dodge) { dodges++; continue; }
            let dv = dmgv, extra = 0;""", """            if (atk && a.dodge && !sleepers.has(a.id) && !(a.frozen > 0) && rng() < a.dodge) { dodges++; continue; }
            if (atk && !sleepers.has(a.id) && !(a.frozen > 0) && party.some(x => x.grace && x.hp > 0) && rng() < party.find(x => x.grace && x.hp > 0).grace) { dodges++; continue; } // ch72: 踊り子
            let dv = dmgv, extra = 0;""")
rep("""            a.hp -= real; total += real;
            credit(key, nm, 'mon', real, a.hp <= 0);""", """            a.hp -= real; total += real;
            credit(key, nm, 'mon', real, a.hp <= 0);
            if (atk && a.reflect && real > 0 && mon.hp > 1) { const rd = Math.min(mon.hp - 1, Math.max(1, Math.round(real * a.reflect))); mon.hp -= rd; notes.push([(EN ? `% struck back for ${rd}` : `が拳で${rd}返した`), a.name]); } // ch72: 武闘家""")

# 占い師：出会った瞬間の技を見抜く
rep("""        // 出会った瞬間の特性
        if (boost > 0)""", """        // 出会った瞬間の特性
        // ch72: 起きている占い師がいると、出会った瞬間の技を見抜いて防ぐ
        const seer = alive().find(a => a.foresee && !sleepers.has(a.id) && !(a.frozen > 0));
        const fore = !!seer && !!((TT.drag && !noHold) || (TT.jumble && !noHold) || (TT.sticky && !noHold) || (TT.intimidate && !PT.has('fearless')) || (TT.lullaby && !noSleep) || (TT.miasma && !noDebuff) || (TT.frost && !noHold) || M.scream || M.surprise || (TT.stare && !noHold));
        if (fore) ev('trait', (EN ? `${seer.name} foresaw ${M.name}'s tricks! Its opening moves were stopped` : `${seer.name}は${M.name}の技を占いで見抜いた！ 出会った瞬間の技を防いだ`), r, mon, { who: seer.id });
        if (boost > 0)""")
for k in ['drag', 'jumble', 'sticky', 'lullaby', 'miasma', 'frost']:
    rep(f"        if (TT.{k} && ", f"        if (!fore && TT.{k} && ")
rep("        if (TT.intimidate && !PT.has('fearless')) ev(", "        if (!fore && TT.intimidate && !PT.has('fearless')) ev(")
rep("            if (TT.intimidate && !PT.has('fearless')) total =", "            if (!fore && TT.intimidate && !PT.has('fearless')) total =")
rep("        if (M.scream) {", "        if (M.scream && !fore) {")
rep("const surprise = M.surprise && first;", "const surprise = M.surprise && first && !fore;")
rep("let frozen = !!TT.stare && !noHold, first", "let frozen = !!TT.stare && !noHold && !fore, first")

# 反撃：狂戦士・侍
rep("let total = fighters.reduce((sum, a) => sum + Math.round(a.atk * wkMul(a) * (a.chill > 0 ? 0.85 : 1) * (RR.heavy && (" + W + " || a.cls === 'knight') ? 0.5 : 1)), 0);",
    "let total = fighters.reduce((sum, a) => sum + Math.round(a.atk * wkMul(a) * (a.chill > 0 ? 0.85 : 1) * (RR.heavy && (" + W + " || a.cls === 'knight') ? 0.5 : 1)\n              * (a.rage && a.hp < a.maxhp / 2 ? a.rage : 1) * (a.iai && firstCounter ? a.iai : 1)), 0); // ch72: 狂戦士・侍")
open(P, 'w', encoding='utf-8').write(s)
print('ok')
