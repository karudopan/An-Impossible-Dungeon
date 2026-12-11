# ch90 地上の絵（日1〜10と夜 'calm'）を PNG にしてページの SURF_IMG に入れる（何度実行しても同じ）
# python3 embed90.py [index.html]
import sys, io, base64, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import surface90
from PIL import Image
def exact_png(rgb):
    px = list(rgb.convert("RGB").get_flattened_data() if hasattr(rgb, "get_flattened_data") else rgb.getdata())
    cols = sorted(set(px)); idx = {c: i for i, c in enumerate(cols)}
    p = Image.new('P', rgb.size); p.putpalette([v for c in cols for v in c]); p.putdata([idx[c] for c in px])
    assert list(p.convert("RGB").get_flattened_data() if hasattr(p, "get_flattened_data") else p.convert("RGB").getdata()) == px
    b = io.BytesIO(); p.save(b, 'PNG', optimize=True); return b.getvalue(), len(cols)
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../prototype/index.html')
s = open(P, encoding='utf8').read()
out, tot = {}, 0
for t in surface90.ORDER:
    data, nc = exact_png(surface90.render(int(t) if t != 'calm' else t).image(1))
    out[t] = 'data:image/png;base64,' + base64.b64encode(data).decode(); tot += len(data)
    print(t, nc, 'colors', len(data), 'bytes')
print('total', tot)
js = ("// ch90 地上（空・山・町・森・野原）の絵。docs/art/surface90/surface90.py で描いた日ごとの1枚（1〜10日目と夜）\n"
      "const SURF_IMG = {\n" + ",\n".join(f"  '{k}': '{v}'" for k, v in out.items()) + "\n};\n")
a = s.find("// ch90 地上（空・山・町・森・野原）の絵。")
if a < 0: a = b = s.index("// ch90 地上の絵の読みこみ")
else: b = s.index("// ch90 地上の絵の読みこみ")
s = s[:a] + js + s[b:]
open(P, 'w', encoding='utf8').write(s)
