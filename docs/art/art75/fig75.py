# ch75 図：★★の罠の描き直し（前／後。後はアイコン・部屋の絵・発動中の絵）
import re, sys, json
sys.path.insert(0, '.')
from lib70 import img
from PIL import Image, ImageDraw, ImageFont
NEW = '/home/user/An-Impossible-Dungeon/prototype/index.html'; OLD = sys.argv[2] if len(sys.argv) > 2 else '../old75.html'
def spr(path):
    s = open(path, encoding='utf8').read(); a = s.index('const SPR16 = {'); b = s.index('\n};', a); o = {}
    for m in re.finditer(r'\n  (\w+): (\[[^\n]*\]),', s[a:b]): o[m.group(1)] = json.loads(m.group(2).replace("'", '"'))
    return o, s
N, src = spr(NEW); O, _ = spr(OLD)
import u75a, u75b, u75c
K = list(u75a.T) + list(u75b.T) + list(u75c.T)
VT = {'pit': 'pit', 'saw': 'saw', 'barrel': 'barrel', 'blade': 'blade', 'spikewall': 'spikewall', 'flower': 'flower', 'vine': 'vine', 'acid': 'acid', 'mirror': 'mirror', 'bolt': 'boltrod', 'tchest': 'tchest'}
name = {m.group(1): m.group(2) for m in re.finditer(r'\n    (\w+): \{"name": \(EN \? "[^"]*" : "([^"]*)"\)', src)}
F = ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', 18); FS = ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', 15)
k = 4; CW, CH = 492, 17 * k + 34
COLS = 3; W = (CW + 8) * COLS + 8; H = 56 + CH * 12
out = Image.new('RGB', (W, H), '#1a1c2c'); d = ImageDraw.Draw(out)
d.text((16, 14), '★★の罠の描き直し（左：前　右：今回［アイコン・部屋の絵・発動中］）', font=F, fill='#ffcd75')
for n, key in enumerate(K):
    x0 = 8 + (n % COLS) * (CW + 8); y0 = 50 + (n // COLS) * CH
    d.rectangle([x0, y0, x0 + CW, y0 + CH - 6], fill='#262b44' if (n // COLS) % 2 else '#2c3352')
    d.text((x0 + 10, y0 + CH - 30), name.get(key, key), font=FS, fill='#f4f4f4')
    x = x0 + 10
    vis = O.get('t_' + key) or O.get(VT.get(key, ''), None)
    for r in [O.get('i_' + key), vis]:
        if r: out.paste(img(r, k), (x, y0 + 6)); x += len(r[0]) * k + 6
    d.text((x + 2, y0 + 26), '→', font=F, fill='#ffcd75'); x += 26
    for r in [N.get('i_' + key), N.get('t_' + key), N.get('t_' + key + '_on')]:
        if r: out.paste(img(r, k), (x, y0 + 6)); x += len(r[0]) * k + 6
out.save(sys.argv[1] if len(sys.argv) > 1 else 'fig74.png'); print(out.size)
