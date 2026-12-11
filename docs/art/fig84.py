# ch84 図：占い師と魔王の描き直し（変更前／変更後を、基準の勇者・僧侶・戦士と並べる）
# python3 fig84.py <old.html> <new.html> <out.png>
import sys, re, json
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
T = ImageFont.truetype(FP, 28); F = ImageFont.truetype(FP, 22); N = ImageFont.truetype(FP, 17)
OLD, NEW, OUT = sys.argv[1:4]
def load(path):
    h = open(path, encoding='utf-8').read()
    blk = h[h.index('const SP_PAL = {'):]; blk = blk[:blk.index('};')]
    pal = dict(re.findall(r"'(.)': '(#[0-9a-fA-F]{6})'", blk))
    spr = {}
    for l in h.split('\n'):
        m = re.match(r"^  (\w+)([01]): (\['[^\]]*\]),$", l)
        if m: spr[m.group(1) + m.group(2)] = json.loads(m.group(3).replace("'", '"'))
    return pal, spr
po, so = load(OLD); pn, sn = load(NEW)
NAME = dict(warrior='戦士', priest='僧侶', hero='勇者', darkmage='闇の魔導士', seer='占い師', maou='魔王')
def draw(rows, pal, sc):
    im = Image.new('RGBA', (16 * sc, 16 * sc), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c != '.': d.rectangle([x * sc, y * sc, x * sc + sc - 1, y * sc + sc - 1], fill=pal[c])
    return im
pad, sc = 28, 9; cell = 16 * sc + 24
W = pad * 2 + 7 * cell + 40
img = Image.new('RGB', (W, 820), (18, 20, 32)); d = ImageDraw.Draw(img)
d.text((pad, 18), '占い師と魔王を描き直し：勇者・僧侶・戦士と同じ体つき（頭8マス・目は7〜8行目・同じ足元）', font=T, fill=(240, 240, 248))
def row(y, label, col, items):
    d.text((pad, y + 60), label, font=F, fill=col)
    for i, (k, pal, spr, f) in enumerate(items):
        x = pad + 110 + i * cell
        im = draw(spr[k + f], pal, sc); img.paste(im, (x, y), im)
        d.text((x + 8 * sc, y + 16 * sc + 6), NAME[k] + ('' if f == '0' else '（歩き）'), font=N, fill=(210, 210, 222), anchor='mt')
row(70, '基準', (160, 200, 255), [(k, pn, sn, '0') for k in ['warrior', 'priest', 'hero', 'darkmage']])
row(290, '変更前', (150, 150, 165), [(k, po, so, f) for k in ['seer', 'maou'] for f in '01'])
row(510, '変更後', (255, 205, 117), [(k, pn, sn, f) for k in ['seer', 'maou'] for f in '01'])
notes = ['占い師：紫のターバンに金の宝石、星柄の紺のローブ、右手に水晶玉。黒髪を顔の両脇にたらす',
         '魔王：曲がった角＋金の冠、紫の肌に赤い目、赤い高襟とマント、金縁の紺の鎧、赤い宝珠の杖。闇の魔導士（灰色の顔）と見分けがつく']
for i, t in enumerate(notes): d.text((pad, 730 + i * 34), t, font=N, fill=(220, 220, 232))
img.save(OUT); print(img.size)
