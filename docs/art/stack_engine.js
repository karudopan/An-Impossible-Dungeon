// ch59：状態異常の重ね（エンジン）
const fs = require('fs'); const html = fs.readFileSync(process.argv[2] || '/home/user/An-Impossible-Dungeon/prototype/index.html', 'utf8');
const E = new Function(html.split('// ENGINE START')[1].split('// ENGINE END')[0] + ';return Engine;')();
let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('NG', m); } };
const party = [{ cls: 'warrior', lv: 12 }, { cls: 'priest', lv: 12 }, { cls: 'mage', lv: 12 }];
function game(rooms) {
  const s = E.newGame(E.seeded(1), {}, []); s.items = []; s.rooms = [];
  const add = (k, t, lv, trait) => { const it = { id: s.nextId++, kind: k, type: t, lv, exp: 0 }; if (trait) it.trait = trait; s.items.push(it); return it.id; };
  for (const r of rooms) s.rooms.push({ traps: (r.t || []).map(x => add('trap', x, r.lv || 5)), trapSlots: 3, mon: r.m ? add('mon', r.m, r.lv || 5, r.tr) : null, type: r.type || 'basic' });
  return s;
}
const run = (s, seed = 3, p = party) => E.battle(s, p, E.seeded(seed), true, {});
const maxSt = (res, ch) => Math.max(0, ...res.events.flatMap(e => e.st).map(x => { const m = (x || '').match(new RegExp(ch + '(\\d+)')); return m ? +m[1] : 0; }));
// 1) 罠は2重ね、何度も当たる罠は1回1重ね、上限3
let r = run(game([{ t: ['swampgas'] }]));
let ev = r.events.find(e => e.type === 'trap');
t(ev.st.every(x => x === '毒2'), 'trap gives 2 stacks ' + ev.st);
r = run(game([{ t: ['swampgas', 'swampgas'] }]));
t(maxSt(r, '毒') === 3, 'cap 3 without aura ' + maxSt(r, '毒'));
r = run(game([{ t: ['beehive'] }]));
ev = r.events.find(e => e.type === 'trap');
t(ev.st.some(x => x === '毒1' || x === '毒2' || x === '毒3'), 'multi trap 1 per shot ' + ev.st);
// 2) オーラで6重ね（別の部屋に置いても効く）
r = run(game([{ t: ['swampgas', 'swampgas', 'swampgas'] }, { m: 'slime', tr: 'mpoison' }]));
t(maxSt(r, '毒') === 6, 'aura trait -> 6 ' + maxSt(r, '毒'));
r = run(game([{ t: ['swampgas', 'swampgas', 'swampgas'] }, { m: 'hydra' }]));
t(maxSt(r, '毒') === 6, 'hydra innate aura -> 6');
t(E.MONSTERS.hydra.aura === 'poison' && E.MONSTERS.phoenix.aura === 'burn' && E.MONSTERS.grizzly.aura === 'bleed' && E.MONSTERS.witch.aura === 'curse', 'innate auras');
// 3) 毒のダメージは重ね×5%
const s3 = game([{ t: ['swampgas'] }, {}]); r = run(s3);
const pe = r.events.find(e => e.type === 'poison'), before = r.events[r.events.indexOf(pe) - 1];
const dmg = before.hp.map((h, i) => h - pe.hp[i]); const mh = r.party.map(a => a.maxhp);
t(dmg.every((d, i) => d === Math.min(before.hp[i], Math.ceil(mh[i] * 0.05 * 2))), 'poison tick = 2 stacks x5% ' + dmg + ' / ' + mh);
// 4) やけどは1回ごとに1重ね減る
r = run(game([{ t: ['torchtrap'] }, { m: 'slime', lv: 1 }]));
const bs = r.events.filter(e => e.type === 'burn').map(e => e.st.join(','));
t(bs.length >= 1, 'burn ticks ' + JSON.stringify(bs));
// 5) 活かす役：重ねるほど強い
const hit = (n) => { const s = game([{ t: Array(n).fill('swampgas').concat(['acorn']), lv: 5 }, { m: 'slime', tr: 'mpoison' }]); const res = run(s); const e = res.events.find(x => x.type === 'trap' && /どんぐり/.test(x.text)); return e.text; };
const t1 = hit(1), t2 = hit(2);
t(/毒（2重ね）を突いた/.test(t1) && /毒（4重ね）を突いた/.test(t2), 'payoff names stacks ' + t1 + ' / ' + t2);
// ダメージ倍率そのもの：同じ冒険者・同じ罠で、毒2重ねと4重ね（HPで頭打ちにならないよう高レベルの冒険者）
const big = [{ cls: 'warrior', lv: 40 }, { cls: 'priest', lv: 40 }];
const hd = n => { const s = game([{ t: Array(n).fill('swampgas').concat(['acorn']), lv: 3 }, { m: 'slime', tr: 'mpoison' }]); const res = run(s, 3, big); const i = res.events.findIndex(x => x.type === 'trap' && /どんぐり/.test(x.text)); return res.events[i - 1].hp[0] - res.events[i].hp[0]; };
const d1 = hd(1), d2 = hd(2);
t(d2 > d1 * 1.15, 'more stacks more damage ' + d1 + ' -> ' + d2);
// 6) 毒爆ぜ：重ねを消費
r = run(game([{ t: ['swampgas', 'swampgas', 'toxicfog'] }]));
ev = r.events.filter(e => e.type === 'trap').pop();
t(/毒（3重ね）が一気に回った/.test(ev.text), 'detonate uses stacks ' + ev.text);
// 7) 弱体・もろいの倍率
r = run(game([{ t: ['acid'] }, { m: 'slime', lv: 3 }]));
t(maxSt(r, '脆') === 2, 'vuln 2 stacks');
// 8) 伝染は重ねごとうつす
let spreadOk = false;
for (let sd = 1; sd < 30 && !spreadOk; sd++) { const res = run(game([{ t: ['blowdart', 'blowdart'] }, { m: 'broom' }]), sd); const e = res.events.find(x => x.type === 'matk'); if (e && e.st.filter(x => /毒[23]/.test(x)).length >= 2) spreadOk = true; }
t(spreadOk, 'spread copies stacks');
// 9) 呪術（2倍重なる）
r = run(game([{ t: ['swampgas'], type: 'brew' }]));
t(r.events.find(e => e.type === 'trap').st.every(x => x === '毒3'), 'amp room doubles (capped 3)');
// 10) 呪文「呪いの霧」は弱体3・もろさ3
const s10 = game([{ m: 'slime', lv: 1 }]); r = E.battle(s10, party, E.seeded(2), true, { casts: [{ id: 'curse', hook: 1 }] });
const sp = r.events.find(e => e.type === 'spell');
t(sp.st.every(x => x.includes('弱3') && x.includes('脆3')), 'curse spell -> 3/3 ' + sp.st);
// 11) 浄化の冒険者には効かない
r = E.battle(game([{ t: ['swampgas'] }]), party, E.seeded(3), true, { traits: ['purify'] });
t(r.events.find(e => e.type === 'trap').st.every(x => x === ''), 'purify blocks');
// 12) 説明：数字が出る
t(/2重ね/.test(E.TRAPS.swampgas.desc) && /1重ね/.test(E.MONSTERS.hornet.desc) && /重ねるごとに\+20%/.test(E.TRAPS.acorn.desc) && /オーラ/.test(E.MONSTERS.hydra.desc), 'descs');
console.log('ok', ok, 'bad', bad);
