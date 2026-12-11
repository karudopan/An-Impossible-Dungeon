# ch86 図：新しい10職（絵・登場日・効果・3冊の書）と新しい7イベント
# node fig86_data.js > data.json ; python3 fig86.py <index.html> <data.json> <out.png>
import sys, re, json
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
T = ImageFont.truetype(FP, 30); F = ImageFont.truetype(FP, 23); N = ImageFont.truetype(FP, 17); S = ImageFont.truetype(FP, 15)
HTML, DATA, OUT = sys.argv[1:4]
h = open(HTML, encoding='utf-8').read()
blk = h[h.index('const SP_PAL = {'):]; blk = blk[:blk.index('};')]
pal = dict(re.findall(r"'(.)': '(#[0-9a-fA-F]{6})'", blk))
spr = {}
for l in h.split('\n'):
    m = re.match(r"^  (\w+)([01]): (\['[^\]]*\]),$", l)
    if m: spr[m.group(1) + m.group(2)] = json.loads(m.group(3).replace("'", '"'))
data = json.load(open(DATA, encoding='utf-8'))
def draw(rows, sc):
    im = Image.new('RGBA', (16 * sc, 16 * sc), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c != '.': d.rectangle([x * sc, y * sc, x * sc + sc - 1, y * sc + sc - 1], fill=pal[c])
    return im
def wrap(t, font, w):
    out, cur = [], ''
    for ch in t:
        if font.getlength(cur + ch) > w: out.append(cur); cur = ch
        else: cur += ch
    return out + [cur] if cur else out
pad, CW, CH = 28, 760, 150
W = pad * 2 + CW * 2 + 20
H = 90 + 5 * (CH + 12) + 70 + 7 * 92 + 30
img = Image.new('RGB', (W, H), (18, 20, 32)); d = ImageDraw.Draw(img)
d.text((pad, 20), '新しい冒険者の職業10種（151〜241日目に10日ごと1職ずつ登場）', font=T, fill=(240, 240, 248))
for i, c in enumerate(data):
    x = pad + (i % 2) * (CW + 20); y = 80 + (i // 2) * (CH + 12)
    d.rounded_rectangle([x, y, x + CW, y + CH], 10, fill=(30, 33, 52), outline=(70, 76, 110))
    im = draw(spr[c['k'] + '0'], 7); img.paste(im, (x + 12, y + 14), im)
    im = draw(spr[c['k'] + '1'], 3); img.paste(im, (x + 130, y + 90), im)
    tx = x + 190
    d.text((tx, y + 12), c['name'], font=F, fill=(255, 214, 120))
    d.text((tx + F.getlength(c['name']) + 14, y + 17), f"{(c['from'] - 1) * 10 + 1}日目から", font=N, fill=(150, 200, 255))
    for j, l in enumerate(wrap(c['desc'], N, CW - 200)[:3]): d.text((tx, y + 46 + j * 22), l, font=N, fill=(222, 222, 234))
    bx = tx
    d.text((bx, y + CH - 28), '書：', font=S, fill=(170, 170, 190)); bx += S.getlength('書：')
    for b in c['books']:
        col = (255, 150, 120) if b['kind'] == 'trap' else (140, 230, 160)
        lab = b['n'] + ('（罠）' if b['kind'] == 'trap' else '（モ）')
        d.text((bx, y + CH - 28), lab, font=S, fill=col); bx += S.getlength(lab) + 12
y0 = 80 + 5 * (CH + 12) + 16
d.text((pad, y0), '新しいイベント7種（2〜9日目に20%で1つ。1周期に同じものは1回まで）', font=T, fill=(240, 240, 248))
EVS = [('seer0', '占い師の天幕', '夜', '20Gで運勢（ひとことの助言＋転移石）／タダで占う（お金が増えるか減るか半々）／正体の予告を前倒しで見る'),
       ('gladiator0', '闘技場からの招待', '昼', 'いちばん強いモンスターが6割で優勝（賞金＋経験値、負けても少し）／みんなで見物（経験値）／断る'),
       ('alchemist0', '錬金術師の実験', '部屋', '場所を貸す（6割で経験値、失敗で修理代）／材料費を出して必ず成功／追い返す'),
       ('tamer0', '逃げ出した猛獣', '昼', '★★のモンスターを仲間にする／返してお礼のお金／調教を教わる（経験値）'),
       ('jester0', '地上のお祭り', '昼', '屋台を出す（配置中のモンスターが多いほどもうかる）／遊びに行く（経験値）／福引（転移石2つ・★★の罠・はずれ）'),
       ('miko0', '旅の巫女', '夜', 'おみくじ（大吉・吉・凶）／お守り（次の探索の候補が4つ）／モンスターのお祓い（経験値）'),
       ('merchant0', '古本売り', '昼', '才能の書を1冊買う（次のゲームにも持ち越せる）／立ち読み（モンスターが少し賢くなる）')]
for i, (k, nm, bg, t) in enumerate(EVS):
    y = y0 + 54 + i * 92
    bgc = {'夜': (24, 28, 70), '昼': (80, 150, 210), '部屋': (90, 60, 40)}[bg]
    d.rounded_rectangle([pad, y, pad + 86, y + 80], 8, fill=bgc)
    im = draw(spr[k], 4); img.paste(im, (pad + 11, y + 8), im)
    d.text((pad + 104, y + 6), nm, font=F, fill=(255, 214, 120))
    for j, l in enumerate(wrap(t, N, W - pad * 2 - 110)[:2]): d.text((pad + 104, y + 38 + j * 22), l, font=N, fill=(222, 222, 234))
img.save(OUT); print(img.size)
