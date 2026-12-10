# ch72 の図：新しい10職の絵と効果／罠を外しても位置が動かない部屋の画面
import sys; sys.path.insert(0, '.')
from PIL import Image, ImageDraw, ImageFont
from lib70 import img, old
JP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
f16, f13 = ImageFont.truetype(JP, 17), ImageFont.truetype(JP, 13)
CL = [('merchant', '商人', '21日目〜', '倒すとお金が多い'), ('knight', '騎士', '41日目〜', '罠を2回まで盾で防ぐ'),
      ('berserker', '狂戦士', '61日目〜', 'HP半分以下で反撃1.8倍'), ('herbalist', '薬師', '71日目〜', '毒・やけど・出血を治す'),
      ('dancer', '踊り子', '81日目〜', '仲間が攻撃を15%かわす'), ('monk', '武闘家', '101日目〜', '受けたダメージの25%を返す'),
      ('sage', '賢者', '111日目〜', '部屋ごとに全員を回復'), ('sapper', '工兵', '121日目〜', '見破られない罠も見破る'),
      ('samurai', '侍', '131日目〜', '最初の反撃が2.5倍'), ('seer', '占い師', '141日目〜', '出会った瞬間の技を防ぐ')]
SC = 5; CW, CH = 200, 140
W = CW * 5 + 20
room = Image.open('../tour72/ja_room.png'); room = room.crop((0, 340, 780, 1220)).resize((390, 440))
H = 50 + CH * 2 + 20 + 40 + 440 + 20
im = Image.new('RGB', (W, H), '#1a1c2c'); d = ImageDraw.Draw(im)
d.text((12, 14), '新しい冒険者10職（職ごとに違う対策が要る）', font=f16, fill='#ffcd75')
for i, (k, nm, day, eff) in enumerate(CL):
    x, y = 10 + (i % 5) * CW, 46 + (i // 5) * CH
    d.rectangle([x + 3, y, x + CW - 3, y + CH - 6], fill='#262b44', outline='#333c57')
    sp = img(old(k + '0'), SC); im.paste(sp, (x + (CW - sp.width) // 2, y + 4))
    d.text((x + 10, y + 86), nm, font=f16, fill='#f4f4f4'); d.text((x + CW - 80, y + 89), day, font=f13, fill='#94b0c2')
    d.text((x + 10, y + 110), eff, font=f13, fill='#a7f070')
y0 = 46 + CH * 2 + 14
d.text((12, y0), '罠を外しても、残りの罠は同じ枠のまま（前は上に詰まっていた）', font=f16, fill='#ffcd75')
im.paste(room, (10, y0 + 32))
tx = 420
lines = ['部屋1：罠1・罠2を置いて、罠1を外した',
         '　前：罠2が1つ目の枠へ移動', '　今：罠2は2つ目の枠のまま', '　次に置く罠は空いた1つ目の枠へ', '',
         '冒険者を倒したときのズーム', '　前：歩き出す前の位置に固定され、', '　　　罠まで歩いて倒れると別の場所が映った',
         '　今：倒れる冒険者そのものを追って映す', '　　　（自分でカメラを動かしていても戻る）']
for j, t in enumerate(lines): d.text((tx, y0 + 40 + j * 26), t, font=f16 if not t.startswith('　') else f13, fill='#f4f4f4' if not t.startswith('　') else '#c2c3c7')
im.save('../tour72/fig72.png'); print(im.size)
