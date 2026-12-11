# ch87 図：引き継ぎ（前回の子を自動で選ぶ）・罠の枠は1部屋1回・新しいヒント、と費用の表
# python3 fig87.py <ch87_test.js の SHOT フォルダ> <out.png>
import sys
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
T = ImageFont.truetype(FP, 30); F = ImageFont.truetype(FP, 21); N = ImageFont.truetype(FP, 17)
D, OUT = sys.argv[1:3]
SH = [('ja_gameover_heir.png', 'ゲームオーバー：前回の子を自動で選択'), ('ja_tools.png', '大工道具：広げた部屋は選べない'),
      ('ja_tip_event.png', 'ヒント：イベント'), ('ja_tip_book.png', 'ヒント：才能の書'),
      ('ja_tip_legend.png', 'ヒント：伝説の冒険者'), ('ja_tip_spell.png', 'ヒント：呪文'),
      ('ja_tip_widened.png', 'ヒント：罠の枠は1部屋1回'), ('ja_tip_heir.png', 'ヒント：引き継ぎ')]
w, h, pad = 300, 650, 24
cols = 4; rows = 2
W = pad + cols * (w + pad); H = 80 + rows * (h + 46) + 330
img = Image.new('RGB', (W, H), (18, 20, 32)); d = ImageDraw.Draw(img)
d.text((pad, 22), '引き継ぎ・D・POINT・罠の枠・新しい要素のヒント', font=T, fill=(240, 240, 248))
for i, (f, cap) in enumerate(SH):
    x = pad + (i % cols) * (w + pad); y = 80 + (i // cols) * (h + 46)
    im = Image.open(f'{D}/{f}').convert('RGB').resize((w, h), Image.LANCZOS)
    img.paste(im, (x, y)); d.rectangle([x - 1, y - 1, x + w, y + h], outline=(70, 76, 110))
    d.text((x + w // 2, y + h + 10), cap, font=N, fill=(255, 214, 120), anchor='mt')
y0 = 80 + rows * (h + 46) + 10
tab = [('', '変更前', '変更後'),
       ('引き継ぎ枠 +1 の費用（Lvごと）', '40 + 30×Lv（1枠目40・5枠目160）', '30 + 15×Lv（1枠目30・5枠目90）'),
       ('引き継ぎ枠を10枠増やす合計', '1750 DP', '975 DP'),
       ('ゲームオーバーで手に入るD・POINT', '進んだ日数×2 ＋ 本番×10 ＋ …', '進んだ日数×2.5 ＋ 本番×10 ＋ …'),
       ('例：30日（本番3回）／100日で勇者撃退', '90 ／ 400', '105 ／ 450'),
       ('罠の枠を増やす（道具・ごほうび等）', '同じ部屋に何回でも', '1部屋に1回まで（広い床の+1は別）')]
cw = [440, 470, 470]
for r, row in enumerate(tab):
    y = y0 + r * 50; x = pad
    for c, t in enumerate(row):
        bg = (40, 44, 70) if r == 0 else (28, 31, 48)
        d.rectangle([x, y, x + cw[c] - 4, y + 44], fill=bg)
        col = (160, 200, 255) if r == 0 else (255, 214, 120) if c == 2 else (222, 222, 234)
        d.text((x + 10, y + 12), t, font=N if c else F if r else N, fill=col)
        x += cw[c]
img.save(OUT); print(img.size)
