# ch74 昔の★★★罠13種の絵を入れ替える（部屋の絵・アイコン・発動中の絵）。何度実行しても同じ結果
import re, sys
sys.path.insert(0, '.')
import t74a, t74b
P = '/home/user/An-Impossible-Dungeon/prototype/index.html'
src = open(P, encoding='utf-8').read()
T = {**t74a.T, **t74b.T}
for k in T:
    for key in ['t_' + k, 't_' + k + '_on', 'i_' + k]:
        src = re.sub(r'\n  ' + key + r': \[[^\n]*\],', '', src)
src = src.replace('\n  // ch74 昔の★★★罠の描き直し（docs/art/art74）', '')
lines = ['  // ch74 昔の★★★罠の描き直し（docs/art/art74）']
for k, f in T.items():
    d = f()
    lines.append('  t_%s: %s,' % (k, d['t']))
    if 'on' in d: lines.append('  t_%s_on: %s,' % (k, d['on']))
    lines.append('  i_%s: %s,' % (k, d['i']))
a = src.index('\n  // ch73 新しい★★★')
src = src[:a] + '\n' + '\n'.join(lines) + src[a:]
open(P, 'w', encoding='utf-8').write(src)
print('ok', len(lines) - 1)
