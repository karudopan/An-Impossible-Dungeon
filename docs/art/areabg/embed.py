import scenes, io, base64
from PIL import Image
def exact_png(rgb):
    px = list(rgb.get_flattened_data()) if hasattr(rgb, 'get_flattened_data') else list(rgb.getdata())
    cols = sorted(set(px)); idx = {c: i for i, c in enumerate(cols)}
    p = Image.new('P', rgb.size); p.putpalette([v for c in cols for v in c]); p.putdata([idx[c] for c in px])
    assert list(p.convert('RGB').getdata()) == px
    b = io.BytesIO(); p.save(b, 'PNG', optimize=True); return b.getvalue()
out = {n: 'data:image/png;base64,' + base64.b64encode(exact_png(f().img(1))).decode() for n, f in scenes.SC.items()}
print('bytes', sum(len(v) for v in out.values()))
js = "const AREA_IMG = {\n" + ",\n".join(f"  {k}: '{v}'" for k, v in out.items()) + "\n};\n"
p = '/home/user/An-Impossible-Dungeon/prototype/index.html'
s = open(p, encoding='utf8').read()
a = s.index("const AREA_IMG = {"); b = s.index("const areaBG = id =>")
s = s[:a] + js + s[b:]
open(p, 'w', encoding='utf8').write(s)
