# ch67 の図：商人（前→後）／掘り出し物で手に入ったもの（新しい種類・重ねた）
from PIL import Image
names = ['pre_tr67_ja_shop', 'tr67_ja_shop', 'bag67_ja_egg', 'bag67_en_egg_merged']
W, H, G = 390, 844, 12
out = Image.new('RGB', (len(names) * W + (len(names) - 1) * G, H), (7, 8, 26))
for i, n in enumerate(names):
    im = Image.open('tour67/' + n + '.png').convert('RGB')
    im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS).crop((0, 0, W, H))
    out.paste(im, (i * (W + G), 0))
out.save('/home/user/An-Impossible-Dungeon/docs/art/bag67.png', optimize=True)
print(out.size)
