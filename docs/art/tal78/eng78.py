# ch78 才能（Lv3・6・10で1つずつ選ぶ）：エンジン側
import sys
P = sys.argv[1] if len(sys.argv) > 1 else '/home/user/An-Impossible-Dungeon/prototype/index.html'
s = open(P, encoding='utf8').read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a[:80], s.count(a)); s = s.replace(a, b)

ENG = r'''  const traitOf = it => (it && TRAITS[it.trait]) || {};
  // ---- ch78 才能：Lv3・Lv6・Lv10 で1つずつ、3つの候補から選んで身につける（育て方で同じ種類でも違う働きに） ----
  const TAL_LV = [3, 6, 10];
  // 罠の才能（罠の性能に足す）
  const TRAP_TAL = {
    sharp: { name: (EN ? 'Honed' : '鋭い仕掛け'), desc: (EN ? 'Damage +30%.' : 'ダメージ+30%'), add: { dmgUp: 0.3 } },
    heavy: { name: (EN ? 'Reinforced' : '頑丈な作り'), desc: (EN ? 'Damage +20%. Thieves are 50% less likely to detect it.' : 'ダメージ+20%。盗賊に見破られにくい（半分）'), add: { dmgUp: 0.2, hardSpot: 0.5 } },
    venom: { name: (EN ? 'Venom Coating' : '毒塗り'), desc: (EN ? 'Hits apply Poison.' : '当たると毒を重ねる'), add: { poison: true }, ok: T => !T.poison },
    powder: { name: (EN ? 'Blasting Powder' : '火薬仕込み'), desc: (EN ? 'Hits apply Burn.' : '当たるとやけどを重ねる'), add: { burn: true }, ok: T => !T.burn },
    barbs: { name: (EN ? 'Barbed' : '返しの棘'), desc: (EN ? 'Hits apply Bleed.' : '当たると出血を重ねる'), add: { bleed: true }, ok: T => !T.bleed },
    hexmark: { name: (EN ? 'Hex Mark' : '呪いの刻印'), desc: (EN ? 'Hits apply Weak (counterattack -10% per stack).' : '当たると弱体を重ねる（1重ねにつき反撃-10%）'), add: { weaken: true }, ok: T => !T.weaken },
    acid: { name: (EN ? 'Corrosive' : '腐食液'), desc: (EN ? 'Hits apply Brittle (+10% damage taken per stack).' : '当たるともろさを重ねる（1重ねにつき受けるダメージ+10%）'), add: { vuln: true }, ok: T => !T.vuln },
    frost: { name: (EN ? 'Frost Rig' : '冷気の仕掛け'), desc: (EN ? 'Hits Chill (freeze solid after 2).' : '当たると凍えさせる（2回で凍りつく）'), add: { chill: true }, ok: T => !T.chill },
    dust: { name: (EN ? 'Sleep Dust' : '眠り粉'), desc: (EN ? 'Hits put targets to sleep.' : '当たると眠らせる'), add: { sleep: true }, ok: T => !T.sleep },
    hidden: { name: (EN ? 'Concealed' : '隠し細工'), desc: (EN ? 'Thieves can\'t detect it.' : '盗賊に見破られない'), add: { undetectable: true }, ok: T => !T.undetectable },
    finisher: { name: (EN ? 'Finisher' : 'とどめの刃'), desc: (EN ? 'Finishes off targets at 20% HP or less.' : 'HPが20%以下になった相手にとどめを刺す'), add: { execute: 0.2 }, ok: T => !T.execute },
    wounded: { name: (EN ? 'Prey on the Weak' : '弱り目狙い'), desc: (EN ? '×1.6 vs. targets below half HP.' : 'HPが半分を切った相手に1.6倍'), add: { wounded: true }, ok: T => !T.wounded },
    fresh: { name: (EN ? 'Opening Blow' : '出鼻くじき'), desc: (EN ? '×1.6 vs. unhurt targets.' : '無傷の相手に1.6倍'), add: { fresh: true }, ok: T => !T.fresh },
    grudge: { name: (EN ? 'Grudge' : '怨念'), desc: (EN ? '+30% damage per fallen adventurer.' : '倒れた冒険者1人につきダメージ+30%'), add: { perKill: 0.3 } },
    torment: { name: (EN ? 'Torment' : 'なぶり仕掛け'), desc: (EN ? '+25% damage per kind of ailment on the target.' : '相手の状態異常1種類につきダメージ+25%'), add: { payAny: 0.25 } },
    snare: { name: (EN ? 'Snare' : '足止め'), desc: (EN ? 'Snares: this room\'s monster gets 1 extra first attack.' : '足止めし、この部屋のモンスターの最初の攻撃を1回増やす'), add: { stuck: true }, ok: T => !T.stuck },
    gate: { name: (EN ? 'Gatekeeper' : '入口の番'), desc: (EN ? 'Stronger in rooms near the entrance (up to ×1.6).' : '入口に近い部屋ほど強い（最大1.6倍）'), add: { entry: true }, ok: T => !T.entry && !T.deep },
    depth: { name: (EN ? 'Inner Guard' : '奥の守り'), desc: (EN ? 'Stronger in deeper rooms (up to ×2).' : '奥の部屋ほど強い（最大2倍）'), add: { deep: true }, ok: T => !T.entry && !T.deep },
    duel: { name: (EN ? 'Duelist' : '一騎打ち'), desc: (EN ? '×1.8 when 2 or fewer adventurers remain.' : '冒険者が2人以下のとき1.8倍'), add: { lone: true }, ok: T => !T.lone },
    crowd: { name: (EN ? 'Crowd Breaker' : '群れ崩し'), desc: (EN ? 'Stronger the more adventurers there are (×1.6 vs. 5).' : '冒険者が多いほど強い（5人で1.6倍）'), add: { crowd: true }, ok: T => !T.crowd },
  };
  // 罠の性能（才能を足したもの）
  function trapDefOf(it) {
    const T0 = TRAPS[it.type];
    if (!it.tal || !it.tal.length) return T0;
    const T = { ...T0 };
    for (const k of it.tal) {
      const A = (TRAP_TAL[k] || {}).add || {};
      for (const f in A) T[f] = typeof A[f] === 'number' && typeof T[f] === 'number' ? T[f] + A[f] : A[f];
    }
    return T;
  }
  const trapDmgIt = it => { const T = trapDefOf(it), d = trapDmg(it.type, it.lv) * (1 + (T.dmgUp || 0)); return T.percent ? Math.round(d * 10) / 10 : Math.max(1, Math.round(d)); };
  // モンスターの特性（生まれつきの特性＋才能）を1つにまとめる
  function traitMix(it) {
    const list = [TRAITS[it.trait], ...((it.tal || []).map(k => TRAITS[k]))].filter(Boolean);
    if (list.length <= 1) return list[0] || {};
    const o = {};
    for (const t of list) for (const k in t) {
      if (k === 'name' || k === 'desc' || k === 'old') continue;
      const v = t[k];
      if (k === 'set') o.set = { ...(o.set || {}), ...v };
      else if (k === 'pay') { o.pay = { ...(o.pay || {}) }; for (const q in v) o.pay[q] = (o.pay[q] || 0) + v[q]; }
      else if (typeof v === 'number' && typeof o[k] === 'number') o[k] += v;
      else o[k] = v;
    }
    o.name = list[0].name; o.desc = list[0].desc;
    return o;
  }
  const talSlots = it => TAL_LV.filter(l => it.lv >= l).length;
  const talPending = it => !it.sleep && (it.tal || []).length < talSlots(it);
  const talentDef = (it, k) => (it.kind === 'trap' ? TRAP_TAL : TRAITS)[k];
  // 選べる才能（いま持っているもの・合わないものは出さない）
  function talentPool(it) {
    if (it.kind === 'trap') {
      const T = trapDefOf(it), have = it.tal || [];
      return Object.keys(TRAP_TAL).filter(k => !have.includes(k) && (!TRAP_TAL[k].ok || TRAP_TAL[k].ok(T)));
    }
    const M = MONSTERS[it.type], X = traitMix(it), have = [it.trait, ...(it.tal || [])];
    return Object.keys(TRAITS).filter(k => {
      const t = TRAITS[k];
      if (t.old || have.includes(k)) return false;
      if (t.set) for (const f in t.set) {
        if (f === 'ai' ? (M.ai === t.set.ai || M.ai === 'all' || (X.set && X.set.ai)) : (M[f] || (X.set && X.set[f]))) return false;
      }
      for (const f in t) if (INNATE.includes(f) && (M[f] || X[f])) return false;
      if (t.hits && (X.hits || (M.hits || 1) > 1)) return false;
      if ((X.atk || 0) + (t.atk || 0) < -0.6 || (X.hp || 0) + (t.hp || 0) < -0.4) return false;
      if (t.pay && X.pay && Object.keys(t.pay).some(q => X.pay[q])) return false;
      return true;
    });
  }
  // 候補を3つ決める（一度決めた候補は、選ぶまで変わらない）
  function talentOffer(it, rng) {
    if (!talPending(it)) return null;
    const lv = TAL_LV[(it.tal || []).length];
    if (it.offer && it.offer.lv === lv) return it.offer;
    const pool = talentPool(it).slice(), ids = [];
    const r = rng || Math.random;
    while (ids.length < 3 && pool.length) ids.push(pool.splice(Math.floor(r() * pool.length), 1)[0]);
    it.offer = { lv, ids };
    return it.offer;
  }
  function chooseTalent(it, k) {
    const o = talentOffer(it);
    if (!o || !o.ids.includes(k)) return false;
    it.tal = [...(it.tal || []), k];
    delete it.offer;
    return true;
  }
  // 自動で選ぶ（自動プレイ用）：候補の先頭
  function autoTalents(s, rng) {
    let n = 0;
    for (const it of s.items) while (talPending(it)) { const o = talentOffer(it, rng); if (!o.ids.length) { it.tal = [...(it.tal || []), null]; break; } chooseTalent(it, o.ids[0]); n++; }
    return n;
  }
'''
rep("  const traitOf = it => (it && TRAITS[it.trait]) || {};\n", ENG)
# 才能を合わせて使う
rep("const M = MONSTERS[it.type], T0 = traitOf(it), inn = innateOf(M);", "const M = MONSTERS[it.type], T0 = traitMix(it), inn = innateOf(M);")
rep("const st = monStats(it.type, it.lv), T = traitOf(it);", "const st = monStats(it.type, it.lv), T = traitMix(it);")
rep("const mentor = placed.some(it => traitOf(it).mentor) ? 1.2 : 1;", "const mentor = placed.some(it => traitMix(it).mentor) ? 1.2 : 1;")
rep("(1 + (traitOf(it).learn || 0))", "(1 + (traitMix(it).learn || 0))")
rep("if (ps.some(it => traitOf(it).collector)) gold = Math.round(gold * 1.2);", "if (ps.some(it => traitMix(it).collector)) gold = Math.round(gold * 1.2);")
rep("if (it && traitOf(it).greedy) gold += p.kills * 5 * s.cycle;", "if (it && traitMix(it).greedy) gold += p.kills * 5 * s.cycle;")
# 戦闘：罠の才能
rep("const it = getItem(s, tid), T = TRAPS[it.type], RT = MD ? MD.T : {};", "const it = getItem(s, tid), T = trapDefOf(it), RT = MD ? MD.T : {};")
rep("rng() < Math.min(0.95, a.detect * (T.bait ? 2.5 : 1)));", "rng() < Math.min(0.95, a.detect * (T.bait ? 2.5 : 1) * (1 - (T.hardSpot || 0))));")
rep("const d0 = trapDmg(it.type, it.lv + (RR.lvUp || 0)) * (T.percent ? 1 : 1 + (RR.trapUp || 0)) * (1 + 0.02 * metaLv(s, 'trapPow')),",
    "const d0 = trapDmg(it.type, it.lv + (RR.lvUp || 0)) * (1 + (T.dmgUp || 0)) * (T.percent ? 1 : 1 + (RR.trapUp || 0)) * (1 + 0.02 * metaLv(s, 'trapPow')),")
# 書き出し
rep("monDef, TRAITS, rollTrait, traitOf, INNATE,", "monDef, TRAITS, rollTrait, traitOf, INNATE, TAL_LV, TRAP_TAL, trapDefOf, trapDmgIt, traitMix, talSlots, talPending, talentDef, talentPool, talentOffer, chooseTalent, autoTalents,")
open(P, 'w', encoding='utf8').write(s)
print('ok')
