# ch79 図：才能の書（撃退で落ちる・使う・詳細）の画面3枚と、自動プレイの結果
# python3 fig79.py <shot79_drop.png> <shot79_pick.png> <shot79_detail.png> <out.png>
import sys
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
F = ImageFont.truetype(FP, 24); S = ImageFont.truetype(FP, 18); T = ImageFont.truetype(FP, 30)
shots = [Image.open(p).convert('RGB') for p in sys.argv[1:4]]
cap = ['① 撃退でときどき書が落ちる', '② 詳細から1冊使う', '③ 付け替え・外す（書は消える）']
W, H = shots[0].size
pad = 24; top = 70; bot = 250
img = Image.new('RGB', (pad + 3 * (W + pad), top + H + 40 + bot), (18, 20, 32))
d = ImageDraw.Draw(img)
d.text((pad, 20), '才能の書：冒険者の職業ごとに3冊（全69冊）。モンスター・罠1つに1冊', font=T, fill=(240, 240, 248))
for i, im in enumerate(shots):
    x = pad + i * (W + pad)
    img.paste(im, (x, top))
    d.rectangle([x - 2, top - 2, x + W + 1, top + H + 1], outline=(79, 180, 208), width=2)
    d.text((x + W // 2, top + H + 10), cap[i], font=F, fill=(184, 240, 255), anchor='mt')
# 自動プレイ（中くらいのD・POINT、300回×乱数4通りの平均。才能はランダムに選ぶ／下がる量の少ないものを選ぶ）
y0 = top + H + 60
d.text((pad, y0), '自動プレイ（中くらいのD・POINT・300回×乱数8通りの平均）', font=F, fill=(240, 240, 248))
rows = [('書を使わない', [71.7, 21.6, 8.0], (150, 150, 165)),
        ('落とした書を使う', [75.7, 27.5, 9.8], (79, 180, 208))]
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
d.text((pad, y0 + 200), '撃退で落ちる確率：襲来10%・本番45%（1回のゲームで使う書はおよそ8冊）。すべて最大のD・POINT：300日 39% → 49%', font=S, fill=(200, 200, 210))
img.save(sys.argv[4])
print(img.size)
