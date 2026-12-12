# ch96 図：編成の枠ボタン・枠を選んで置く・本番中の呪文の詳細・お守りで候補6つ・最初の探索先の入れ替え
# python3 fig96.py <ch96_test.js のスクリーンショットのフォルダ> <out.png>
import sys
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
T = ImageFont.truetype(FP, 30); F = ImageFont.truetype(FP, 20)
DIR, OUT = sys.argv[1:3]
shots = [('bag', '編成：枠をタップして置く・入れ替え'), ('pickroom', '手持ちの「置く」：枠を選べる'), ('spell', '本番中：呪文の詳細（戦闘は一時停止）'), ('charm6', 'お守り：候補が6つ'), ('explore', '2回目から：最初の探索先が入れ替わる')]
# 下半分（シート）だけ切り出す
crop = (0, 300, 780, 1688)
ims = [Image.open(f'{DIR}/ch96_ja_{k}.png').convert('RGB').crop(crop) for k, _ in shots]
s = 0.5; w, h = int(780 * s), int(1388 * s); pad = 20
W = pad + len(ims) * (w + pad); H = 70 + 34 + h + pad
img = Image.new('RGB', (W, H), (18, 20, 32)); d = ImageDraw.Draw(img)
d.text((pad, 18), 'ch96：編成を扱いやすく・呪文の詳細・お守り6つ・最初の探索先の入れ替え', font=T, fill=(240, 240, 248))
for i, (im, (_, lab)) in enumerate(zip(ims, shots)):
    x = pad + i * (w + pad)
    d.text((x, 70), lab, font=F, fill=(240, 210, 120))
    img.paste(im.resize((w, h), Image.LANCZOS), (x, 104))
img.save(OUT); print(OUT, img.size)
