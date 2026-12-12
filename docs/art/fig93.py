# ch93 図：モンスター7系統の攻撃と、罠（振り子）の発動をスローで並べる
# python3 fig93.py <cap93.js の出力フォルダ> <out.png>
import sys, json
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
T = ImageFont.truetype(FP, 30); F = ImageFont.truetype(FP, 20); S = ImageFont.truetype(FP, 15)
DIR, OUT = sys.argv[1:3]
meta = json.load(open(f'{DIR}/meta.json'))
LAB = {'swing': ('斬りかかる', 'ゴブリン：下がってためて、踏みこんで斬る'), 'bounce': ('はねる', 'スライム：つぶれて跳び、着地でつぶれる'),
       'pounce': ('とびかかる', 'オオカミ：身をかがめて跳び、爪でひっかく'), 'swoop': ('急降下', 'コウモリ：舞い上がって急降下'),
       'stomp': ('踏みつける', 'ゴーレム：のび上がって踏みつけ、土ぼこりと揺れ'), 'cast': ('魔法', '魔女：光を集めて魔法の玉を撃つ'),
       'breath': ('火を吹く', 'サラマンダー：のけぞって火の粉を吹く'), 'trap': ('罠', '振り子の刃：カチッと光って震え、振り下ろす')}
rows = ['swing', 'bounce', 'pounce', 'swoop', 'stomp', 'cast', 'breath', 'trap']
cols = 6; sc = 0.75
first = Image.open(f'{DIR}/swing_0.png'); cw, ch = int(first.width * sc), int(first.height * sc)
tr0 = Image.open(f'{DIR}/trap_0.png'); tw_, th = int(tr0.width * sc), int(tr0.height * sc)
pad, lw = 20, 230
H = 80 + 7 * (ch + 14) + (th + 14) + pad; W = pad + lw + cols * (cw + 6) + pad
img = Image.new('RGB', (W, H), (18, 20, 32)); d = ImageDraw.Draw(img)
d.text((pad, 22), '戦闘の演出：種族ごとに動きが変わる（スローで撮影・左から右へ）', font=T, fill=(240, 240, 248))
y = 80
for r in rows:
    n = meta[r]['n']; idx = [round(i * (n - 1) / (cols - 1)) for i in range(cols)] if n >= cols else list(range(n))
    hh = th if r == 'trap' else ch
    t, sub = LAB[r]
    d.text((pad, y + 6), t, font=F, fill=(255, 214, 120))
    words = sub.split('：'); d.text((pad, y + 36), words[0], font=S, fill=(200, 204, 220))
    d.text((pad, y + 56), words[1][:13], font=S, fill=(170, 176, 200)); d.text((pad, y + 74), words[1][13:], font=S, fill=(170, 176, 200))
    for j, k in enumerate(idx):
        im = Image.open(f'{DIR}/{r}_{k}.png').convert('RGB'); im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
        img.paste(im, (pad + lw + j * (cw + 6), y))
    y += hh + 14
img.save(OUT); print(OUT, img.size)
