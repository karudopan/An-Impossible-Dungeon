# ch95 図：タイトル画面で入口へ歩く冒険者（変更前→変更後）。1コマずつ縦に並べ、6倍に拡大
# python3 fig95.py <cap95.js の出力フォルダ> <title のスクリーンショット> <out.png>
import sys
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
T = ImageFont.truetype(FP, 28); F = ImageFont.truetype(FP, 20)
DIR, SHOT, OUT = sys.argv[1:4]
K = 6; cw, ch = 70 * K, 22 * K; pad = 24
title = Image.open(SHOT).convert('RGB'); title = title.resize((title.width * 2 // 5, title.height * 2 // 5))
W = pad * 3 + 2 * cw + 30 + title.width; H = 80 + 8 * (ch + 6) + pad
img = Image.new('RGB', (W, H), (18, 20, 32)); d = ImageDraw.Draw(img)
d.text((pad, 20), 'タイトル画面：入口へ歩く冒険者も足を動かす', font=T, fill=(240, 240, 248))
for i, (tag, lab, col) in enumerate([('pre', '変更前：体ごと下がる絵', (230, 130, 130)), ('post', '変更後：足を開く→体が上がる', (140, 230, 140))]):
    x = pad + i * (cw + 30)
    d.text((x, 54), lab, font=F, fill=col)
    for k in range(8):
        im = Image.open(f'{DIR}/{tag}_{k}.png').convert('RGB').resize((cw, ch), Image.NEAREST)
        img.paste(im, (x, 84 + k * (ch + 6)))
img.paste(title, (pad * 2 + 2 * cw + 30, 84))
img.save(OUT); print(OUT, img.size)
