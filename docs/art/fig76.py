# ch76 図：探索のカード（前/後）と図鑑の詳細（前/後）
from PIL import Image, ImageDraw, ImageFont
import sys
D = sys.argv[1] if len(sys.argv) > 1 else 'tour76'
F = ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', 30)
cmp = Image.open(f'{D}/cmp.png').convert('RGB')
cmp = cmp.resize((1100, round(cmp.height * 1100 / cmp.width)), Image.LANCZOS)
zb = Image.open(f'{D}/before_zkd2.png').convert('RGB').crop((150, 130, 630, 610))
za = Image.open(f'{D}/after_zkd2.png').convert('RGB').crop((150, 130, 630, 610))
W, pad = 1100, 50
H = pad + cmp.height + 60 + pad + 480 + 30
c = Image.new('RGB', (W, H), (20, 22, 34)); d = ImageDraw.Draw(c)
d.text((W // 4, 10), '前', font=F, fill=(220, 220, 230), anchor='mt')
d.text((W * 3 // 4, 10), '後', font=F, fill=(255, 220, 120), anchor='mt')
c.paste(cmp, (0, pad))
y = pad + cmp.height + 30
d.text((W // 2, y), '図鑑の詳細（森）', font=F, fill=(220, 220, 230), anchor='mt')
y += 50
c.paste(zb, (W // 4 - 240, y)); c.paste(za, (W * 3 // 4 - 240, y))
c.save(f'{D}/../fig76.png')
print(c.size)
