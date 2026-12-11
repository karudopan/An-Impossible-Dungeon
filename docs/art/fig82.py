# ch82 図：伝説の冒険者（5種の絵と、10日前の予告・予告シート・本番のカットイン）
# python3 fig82.py <index.html> <shotsDir> <out.png>   ※ shotsDir は legend82_test.js（SHOT=...）で撮った画面
import sys, re, json
from PIL import Image, ImageDraw, ImageFont
FP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
F = ImageFont.truetype(FP, 22); T = ImageFont.truetype(FP, 30); S = ImageFont.truetype(FP, 17); N = ImageFont.truetype(FP, 26)
HTML, SH, OUT = sys.argv[1:4]
h = open(HTML, encoding='utf-8').read()
blk = h[h.index('const SP_PAL = {'):]; blk = blk[:blk.index('};')]
pal = dict(re.findall(r"'(.)': '(#[0-9a-fA-F]{6})'", blk))
def spr(key):
    line = [x for x in h.split('\n') if x.startswith('  ' + key + ':')][0]
    return json.loads(line[line.index('['):line.rindex(']') + 1].replace("'", '"'))
def draw(rows, sc):
    im = Image.new('RGBA', (16 * sc, 16 * sc), (0, 0, 0, 0)); px = im.load()
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c == '.': continue
            col = tuple(int(pal[c][j:j + 2], 16) for j in (1, 3, 5)) + (255,)
            for dy in range(sc):
                for dx in range(sc): px[x * sc + dx, y * sc + dy] = col
    return im
LEG = [('lsword', '剣聖', 'ムラクモ', '罠-30%・2割かわす\n最初の反撃×3'), ('lsage', '大賢者', 'メルリナ', '毎部屋で全員回復\nどんな罠も見破る'),
       ('lsaint', '聖女', 'セレスティア', '大回復・毒などを治す\n仲間の回避+20%・罠-15%'), ('ldragoon', '竜騎士', 'ドラグ', '盾で罠3回・かばう\nダメージの3割を返す'),
       ('lshadow', '影の王', 'ノクス', '35%かわす・魔物の攻撃-20%\n出会いの技を見破る')]
shots = [('legend82_talk.png', '①前の本番のあと（10日前）\nピコが予告'), ('legend82_home.png', '②予告欄が金色に光る\n伝説の冒険者だけ姿が見える'),
         ('legend82_sheet.png', '③予告シート：能力と\nごほうび（書・D・POINT+50）'), ('legend82_cutin.png', '④本番の日：金色のカットイン')]
crop = (0, 0, 390, 700)
W, H = crop[2] - crop[0], crop[3] - crop[1]
pad, colw = 24, 250
img = Image.new('RGB', (pad * 2 + 4 * (W + pad) - pad, 70 + 300 + 60 + H + 90), (18, 20, 32))
d = ImageDraw.Draw(img)
d.text((pad, 18), '伝説の冒険者：301日目より先の本番に、まれに1人まじる（5種・来る10日前に予告）', font=T, fill=(240, 240, 248))
x0 = (img.width - 5 * colw) // 2
for i, (k, nm, pn, ab) in enumerate(LEG):
    x = x0 + i * colw
    sp = draw(spr(k + '0'), 10)
    glow = Image.new('RGBA', (180, 180), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow); gd.ellipse([10, 10, 170, 170], fill=(255, 205, 117, 40))
    img.paste(glow, (x + colw // 2 - 90, 80), glow)
    img.paste(sp, (x + colw // 2 - 80, 90), sp)
    d.text((x + colw // 2, 262), f'{nm}{pn}', font=N, fill=(255, 205, 117), anchor='mt')
    d.multiline_text((x + colw // 2, 298), ab, font=S, fill=(210, 210, 222), anchor='ma', align='center', spacing=4)
y = 70 + 300 + 50
for i, (f, cap) in enumerate(shots):
    x = pad + i * (W + pad)
    d.multiline_text((x + W // 2, y - 46), cap, font=S, fill=(230, 230, 240), anchor='ma', align='center', spacing=3)
    im = Image.open(f'{SH}/{f}').convert('RGB').crop(crop)
    img.paste(im, (x, y))
    d.rectangle([x - 2, y - 2, x + W + 1, y + H + 1], outline=(255, 205, 117), width=2)
d.text((pad, img.height - 64), '・300日目まではこれまでどおり（乱数の流れも同じ）。襲来には来ない。確率は1回の本番につき12%（Lvは本番+6、だれか1人と入れかわる）。', font=S, fill=(200, 200, 210))
d.text((pad, img.height - 38), '・撃退すると才能の書を必ず1冊（どの職業の書かはランダム）、ゲームオーバー時のD・POINT +50。', font=S, fill=(200, 200, 210))
img.save(OUT); print(img.size)
