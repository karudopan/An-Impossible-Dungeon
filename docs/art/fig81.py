# ch81 図：UIの統一（変更前 / 変更後）
# python3 fig81.py <beforeDir> <afterDir> <out.png>   ※ docs/art/ui81/tour81.js で撮った画面
import sys
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
F = ImageFont.truetype(FP, 22); T = ImageFont.truetype(FP, 30); S = ImageFont.truetype(FP, 18)
B, A, OUT = sys.argv[1:4]
names = [('03_menu', 'メニュー'), ('08_item', '詳細'), ('16_event', 'イベント'), ('22_bosscheck', '確認')]
crop = (0, 150, 390, 760)
W, H = crop[2] - crop[0], crop[3] - crop[1]
pad, top, lab = 20, 64, 34
img = Image.new('RGB', (pad + len(names) * (W + pad) + 40, top + 2 * (H + lab + 10) + 70), (18, 20, 32))
d = ImageDraw.Draw(img)
d.text((pad, 18), 'UIの統一：ウィンドウ・見出し・情報の欄・札を、ボタンと同じドット絵の枠に', font=T, fill=(240, 240, 248))
for r, (dirn, rl, col) in enumerate([(B, '変更前', (150, 150, 165)), (A, '変更後', (255, 205, 117))]):
    y = top + r * (H + lab + 10)
    d.text((pad + 6, y + 4), rl, font=F, fill=col)
    for i, (n, cap) in enumerate(names):
        x = pad + 40 + i * (W + pad)
        im = Image.open(f'{dirn}/{n}.png').convert('RGB').crop(crop)
        img.paste(im, (x, y + lab))
        d.rectangle([x - 2, y + lab - 2, x + W + 1, y + lab + H + 1], outline=col, width=2)
        if r == 0: d.text((x + W // 2, y + 6), cap, font=F, fill=(220, 220, 230), anchor='mt')
d.text((pad, img.height - 52), 'ウィンドウの外枠は角の欠けた4重の枠に金の鋲、見出しはどの画面も同じ帯と印、欄は平らな枠（用途ごとに色違い）、札は同じ高さと形。', font=S, fill=(200, 200, 210))
img.save(OUT); print(img.size)
