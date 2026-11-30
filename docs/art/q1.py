import json, sys
from px2 import Canvas, shift

S = {}

def skeleton(f=0):
    c = Canvas()
    y = 1 if f else 0
    # 盾（奥）
    c.ellipse(3.6, 10.8 + y * .5, 2.7, 2.9, 'wood')
    # 剣
    c.rect(12, 1 + y, 12, 8 + y, 'steel')
    c.rect(11, 9 + y, 13, 9 + y, 'gold')
    c.rect(12, 10 + y, 12, 10 + y, 'wood')
    # 頭蓋骨とあご
    c.ellipse(7.6, 4.6 + y, 3.7, 3.4, 'bone')
    c.rect(5, 7 + y, 9, 8 + y, 'bone')
    # 肋骨・骨盤・腕・脚
    c.ellipse(7.5, 10.6, 2.7, 1.9, 'bone')
    c.rect(6, 12, 9, 12, 'bone')
    c.line(9.5, 10, 11.2, 10 + y, 'bone')
    if f == 0:
        c.rect(6, 13, 6, 14, 'bone'); c.rect(9, 13, 9, 14, 'bone')
    else:
        c.rect(5, 13, 5, 14, 'bone'); c.rect(10, 13, 10, 14, 'bone')
    c.flat.update({'steel'})
    g = c.render(sep={('wood', 'bone')})
    g = [list(r) for r in g]
    yy = y
    # 目のくぼみ・赤い光・鼻
    for (x, ry) in [(5, 4), (6, 4), (5, 5), (8, 4), (9, 4), (8, 5)]:
        g[ry + yy][x] = 'K'
    g[5 + yy][6] = 'r'; g[5 + yy][9] = 'r'
    g[6 + yy][7] = 'K'
    # 歯
    for i, x in enumerate(range(5, 10)):
        g[8 + yy][x] = 'e' if i % 2 == 0 else 'F'
    # 肋骨のすき間（暗い骨色）
    for x in (6, 8):
        if g[10][x] not in '.#': g[10][x] = 'F'
        if g[11][x] not in '.#': g[11][x] = 'f'
    # 刃のハイライト・盾の鋲
    for ry in range(1 + yy, 9 + yy):
        g[ry][12] = 'M' if ry < 4 + yy else 'm'
    g[11 + (1 if f else 0) // 2][3] = 'O'
    return [''.join(r) for r in g]

def ghost(f=0):
    c = Canvas()
    y = -1 if f else 0
    c.ellipse(8.4, 6.4 + y, 4.9, 4.6, 'ghost')
    wob = 1 if f else 0
    c.poly([(3.6, 8 + y), (13.2, 8 + y), (12, 11.4 + y), (9, 12.6 + y + wob), (6, 13.8 + y - wob), (2.4, 14 + y), (1.2, 12.6 + y), (3.4, 11.2 + y)], 'ghost')
    c.poly([(12.4, 8.2 + y), (15.2, 9.4 + y), (12.6, 10.6 + y)], 'ghost')
    g = [list(r) for r in c.render()]
    yy = y
    for (x, ry) in [(9, 5), (9, 6), (12, 5), (12, 6)]:
        g[ry + yy][x] = 'K'
    g[8 + yy][10] = 'J'; g[8 + yy][11] = 'J'
    g[7 + yy][7] = 'R'
    return [''.join(r) for r in g]

def spider(f=0):
    c = Canvas()
    c.ellipse(8, 5.2, 4.1, 3.3, 'dark')
    c.ellipse(8, 9.8, 2.9, 2.3, 'dark')
    g = [list(r) for r in c.render()]
    # 砂時計の模様
    for (x, y) in [(7, 3), (8, 3), (7, 4), (8, 4), (7, 6), (8, 6), (7, 7), (8, 7)]:
        g[y][x] = 'r'
    g[5][7] = 'q'; g[5][8] = 'q'
    g[3][7] = 'R'
    # 赤い目と牙
    for (x, y) in [(7, 9), (8, 9)]:
        g[y][x] = 'R'
    g[10][6] = 'r'; g[10][9] = 'r'
    g[12][7] = 'W'; g[12][8] = 'W'
    # 細い脚（黒い線、関節だけ明るく）
    if f == 0:
        legs = [[(4, 8), (3, 7), (2, 6), (1, 7), (0, 8)], [(4, 9), (3, 9), (2, 9), (1, 10), (0, 11)],
                [(5, 11), (4, 11), (3, 12), (2, 13), (2, 14)], [(6, 12), (5, 13), (5, 14)]]
        knees = [(2, 6), (2, 9), (3, 12)]
    else:
        legs = [[(4, 8), (3, 7), (2, 5), (1, 6), (0, 7)], [(4, 9), (3, 8), (2, 8), (1, 9), (0, 10)],
                [(5, 11), (4, 12), (3, 12), (2, 13), (1, 14)], [(6, 12), (6, 13), (6, 14)]]
        knees = [(2, 5), (2, 8), (3, 12)]
    for path in legs:
        for (x, y) in path:
            for xx in (x, 15 - x):
                if g[y][xx] == '.':
                    g[y][xx] = '#'
    for (x, y) in knees:
        for xx in (x, 15 - x):
            g[y][xx] = 'n'
    return [''.join(r) for r in g]

def shadow(f=0):
    c = Canvas()
    y = -1 if f else 0
    c.poly([(8, 0.4 + y), (11.8, 4.6 + y), (12, 7.6 + y), (4, 7.6 + y), (4.2, 4.6 + y)], 'dark')
    tail = [(4.2, 6.6 + y), (11.8, 6.6 + y), (12.4, 10 + y), (11.2, 13.8 + y), (9.8, 12 + y), (8, 14.8 + y), (6.2, 12 + y), (4.8, 13.8 + y), (3.6, 10 + y)]
    if f:
        tail = [(4.2, 6.6 + y), (11.8, 6.6 + y), (12.4, 10 + y), (10.4, 14 + y), (9.2, 12.2 + y), (7.2, 14.8 + y), (5.8, 12.4 + y), (4, 13.4 + y), (3.6, 10 + y)]
    c.poly(tail, 'dark')
    c.poly([(4.6, 7.6 + y), (1.8, 10.6 + y), (2.4, 12.4 + y), (3.6, 11.2 + y), (5.2, 9.6 + y)], 'dark')
    c.poly([(11.4, 7.6 + y), (14.2, 10.6 + y), (13.6, 12.4 + y), (12.4, 11.2 + y), (10.8, 9.6 + y)], 'dark')
    g = [list(r) for r in c.render()]
    yy = y
    # フードの中の暗い顔と、光る目
    for (x, ry) in [(6, 4), (7, 4), (8, 4), (9, 4), (5, 5), (6, 5), (7, 5), (8, 5), (9, 5), (10, 5), (6, 6), (7, 6), (8, 6), (9, 6)]:
        g[ry + yy][x] = 'K'
    g[5 + yy][6] = 'Y'; g[5 + yy][7] = '2'
    g[5 + yy][9] = '2'; g[5 + yy][10] = 'Y'
    # 爪
    g[12 + yy][2] = 'x'; g[12 + yy][13] = 'x'
    return [''.join(r) for r in g]

def zombie(f=0):
    c = Canvas()
    y = 1 if f else 0
    # 脚
    if f == 0:
        c.rect(6, 12, 6, 14, 'wood'); c.rect(9, 12, 9, 14, 'wood')
    else:
        c.rect(5, 12, 5, 14, 'wood'); c.rect(9, 12, 10, 13, 'wood'); c.rect(10, 14, 10, 14, 'wood')
    # 胴（破れた服）
    c.rect(5, 8, 10, 11, 'blue')
    # 前に突き出した両腕
    c.rect(10, 8 + y, 14, 9 + y, 'zom')
    # 頭
    c.ellipse(8.2, 4.8, 3.3, 3.1, 'zom')
    g = [list(r) for r in c.render(sep={('blue', 'zom')})]
    # 髪（ぼさぼさ）
    for (x, yy) in [(6, 2), (7, 2), (8, 2), (5, 3), (6, 3), (9, 2)]:
        g[yy][x] = 'L'
    # 目・口・傷
    g[4][8] = 'K'; g[5][8] = 'K'
    g[4][10] = 'r'; g[5][10] = 'K'
    g[6][9] = 'K'; g[6][10] = 'K'; g[7][9] = '6'
    g[3][9] = 'q'
    # 服の破れ
    g[11][6] = '.' if g[11][6] != '#' else '#'
    g[10][9] = 'v'; g[9][6] = 'v'
    return [''.join(r) for r in g]

for name, fn in [('skeleton', skeleton), ('ghost', ghost), ('spider', spider), ('shadow', shadow), ('zombie', zombie)]:
    S[name] = fn(0); S[name + '1'] = fn(1)
for k, v in S.items():
    assert len(v) == 16 and all(len(r) == 16 for r in v), k
json.dump(S, open(sys.argv[1], 'w'))
