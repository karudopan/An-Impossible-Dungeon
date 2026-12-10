# ch70: 描き直した絵を index.html の同じ名前の行に差し替える
import re, importlib
from lib70 import *
src = open(HTML, encoding='utf8').read()
n = 0
def put(key, rows):
    global src, n
    pat = re.compile(r'(\n  ' + re.escape(key) + r': )\[[^\]]*\]')
    m = pat.search(src); assert m, key
    body = '[' + ', '.join("'" + r + "'" for r in rows) + ']'
    src = src[:m.start()] + m.group(1) + body + src[m.end():]; n += 1
for mname in ['traps_a', 'traps_b', 'traps_c', 'traps_d', 'mons']:
    m = importlib.import_module(mname); noout = getattr(m, 'NOOUT', set())
    for k, rows in m.NEW.items():
        fin = lambda r: r if k in noout else outline(r, len(r[0]), len(r))
        if isinstance(rows[0], list):
            for f, r in enumerate(rows): put(k + str(f), fin(r))
        else: put(k, fin(rows))
open(HTML, 'w', encoding='utf8').write(src)
print('replaced', n)
