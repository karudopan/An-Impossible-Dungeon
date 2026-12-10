# ch64 の図：言語選択 → 英語のタイトル → ホーム → 戦いの結果 → 遊び方
from PIL import Image, ImageDraw
names = ['l1_pick', 'l3_title_en', 'e_home', 'e_result', 'e_help']
W, H, G = 390, 844, 12
out = Image.new('RGB', (len(names) * W + (len(names) - 1) * G, H), (7, 8, 26))
for i, n in enumerate(names):
    out.paste(Image.open('tour64/' + n + '.png').resize((W, H), Image.LANCZOS), (i * (W + G), 0))
out.save('/home/user/An-Impossible-Dungeon/docs/art/i18n64.png', optimize=True)
print(out.size)
