// ch59：重ね（スタック）に合わせて罠・モンスターの説明を作り直す。生まれつきのオーラを4種に
const fs = require('fs');
const P = '/home/user/An-Impossible-Dungeon/prototype/index.html';
const syn = fs.readFileSync('/home/user/An-Impossible-Dungeon/docs/art/syn_data.js', 'utf8');
let body = syn.slice(syn.indexOf('const SN ='), syn.indexOf('\n', syn.indexOf('const SN ='))) + '\n' + syn.slice(syn.indexOf('const TGT'), syn.indexOf('const TRAP_DROP'));
const sub = (a, b) => { if (!body.includes(a)) throw new Error('miss ' + a.slice(0, 60)); body = body.split(a).join(b); };
// 状態異常をかける文：罠は2重ね（何度も当たる罠は1回1重ね）、モンスターは攻撃のたび1重ね
sub(/const GIVE = \{.*\n/.exec(body)[0], `const EXPL = { poison: '部屋に入るたびダメージ', burn: 'ターンごとにダメージ。1重ねずつ減る', chill: '2回で凍りつき、反撃も回復もできない', sleep: 'モンスターに殴られるまで反撃できない', weak: '1重ねにつき反撃-10%', vuln: '1重ねにつき受けるダメージ+10%', bleed: '攻撃を受けるたびに追加ダメージ' };
const STN = { poison: '毒', burn: 'やけど', bleed: '出血', weak: '弱体', vuln: 'もろさ' };
let NST = 2;
const GV = k => STN[k] ? \`\${STN[k]}を\${NST}重ね\` : k === 'chill' ? '凍えさせる' : '眠らせる';
const GIVE = new Proxy({}, { get: (o, k) => \`\${GV(k)}（\${EXPL[k]}）\` });
`);
sub(/const GIVE_SHORT = \{.*\n/.exec(body)[0], 'const GIVE_SHORT = new Proxy({}, { get: (o, k) => GV(k) });\n');
// 2つ以上かけるときの説明（GIVE の中のかっこを使っていた）
sub("gives.map(k => GIVE[k].match(/（(.*)）/) ? SN[k] + '：' + GIVE[k].match(/（(.*)）/)[1] : '').filter(Boolean).join('／')", "gives.map(k => SN[k] + '：' + EXPL[k]).join('／')");
sub("const head = o.target === 'multi'", "NST = o.target === 'multi' ? 1 : 2;\n  const head = o.target === 'multi'");
sub("for (const k of atkG) { s.push('攻撃で' + GIVE[k]); gives.push(k); }", "NST = 1;\n  for (const k of atkG) { s.push((STN[k] ? '攻撃のたび' : '攻撃で') + GIVE[k]); gives.push(k); }");
sub("s.push('3ターンごとに全員へ炎の息（やけどにする）')", "s.push('3ターンごとに全員へ炎の息（やけどを1重ね）')");
sub("s.push('出会った瞬間、全員を毒にする')", "s.push('出会った瞬間、全員に毒を2重ね')");
// 活かす側：重ねた数で伸びる
sub("if (o.pay) for (const k in o.pay) out.push(`${AT[k]}相手に${(1 + o.pay[k]).toFixed(1).replace(/\\.0$/, '')}倍`);",
    "if (o.pay) for (const k in o.pay) out.push(`${AT[k]}相手に${(1 + o.pay[k]).toFixed(1).replace(/\\.0$/, '')}倍` + (STN[k] ? '（重ねるごとに+20%）' : ''));");
sub("out.push(`相手の状態異常1つにつきダメージ+", "out.push(`相手の状態異常1種類につきダメージ+");
sub("out.push('毒の相手には毒3回分を一気に与える（毒は消える）')", "out.push('毒の相手には毒4回分を一気に与える（重ねが多いほど大きい。毒は消える）')");
sub("out.push('やけどの相手にはやけど4回分を一気に与える（やけどは消える）')", "out.push('やけどの相手にはやけど4回分を一気に与える（重ねが多いほど大きい。やけどは消える）')");
sub("out.push('当たった相手の状態異常を、ほかの冒険者全員にうつす')", "out.push('当たった相手の状態異常を、重ねた数ごとほかの冒険者全員にうつす')");
sub("out.push('この部屋の状態異常の効き目が2倍')", "out.push('この部屋では状態異常が2倍重なる')");
sub("if (o.payMoved) out.push", "if (o.aura) out.push(`オーラ：ダンジョン全体で、${{ poison: '毒', burn: 'やけど', bleed: '出血', curse: '弱体ともろさ' }[o.aura]}を6重ねまでためられる`);\n  if (o.payMoved) out.push");
sub("if (o.payAny) h.push('状態異常を重ねたあと');", "if (o.payAny) h.push('状態異常の種類を増やしたあと');\n  if (o.aura) h.push(`${{ poison: '毒', burn: 'やけど', bleed: '出血', curse: '弱体・もろさ' }[o.aura]}をかける仲間を増やす`);");
const G = new Function(body + ';return {trapDesc,monDesc};')();

let html = fs.readFileSync(P, 'utf8');
const E = new Function(html.split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')();
const AURA = { hydra: 'poison', phoenix: 'burn', grizzly: 'bleed', witch: 'curse' };
const fmt = o => JSON.stringify(o).replace(/,"/g, ', "').replace(/":/g, '": ');
let n = 0;
const put = (k, o, from, to) => {
  const a = html.indexOf(from), b = html.indexOf(to, a);
  const re = new RegExp(`\\n    ${k}: \\{"name".*\\},\\n`);
  const seg = html.slice(a, b); const m = seg.match(re); if (!m) throw new Error('no line ' + k);
  html = html.slice(0, a) + seg.replace(re, `\n    ${k}: ${fmt(o)},\n`) + html.slice(b); n++;
};
for (const [k, T] of Object.entries(E.TRAPS)) { const o = { ...T }; o.desc = G.trapDesc({ ...o }); put(k, o, '  const TRAPS = {', '  const MONSTERS = {'); }
for (const [k, M] of Object.entries(E.MONSTERS)) { const o = { ...M }; if (AURA[k]) o.aura = AURA[k]; o.desc = G.monDesc({ ...o }); put(k, o, '  const MONSTERS = {', '  const CLASSES = {'); }
fs.writeFileSync(P, html);
console.log('rewrote', n);
for (const k of ['beehive', 'swampgas', 'acorn', 'toxicfog', 'blackflame', 'roar']) console.log(k, G.trapDesc({ ...E.TRAPS[k] }));
for (const k of ['hydra', 'witch', 'grizzly', 'phoenix', 'croc', 'lich', 'dragonking', 'cauldron']) { const o = { ...E.MONSTERS[k] }; if (AURA[k]) o.aura = AURA[k]; console.log(k, G.monDesc(o)); }
