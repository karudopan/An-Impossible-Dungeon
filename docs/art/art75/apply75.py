# ch75 ★★の罠36種の絵を入れ替える（部屋の絵・アイコン・発動中の絵）。何度実行しても同じ結果
import re, sys
sys.path.insert(0, '.')
import u75a, u75b, u75c
P = '/home/user/An-Impossible-Dungeon/prototype/index.html'
src = open(P, encoding='utf-8').read()
T = {**u75a.T, **u75b.T, **u75c.T}
for k in T:
    for key in ['t_' + k, 't_' + k + '_on', 'i_' + k]:
        src = re.sub(r'\n  ' + key + r': \[[^\n]*\],', '', src)
src = src.replace('\n  // ch75 ★★の罠の描き直し（docs/art/art75）', '')
lines = ['  // ch75 ★★の罠の描き直し（docs/art/art75）']
for k, f in T.items():
    d = f()
    lines.append('  t_%s: %s,' % (k, d['t']))
    if 'on' in d: lines.append('  t_%s_on: %s,' % (k, d['on']))
    lines.append('  i_%s: %s,' % (k, d['i']))
a = src.index('\n  // ch74 昔の★★★罠の描き直し')
src = src[:a] + '\n' + '\n'.join(lines) + src[a:]
open(P, 'w', encoding='utf-8').write(src)
print('ok', len(T), len(lines) - 1)
