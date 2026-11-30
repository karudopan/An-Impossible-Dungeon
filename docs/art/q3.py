import json, sys
from px2 import Canvas

S = {}

def witch(f=0):
    c = Canvas()
    y = 1 if f else 0
    # 杖と緑の宝珠
    c.rect(13, 5 + y, 13, 14, 'wood')
    c.ellipse(13.5, 3.6 + y, 1.7, 1.7, 'slime')
    # ドレス
    c.poly([(5, 8.4), (10.4, 8.4), (12.4, 14.9), (2.8, 14.9)], 'purple')
    # 髪（後ろ）
    c.ellipse(6.2, 7, 2.6, 2.4, 'orange')
    # 顔と鉤鼻
    c.ellipse(8.6, 6.4, 2.4, 2.2, 'gob')
    c.poly([(10.2, 5.8), (12.8, 7.6), (10.4, 8)], 'gob')
    # 腕
    c.rect(11, 9, 12, 10, 'purple')
    # 帽子
    c.rect(3, 4, 12, 4, 'dark')
    c.poly([(5, 4.2), (7.2, 0.6), (9.6, 0.2), (8.6, 1.4), (10.6, 4.2)], 'dark')
    c.flat.add('slime')
    g = [list(r) for r in c.render(sep={('orange', 'gob'), ('purple', 'gob'), ('orange', 'purple'), ('wood', 'purple'), ('dark', 'orange'), ('dark', 'gob')})]
    # 帽子の帯
    for x in range(5, 11):
        if g[3][x] not in '.#': g[3][x] = 'g'
    # 目・口・いぼ
    g[6][9] = 'K'; g[5][9] = 'K'
    g[8][9] = 'Z'; g[8][10] = 'Z'
    g[7][11] = 'z'
    # 手
    g[9][12] = 'd'
    # 宝珠の光
    g[3 + y][13] = 'A'
    # ドレスの裾の飾り
    for x in range(4, 12):
        if g[14][x] not in '.#': g[14][x] = 'U'
    return [''.join(r) for r in g]

def dragon(f=0):
    c = Canvas()
    w = -2 if f else 0
    # 翼（奥）
    c.poly([(6.6, 8.6), (3.2, 3.4 + w), (5.6, 4.4 + w), (6.6, 2.4 + w), (8, 5 + w * .5), (8.8, 8.4)], 'purple')
    # 尻尾（先がスペード）
    c.poly([(4.4, 11), (1.6, 12.6), (0.6, 11), (1.4, 9), (2.6, 10.2), (4.8, 9.6)], 'blue')
    # 脚
    c.rect(5, 13, 6, 14, 'blue'); c.rect(9, 13, 10, 14, 'blue')
    # 胴・腹
    c.ellipse(7.6, 10.8, 3.8, 2.8, 'blue')
    c.ellipse(8.6, 11.6, 2.1, 2, 'gold')
    # 首・頭・鼻先
    c.poly([(8.6, 9), (10, 6.6), (12.2, 8), (10.8, 10.2)], 'blue')
    c.ellipse(11.6, 6, 3, 2.6, 'blue')
    c.poly([(12.6, 5.6), (15.8, 6.6), (15.8, 8.4), (12.4, 8.6)], 'blue')
    # 角
    c.poly([(10, 4.4), (9.2, 1.6), (11, 3.8)], 'bone')
    c.poly([(12, 4), (12.4, 1.4), (13.2, 4)], 'bone')
    g = [list(r) for r in c.render(sep={('purple', 'blue'), ('gold', 'blue'), ('bone', 'blue')})]
    # 目・鼻・口・牙
    g[5][12] = 'W'; g[6][12] = 'K'
    g[7][15] = 'v'
    g[8][13] = 'v'; g[8][14] = 'v'
    g[9][14] = 'W'
    # 腹のうろこ
    for x in (8, 9):
        if g[12][x] in 'Yyo': g[12][x] = 'o'
    # 翼の骨
    for (x, yy) in [(5, 4 + w), (6, 5 + w), (7, 6)]:
        if 0 <= yy < 16 and g[yy][x] not in '.#': g[yy][x] = 'P'
    return [''.join(r) for r in g]

def magma(f=0):
    c = Canvas()
    if f == 0:
        c.ellipse(8, 10.6, 6.6, 4.8, 'red', clip=lambda x, y: y <= 14)
        c.poly([(6.4, 6.6), (8.4, 3.6), (10, 6.6)], 'red')
        ey = 9
    else:
        c.ellipse(8, 11.4, 7.4, 4.2, 'red', clip=lambda x, y: y <= 14)
        c.poly([(6.6, 8), (8.6, 5.4), (10, 8)], 'red')
        ey = 10
    g = [list(r) for r in c.render()]
    # 光るひび
    cracks = [(4, 10), (5, 11), (5, 12), (11, 9), (12, 10), (11, 11), (8, 13), (9, 13), (3, 12)]
    for (x, y) in cracks:
        y2 = y + (1 if f else 0)
        if 0 <= y2 < 16 and g[y2][x] not in '.#': g[y2][x] = '2' if (x + y) % 2 else '3'
    # 目（光る）と口
    for x in (7, 10):
        g[ey][x] = 'K'; g[ey + 1][x] = 'K'
    g[ey][7] = '1'; g[ey][10] = '1'
    g[ey + 2][8] = 'Q'; g[ey + 2][9] = 'Q'
    # ハイライト
    g[ey - 3][5] = 'R' if g[ey - 3][5] not in '.#' else g[ey - 3][5]
    return [''.join(r) for r in g]

def eye(f=0):
    c = Canvas()
    y = -1 if f else 0
    wl = [(4.2, 6.4 + y), (0.4, 3.6 + y + (-1 if f else 1)), (0.6, 7.4 + y), (1.6, 6.8 + y), (2, 9.4 + y), (3.4, 8.6 + y), (4.6, 10 + y)]
    c.poly(wl, 'purple')
    c.poly([(16 - x, yy) for (x, yy) in wl], 'purple')
    c.ellipse(8, 7.4 + y, 5, 4.6, 'white')
    c.ellipse(8.8, 7.4 + y, 2.6, 2.6, 'red')
    c.flat.add('red')
    g = [list(r) for r in c.render(sep={('purple', 'white')})]
    # 虹彩の縁を暗く
    for ry in range(16):
        for x in range(16):
            if g[ry][x] == 'r':
                nb = [g[ry + dy][x + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + dx < 16 and 0 <= ry + dy < 16]
                if any(c2 in 'Wwx' for c2 in nb): g[ry][x] = 'q'
    yy = y
    # 瞳と光
    for (x, ry) in [(8, 7), (9, 7), (8, 8), (9, 8)]:
        g[ry + yy][x] = 'K'
    g[6 + yy][8] = 'W'
    # 血管
    for (x, ry) in [(4, 6), (4, 8), (5, 9), (12, 9)]:
        if g[ry + yy][x] in 'Wwx': g[ry + yy][x] = 'R'
    # 下まぶた
    for x in range(6, 11):
        if g[11 + yy][x] in 'Wwx': g[11 + yy][x] = 'x'
    return [''.join(r) for r in g]

for name, fn in [('witch', witch), ('dragon', dragon), ('magma', magma), ('eye', eye)]:
    S[name] = fn(0); S[name + '1'] = fn(1)
for k, v in S.items():
    assert len(v) == 16 and all(len(r) == 16 for r in v), k
json.dump(S, open(sys.argv[1], 'w'))
