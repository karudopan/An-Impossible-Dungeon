# ch80 図：才能の書の持ち越し（ゲームオーバー・引き継いだ子・次のゲームの手持ち）
# python3 fig80.py <shot80_over.png> <shot80_heir.png> <shot80_bag.png> <out.png>
import sys
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
F = ImageFont.truetype(FP, 24); S = ImageFont.truetype(FP, 19); T = ImageFont.truetype(FP, 30)
shots = [Image.open(p).convert('RGB') for p in sys.argv[1:4]]
cap = ['① ゲームオーバーでも書は残る', '② 引き継いだ子は書つき', '③ 次のゲームの手持ちに書']
W, H = shots[0].size
pad = 24; top = 70; bot = 110
img = Image.new('RGB', (pad + 3 * (W + pad), top + H + 40 + bot), (18, 20, 32))
d = ImageDraw.Draw(img)
d.text((pad, 20), '才能の書は次のゲームへ持ち越す（使った書は戻らない）', font=T, fill=(240, 240, 248))
for i, im in enumerate(shots):
    x = pad + i * (W + pad)
    img.paste(im, (x, top))
    d.rectangle([x - 2, top - 2, x + W + 1, top + H + 1], outline=(79, 180, 208), width=2)
    d.text((x + W // 2, top + H + 10), cap[i], font=F, fill=(184, 240, 255), anchor='mt')
y0 = top + H + 56
d.text((pad, y0), '落ちる確率：襲来の撃退 10% → 3%、本番 45% → 15%', font=F, fill=(240, 240, 248))
d.text((pad, y0 + 36), '持ち越した書・引き継いだ子の書は、ゲームをまたいでたまっていく。重なった子の2冊目は手持ちへ。', font=S, fill=(200, 200, 210))
img.save(sys.argv[4])
print(img.size)
