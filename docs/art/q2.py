import json, sys
from px2 import Canvas

S = {}

def salamander(f=0):
    c = Canvas()
    c.poly([(1.2, 3.6), (3.2, 4.4), (3.4, 8.6), (5.6, 10.6), (4.2, 12.4), (1.4, 9.4)], 'red')
    c.ellipse(7.6, 11.4, 4.2, 1.9, 'red')
    c.ellipse(12.2, 9.8, 3.1, 2.3, 'red')
    c.poly([(13, 8.6), (16, 9.6), (16, 11.2), (12.5, 11.4)], 'red')
    legs = [(4, 13, 5, 13), (3, 14, 4, 14), (10, 13, 11, 13), (11, 14, 12, 14)] if f == 0 else \
           [(5, 13, 6, 13), (5, 14, 6, 14), (9, 13, 10, 13), (9, 14, 10, 14)]
    for (x0, y0, x1, y1) in legs:
        c.rect(x0, y0, x1, y1, 'red')
    sw = 0.7 if f else 0
    c.poly([(5.2, 10), (5.6, 7.6), (6.4 + sw, 5.6), (7.2, 7.6), (7.6, 10)], 'fire')
    c.poly([(8.4, 10), (8.8, 8), (9.5 - sw, 6.4), (10.2, 8), (10.6, 10)], 'fire')
    c.flat.add('fire')
    g = [list(r) for r in c.render(sep={('red', 'fire')})]
    # 炎：芯を明るく
    for (x, y) in [(6, 8), (6, 9), (9, 9), (9, 8)]:
        if g[y][x] not in '.#': g[y][x] = '1'
    # 腹
    for x in range(5, 11):
        if g[12][x] in 'rRq': g[12][x] = 'y'
    g[12][4] = 'o' if g[12][4] in 'rRq' else g[12][4]
    # 目・口・斑点
    g[9][13] = 'K'; g[10][13] = 'K'; g[9][12] = 'R'
    g[11][13] = 'q'; g[11][14] = 'q'
    for (x, y) in [(5, 11), (8, 11), (2, 7)]:
        if g[y][x] in 'rRq': g[y][x] = 'y'
    return [''.join(r) for r in g]

def orc(f=0):
    c = Canvas()
    y = 1 if f else 0
    # 斧（奥）
    c.rect(13, 3 + y, 13, 12, 'wood')
    c.poly([(13.4, 2.6 + y), (15.8, 1.6 + y), (15.8, 7 + y), (13.4, 6 + y)], 'steel')
    # 脚
    if f == 0:
        c.rect(5, 13, 6, 14, 'wood'); c.rect(9, 13, 10, 14, 'wood')
    else:
        c.rect(4, 13, 5, 14, 'wood'); c.rect(10, 13, 11, 14, 'wood')
    # 胴（革鎧）と肩当て
    c.ellipse(7.6, 10.8, 4.2, 2.9, 'brown')
    c.ellipse(4, 8.8, 1.8, 1.5, 'steel')
    # 腕
    c.rect(11, 9, 12, 11, 'green')
    # 頭
    c.ellipse(7.8, 5.2, 3.6, 3.3, 'green')
    c.rect(5, 6, 11, 8, 'green')
    c.poly([(4.6, 4.4), (2.6, 3.2), (4.6, 6.4)], 'green')
    g = [list(r) for r in c.render(sep={('brown', 'green'), ('steel', 'brown'), ('wood', 'brown'), ('steel', 'green')})]
    # まげ
    for (x, yy) in [(7, 0), (6, 1), (7, 1), (8, 1)]:
        g[yy][x] = 'K'
    g[0][6] = '#' if g[0][6] == '.' else g[0][6]; g[0][8] = '#' if g[0][8] == '.' else g[0][8]
    # 目（赤）と怒った眉
    g[5][8] = 'r'; g[5][10] = 'r'
    g[4][8] = 'H'; g[4][9] = 'H'; g[4][10] = 'H'
    # 口と牙
    for x in range(7, 11):
        g[7][x] = 'H'
    g[6][7] = 'E'; g[6][10] = 'E'
    # ベルトと鋲
    for x in range(4, 12):
        if g[11][x] in 'Ttl': g[11][x] = 'O'
    g[11][7] = 'Y'
    return [''.join(r) for r in g]

