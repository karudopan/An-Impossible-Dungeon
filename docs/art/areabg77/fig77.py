# ch77 図：探索先の背景（前/後）と、カードでの見え方（前/後）
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, '/home/user/An-Impossible-Dungeon/docs/art/areabg')
import scenes77, scenes as old
from PIL import Image, ImageDraw, ImageFont
T = sys.argv[1] if len(sys.argv) > 1 else 'tour76'
F = ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', 26)
JA = {'forest': '森', 'mine': '廃坑', 'cave': '洞窟', 'swamp': '沼地', 'grave': '墓地', 'castle': '古城', 'volcano': '火山', 'witchwood': '魔女の森', 'ruins': '古代遺跡', 'dragonnest': '竜の巣', 'abyssgate': '魔界の門', 'demoncastle': '魔王城', 'skytemple': '天空の神殿'}
names = list(old.SC); W = 7; S = 4; cell = 48 * S + 8
rows = (len(names) + W - 1) // W
top = 40
cards = [f for f in ('forest', 'castle', 'ruins', 'skytemple')]
crop = lambda im: im.crop((0, 0, im.width, round(im.height * 0.43)))
ca = [crop(Image.open(f'{T}/after_{n}.png').convert('RGB')) for n in cards]
cb = [crop(Image.open(f'{T}/after77_{n}.png').convert('RGB')) for n in cards]
cw = 540; ch = round(ca[0].height * cw / ca[0].width)
H = top + rows * (cell * 2 + 40) + 60 + len(cards) * (ch + 10) + 20
Wd = W * cell + 90
c = Image.new('RGB', (Wd, H), (20, 22, 34)); d = ImageDraw.Draw(c)
d.text((Wd // 2, 8), '探索先の背景（上：前　下：後）', font=F, fill=(230, 230, 240), anchor='mt')
y = top
for r in range(rows):
    d.text((8, y + cell // 2), '前', font=F, fill=(200, 200, 210), anchor='lm')
    d.text((8, y + cell + 24 + cell // 2), '後', font=F, fill=(255, 220, 120), anchor='lm')
    for i, n in enumerate(names[r * W:(r + 1) * W]):
        x = 60 + i * cell
        c.paste(old.SC[n]().img(S), (x, y)); c.paste(scenes77.SC[n]().image(S), (x, y + cell + 24))
        d.text((x + cell // 2 - 4, y + cell + 2), JA[n], font=ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', 18), fill=(200, 200, 210), anchor='mt')
    y += cell * 2 + 40
d.text((Wd // 2, y + 10), '見つけたもののカード（左：前　右：後）', font=F, fill=(230, 230, 240), anchor='mt')
y += 50
for a, b in zip(ca, cb):
    c.paste(a.resize((cw, ch)), (Wd // 2 - cw - 8, y)); c.paste(b.resize((cw, ch)), (Wd // 2 + 8, y)); y += ch + 10
c.save(os.path.join(HERE, '..', 'fig77.png')); print(c.size)
