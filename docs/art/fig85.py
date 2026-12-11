# ch85 図：魔王をもう一度描き直し（ch83・ch84・ch85 の魔王を、基準の冒険者と並べる）
# python3 fig85.py <ch83.html> <ch84.html> <new.html> <out.png>
import sys, re, json
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
T = ImageFont.truetype(FP, 28); F = ImageFont.truetype(FP, 22); N = ImageFont.truetype(FP, 17)
A, B, C, OUT = sys.argv[1:5]
def load(path):
    h = open(path, encoding='utf-8').read()
    blk = h[h.index('const SP_PAL = {'):]; blk = blk[:blk.index('};')]
    pal = dict(re.findall(r"'(.)': '(#[0-9a-fA-F]{6})'", blk))
    spr = {}
    for l in h.split('\n'):
        m = re.match(r"^  (\w+)([01]): (\['[^\]]*\]),$", l)
        if m: spr[m.group(1) + m.group(2)] = json.loads(m.group(3).replace("'", '"'))
    return pal, spr
V = [load(p) for p in (A, B, C)]
pn, sn = V[2]
NAME = dict(warrior='戦士', priest='僧侶', hero='勇者', blackknight='暗黒騎士', darkmage='闇の魔導士', maou='魔王')
def draw(rows, pal, sc):
    im = Image.new('RGBA', (16 * sc, 16 * sc), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c != '.': d.rectangle([x * sc, y * sc, x * sc + sc - 1, y * sc + sc - 1], fill=pal[c])
    return im
pad, sc = 28, 8; cell = 16 * sc + 26
W = pad * 2 + 130 + 5 * cell + 150
img = Image.new('RGB', (W, 1010), (18, 20, 32)); d = ImageDraw.Draw(img)
d.text((pad, 18), '魔王をもう一度描き直し：角と冠・白い顔に赤い目・紫の炎', font=T, fill=(240, 240, 248))
def put(x, y, rows, pal, label, s=sc):
    im = draw(rows, pal, s); img.paste(im, (x, y), im)
    if label: d.text((x + 8 * s, y + 16 * s + 6), label, font=N, fill=(210, 210, 222), anchor='mt')
y = 70
d.text((pad, y + 56), '基準', font=F, fill=(160, 200, 255))
for i, k in enumerate(['warrior', 'priest', 'hero', 'blackknight', 'darkmage']):
    put(pad + 130 + i * cell, y, sn[k + '0'], pn, NAME[k])
for r, (lab, col) in enumerate([('ch83', (150, 150, 165)), ('ch84', (150, 150, 165)), ('今回', (255, 205, 117))]):
    y = 270 + r * 190; pal, spr = V[r]
    d.text((pad, y + 56), lab, font=F, fill=col)
    put(pad + 130, y, spr['maou0'], pal, '魔王')
    put(pad + 130 + cell, y, spr['maou1'], pal, '魔王（歩き）')
    for j, s in enumerate([2, 3]):   # 実際の大きさに近い表示
        put(pad + 130 + 2 * cell + 20 + j * 90, y + 40, spr['maou0'], pal, '', s)
    if r < 2:
        d.text((pad + 130 + 2 * cell + 220, y + 50), ['灰色の顔が闇の魔導士と似ていた', '紫の顔がぼやけ、牙が目に見えた'][r], font=N, fill=(190, 190, 205))
notes = ['角：冠の両側から外へ反って上に伸びる（ch83・ch84 より太く、冠とひとつながり）',
         '顔：勇者たちと同じ位置と大きさ。白い肌に赤い目。前髪の影で目元を暗くした',
         '体：紫の胸当てに赤い宝石と金の帯、左に赤いマント、右手の上に紫の炎（杖をやめて角の形を見せる）']
for i, t in enumerate(notes): d.text((pad, 870 + i * 34), t, font=N, fill=(220, 220, 232))
img.save(OUT); print(img.size)
