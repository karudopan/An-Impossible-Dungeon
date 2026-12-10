# ch69 の図：部屋（強化・全部外す）／一覧（選んで売る）／強化画面（部屋ごと・上に残る操作）／戦闘（ドラッグで見回す）
from PIL import Image
names = ['ui69_ja_room', 'ui69_ja_multi', 'ui69_ja_up', 'ui69_ja_battle']
W, H, G = 390, 844, 12
out = Image.new('RGB', (len(names) * W + (len(names) - 1) * G, H), (7, 8, 26))
for i, n in enumerate(names):
    out.paste(Image.open('tour69/' + n + '.png').convert('RGB').resize((W, H), Image.LANCZOS), (i * (W + G), 0))
out.save('/home/user/An-Impossible-Dungeon/docs/art/ui69.png', optimize=True)
print(out.size)
