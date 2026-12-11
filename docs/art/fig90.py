# ch90 図：地上（変更前→変更後・昼と夜）、冒険者風のピコ、冒険者図鑑
# python3 fig90.py <変更前の地上のフォルダ> <変更後の地上のフォルダ> <ch90_test.js の SHOT フォルダ> <index.html> <out.png>
import sys, re, json
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
T = ImageFont.truetype(FP, 30); F = ImageFont.truetype(FP, 20)
PRE, POST, SHOT, HTML, OUT = sys.argv[1:6]
pad = 24; cw = 390
def crop_surface(p):   # 画面の上（地上）だけ。390×844 の画面を2倍で撮ったもの
    im = Image.open(p); return im.crop((0, 240, 780, 660)).resize((cw, 210), Image.LANCZOS)
# ピコの絵（SP_PAL と SPR16 から描く）
s = open(HTML, encoding='utf8').read()
pal = dict(re.findall(r"'(.)': '(#[0-9a-fA-F]{6})'", s[s.index('const SP_PAL'):s.index('const SPR16')]))
def spr(rows, k=10):
    im = Image.new('RGBA', (len(rows[0]) * k, len(rows) * k), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch in pal: d.rectangle([x * k, y * k, x * k + k - 1, y * k + k - 1], fill=pal[ch])
    return im
def rows_of(src, key):
    m = re.search(r"\n  " + key + r": (\[[^\]]*\])", src); return json.loads(m.group(1).replace("'", '"'))
pre_html = open(PRE + '/../pre90.html', encoding='utf8').read() if len(sys.argv) < 7 else open(sys.argv[6], encoding='utf8').read()
old = spr(rows_of(pre_html, 'pico0'), 8); new0, new1 = spr(rows_of(s, 'pico0'), 10), spr(rows_of(s, 'pico1'), 10)
adv = [spr(rows_of(s, k), 10) for k in ('warrior0', 'dancer0', 'hero0')]
W = pad * 5 + cw * 4
row1 = 210 + 40; row2 = 560
H = 80 + row1 * 1 + 30 + row2 + pad
img = Image.new('RGB', (W, H), (18, 20, 32)); d = ImageDraw.Draw(img)
d.text((pad, 22), '地上を探索先と同じ描き方に・ピコを冒険者と同じ16×16に・冒険者図鑑', font=T, fill=(240, 240, 248))
y = 80
for i, (lab, p) in enumerate([('変更前（昼）', PRE + '/top_4.png'), ('変更後（昼）', POST + '/top_4.png'), ('変更前（夜）', PRE + '/top_9.png'), ('変更後（夜）', POST + '/top_9.png')]):
    x = pad + i * (cw + pad)
    d.text((x, y), lab, font=F, fill=(255, 214, 120) if '後' in lab else (180, 186, 210))
    img.paste(crop_surface(p), (x, y + 30))
y += row1 + 30
# ピコ
x = pad
d.text((x, y), 'ピコ：変更前（20×20の胸から上）', font=F, fill=(180, 186, 210))
img.paste(old, (x + 20, y + 36), old)
d.text((x, y + 230), '変更後（16×16の全身・2コマで手を振る）', font=F, fill=(255, 214, 120))
img.paste(new0, (x + 20, y + 266), new0); img.paste(new1, (x + 200, y + 266), new1)
d.text((x, y + 440), '冒険者（くらべる用）', font=F, fill=(180, 186, 210))
for i, a in enumerate(adv):
    sm = a.resize((96, 96), Image.NEAREST); img.paste(sm, (x + 20 + i * 120, y + 470), sm)
# 図鑑
for i, (lab, p, top) in enumerate([('冒険者図鑑：戦うと載る', SHOT + '/ja_adv_list.png', 340), ('くわしく：特徴・時期・回数', SHOT + '/ja_adv_detail.png', 540), ('魔王軍は夜の地上が背景', SHOT + '/ja_adv_boss.png', 580)]):
    xx = pad + (i + 1) * (cw + pad)
    d.text((xx, y), lab, font=F, fill=(255, 214, 120))
    im = Image.open(p); im = im.crop((0, top, 780, min(im.height, top + 2 * (row2 - 34))))
    im = im.resize((cw, im.height * cw // 780), Image.LANCZOS)
    img.paste(im, (xx, y + 34))
img.save(OUT); print('saved', OUT, img.size)
