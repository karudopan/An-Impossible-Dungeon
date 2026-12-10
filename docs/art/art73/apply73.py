# ch73 新しい★★★26種を index.html に入れる（データ・探索先の表・絵）。何度実行しても同じ結果
import re, sys, json
sys.path.insert(0, '.')
from lib73 import fin, bob
from data73 import TR, MO, line_trap, line_mon
import m_a, m_b, m_c, t_a, t_b
P = '/home/user/An-Impossible-Dungeon/prototype/index.html'
TUNE = json.load(open('tune73.json')) if len(sys.argv) > 1 and sys.argv[1] == 'tuned' else {}
src = open(P, encoding='utf-8').read()
def drop(key):
    global src
    src = re.sub(r'\n    ' + key + r': \{[^\n]*\},', '', src)
    for suf in ['0', '1', '', '_on']:
        for pre in ['m_', 't_', 'p_', 'i_']:
            src = re.sub(r'\n  ' + pre + key + suf + r': \[[^\n]*\],', '', src)
for t in TR: drop(t[0])
for m in MO: drop(m[0])
# データ
tl = [line_trap(t, *TUNE.get(t[0], [None, None])) for t in TR]
ml = [line_mon(m, *TUNE.get(m[0], [None, None])) for m in MO]
a = src.index('\n  };\n  const MONSTERS = {'); src = src[:a] + '\n' + '\n'.join(tl) + src[a:]
a = src.index('\n  };\n  const CLASSES = {'); src = src[:a] + '\n' + '\n'.join(ml) + src[a:]
# 探索先の表：★★★を足し、★★★が出る合計の割合は前と同じにする
POST = '''
  // ch73: どの探索先にも★★★を2種ずつ（罠・モンスターとも）。★★★が出る合計の割合は前と同じ（1種あたりは半分）
  for (const p of PLACES) for (const [kind, D] of [['trap', TRAPS], ['mon', MONSTERS]]) {
    const add = Object.keys(D).filter(k => D[k].place === p.id && D[k].rank === 3 && !p.table.some(e => e[1] === k));
    if (!add.length) continue;
    const old = p.table.filter(e => e[0] === kind && D[e[1]].rank === 3);
    const w = +(old.reduce((t, e) => t + e[2], 0) / (old.length + add.length)).toFixed(3);
    old.forEach(e => { e[2] = w; });
    p.table.splice(p.table.indexOf(old[old.length - 1]) + 1, 0, ...add.map(k => [kind, k, w]));
  }
'''
if '// ch73: どの探索先にも' not in src:
    anchor = "    PLACES.push({ ...np, tier: 4, unlock: 99, map: true, table });\n  }\n"
    assert src.count(anchor) == 1
    src = src.replace(anchor, anchor + POST)
# 絵
def spr(key, rows): return f"  {key}: [" + ', '.join(f"'{r}'" for r in rows) + '],'
FR1 = {'jackal': lambda r: [x.replace('r', 'Y').replace('R', 'W') if i in (6,) else x for i, x in enumerate(r)],
       'thunderbird': lambda r: bob(r, 23), 'succubus': lambda r: bob(r, 23), 'puppetmaster': lambda r: bob(r, 14),
       'centipede': lambda r: bob(r, 17), 'frostwyrm': lambda r: bob(r, 19), 'toadking': lambda r: bob(r, 19)}
lines = []
for M in (m_a.M, m_b.M, m_c.M):
    for k, f in M.items():
        r = f().rows(); r1 = FR1.get(k, lambda r: bob(r, 18))(r)
        lines += [spr('m_' + k + '0', fin(r)), spr('m_' + k + '1', fin(r1))]
for T in (t_a.T, t_b.T):
    for k, f in T.items():
        d = f()
        lines.append(spr('t_' + k, d['t']))
        if 'on' in d: lines.append(spr('t_' + k + '_on', d['on']))
        if 'p' in d: lines.append(spr('p_' + k, d['p']))
        lines.append(spr('i_' + k, d['i']))
a = src.index('const SPR16 = {'); b = src.index('\n};', a)
src = src[:b] + '\n  // ch73 新しい★★★（docs/art/art73）\n' + '\n'.join(lines) + src[b:] if '// ch73 新しい★★★' not in src else src[:b] + '\n' + '\n'.join(lines) + src[b:]
# ドリルは回さない
if "'minecart', 'drill'" not in src: src = src.replace("const NO_SPIN = ['minecart'];", "const NO_SPIN = ['minecart', 'drill'];")
open(P, 'w', encoding='utf-8').write(src)
print('ok', len(tl), len(ml), len(lines))
