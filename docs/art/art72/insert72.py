# ch72: 新しい10職の絵を index.html の bard1 の後ろに入れる（もう入っていれば置き換える）
import re, sys
sys.path.insert(0, '.')
from advs import NEW, frames
P = '/home/user/An-Impossible-Dungeon/prototype/index.html'
src = open(P, encoding='utf-8').read()
lines = []
for k, v in NEW.items():
    f0, f1 = frames(v)
    for i, f in enumerate((f0, f1)):
        key = f'{k}{i}'
        src = re.sub(r'\n  ' + key + r': \[[^\n]*\],', '', src)
        lines.append(f"  {key}: [" + ', '.join(f"'{r}'" for r in f) + '],')
m = re.search(r'\n  bard1: \[[^\n]*\],', src)
src = src[:m.end()] + '\n' + '\n'.join(lines) + src[m.end():]
open(P, 'w', encoding='utf-8').write(src)
print('inserted', len(lines))
