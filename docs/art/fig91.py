# ch91 図：商人5種とピコ（変更前→変更後・冒険者とくらべる）と、右から来る冒険者・帰る商人
# python3 fig91.py <変更前の index.html> <変更後の index.html> <ch91_test.js の SHOT フォルダ> <out.png>
import sys, re, json
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
T = ImageFont.truetype(FP, 30); F = ImageFont.truetype(FP, 20); S = ImageFont.truetype(FP, 16)
PRE, POST, SHOT, OUT = sys.argv[1:5]
def load(p):
    s = open(p, encoding='utf8').read()
    pal = dict(re.findall(r"'(.)': '(#[0-9a-fA-F]{6})'", s[s.index('const SP_PAL'):s.index('const SPR16')]))
    def rows(k):
        m = re.search(r"\n  " + k + r": (\[[^\]]*\])", s); return json.loads(m.group(1).replace("'", '"'))
    return pal, rows
def spr(pal, rows, k=6):
    im = Image.new('RGBA', (len(rows[0]) * k, len(rows) * k), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch in pal: d.rectangle([x * k, y * k, x * k + k - 1, y * k + k - 1], fill=pal[ch])
    return im
P0, R0 = load(PRE); P1, R1 = load(POST)
NAMES = [('pico0', 'ピコ'), ('mm_mon0', 'モンスター商人'), ('mm_trap0', '罠商人'), ('mm_explorer0', '探索者'), ('mm_magic0', '魔具商人'), ('mm_wizard0', '魔法使い')]
ADV = ['warrior0', 'thief0', 'priest0', 'mage0', 'hero0']
pad, cell = 24, 140
W = pad * 2 + cell * 8; H = 80 + 3 * (cell + 40) + 40 + 330 + pad
img = Image.new('RGB', (W, H), (18, 20, 32)); d = ImageDraw.Draw(img)
d.text((pad, 22), '商人とピコを冒険者と同じ骨格に・冒険者は地上の右から・襲来で商人は帰る', font=T, fill=(240, 240, 248))
y = 80
for lab, P, R, keys, col in [('変更前', P0, R0, [k for k, _ in NAMES], (180, 186, 210)), ('変更後', P1, R1, [k for k, _ in NAMES], (255, 214, 120)), ('冒険者（くらべる用）', P1, R1, ADV, (180, 186, 210))]:
    d.text((pad, y), lab, font=F, fill=col)
    for i, k in enumerate(keys):
        rows = R(k); sc = 6 if len(rows) <= 16 else 5
        im = spr(P, rows, sc); x = pad + i * cell + (cell - im.width) // 2
        d.rectangle([pad + i * cell + 4, y + 30, pad + i * cell + cell - 4, y + 30 + cell - 8], fill=(58, 64, 88))
        img.paste(im, (x, y + 30 + (cell - 8 - im.height) // 2), im)
        if keys is not ADV: d.text((pad + i * cell + 8, y + 32), dict(NAMES)[k], font=S, fill=(230, 230, 240))
    y += cell + 40
d.text((pad, y), '商人が来ている日（左）→ 襲来を選ぶと商人は帰り、冒険者は右から歩いてくる（右）', font=F, fill=(255, 214, 120))
for i, f in enumerate(['home_merchant.png', 'raid_walkin.png']):
    im = Image.open(SHOT + '/' + f).crop((0, 240, 780, 660)).resize((560, 302), Image.LANCZOS)
    img.paste(im, (pad + i * 580, y + 30))
img.save(OUT); print('saved', OUT, img.size)
