# ch83 図：冒険者の絵の画風を統一（変更前／変更後）と、伝説の冒険者の書（5人×3冊）
# python3 fig83.py <old.html> <new.html> <out.png>
import sys, re, json
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
T = ImageFont.truetype(FP, 30); F = ImageFont.truetype(FP, 22); S = ImageFont.truetype(FP, 16); N = ImageFont.truetype(FP, 15)
OLD, NEW, OUT = sys.argv[1:4]
def load(path):
    h = open(path, encoding='utf-8').read()
    blk = h[h.index('const SP_PAL = {'):]; blk = blk[:blk.index('};')]
    pal = dict(re.findall(r"'(.)': '(#[0-9a-fA-F]{6})'", blk))
    spr = {}
    for l in h.split('\n'):
        m = re.match(r"^  (\w+)0: (\[.*\]),$", l)
        if m: spr[m.group(1)] = json.loads(m.group(2).replace("'", '"'))
    return h, pal, spr
ho, po, so = load(OLD); hn, pn, sn = load(NEW)
REDRAWN = ['knight', 'berserker', 'monk', 'herbalist', 'sage', 'dancer', 'seer', 'sapper', 'samurai', 'merchant', 'maou', 'blackknight', 'darkmage']
LEG = ['lsword', 'lsage', 'lsaint', 'ldragoon', 'lshadow']
KEEP = ['warrior', 'thief', 'mage', 'priest', 'hero']
NAME = dict(warrior='戦士', thief='盗賊', mage='魔法使い', priest='僧侶', hero='勇者', knight='騎士', berserker='狂戦士', monk='武闘家', herbalist='薬師', sage='賢者', dancer='踊り子',
            seer='占い師', sapper='工兵', samurai='侍', merchant='商人', maou='魔王', blackknight='暗黒騎士', darkmage='闇の魔導士', lsword='剣聖', lsage='大賢者', lsaint='聖女', ldragoon='竜騎士', lshadow='影の王')
def draw(rows, pal, sc):
    im = Image.new('RGBA', (16 * sc, 16 * sc), (0, 0, 0, 0)); px = im.load()
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c == '.': continue
            col = tuple(int(pal[c][j:j + 2], 16) for j in (1, 3, 5)) + (255,)
            for dy in range(sc):
                for dx in range(sc): px[x * sc + dx, y * sc + dy] = col
    return im
sc, cw = 5, 96
pad = 24
W = pad * 2 + 18 * cw
img = Image.new('RGB', (W, 1010), (18, 20, 32)); d = ImageDraw.Draw(img)
d.text((pad, 16), '冒険者の絵を、勇者・僧侶・戦士と同じ体つきにそろえた（顔は7〜8行目・頭は8マス・足元は同じ影）', font=T, fill=(240, 240, 248))
# 基準
y = 66
d.text((pad, y), '基準（変えていない）', font=F, fill=(160, 200, 255))
for i, k in enumerate(KEEP):
    x = pad + i * cw
    img.paste(draw(sn[k], pn, sc), (x + 8, y + 32), draw(sn[k], pn, sc))
    d.text((x + 48, y + 32 + 82), NAME[k], font=N, fill=(210, 210, 222), anchor='mt')
# 変更前／変更後
for r, (lab, spr, pal, col) in enumerate([('変更前', so, po, (150, 150, 165)), ('変更後', sn, pn, (255, 205, 117))]):
    yy = 210 + r * 130
    d.text((pad, yy), lab, font=F, fill=col)
    for i, k in enumerate(REDRAWN + (LEG if r == 1 else [k for k in LEG if k in spr])):
        if k not in spr: continue
        x = pad + 80 + i * (cw - 10)
        im = draw(spr[k], pal, sc); img.paste(im, (x, yy + 4), im)
        d.text((x + 40, yy + 86), NAME[k], font=N, fill=(210, 210, 222), anchor='mt')
d.line([pad, 478, W - pad, 478], fill=(60, 66, 90), width=2)
# 伝説の書
E = hn.split('// ENGINE START')[1]
def tal(k):
    m = re.search(r"^    " + k + r": \{ name: \(EN \? '(?:[^'\\]|\\.)*' : '([^']+)'\), desc: \(EN \? '(?:[^'\\]|\\.)*' : '([^']+)'\)", E, re.M)
    return m.group(1), m.group(2)
bc = re.search(r"lsword: \['(\w+)', '(\w+)', '(\w+)'\], lsage: \['(\w+)', '(\w+)', '(\w+)'\], lsaint: \['(\w+)', '(\w+)', '(\w+)'\],\s*ldragoon: \['(\w+)', '(\w+)', '(\w+)'\], lshadow: \['(\w+)', '(\w+)', '(\w+)'\]", E).groups()
d.text((pad, 494), '伝説の冒険者の書（5人×3冊・罠用とモンスター用）：働きを2つ持つかわりに代償も重い。撃退したとき、ほかの冒険者と同じ確率（本番15%）で落とす', font=F, fill=(240, 240, 248))
colw = (W - 2 * pad) // 5
for i, k in enumerate(LEG):
    x = pad + i * colw; yy = 540
    im = draw(sn[k], pn, 6); img.paste(im, (x + colw // 2 - 48, yy), im)
    d.text((x + colw // 2, yy + 100), NAME[k], font=F, fill=(255, 205, 117), anchor='mt')
    for j in range(3):
        nm, ds = tal(bc[i * 3 + j])
        ty = yy + 136 + j * 108
        d.rectangle([x + 6, ty, x + colw - 10, ty + 98], outline=(120, 100, 60), width=2, fill=(40, 34, 30))
        d.text((x + 16, ty + 8), nm + 'の書', font=S, fill=(255, 230, 160))
        # 折り返し
        line, lines = '', []
        for ch in ds:
            if d.textlength(line + ch, font=N) > colw - 36: lines.append(line); line = ''
            line += ch
        lines.append(line)
        d.multiline_text((x + 16, ty + 32), '\n'.join(lines[:4]), font=N, fill=(210, 210, 222), spacing=3)
img.save(OUT); print(img.size)
