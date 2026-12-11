# ch89 図：説明文の見直し（変更前→変更後の例）と、詳細画面の「用語」欄
# python3 fig89.py <ch89_test.js の SHOT フォルダ> <out.png>
import sys
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
T = ImageFont.truetype(FP, 30); F = ImageFont.truetype(FP, 19); N = ImageFont.truetype(FP, 17)
D, OUT = sys.argv[1:3]
EX = [
  ('罠「毒の罠」系', '毒を2重ね（部屋に入るたびダメージ）', '毒を2つ重ねる'),
  ('特性「毒喰らい」', '毒の相手に1.6倍（重ねるごとに+20%）', '毒の相手に1.6倍のダメージ（重なるほど増える）'),
  ('特性「毒爆ぜ」', '毒の相手には毒4回分を一気に与える（重ねが多いほど大きい。毒は消える）', '毒の相手に、毒4回分のダメージをまとめて与える（毒は消える）'),
  ('特性「伝染」', '攻撃した相手の状態異常を、重ねた数ごとほかの冒険者全員にうつす', '攻撃した相手の状態異常を、重なった数のまま、ほかの冒険者全員にうつす'),
  ('モンスター（呪いの爪）', '攻撃のたび弱体を1重ね（1重ねにつき反撃-10%）', '攻撃のたびに弱体を1つ重ねる（数値は用語欄：反撃-12%）'),
  ('特性「毒の重ねがけ」', 'オーラ：ダンジョン全体で、毒を6重ねまでためられる（ふつうは3）', 'ダンジョン全体で、毒を6つまで重ねられる（ふつうは3つ）'),
  ('才能の書「びっくり箱」', '当たると並びをばらばらにし、動かされた相手に1.4倍', '当たると並びをばらばらにし、並びを崩された相手に1.4倍のダメージ'),
  ('冒険者「占い師」', '起きている間、モンスターの出会った瞬間の技（引きずり出し・かく乱・威圧・子守唄・瘴気・冷気・叫び声・不意打ち・金縛り）を見抜いて防ぐ', '起きている間、モンスターが出会った瞬間に使う技（不意打ち・子守唄・叫び声など）を見抜いて防ぐ'),
  ('遊び方「イベント発生」', '…日は使わない。迷子・宝箱・流れ星・密偵・地図をくれる探検家・呪文をくれる魔法使いなど11種類（同じ周に同じイベントは1回まで）。', '…上のピンクの帯をタップして、選択肢を選ぶ。日は使わない。'),
]
def wrap(t, f, w):
  out, cur = [], ''
  for ch in t:
    if f.getlength(cur + ch) > w: out.append(cur); cur = ch
    else: cur += ch
  return out + [cur]
cw = [230, 470, 470]; pad = 24; lh = 25
rows = []
for name, a, b in EX:
  la, lb = wrap(a, F, cw[1] - 20), wrap(b, F, cw[2] - 20)
  rows.append((name, la, lb, max(len(la), len(lb)) * lh + 18))
tabW = sum(cw); sw = 360; sh = round(sw * 1688 * 0.62 / 780)
W = pad * 3 + tabW + sw; H = max(80 + 40 + sum(r[3] for r in rows), 80 + sh + 40) + pad
img = Image.new('RGB', (W, H), (18, 20, 32)); d = ImageDraw.Draw(img)
d.text((pad, 22), '説明文の見直し：短く、何が何倍かはっきり。状態異常の意味は「用語」欄へ', font=T, fill=(240, 240, 248))
x0, y = pad, 80
for i, h in enumerate(['どこの文', '変更前', '変更後']):
  d.rectangle([x0 + sum(cw[:i]), y, x0 + sum(cw[:i + 1]) - 2, y + 34], fill=(44, 48, 78))
  d.text((x0 + sum(cw[:i]) + 10, y + 7), h, font=F, fill=(255, 214, 120))
y += 40
for k, (name, la, lb, h) in enumerate(rows):
  bg = (28, 31, 50) if k % 2 else (23, 26, 42)
  d.rectangle([x0, y, x0 + tabW - 2, y + h - 4], fill=bg)
  d.text((x0 + 10, y + 9), name, font=N, fill=(200, 206, 224))
  for j, ln in enumerate(la): d.text((x0 + cw[0] + 10, y + 9 + j * lh), ln, font=F, fill=(170, 150, 160))
  for j, ln in enumerate(lb): d.text((x0 + cw[0] + cw[1] + 10, y + 9 + j * lh), ln, font=F, fill=(180, 240, 170))
  y += h
sx = pad * 2 + tabW
im = Image.open(f'{D}/ja_detail_terms.png').convert('RGB')
im = im.crop((0, round(im.height * 0.38), im.width, im.height)).resize((sw, sh), Image.LANCZOS)
img.paste(im, (sx, 80)); d.rectangle([sx - 1, 79, sx + sw, 80 + sh], outline=(70, 76, 110))
d.text((sx + sw // 2, 80 + sh + 10), '詳細画面の下に「用語」欄（数値はゲームの値）', font=N, fill=(255, 214, 120), anchor='mt')
img.save(OUT)
