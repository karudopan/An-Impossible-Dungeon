import json, sys
from px2 import Canvas

B = '.' * 16
def pad(rows, top=0):
    rows = [B] * top + rows
    return rows + [B] * (16 - len(rows))

T = {}
# ---- ダンジョン内 ----
T['pit'] = [
    '................',
    '..############..',
    '.#mVVVVVVVVVVn#.',
    '#mVVMVVVMVVVMVn#',
    '.##nnnnnnnnnn##.',
]
T['spikewall'] = [
    '..######..',
    '.#NnnnnN#.',
    '#NnWnnWnN#',
    '#NmMmmMmN#',
    '#NnNnnNnN#',
    '#NnWnnWnN#',
    '#NmMmmMmN#',
    '#NnNnnNnN#',
    '.#NNNNNN#.',
    '..######..',
]
T['arrowtrap'] = [
    '#########',
    '#mmmmmmn#',
    '#mKmKmKn#',
    '#nMnMnMN#',
    '#mmmmmmn#',
    '#nnnnnnN#',
    '#########',
]
T['blade'] = [
    '...#...',
    '..#n#..',
    '..#m#..',
    '..#n#..',
    '..#m#..',
    '#.#n#.#',
    '#M#n#M#',
    '#MMnMM#',
    '#mMMMm#',
    '.#nmn#.',
    '..###..',
]
T['boltrod'] = [
    '..####..',
    '..#nn#..',
    '..#oO#..',
    '..#nn#..',
    '..#oO#..',
    '.#yYYy#.',
    '#yYWWYy#',
    '#yYWWYy#',
    '.#yYYy#.',
    '..####..',
]

def glue():
    c = Canvas(16, 6)
    c.ellipse(8, 4.2, 7.4, 1.5, 'pink')
    c.ellipse(4.5, 2.4, 1.4, 1.4, 'pink')
    c.ellipse(11.5, 2.2, 1.2, 1.2, 'pink')
    g = [list(r) for r in c.render()]
    g[2][4] = 'S'; g[1][11] = 'S' if g[1][11] not in '.#' else g[1][11]
    g[4][7] = 'S'; g[4][8] = 'S'
    return [''.join(r) for r in g]
T['glue'] = glue()

def poison():
    c = Canvas(16, 7)
    c.ellipse(8, 5.4, 7.2, 1.4, 'green')
    for (x, y, r) in [(5, 3, 1.3), (10.5, 2.2, 1.6), (7.6, 1, .9)]:
        c.ellipse(x, y, r, r, 'slime')
    g = [list(r) for r in c.render()]
    g[3][4] = 'A'; g[2][10] = 'A'
    for x in (5, 8, 11):
        if g[5][x] not in '.#': g[5][x] = 'H'
    return [''.join(r) for r in g]
T['poison'] = poison()

# ---- アイコン ----
I = {}
I['i_pit'] = pad([
    '....########....',
    '..##mmmmmmmn##..',
    '.#mmVVVVVVVVnn#.',
    '#mVVVVVVVVVVVVn#',
    '#mVVMVVVMVVVMVn#',
    '#mVnMnVnMnVnMnn#',
    '.#VnmnVnmnVnmV#.',
    '..##VVVVVVVV##..',
    '....########....',
], 4)
I['i_spikewall'] = pad([
    '..############..',
    '.#NnnnnnnnnnnN#.',
    '#NnnWnnnWnnnWnN#',
    '#NnmMmnmMmnmMmN#',
    '#NnnNnnnNnnnNnN#',
    '#NnnnnnnnnnnnnN#',
    '#NnnWnnnWnnnWnN#',
    '#NnmMmnmMmnmMmN#',
    '#NnnNnnnNnnnNnN#',
    '.#NNNNNNNNNNNN#.',
    '..############..',
], 2)

def i_glue():
    c = Canvas()
    c.ellipse(8, 12, 7.4, 2.4, 'pink')
    c.ellipse(5, 8.6, 1.8, 1.8, 'pink')
    c.ellipse(10.8, 7.4, 1.4, 1.4, 'pink')
    c.rect(7, 4, 8, 10, 'pink')
    c.ellipse(7.5, 3.6, 1.6, 1.2, 'pink')
    g = [list(r) for r in c.render()]
    for (x, y) in [(4, 8), (10, 7), (7, 4), (5, 12), (6, 11)]:
        if g[y][x] not in '.#': g[y][x] = 'S'
    return [''.join(r) for r in g]
I['i_glue'] = i_glue()

def i_curse():
    c = Canvas()
    c.poly([(4.6, 12.4), (5, 6.4), (8, 1.6), (11, 6.4), (11.4, 12.4)], 'purple')
    g = [list(r) for r in c.render()]
    for (x, y) in [(6, 7), (6, 8), (9, 7), (9, 8)]:
        g[y][x] = 'K'
    g[10][7] = 'K'; g[10][8] = 'K'
    g[3][8] = 'W'; g[4][7] = 'P'
    import math
    for a in range(0, 360, 8):
        r = math.radians(a)
        x, y = round(7.5 + math.cos(r) * 7.2), round(13.4 + math.sin(r) * 1.6)
        if 0 <= y < 16 and 0 <= x < 16 and g[y][x] in '.#':
            g[y][x] = 'P'
    for (x, y) in [(3, 13), (12, 13), (7, 15)]:
        if g[y][x] == 'P': g[y][x] = 'W'
    return [''.join(r) for r in g]
I['i_curse'] = i_curse()

def i_gold():
    c = Canvas()
    c.ellipse(8, 8, 5.6, 5.6, 'gold')
    g = [list(r) for r in c.render()]
    # 内側の縁と星の刻印
    import math
    for y in range(16):
        for x in range(16):
            d = math.hypot(x + .5 - 8, y + .5 - 8)
            if 3.6 < d < 4.4 and g[y][x] not in '.#': g[y][x] = 'o'
    for (x, y) in [(7, 7), (8, 7), (7, 8), (8, 8)]:
        g[y][x] = 'Y'
    g[4][5] = 'W'; g[5][4] = 'Y'
    return [''.join(r) for r in g]
I['i_gold'] = i_gold()

ALL = {}
ALL.update(T); ALL.update(I)
for k, v in ALL.items():
    w = len(v[0])
    for i, r in enumerate(v):
        assert len(r) == w, (k, i, len(r), r)
json.dump(ALL, open(sys.argv[1], 'w'))
