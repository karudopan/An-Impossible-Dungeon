# ch94 図：冒険者・商人の歩きの絵（変更前→変更後）と、地上を歩く戦士のスロー撮影
# python3 fig94.py <cap94.js の出力フォルダ> <out.png>
import sys, json
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
T = ImageFont.truetype(FP, 30); F = ImageFont.truetype(FP, 20); S = ImageFont.truetype(FP, 16)
DIR, OUT = sys.argv[1:3]
D = json.load(open(f'{DIR}/frames.json'))
NAMES = {'warrior': '戦士', 'thief': '盗賊', 'knight': '騎士', 'ninja': '忍者', 'mage': '魔法使い（ローブ）', 'priest': '僧侶（ローブ）', 'dancer': '踊り子', 'mm_trap': '罠商人'}
K = 6
def spr(pal, rows):
    h = len(rows); im = Image.new('RGBA', (16 * K, 17 * K), (0, 0, 0, 0)); d = ImageDraw.Draw(im); off = 17 - h
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch in pal: d.rectangle([x * K, (y + off) * K, x * K + K - 1, (y + off) * K + K - 1], fill=pal[ch])
    return im
keys = ['warrior', 'thief', 'knight', 'ninja', 'mage', 'priest', 'mm_trap']
pad, lw, cw = 24, 200, 16 * K + 8
W = pad * 2 + lw + 2 * (4 * cw + 30); H = 120 + len(keys) * (17 * K + 22) + 60 + 220
img = Image.new('RGB', (W, H), (18, 20, 32)); d = ImageDraw.Draw(img)
d.text((pad, 20), '歩き方の修正：足を動かし、影にめりこまない（左から右へ1歩ずつ）', font=T, fill=(240, 240, 248))
x0 = pad + lw; x1 = x0 + 4 * cw + 30
d.text((x0, 72), '変更前：体ごと1ドット下がる絵と交互', font=F, fill=(230, 130, 130))
d.text((x1, 72), '変更後：足を開く → 足をのばして体が上がる', font=F, fill=(140, 230, 140))
y = 110
for k in keys:
    pre, post = D['pre'][k], D['post'][k]
    d.text((pad, y + 40), NAMES[k], font=F, fill=(220, 224, 236))
    gy = y + 17 * K
    for j, fi in enumerate([0, 1, 0, 1]):
        img.paste(spr(D['pre']['pal'], pre[fi]), (x0 + j * cw, y), spr(D['pre']['pal'], pre[fi]))
    for j, fi in enumerate([2, 3, 2, 3]):
        s = spr(D['post']['pal'], post[fi]); img.paste(s, (x1 + j * cw, y), s)
    d.line([x0, gy, x0 + 4 * cw - 8, gy], fill=(80, 86, 110)); d.line([x1, gy, x1 + 4 * cw - 8, gy], fill=(80, 86, 110))
    y += 17 * K + 22
d.text((pad, y + 10), 'ゲームの中（地上を歩く戦士・スロー）　上：変更前　下：変更後', font=F, fill=(220, 224, 236))
y += 46
for i, t in enumerate(['pre', 'post']):
    for k in range(8):
        im = Image.open(f'{DIR}/{t}_{k}.png').convert('RGB'); im = im.resize((im.width * 6 // 10, im.height * 6 // 10), Image.NEAREST)
        img.paste(im, (pad + k * (im.width + 4), y + i * (im.height + 6)))
img = img.crop((0, 0, W, y + 2 * (im.height + 6) + pad))
img.save(OUT); print(OUT, img.size)
