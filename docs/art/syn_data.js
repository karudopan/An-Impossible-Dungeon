// 罠・モンスターを「状態異常をかける側／活かす側」に作り替える
const fs = require('fs');
const P = '/home/user/An-Impossible-Dungeon/prototype/index.html';
let html = fs.readFileSync(P, 'utf8');
const code = html.split('// ENGINE START')[1].split('// ENGINE END')[0];
const E = new Function(code + ';return Engine;')();
const SN = { poison: '毒', burn: 'やけど', chill: '凍え', sleep: '眠り', weak: '弱体', vuln: 'もろい', bleed: '出血' };

// 罠：target/shots は残し、それ以外の効果をすべて置きかえる
const TR = {
  thorn: 'bleed', log: 'wakeHit fresh', beehive: 'poison', snare: 'stuck bleed', acorn: 'pay:poison:0.8',
  sleepshroom: 'sleep', fallentree: 'stuck pay:bleed:0.8', whipvine: 'pull', oldroot: 'stuck payAny:0.3',
  spike: '', rock: 'pay:vuln:0.8', arrow: 'bleed', minecart: 'swap', torchtrap: 'burn',
  pit: 'execute:0.31', saw: 'chain:0.35', barrel: 'ignite crowd', cavein: 'vuln crowd',
  icicle: 'shatter', stalag: 'payMoved:0.8', batswarm: 'pay:chill:0.6', cobweb: 'stuck', moss: 'weaken',
  blade: 'bleed', spikewall: 'shatter', darkness: 'chill undetectable', gpendulum: 'payAny:0.35',
  glue: 'stuck', quicksand: 'execute:0.26', swampgas: 'poison', blowdart: 'poison', leechpond: 'bleed',
  flower: 'sleep', vine: 'pay:poison:0.8', acid: 'vuln', toxicfog: 'detonate poison',
  curse: 'undetectable perKill:0.35', poison: 'poison', gravehand: 'stuck chill', coffin: 'undetectable wakeHit', onibi: 'burn undetectable',
  mirror: 'percent', scythe: 'execute:0.29 perKill:0.3', bell: 'weaken healcut', hellgate: 'undetectable percent perKill:0.4',
  ice: 'chill', portcullis: 'stuck', spearwall: 'bleed', chandelier: 'fresh', crossbow: 'perKill:0.4',
  bolt: 'payAny:0.3', tchest: 'undetectable', cannon: 'shatter', guillotine: 'execute:0.5',
  fire: 'burn', lavapool: 'burn', volcbomb: 'pay:burn:0.8', steam: 'weaken', hotfloor: 'entry',
  eruption: 'ignite', firepillar: 'burn', magmarain: 'vuln', furnace: 'ignite burn',
  magiccircle: 'amp', poisonapple: 'sleep', lostfog: 'chill entry', pumpkinbomb: 'burn', stardust: 'chain:0.25',
  incense: 'sleep undetectable', thundercloud: 'wakeHit', shadowhand: 'spread', grandcurse: 'weaken payAny:0.3',
  stonearrow: 'bleed', sandpit: 'execute:0.3', boulder: 'shuffle crowd', tablet: 'vuln undetectable', scarabnest: 'poison entry',
  laser: 'burn percent', bladecorridor: 'chain:0.35', crushceiling: 'fresh crowd', ancienteye: 'undetectable pay:vuln:1.0',
  scalefloor: 'vuln', bonestake: 'bleed', gempile: 'bait', breathvent: 'burn', scalearrow: 'pay:bleed:0.6',
  dragontail: 'payMoved:0.8', goldslide: 'shuffle entry', roar: 'weaken chill', kingflame: 'ignite burn',
  soulchain: 'weaken spread', demonmaw: 'execute:0.31 bleed', abyssrift: 'undetectable percent payAny:0.3',
  blackflame: 'burn poison', execblade: 'perKill:0.4 execute:0.12', doomclock: 'sleep wakeHit',
  holylight: 'percent undetectable vuln', angelfeather: 'sleep', judgment: 'payAny:0.35 vuln',
};
// モンスター：体の能力は残し、状態異常まわりと「誰と組むか」の能力を置きかえる
const MON_DROP = ['drag', 'jumble', 'knock', 'payMoved', 'perKill', 'trapBoost', 'poisonAtk', 'weakAtk', 'armorbreak', 'vs', 'trapper', 'cheer', 'pay', 'payAny', 'shatter', 'wakeHit', 'detonate', 'ignite', 'spread', 'amp', 'burnAtk', 'chillAtk', 'bleedAtk', 'frost'];
const MO = {
  goblin: 'ai:random wakeHit', wolf: 'perKill:0.35 -execute', grizzly: 'bleedAtk -crit', hornet: 'poisonAtk', treant: 'amp',
  rat: 'armorbreak', kobold: 'trapBoost:0.15', minerghost: 'chillAtk', rockworm: 'pay:vuln:0.6 -stare', crystalgolem: 'shatter -thorns',
  spider: 'poisonAtk', slug: 'weakAtk', lizardman: 'payMoved:0.6', cavefrog: 'ai:random chillAtk', eye: 'frost -stare', basilisk: 'chillAtk',
  leech: 'pay:bleed:0.6', poisonslime: 'poisonAtk', croc: 'pay:poison:0.8 -execute', wisp: 'burnAtk', swampsnake: 'detonate', hydra: 'poisonAtk',
  ghost: 'chillAtk', ghoul: 'perKill:0.3', skelarcher: 'wakeHit -crit', vampire: 'pay:bleed:0.6 -intimidate', mummy: 'weakAtk', banshee: 'weakAtk',
  imp: 'ai:back burnAtk', cursedoll: 'weakAtk', candleghost: 'burnAtk', jester: 'ai:random jumble', darkknight: 'armorbreak',
  salamander: 'burnAtk', hellhound: 'pay:burn:0.6', ifrit: 'burnAtk', lavagolem: 'ignite', phoenix: 'burnAtk',
  blackcat: 'payAny:0.25 -crit', owl: 'wakeHit -execute', broom: 'ai:random spread', cauldron: 'poisonAtk amp', witch: 'weakAtk payAny:0.25',
  dryad: 'lullaby', nightmare: 'wakeHit',
  stonesoldier: 'pay:vuln:0.5', mummycat: 'weakAtk', sandsnake: 'poisonAtk', guardianorb: 'trapBoost:0.2', sphinx: 'payAny:0.25', pharaoh: 'spread',
  dragonfly: 'bleedAtk', dragonewt: 'ai:random pay:burn:0.6', gemlizard: 'payAny:0.2', wyvern: 'poisonAtk', dragonking: 'ignite',
  abysshound: 'perKill:0.3 -crit', archimp: 'weakAtk', stonegargoyle: 'chillAtk', shadowlord: 'weakAtk payAny:0.3 -crit',
  valkyrie: 'payAny:0.3', skygolem: 'frost', mole: 'drag', shadow: 'drag', gargoyle: 'payMoved:0.6', titan: 'knock', earthdragon: 'knock', crow: 'perKill:0.3', ancientweapon: 'trapBoost:0.2', cartmimic: 'trapBoost:0.15',
};
function parse(spec, o) {
  for (const t of spec.split(/\s+/).filter(Boolean)) {
    if (t[0] === '-') { delete o[t.slice(1)]; continue; }
    const p = t.split(':');
    if (p[0] === 'pay') { o.pay = o.pay || {}; o.pay[p[1]] = +p[2]; }
    else if (p.length === 2) o[p[0]] = isNaN(+p[1]) ? p[1] : +p[1];
    else o[p[0]] = true;
  }
}
const TGT = { all: '全員にダメージ', one: 'ランダムな1人にダメージ', front: '先頭の1人にダメージ', back: '最後尾の1人にダメージ', front2: '前の2人にダメージ', back2: '後ろの2人にダメージ', strongest: 'HPが一番高い相手にダメージ', weakest: 'HPが一番低い相手にダメージ', thief: '盗賊を優先してダメージ', mage: '魔法使いを優先してダメージ', priest: '僧侶を優先してダメージ', warrior: '戦士・勇者を優先してダメージ' };
const GIVE = { poison: '毒にする（部屋に入るたびダメージ。重ねるほど増える）', burn: 'やけどにする（ターンごとにダメージ。だんだん弱まる）', chill: '凍えさせる（2回で凍りつき、反撃も回復もできない）', sleep: '眠らせる（モンスターに殴られるまで反撃できない）', weak: '攻撃力を下げる（弱体）', vuln: 'もろくする（受けるダメージ1.25倍）', bleed: '出血させる（攻撃を受けるたびに追加ダメージ）' };
const GIVE_SHORT = { poison: '毒にする', burn: 'やけどにする', chill: '凍えさせる', sleep: '眠らせる', weak: '攻撃力を下げる', vuln: 'もろくする', bleed: '出血させる' };
const AT = { poison: '毒の', burn: 'やけどの', chill: '凍えた', sleep: '眠っている', weak: '弱体の', vuln: 'もろい', bleed: '出血している' };
function payText(o) {
  const out = [];
  if (o.pay) for (const k in o.pay) out.push(`${AT[k]}相手に${(1 + o.pay[k]).toFixed(1).replace(/\.0$/, '')}倍`);
  if (o.payAny) out.push(`相手の状態異常1つにつきダメージ+${Math.round(o.payAny * 100)}%`);
  if (o.shatter) out.push('凍った相手に2.5倍・凍えた相手に1.6倍（氷は砕ける）');
  if (o.wakeHit) out.push('眠っている相手に2.5倍（起こしてしまう）');
  if (o.detonate) out.push('毒の相手には毒3回分を一気に与える（毒は消える）');
  if (o.ignite) out.push('やけどの相手にはやけど4回分を一気に与える（やけどは消える）');
  if (o.spread) out.push('当たった相手の状態異常を、ほかの冒険者全員にうつす');
  if (o.amp) out.push('この部屋の状態異常の効き目が2倍');
  if (o.payMoved) out.push(`並びを崩された相手に${(1 + o.payMoved).toFixed(1).replace(/\.0$/, '')}倍`);
  if (o.perKill) out.push(`倒れた冒険者1人につきダメージ+${Math.round(o.perKill * 100)}%`);
  if (o.chain) out.push(`この部屋で先に罠が当たった回数1回につき威力+${Math.round(o.chain * 100)}%`);
  if (o.trapBoost) out.push(`この部屋で罠が当たった回数1回につき攻撃+${Math.round(o.trapBoost * 100)}%`);
  if (o.swap) out.push('当たったあと、先頭と最後尾を入れ替える');
  if (o.pull) out.push('当たったあと、最後尾の冒険者を先頭へ引きずり出す');
  if (o.shuffle) out.push('当たったあと、冒険者の並びをばらばらにする');
  if (o.drag) out.push('出会った瞬間、最後尾の冒険者を先頭へ引きずり出す');
  if (o.jumble) out.push('出会った瞬間、冒険者の並びをばらばらにする');
  if (o.knock) out.push('攻撃した相手を最後尾へ吹き飛ばす');
  if (o.bait) out.push('囮：盗賊に見破られやすいが、見破られるとこの部屋のほかの罠は見破られなくなる');
  return out;
}
function hint(gives, o, extra) {
  const N = k => (k === 'vuln' ? 'もろさ' : SN[k]);
  const V = k => (k === 'vuln' ? 'もろくする' : k === 'weak' ? '弱体にする' : SN[k] + 'にする');
  const h = [];
  if (gives.length) h.push(`${gives.map(N).join('・')}を活かす仲間と組む`);
  const uses = Object.keys(o.pay || {}).concat(o.shatter ? ['chill'] : [], o.wakeHit ? ['sleep'] : [], o.detonate ? ['poison'] : [], o.ignite ? ['burn'] : []);
  const u = [...new Set(uses)].filter(k => !gives.includes(k));
  if (u.length) h.push(`${u.map(V).join('・')}仲間のあと`);
  if (o.payAny) h.push('状態異常を重ねたあと');
  if (o.spread || o.amp) h.push('状態異常をかける仲間と組む');
  if (o.swap || o.pull || o.shuffle || o.drag || o.jumble || o.knock) h.push('先頭・最後尾をねらう仲間と組む');
  if (o.payMoved) h.push('並びを崩す仲間のあと');
  if (o.perKill) h.push('とどめを刺す仲間のあと');
  if (o.chain || o.trapBoost) h.push('罠をたくさん置ける部屋');
  if (o.bait) h.push('同じ部屋に強い罠を置く');
  return [...new Set([...h, ...extra])].slice(0, 2).join('、');
}
function trapDesc(o) {
  const s = [];
  const head = o.target === 'multi' ? `ランダムに${o.shots}回ダメージ` : TGT[o.target];
  s.push(o.percent ? head.replace('ダメージ', '最大HPの一定割合のダメージ') : head);
  const gives = ['poison', 'burn', 'chill', 'sleep', 'weak', 'vuln', 'bleed'].filter(k => k === 'weak' ? o.weaken : o[k]);
  if (gives.length === 1) s.push(GIVE[gives[0]]);
  else if (gives.length) s.push(gives.map(k => GIVE_SHORT[k]).join('、') + '（' + gives.map(k => GIVE[k].match(/（(.*)）/) ? SN[k] + '：' + GIVE[k].match(/（(.*)）/)[1] : '').filter(Boolean).join('／') + '）');
  s.push(...payText(o));
  if (o.stuck) s.push('足止めし、この部屋のモンスターの最初の攻撃を1回増やす');
  if (o.healcut) s.push('以後、僧侶の回復が大きく減る');
  if (o.execute) s.push(`HPが${Math.round(o.execute * 100)}%以下になった相手にとどめを刺す`);
  if (o.wounded) s.push('HPが半分以下の相手に1.6倍');
  if (o.fresh) s.push('無傷の相手に1.6倍');
  if (o.crowd) s.push('冒険者が多いほど強い');
  if (o.lone) s.push('冒険者が2人以下なら1.8倍');
  if (o.entry) s.push('入口に近い部屋ほど強い');
  if (o.deep) s.push('奥の部屋ほど強い');
  if (o.undetectable) s.push('盗賊に見破られない');
  const extra = [];
  if (o.target === 'all' || o.crowd) extra.push('大人数');
  if (o.target === 'multi') extra.push('出血の相手');
  if (o.lone) extra.push('少人数');
  if (o.execute) extra.push('弱った相手のとどめ');
  if (o.stuck) extra.push('モンスターと組む');
  const hn = hint(gives, o, extra);
  return s.join('。') + (hn ? `（得意：${hn}）` : '');
}
const AI = { all: '全員を同時に攻撃する', back: '最後尾の相手を狙う', front: '先頭の相手を狙う', weakest: 'HPが一番低い相手を狙う', priest: '僧侶を優先して狙う', mage: '魔法使いを優先して狙う', thief: '盗賊を優先して狙う', warrior: '戦士・勇者を優先して狙う' };
function monDesc(o) {
  const s = [];
  if (AI[o.ai]) s.push(AI[o.ai]);
  if (o.hits > 1) s.push(`1ターンに${o.hits}回攻撃`);
  if (o.slow) s.push('2ターンに1回だけ攻撃');
  if (o.surprise) s.push('最初の一撃は3倍の不意打ち');
  if (o.opener) s.push('最初のターンの攻撃が2倍');
  if (o.breath) s.push('3ターンごとに全員へ炎の息（やけどにする）');
  const gives = [];
  const atkG = [['poisonAtk', 'poison'], ['burnAtk', 'burn'], ['chillAtk', 'chill'], ['bleedAtk', 'bleed'], ['weakAtk', 'weak'], ['armorbreak', 'vuln']].filter(([f]) => o[f]).map(([, k]) => k);
  for (const k of atkG) { s.push('攻撃で' + GIVE[k]); gives.push(k); }
  if (o.breath && !gives.includes('burn')) gives.push('burn');
  if (o.miasma) { s.push('出会った瞬間、全員を毒にする'); gives.push('poison'); }
  if (o.frost) { s.push('出会った瞬間、全員を凍えさせる（2回で凍りつく）'); gives.push('chill'); }
  if (o.lullaby) { s.push('出会った瞬間、1人を眠らせる'); gives.push('sleep'); }
  s.push(...payText(o));
  if (o.scream) s.push('出会った瞬間の叫び声で全員にダメージ');
  if (o.sticky) s.push('冒険者を足止め（最初の攻撃+1回）');
  if (o.intimidate) s.push(`この部屋の冒険者の攻撃-${Math.round(o.intimidate * 100)}%`);
  if (o.stare) s.push('冒険者の最初の反撃を封じる');
  if (o.stealth) s.push('この部屋の罠が見破られない');
  if (o.armor) s.push(`受けるダメージを${Math.round(o.armor * 10)}割減らす`);
  if (o.evade) s.push(`${Math.round(o.evade * 10)}割の確率で反撃をかわす`);
  if (o.guard) s.push('最初の反撃のダメージ半分');
  if (o.thorns) s.push(`受けた反撃の${Math.round(o.thorns * 100)}%を先頭に返す`);
  if (o.regen) s.push('毎ターンHPが回復する');
  if (o.drain) s.push('与えたダメージの半分を回復');
  if (o.mend) s.push('HPが半分を切ると1度だけ40%回復');
  if (o.grit) s.push('倒れるダメージを1度だけHP1で耐える');
  if (o.revive) s.push('倒されても1度だけ起き上がる');
  if (o.explode) s.push('倒されると爆発して全員にダメージ');
  if (o.crit) s.push(`${Math.round(o.crit * 100)}%の確率で会心（2倍）`);
  if (o.berserk) s.push('HPが半分を切ると攻撃1.6倍');
  if (o.frenzy) s.push('ターンごとに攻撃+15%');
  if (o.execute) s.push(`HPが${Math.round(o.execute * 100)}%以下の相手にとどめ`);
  const extra = [];
  if (o.ai === 'all' || o.breath || o.scream) extra.push('大人数');
  if (o.hits > 1) extra.push('出血の相手');
  if (o.armor || o.guard) extra.push('攻撃の強い相手');
  if (o.regen || o.revive || o.drain || o.mend) extra.push('長い戦い');
  if (o.surprise || o.opener) extra.push('最初の一撃');
  if (o.ai === 'back') extra.push('後ろの魔法使い・僧侶');
  if (o.ai === 'priest') extra.push('僧侶がいるとき');
  const hn = hint([...new Set(gives)], o, extra);
  return (s.length ? s.join('。') : '特別な能力はない') + (hn ? `（得意：${hn}）` : '');
}
const TRAP_DROP = ['swap', 'pull', 'shuffle', 'bait', 'chain', 'payMoved', 'perKill', 'poison', 'burn', 'chill', 'sleep', 'weaken', 'vuln', 'bleed', 'freeze', 'stuck', 'healcut', 'percent', 'execute', 'undetectable', 'wounded', 'fresh', 'crowd', 'lone', 'entry', 'deep', 'pay', 'payAny', 'shatter', 'wakeHit', 'detonate', 'ignite', 'spread', 'amp'];
const ORDER_T = ['name', 'ch', 'desc', 'rank', 'place', 'target', 'shots', 'vis', 'base', 'grow'];
let nT = 0, nM = 0;
for (const [k, T] of Object.entries(E.TRAPS)) {
  if (!(k in TR)) throw new Error('trap spec missing ' + k);
  const o = { ...T }; TRAP_DROP.forEach(f => delete o[f]);
  parse(TR[k], o);
  if (T.execute && o.execute) o.execute = T.execute;
  o.desc = trapDesc(o);
  const out = {}; ORDER_T.forEach(f => { if (f in o) out[f] = o[f]; }); for (const f in o) if (!(f in out)) out[f] = o[f];
  const re = new RegExp(`\\n    ${k}: \\{"name".*\\},\\n`);
  const line = `\n    ${k}: ${JSON.stringify(out).replace(/,"/g, ', "').replace(/":/g, '": ')},\n`;
  if (!re.test(html)) { const at = html.indexOf('\n  };\n  const MONSTERS = {'); html = html.slice(0, at) + line.slice(0, -1) + html.slice(at); }
  else html = html.replace(re, line);
  nT++;
}
for (const [k, M] of Object.entries(E.MONSTERS)) {
  const o = { ...M };
  // 元の状態異常かける能力はスペックに書いたものだけ残す
  MON_DROP.forEach(f => delete o[f]);
  if (MO[k]) parse(MO[k], o);
  o.desc = monDesc(o);
  const re = new RegExp(`\\n    ${k}: \\{"name".*\\},\\n`);
  const MON_SECTION = html.indexOf('  const MONSTERS = {');
  const idx = html.slice(MON_SECTION).search(re);
  if (idx < 0 || idx > html.slice(MON_SECTION).indexOf('  const CLASSES = {')) { const at = html.indexOf('\n  };\n  const CLASSES = {'); html = html.slice(0, at) + `\n    ${k}: ${JSON.stringify(o).replace(/,"/g, ', "').replace(/":/g, '": ')},` + html.slice(at); nM++; continue; }
  const at = MON_SECTION + idx;
  const line = html.slice(at).match(re)[0];
  html = html.slice(0, at) + `\n    ${k}: ${JSON.stringify(o).replace(/,"/g, ', "').replace(/":/g, '": ')},\n` + html.slice(at + line.length);
  nM++;
}
fs.writeFileSync(P, html);
console.log('traps', nT, 'mons', nM);
