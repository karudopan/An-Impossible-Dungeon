# ch78 才能 v2：才能は「伸ばす代わりに何かを削る」育て方の分かれ道（強さの上乗せではなく幅）
import sys, re
P = sys.argv[1] if len(sys.argv) > 1 else '/home/user/An-Impossible-Dungeon/prototype/index.html'
s = open(P, encoding='utf8').read()
a = s.index('  // ---- ch78 才能'); b = s.index('  // 罠の性能（才能を足したもの）')
J = lambda en, ja: f"(EN ? '{en}' : '{ja}')"
def tt(k, en, ja, den, dja, add, ok=None):
    o = f"    {k}: {{ name: {J(en, ja)}, desc: {J(den, dja)}, add: {add}"
    if ok: o += f", ok: {ok}"
    return o + " },\n"
TRAP = [
 ('sharp', 'Honed', '鋭い仕掛け', 'Damage +25%. Thieves spot it more easily (×1.5).', 'ダメージ+25%。そのかわり盗賊に見破られやすい（1.5倍）', '{ dmgUp: 0.25, spotUp: 0.5 }', 'T => !T.undetectable'),
 ('heavy', 'Reinforced', '頑丈な作り', 'Half as likely to be spotted by thieves. Damage -10%.', '盗賊に見破られにくい（半分）。ダメージ-10%', '{ dmgUp: -0.1, spotUp: -0.5 }', 'T => !T.undetectable'),
 ('venom', 'Venom Coating', '毒塗り', 'Hits apply Poison. Damage -30%.', '当たると毒を重ねる。ダメージ-30%', '{ poison: true, dmgUp: -0.3 }', 'T => !T.poison'),
 ('powder', 'Blasting Powder', '火薬仕込み', 'Hits apply Burn. Damage -30%.', '当たるとやけどを重ねる。ダメージ-30%', '{ burn: true, dmgUp: -0.3 }', 'T => !T.burn'),
 ('barbs', 'Barbed', '返しの棘', 'Hits apply Bleed. Damage -30%.', '当たると出血を重ねる。ダメージ-30%', '{ bleed: true, dmgUp: -0.3 }', 'T => !T.bleed'),
 ('hexmark', 'Hex Mark', '呪いの刻印', 'Hits apply Weak (counterattack -10% per stack). Damage -30%.', '当たると弱体を重ねる（1重ねにつき反撃-10%）。ダメージ-30%', '{ weaken: true, dmgUp: -0.3 }', 'T => !T.weaken'),
 ('acid', 'Corrosive', '腐食液', 'Hits apply Brittle (+10% damage taken per stack). Damage -30%.', '当たるともろさを重ねる（1重ねにつき受けるダメージ+10%）。ダメージ-30%', '{ vuln: true, dmgUp: -0.3 }', 'T => !T.vuln'),
 ('frost', 'Frost Rig', '冷気の仕掛け', 'Hits Chill (freeze solid after 2). Damage -30%.', '当たると凍えさせる（2回で凍りつく）。ダメージ-30%', '{ chill: true, dmgUp: -0.3 }', 'T => !T.chill'),
 ('dust', 'Sleep Dust', '眠り粉', 'Hits put targets to sleep. Damage -40%.', '当たると眠らせる。ダメージ-40%', '{ sleep: true, dmgUp: -0.4 }', 'T => !T.sleep'),
 ('hidden', 'Concealed', '隠し細工', 'Thieves can\\\'t spot it. Damage -25%.', '盗賊に見破られない。ダメージ-25%', '{ undetectable: true, dmgUp: -0.25 }', 'T => !T.undetectable'),
 ('finisher', 'Finisher', 'とどめの刃', 'Finishes off targets at 20% HP or less. Damage -20%.', 'HPが20%以下になった相手にとどめを刺す。ダメージ-20%', '{ execute: 0.2, dmgUp: -0.2 }', 'T => !T.execute'),
 ('wounded', 'Prey on the Weak', '弱り目狙い', '×1.6 vs. targets below half HP. Damage -25%.', 'HPが半分を切った相手に1.6倍。ダメージ-25%', '{ wounded: true, dmgUp: -0.25 }', 'T => !T.wounded && !T.fresh'),
 ('fresh', 'Opening Blow', '出鼻くじき', '×1.6 vs. unhurt targets. Damage -25%.', '無傷の相手に1.6倍。ダメージ-25%', '{ fresh: true, dmgUp: -0.25 }', 'T => !T.fresh && !T.wounded'),
 ('grudge', 'Grudge', '怨念', '+30% damage per fallen adventurer. Damage -25%.', '倒れた冒険者1人につきダメージ+30%。ダメージ-25%', '{ perKill: 0.3, dmgUp: -0.25 }', 'T => !T.perKill'),
 ('torment', 'Torment', 'なぶり仕掛け', '+25% damage per kind of ailment on the target. Damage -25%.', '相手の状態異常1種類につきダメージ+25%。ダメージ-25%', '{ payAny: 0.25, dmgUp: -0.25 }', 'T => !T.payAny'),
 ('snare', 'Snare', '足止め', 'This room\\\'s monster gets 1 extra first attack. Damage -30%.', '足止めし、この部屋のモンスターの最初の攻撃を1回増やす。ダメージ-30%', '{ stuck: true, dmgUp: -0.3 }', 'T => !T.stuck'),
 ('gate', 'Gatekeeper', '入口の番', 'Stronger near the entrance (up to ×1.6). Damage -25%.', '入口に近い部屋ほど強い（最大1.6倍）。ダメージ-25%', '{ entry: true, dmgUp: -0.25 }', 'T => !T.entry && !T.deep'),
 ('depth', 'Inner Guard', '奥の守り', 'Stronger in deeper rooms (up to ×2). Damage -30%.', '奥の部屋ほど強い（最大2倍）。ダメージ-30%', '{ deep: true, dmgUp: -0.3 }', 'T => !T.entry && !T.deep'),
 ('duel', 'Duelist', '一騎打ち', '×1.8 when 2 or fewer adventurers remain. Damage -25%.', '冒険者が2人以下のとき1.8倍。ダメージ-25%', '{ lone: true, dmgUp: -0.25 }', 'T => !T.lone && !T.crowd'),
 ('crowd', 'Crowd Breaker', '群れ崩し', 'Stronger the more adventurers (×1.6 vs. 5). Damage -25%.', '冒険者が多いほど強い（5人で1.6倍）。ダメージ-25%', '{ crowd: true, dmgUp: -0.25 }', 'T => !T.crowd && !T.lone'),
]
MON = [
 ('stout', 'Stout', '頑強', 'HP +40%, Attack -20%.', 'HP+40%・攻撃-20%', '{ hp: 0.4, atk: -0.2 }'),
 ('brawn', 'Brawn', '剛力', 'Attack +40%, HP -20%.', '攻撃+40%・HP-20%', '{ atk: 0.4, hp: -0.2 }'),
 ('shell', 'Hard Shell', '甲殻', 'Takes 25% less damage. Attack -20%.', '受けるダメージ-25%・攻撃-20%', '{ armor: 0.25, atk: -0.2 }'),
 ('agile', 'Agile', '身のこなし', 'Dodges 25% of counterattacks. HP -15%.', '反撃を25%かわす・HP-15%', '{ evade: 0.25, hp: -0.15 }'),
 ('flurry', 'Flurry', '連撃', '+1 attack per turn. Attack -45%.', '攻撃回数+1・攻撃-45%', '{ hits: 1, atk: -0.45 }'),
 ('vital', 'Vital Strike', '急所狙い', '20% chance of a critical hit (double damage). HP -15%.', '20%で会心（ダメージ2倍）・HP-15%', '{ crit: 0.2, hp: -0.15 }'),
 ('ptooth', 'Poison Tooth', '毒の牙', 'Each attack adds 1 Poison. Attack -25%.', '攻撃のたび毒を1重ね・攻撃-25%', '{ set: { poisonAtk: true }, atk: -0.25 }'),
 ('fclaw', 'Fire Claw', '火の爪', 'Each attack adds 1 Burn. Attack -25%.', '攻撃のたびやけどを1重ね・攻撃-25%', '{ set: { burnAtk: true }, atk: -0.25 }'),
 ('bclaw', 'Rending Claw', '裂く爪', 'Each attack adds 1 Bleed. Attack -25%.', '攻撃のたび出血を1重ね・攻撃-25%', '{ set: { bleedAtk: true }, atk: -0.25 }'),
 ('cclaw', 'Cursed Claw', '呪われた爪', 'Each attack adds 1 Weak (counterattack -10% per stack). Attack -25%.', '攻撃のたび弱体を1重ね（1重ねにつき反撃-10%）・攻撃-25%', '{ set: { weakAtk: true }, atk: -0.25 }'),
 ('ifang', 'Ice Fang', '氷の牙', 'Attacks Chill (freeze solid after 2). Attack -25%.', '攻撃で凍えさせる（2回で凍りつく）・攻撃-25%', '{ set: { chillAtk: true }, atk: -0.25 }'),
 ('crush', 'Crusher', '砕く一撃', 'Each attack adds 1 Brittle (+10% damage taken per stack). Attack -25%.', '攻撃のたびもろさを1重ね（1重ねにつき受けるダメージ+10%）・攻撃-25%', '{ armorbreak: true, atk: -0.25 }'),
 ('stalk', 'Stalker', '弱者狩り', 'Targets the lowest-HP adventurer.', 'HPが一番低い相手を狙う', "{ set: { ai: 'weakest' } }"),
 ('rear', 'Rear Strike', '背後討ち', 'Targets the last in line. Attack +10%.', '最後尾を狙う・攻撃+10%', "{ set: { ai: 'back' }, atk: 0.1 }"),
 ('point', 'Spearhead', '先鋒狩り', 'Targets the front. Attack +15%.', '先頭を狙う・攻撃+15%', "{ set: { ai: 'front' }, atk: 0.15 }"),
 ('regrow', 'Regrowth', '自然治癒', 'Recovers 8% HP every turn. Attack -15%.', '毎ターンHPが8%回復・攻撃-15%', '{ regen: 0.08, atk: -0.15 }'),
 ('tenac', 'Tenacity', '粘り腰', 'Survives a lethal blow once with 1 HP. HP -10%.', '倒れるダメージを1度だけHP1で耐える・HP-10%', '{ grit: true, hp: -0.1 }'),
 ('rage', 'Last Stand', '逆上', 'Attack ×1.6 below half HP. HP -10%.', 'HPが半分を切ると攻撃1.6倍・HP-10%', '{ berserk: true, hp: -0.1 }'),
 ('quick', 'Quick Draw', '早業', 'First turn\\\'s attack is doubled. HP -15%.', '最初のターンの攻撃が2倍・HP-15%', '{ opener: true, hp: -0.15 }'),
 ('leech', 'Leech', '生気吸い', 'Heals half the damage it deals. Attack -20%.', '与えたダメージの半分を回復・攻撃-20%', '{ set: { drain: true }, atk: -0.2 }'),
 ('reap', 'Reaper\\\'s Mark', '死の刻印', '+30% damage per fallen adventurer. Attack -20%.', '倒れた冒険者1人につきダメージ+30%・攻撃-20%', '{ perKill: 0.3, atk: -0.2 }'),
 ('sadist', 'Sadist', '嗜虐', '+25% damage per kind of ailment on the target. Attack -20%.', '相手の状態異常1種類につきダメージ+25%・攻撃-20%', '{ payAny: 0.25, atk: -0.2 }'),
 ('lurk', 'Lurker', '潜伏', 'The first strike deals ×3. HP -20%.', '最初の一撃が3倍・HP-20%', '{ set: { surprise: true }, hp: -0.2 }'),
 ('glare', 'Glare', 'にらみ', 'Adventurers in this room deal 20% less. Attack -20%.', 'この部屋の冒険者の攻撃-20%・自分の攻撃-20%', '{ intimidate: 0.2, atk: -0.2 }'),
 ('axe', 'Headsman', '首狩り', 'Finishes off targets at 20% HP or less. Attack -15%.', 'HPが20%以下になった相手にとどめを刺す・攻撃-15%', '{ execute: 0.2, atk: -0.15 }'),
 ('study', 'Studious', '努力家', 'EXP gained +50%. Attack -10%.', '得る経験値+50%・攻撃-10%', '{ learn: 0.5, atk: -0.1 }'),
 ('spikes', 'Spiked Hide', '針の皮', 'Returns 30% of counterattack damage to the front adventurer. Attack -15%.', '受けた反撃の30%を先頭の冒険者に返す・攻撃-15%', '{ thorns: 0.3, atk: -0.15 }'),
 ('trapwise', 'Trap-Savvy', '罠使い', 'Attack +15% per trap hit in this room. HP -15%.', 'この部屋で罠が当たった回数1回につき攻撃+15%・HP-15%', '{ trapBoost: 0.15, hp: -0.15 }'),
]
blk = "  // ---- ch78 才能：Lv3・Lv6・Lv10 で1つずつ、3つの候補から選ぶ。才能は「何かを伸ばす代わりに何かを削る」育て方の分かれ道 ----\n"
blk += "  //   （このゲームは数字の上乗せに敏感なので、強さを足すのではなく、同じ種類でも違う働き方に育つようにする）\n"
blk += "  const TAL_LV = [3, 6, 10];\n  // 罠の才能（罠の性能に足す。dmgUp はダメージの増減、spotUp は盗賊に見破られる確率の増減）\n  const TRAP_TAL = {\n"
for t in TRAP: blk += tt(*t)
blk += "  };\n  // モンスターの才能（生まれつきの特性と同じ書き方。数値は足し合わせる）\n  const MON_TAL = {\n"
for t in MON: blk += tt(*t)
blk += "  };\n"
s = s[:a] + blk + s[b:]
# traitMix: 才能は MON_TAL から
r1 = "const list = [TRAITS[it.trait], ...((it.tal || []).map(k => TRAITS[k]))].filter(Boolean);"
assert r1 in s; s = s.replace(r1, "const list = [TRAITS[it.trait], ...((it.tal || []).map(k => MON_TAL[k] && MON_TAL[k].add))].filter(Boolean);")
r2 = "const talentDef = (it, k) => (it.kind === 'trap' ? TRAP_TAL : TRAITS)[k];"
assert r2 in s; s = s.replace(r2, "const talentDef = (it, k) => (it.kind === 'trap' ? TRAP_TAL : MON_TAL)[k];")
# モンスターの候補
a2 = s.index("    const M = MONSTERS[it.type], X = traitMix(it), have = [it.trait, ...(it.tal || [])];")
b2 = s.index("  // 候補を3つ決める")
s = s[:a2] + r'''    const M = MONSTERS[it.type], X = traitMix(it), inn = innateOf(M), have = it.tal || [];
    return Object.keys(MON_TAL).filter(k => {
      const t = MON_TAL[k].add;
      if (have.includes(k)) return false;
      for (const f in t) {
        if (f === 'set') { for (const g in t.set) if (g === 'ai' ? (M.ai === t.set.ai || M.ai === 'all' || (X.set && X.set.ai)) : (M[g] || (X.set && X.set[g]))) return false; }
        else if (f === 'hp' || f === 'atk') continue;
        else if (f === 'hits') { if (X.hits || (M.hits || 1) > 1) return false; }
        else if (X[f] || inn[f] || (typeof t[f] === 'boolean' && M[f])) return false;
      }
      if ((X.atk || 0) + (t.atk || 0) < -0.6 || (X.hp || 0) + (t.hp || 0) < -0.4) return false;
      return true;
    });
  }
''' + s[b2:]
# 盗賊の見破り：spotUp
r3 = "rng() < Math.min(0.95, a.detect * (T.bait ? 2.5 : 1) * (1 - (T.hardSpot || 0))));"
assert r3 in s; s = s.replace(r3, "rng() < Math.min(0.95, a.detect * (T.bait ? 2.5 : 1) * (1 + (T.spotUp || 0))));")
s = s.replace("const trapDmgIt = it => { const T = trapDefOf(it), d = trapDmg(it.type, it.lv) * (1 + (T.dmgUp || 0));", "const trapDmgIt = it => { const T = trapDefOf(it), d = trapDmg(it.type, it.lv) * Math.max(0.1, 1 + (T.dmgUp || 0));")
s = s.replace("const d0 = trapDmg(it.type, it.lv + (RR.lvUp || 0)) * (1 + (T.dmgUp || 0)) *", "const d0 = trapDmg(it.type, it.lv + (RR.lvUp || 0)) * Math.max(0.1, 1 + (T.dmgUp || 0)) *")
s = s.replace("const trapValue = it => { const T = trapDefOf(it), d = trapDmg(it.type, it.lv) * (1 + (T.dmgUp || 0));", "const trapValue = it => { const T = trapDefOf(it), d = trapDmg(it.type, it.lv) * Math.max(0.1, 1 + (T.dmgUp || 0));")
s = s.replace("INNATE, TAL_LV, TRAP_TAL, trapDefOf,", "INNATE, TAL_LV, TRAP_TAL, MON_TAL, trapDefOf,")
open(P, 'w', encoding='utf8').write(s)
print('ok')
