# ch88 図：ゲーム名の変更（タイトル画面の変更前・変更後、日本語・英語）
# python3 fig88.py <変更前の name88_test.js 出力> <変更後の出力> <out.png>
import sys
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
T = ImageFont.truetype(FP, 30); N = ImageFont.truetype(FP, 19)
OLD, NEW, OUT = sys.argv[1:4]
SH = [(OLD, 'ja', '変更前（日本語）'), (NEW, 'ja', '変更後（日本語）'), (OLD, 'en', '変更前（英語）'), (NEW, 'en', '変更後（英語）')]
w, pad, top = 330, 24, 80
h = 330 * 844 // 390 * 3 // 5  # 上60%（ロゴの部分）だけ切り出す
W = pad + 4 * (w + pad); H = top + h + 56
img = Image.new('RGB', (W, H), (18, 20, 32)); d = ImageDraw.Draw(img)
d.text((pad, 22), 'ゲーム名「クリアできないダンジョンを作ろう」／Build an Unclearable Dungeon', font=T, fill=(240, 240, 248))
for i, (D, lang, cap) in enumerate(SH):
    x = pad + i * (w + pad)
    im = Image.open(f'{D}/t88_{lang}_390.png').convert('RGB')
    im = im.crop((0, 0, im.width, im.height * 3 // 5)).resize((w, h), Image.LANCZOS)
    img.paste(im, (x, top)); d.rectangle([x - 1, top - 1, x + w, top + h], outline=(70, 76, 110))
    d.text((x + w // 2, top + h + 14), cap, font=N, fill=(255, 214, 120), anchor='mt')
img.save(OUT)