def treant(f=0):
    c = Canvas()
    y = 1 if f else 0
    # 根の脚
    c.poly([(5, 12), (3, 14.8), (6, 14.8), (7, 12)], 'wood')
    c.poly([(9, 12), (10, 14.8), (13, 14.8), (11, 12)], 'wood')
    # 幹
    c.rect(5, 6, 10, 12, 'brown')
    # 枝の腕
    c.line(5, 8, 2, 6 - y, 'wood'); c.line(2, 6 - y, 1, 4 - y, 'wood')
    c.line(10, 8, 13, 6 + y, 'wood'); c.line(13, 6 + y, 14, 4 + y, 'wood')
    # 葉の冠
    c.ellipse(8, 3.6, 6.4, 3.3, 'green')
    c.ellipse(2, 4.6 - y, 1.4, 1.2, 'green'); c.ellipse(14, 4.6 + y, 1.4, 1.2, 'green')
    g = [list(r) for r in c.render(sep={('green', 'brown'), ('green', 'wood'), ('brown', 'wood')})]
    # 葉の重なり（暗い房）
    for (x, yy) in [(4, 4), (5, 5), (8, 4), (9, 5), (11, 3), (12, 4), (6, 2), (2, 3)]:
        if g[yy][x] in 'gG': g[yy][x] = 'h'
    for (x, yy) in [(5, 2), (9, 1), (3, 3)]:
        if g[yy][x] in 'gh': g[yy][x] = 'G'
    # 顔（大きな洞の目・怒った眉・口）
    for (x, yy) in [(6, 8), (6, 9), (9, 8), (9, 9)]:
        g[yy][x] = 'K'
    g[9][6] = 'Y'; g[9][9] = 'Y'
    g[7][5] = 'L'; g[7][6] = 'L'; g[7][9] = 'L'; g[7][10] = 'L'
    for x in range(6, 10):
        g[11][x] = 'K'
    g[12][7] = 'L'; g[12][8] = 'L'
    # 樹皮のすじ
    for (x, yy) in [(7, 7), (8, 10), (6, 11), (9, 7)]:
        if g[yy][x] in 'Ttl': g[yy][x] = 'l'
    return [''.join(r) for r in g]

def gargoyle(f=0):
    c = Canvas()
    w = -1 if f else 0
    # 翼（奥）
    c.poly([(5.6, 8), (0.4, 2.4 + w), (0.8, 6 + w), (0.4, 9.6), (2.6, 9), (3.6, 10.6), (5.4, 10.4)], 'steel')
    c.poly([(10.4, 8), (15.6, 2.4 + w), (15.2, 6 + w), (15.6, 9.6), (13.4, 9), (12.4, 10.6), (10.6, 10.4)], 'steel')
    # 脚（しゃがむ）
    c.rect(5, 12, 6, 14, 'gray'); c.rect(9, 12, 10, 14, 'gray')
    # 胴と頭
    c.ellipse(8, 10.4, 3.4, 2.8, 'gray')
    c.ellipse(8, 5.6, 2.9, 2.5, 'gray')
    # 角
    c.poly([(5.8, 4.4), (4.4, 1.4), (6.8, 3.6)], 'bone')
    c.poly([(10.2, 4.4), (11.6, 1.4), (9.2, 3.6)], 'bone')
    g = [list(r) for r in c.render(sep={('steel', 'gray'), ('bone', 'gray')})]
    # 目（青く光る）と牙
    g[5][6] = 'B'; g[5][9] = 'B'
    g[7][7] = 'W'; g[7][8] = 'W'
    # 爪
    for x in (5, 6, 9, 10):
        g[14][x] = 'f' if x in (5, 9) else 'e'
    # 翼の骨
    for (x, yy) in [(2, 4 + w), (13, 4 + w), (3, 6), (12, 6)]:
        if 0 <= yy < 16 and g[yy][x] not in '.#': g[yy][x] = 'm'
    # ひび
    g[10][7] = 'N'; g[11][8] = 'N'
    return [''.join(r) for r in g]

for name, fn in [('salamander', salamander), ('orc', orc), ('treant', treant), ('gargoyle', gargoyle)]:
    S[name] = fn(0); S[name + '1'] = fn(1)
for k, v in S.items():
    assert len(v) == 16 and all(len(r) == 16 for r in v), k
json.dump(S, open(sys.argv[1], 'w'))
