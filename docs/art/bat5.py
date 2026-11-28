import json
from px import Canvas, MATS

MATS['bwing'] = ('Q', 'Q', 'Q', 'Q')
MATS['bfur'] = ('t', 't', 't', 't')
MATS['bear'] = ('l', 'l', 'l', 'l')
MATS['bbone'] = ('l', 'l', 'l', 'l')

def bat_side(f=0):
    c = Canvas(16, 16)
    if f == 0:  # 翼を上げた
        c.poly([(8.5, 8.5), (1.2, 0.6), (0.4, 3.5), (1.8, 6.2), (3, 5.2), (4.2, 8.4), (5.4, 7.4), (7, 10.4)], 'bwing')
    else:       # 翼を下げた
        c.poly([(8.5, 9.5), (1.5, 14.4), (3, 15.2), (4.2, 13.6), (5.6, 15.4), (6.8, 13.6), (9, 12.4)], 'bwing')
    c.ellipse(9.2, 10.2, 3.6, 2.4, 'bfur')
    c.ellipse(12.4, 7.8, 2.6, 2.3, 'bfur')
    c.poly([(11, 6.4), (11.2, 2.6), (12.8, 5.8)], 'bear')
    c.poly([(12.6, 5.8), (14.2, 3), (14.6, 6.8)], 'bear')
    c.poly([(14, 7.2), (16, 8), (14.4, 9.4)], 'bfur')
    for m in ('bwing', 'bfur', 'bear', 'bbone'):
        c.flat.add(m)
    # 翼の骨
    if f == 0:
        c.line(8, 8, 1.5, 1.2, 'bbone')
        c.line(2, 1.6, 2.2, 5.4, 'bbone')
        c.line(2.4, 1.8, 4.4, 7.6, 'bbone')
    else:
        c.line(8, 10, 2, 14, 'bbone')
        c.line(5, 12, 5.4, 14.4, 'bbone')
    rows = c.render()
    g = [list(r) for r in rows]
    # 体の上側を明るく（毛並み）
    for y in range(16):
        for x in range(16):
            if g[y][x] == 't' and y > 0 and g[y - 1][x] in '.#':
                g[y][x] = 'T'
    g[7][13] = 'r'      # 目
    g[9][14] = 'W'      # 牙
    g[5][12] = 'k'; g[5][13] = '#'
    if f == 0:
        g[12][8] = '#'; g[13][7] = '#'; g[12][10] = '#'; g[13][11] = '#'  # 足
    return [''.join(r) for r in g]

def bat_front(f=0):
    c = Canvas(16, 16)
    if f == 0:
        left = [(6.5, 7), (0.3, 3.5), (0.5, 9), (1.8, 8), (2.6, 10.4), (3.8, 9.2), (4.8, 11.6), (6.6, 10)]
    else:
        left = [(6.5, 7.5), (1, 0.6), (0.3, 4.5), (1.8, 4.4), (2.4, 7), (3.6, 6.4), (4.6, 9), (6.6, 10)]
    right = [(15.8 - x if True else x, y) for (x, y) in left]
    right = [(16 - x, y) for (x, y) in left]
    c.poly(left, 'bwing'); c.poly(right, 'bwing')
    c.ellipse(8, 9.4, 2.3, 2.9, 'bfur')
    c.ellipse(8, 6.3, 2.3, 1.9, 'bfur')
    c.poly([(5.8, 5.6), (5.8, 2.6), (7.4, 4.6)], 'bear')
    c.poly([(10.2, 5.6), (10.2, 2.6), (8.6, 4.6)], 'bear')
    for m in ('bwing', 'bfur', 'bear', 'bbone'):
        c.flat.add(m)
    if f == 0:
        c.line(6, 6.6, 1, 4, 'bbone'); c.line(10, 6.6, 15, 4, 'bbone')
        c.line(2, 4.8, 3.6, 9.4, 'bbone'); c.line(14, 4.8, 12.4, 9.4, 'bbone')
    else:
        c.line(6, 7, 1.4, 1.4, 'bbone'); c.line(10, 7, 14.6, 1.4, 'bbone')
        c.line(2.2, 2.6, 3.4, 7, 'bbone'); c.line(13.8, 2.6, 12.6, 7, 'bbone')
    rows = c.render()
    g = [list(r) for r in rows]
    for y in range(16):
        for x in range(16):
            if g[y][x] == 't' and y > 0 and g[y - 1][x] in '.#': g[y][x] = 'T'
    g[6][7] = 'r'; g[6][9] = 'r'
    g[8][7] = 'W'; g[8][9] = 'W'
    g[4][6] = 'k'; g[4][10] = 'k'
    return [''.join(r) for r in g]

S = {'A_side': bat_side(0), 'A_side1': bat_side(1), 'B_front': bat_front(0), 'B_front1': bat_front(1)}
S['current'] = json.load(open('new5v4.json'))['bat']
S['wolf_ref'] = json.load(open('monsters16_final.json'))['wolf']
json.dump(S, open('bat5.json', 'w'))
