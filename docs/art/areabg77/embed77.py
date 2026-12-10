# ch77 新しい探索先の背景を PNG にしてページの AREA_IMG に入れる（何度実行しても同じ）
import sys, io, base64, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes77
from PIL import Image
def exact_png(rgb):
    px = list(rgb.getdata())
    cols = sorted(set(px)); idx = {c: i for i, c in enumerate(cols)}
    p = Image.new('P', rgb.size); p.putpalette([v for c in cols for v in c]); p.putdata([idx[c] for c in px])
    assert list(p.convert('RGB').getdata()) == px
    b = io.BytesIO(); p.save(b, 'PNG', optimize=True); return b.getvalue(), len(cols)
P = sys.argv[1] if len(sys.argv) > 1 else '/home/user/An-Impossible-Dungeon/prototype/index.html'
s = open(P, encoding='utf8').read()
order = ['forest', 'mine', 'cave', 'swamp', 'grave', 'castle', 'volcano', 'witchwood', 'ruins', 'dragonnest', 'abyssgate', 'demoncastle', 'skytemple']
out = {}
for n in order:
    data, nc = exact_png(scenes77.SC[n]().image(1)); out[n] = 'data:image/png;base64,' + base64.b64encode(data).decode()
    print(n, nc, 'colors', len(data), 'bytes')
js = "const AREA_IMG = {\n" + ",\n".join(f"  {k}: '{v}'" for k, v in out.items()) + "\n};\n"
a = s.index("const AREA_IMG = {"); b = s.index("const areaBG = id =>")
s = s[:a] + js + s[b:]
open(P, 'w', encoding='utf8').write(s)
