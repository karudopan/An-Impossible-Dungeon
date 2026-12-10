# ch70 の図：城の前後（1日目・10日目）＋描き直した罠とモンスターの前後
import importlib, json, sys
from PIL import Image, ImageDraw, ImageFont
from lib70 import *
SCR = '/tmp/claude-0/-home-user-An-Impossible-Dungeon/65626c7c-2b7b-554e-849f-e081df262cbe/scratchpad/'
PRE = SCR + 'pre70.html'
src_pre = open(PRE, encoding='utf8').read()
def old_pre(key):
    import re
    m = re.search(r'\n  ' + key + r': (\[[^\]]*\])', src_pre)
    return json.loads(m.group(1).replace("'", '"'))
def new_now(key):
    return old(key)
F = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
import os
font = ImageFont.truetype(F, 15) if os.path.exists(F) else ImageFont.load_default()
small = ImageFont.truetype(F, 12) if os.path.exists(F) else ImageFont.load_default()
names = json.load(open(SCR + 'art/names70.json'))
keys = []
for m in ['traps_a', 'traps_b', 'traps_c', 'traps_d']:
    keys += [(k, k) for k in importlib.import_module(m).NEW]
for k in importlib.import_module('mons').NEW: keys.append((k, k + '0'))
W = 1400
# 城
s1 = [Image.open(SCR + f'tour70/{t}_surf_d{d}.png') for t in ('pre', 'now') for d in (1, 10)]
sw = 680; sh = round(s1[0].height * sw / s1[0].width)
s1 = [im.resize((sw, sh), Image.NEAREST) for im in s1]
cell_w, SC = 136, 4
rows = (len(keys) + 9) // 10
H = 40 + 2 * (sh + 26) + 50 + rows * 112 + 20
out = Image.new('RGB', (W, H), '#1a1c2c'); d = ImageDraw.Draw(out)
d.text((14, 8), '城の土台：前（上）→ 後（下）。城の下に山の色がのぞいて浮いて見えていたのを、町の下に丘を足して地面につなげた', fill='#f4f4f4', font=font)
y = 40
for i, im in enumerate(s1):
    x = 14 + (i % 2) * (sw + 12); yy = y + (i // 2) * (sh + 26)
    out.paste(im, (x, yy)); d.text((x, yy + sh + 3), ('前' if i < 2 else '後') + ('・1日目' if i % 2 == 0 else '・10日目（夜）'), fill='#94b0c2', font=small)
y += 2 * (sh + 26) + 10
d.text((14, y), '分かりにくかった罠34種・モンスター6種を描き直し（左＝前、右＝後）', fill='#f4f4f4', font=font); y += 34
for i, (nm, key) in enumerate(keys):
    x = 14 + (i % 10) * cell_w; yy = y + (i // 10) * 112
    d.rectangle([x, yy, x + cell_w - 8, yy + 104], fill='#333c57')
    a, b = img(old_pre(key), SC), img(new_now(key), SC)
    if a.width > 64: a = a.resize((64, 64), Image.NEAREST); b = b.resize((64, 64), Image.NEAREST)
    out.paste(a, (x + 2, yy + 4)); out.paste(b, (x + 64, yy + 4))
    d.text((x + 4, yy + 84), names.get(nm, nm), fill='#f4f4f4', font=small)
out.save(sys.argv[1])
print(out.size)
