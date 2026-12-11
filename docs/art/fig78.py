# ch78 図：才能（Lv3・6・10で3択）の画面3枚と、自動プレイの結果
# python3 fig78.py <shot78_up.png> <shot78_pick.png> <shot78_detail.png> <out.png>
import sys
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
F = ImageFont.truetype(FP, 24); S = ImageFont.truetype(FP, 18); T = ImageFont.truetype(FP, 30)
shots = [Image.open(p).convert('RGB') for p in sys.argv[1:4]]
cap = ['① 強化画面：才能を選べる子を案内', '② 3つの候補から1つ選ぶ', '③ 詳細：身につけた才能']
W, H = shots[0].size
pad = 24; top = 70; bot = 300
img = Image.new('RGB', (pad + 3 * (W + pad), top + H + 40 + bot), (18, 20, 32))
d = ImageDraw.Draw(img)
d.text((pad, 20), '才能：Lv3・Lv6・Lv10で、伸ばす代わりに何かが下がる「育て方」を1つずつ選ぶ', font=T, fill=(240, 240, 248))
for i, im in enumerate(shots):
    x = pad + i * (W + pad)
    img.paste(im, (x, top))
    d.rectangle([x - 2, top - 2, x + W + 1, top + H + 1], outline=(79, 180, 208), width=2)
    d.text((x + W // 2, top + H + 10), cap[i], font=F, fill=(184, 240, 255), anchor='mt')
# 自動プレイ（中くらいのD・POINT、300回×乱数4通りの平均。才能はランダムに選ぶ／下がる量の少ないものを選ぶ）
y0 = top + H + 60
d.text((pad, y0), '自動プレイ（中くらいのD・POINT・300回×乱数4通りの平均）', font=F, fill=(240, 240, 248))
rows = [('才能なし', [61.2, 10.2, 2.1], (150, 150, 165)),
        ('才能をランダムに選ぶ', [69.8, 19.5, 4.7], (79, 180, 208)),
        ('下がる量が少ない才能を選ぶ', [63.2, 12.2, 2.9], (255, 215, 94))]
cols = ['100日', '150日', '200日']
cx = [pad + 380, pad + 760, pad + 1000]
bw = 230
for j, c in enumerate(cols):
    d.text((pad + 360 + j * (bw + 70), y0 + 40), c, font=S, fill=(200, 200, 210))
for r, (name, vals, col) in enumerate(rows):
    y = y0 + 70 + r * 52
    d.text((pad, y + 6), name, font=F, fill=col)
    for j, v in enumerate(vals):
        x = pad + 360 + j * (bw + 70)
        d.rectangle([x, y, x + bw, y + 32], fill=(34, 38, 58))
        d.rectangle([x, y, x + int(bw * v / 100), y + 32], fill=col)
        d.text((x + bw + 6, y + 16), f'{v:.0f}%' if v >= 10 else f'{v:.1f}%', font=S, fill=(230, 230, 236), anchor='lm')
d.text((pad, y0 + 240), 'すべて最大のD・POINT：300日 才能なし36% → ランダム35%・控えめ40%（引き継ぎLv21で最初から3つ）', font=S, fill=(200, 200, 210))
img.save(sys.argv[4])
print(img.size)
