"""第1弾：森・廃坑の新モンスター（右向き）"""
import json, sys
from mlib import *

S = {}

def kinoko(f=0):
    c = Canvas()
    sq = 1 if f else 0
    c.rect(5, 9, 10, 13, 'bone')                       # 柄（体）
    c.ellipse(8, 6.2 + sq, 6.6 + sq * .6, 4.2 - sq * .4, 'red', clip=lambda x, y: y <= 8 + sq)
    c.rect(5, 14, 6, 14, 'brown'); c.rect(9, 14, 10, 14, 'brown')
    g = grid(c.render(sep={('bone', 'red'), ('brown', 'bone')}))
    for (x, y) in [(4, 4 + sq), (8, 3 + sq), (11, 5 + sq), (6, 6 + sq), (12, 7 + sq)]:
        if g[y][x] not in '.#': g[y][x] = 'W'
    g[3 + sq][5] = 'R' if g[3 + sq][5] not in '.#' else g[3 + sq][5]
    put(g, [(8, 10 + sq), (10, 10 + sq)], 'K')
    put(g, [(9, 12)], 'q')
    put(g, [(6, 11)], 'S', only='Eef')
    return ungrid(g)

def grizzly(f=0):
    c = Canvas()
    c.ellipse(7.2, 10.8, 4.6, 3.8, 'brown')
    c.ellipse(8.6, 5.4, 3.2, 2.9, 'brown')
    c.ellipse(6.6, 2.6, 1.3, 1.2, 'brown'); c.ellipse(10.2, 2.4, 1.3, 1.2, 'brown')
    c.ellipse(11.8, 6.6, 1.9, 1.3, 'bone')
    c.ellipse(7.6, 11.6, 2.4, 2.4, 'bone')
    c.rect(4, 14, 6, 14, 'brown'); c.rect(8, 14, 10, 14, 'brown')
    if f == 0:
        c.poly([(10.0, 9.0), (13.6, 8.0), (14.8, 9.4), (11.2, 11.4)], 'brown')
        c.poly([(4.2, 8.6), (1.4, 6.0), (2.8, 5.0), (5.6, 7.4)], 'brown')
    else:
        c.poly([(10.0, 9.4), (14.6, 10.8), (14.2, 12.4), (10.4, 12.0)], 'brown')
        c.poly([(4.2, 9.0), (1.4, 10.6), (2.0, 12.2), (5.0, 11.2)], 'brown')
    g = grid(c.render(sep={('bone', 'brown')}))
    put(g, [(10, 4)], 'K'); put(g, [(13, 6)], 'K')
    put(g, [(11, 7), (12, 7)], 'l', only='Eef')
    put(g, [(6, 2), (10, 2)], 'L', only='Ttl')
    claws = [(14, 8), (15, 9), (1, 5), (2, 5)] if f == 0 else [(15, 11), (14, 12), (1, 11), (1, 12)]
    put(g, claws, 'W', only='Ttl')
    return ungrid(g)

def hornet(f=0):
    c = Canvas()
    wy = 1 if f else 0
    c.ellipse(5.4, 9.0, 3.8, 2.6, 'gold')
    c.poly([(1.2, 10.4), (2.6, 9.0), (2.6, 11.0)], 'steel')
    c.ellipse(9.8, 8.0, 1.8, 1.9, 'brown')
    c.ellipse(12.6, 7.6, 2.2, 2.1, 'gold')
    g = grid(c.render(sep={('brown', 'gold')}))
    for x in (4, 6):
        for y in range(6, 12):
            if g[y][x] in 'Yyo': g[y][x] = 'L'
    put(g, [(13, 7), (14, 7), (13, 8)], 'K', only='Yyo')
    for (x, y) in [(8, 10), (8, 11), (10, 10), (11, 11)]:
        if g[y][x] == '.': g[y][x] = '#'
    put(g, [(13, 5), (14, 4)], '#')
    # はね（体の上、白っぽく半透明）
    wings = [(7, 3 + wy, 'w'), (8, 3 + wy, 'W'), (7, 4 + wy, 'x'), (8, 4 + wy, 'w'), (8, 5 + wy, 'x'), (9, 5 + wy, 'x'),
             (10, 4 + wy, 'W'), (11, 4 + wy, 'w'), (10, 5 + wy, 'x'), (11, 3 + wy, 'W')]
    for (x, y, ch) in wings:
        g[y][x] = ch
    return reoutline(ungrid(g))

def rat(f=0):
    c = Canvas()
    c.ellipse(7.0, 11.0, 4.6, 2.7, 'gray')
    c.poly([(10, 8.6), (15.6, 11.2), (10.4, 12.8)], 'gray')
    c.ellipse(11.2, 8.0, 1.5, 1.6, 'gray')
    if f == 0:
        c.rect(4, 13, 5, 14, 'gray'); c.rect(9, 13, 10, 14, 'gray')
        tail = [(2.4, 11), (1, 10), (0.4, 8), (1.4, 6)]
    else:
        c.rect(5, 13, 6, 14, 'gray'); c.rect(8, 13, 9, 14, 'gray')
        tail = [(2.4, 11), (0.8, 11.4), (0.2, 9.6), (0.6, 7.6)]
    for (a, b) in zip(tail, tail[1:]):
        c.line(a[0], a[1], b[0], b[1], 'pink')
    c.flat.add('pink')
    g = grid(c.render())
    put(g, [(11, 8)], 'R', only='mnNV')
    put(g, [(12, 10)], 'Q', only='mnNV')
    put(g, [(15, 11)], 'S')
    put(g, [(14, 12)], 'W', only='mnNV')
    return ungrid(g)

def mole(f=0):
    c = Canvas()
    up = -1 if f else 0
    c.ellipse(8, 14.6, 7.2, 2.2, 'brown', clip=lambda x, y: y <= 14)
    c.ellipse(8, 9.4 + up, 4.2, 4.2, 'gray', clip=lambda x, y: y <= 13)
    c.ellipse(8, 5.6 + up, 3.8, 2.2, 'gold', clip=lambda x, y: y <= 5 + up)
    c.ellipse(3.6, 11.4 + up, 1.6, 1.3, 'pink'); c.ellipse(12.4, 11.4 + up, 1.6, 1.3, 'pink')
    g = grid(c.render(sep={('gray', 'brown'), ('pink', 'gray'), ('gold', 'gray')}))
    put(g, [(8, 3 + up)], 'W', only='Yyo'); put(g, [(7, 3 + up), (9, 3 + up)], 'Y', only='Yyo')
    put(g, [(6, 8 + up), (10, 8 + up)], 'K')
    put(g, [(7, 10 + up), (8, 10 + up), (9, 10 + up)], 'S'); put(g, [(8, 11 + up)], 'q')
    put(g, [(2, 12 + up), (4, 12 + up), (11, 12 + up), (13, 12 + up)], 'W', only='SRqQ')
    put(g, [(3, 14), (11, 14), (6, 15)], 'l', only='Ttl')
    return ungrid(g)

def kobold(f=0):
    c = Canvas()
    c.poly([(3.4, 12), (1.2, 10.4), (2.0, 9.2), (4.4, 10.6)], 'red')       # しっぽ
    c.rect(5, 13, 6, 14, 'brown'); c.rect(8, 13, 9, 14, 'brown')
    c.ellipse(7.2, 10.6, 3.0, 2.8, 'brown')                                # 胴（革）
    c.ellipse(8.2, 5.8, 2.9, 2.6, 'red')                                   # 頭
    c.poly([(10, 5), (14.6, 6.2), (14.4, 8.2), (10, 8)], 'red')            # 鼻先
    c.poly([(5.6, 4.2), (5.6, 0.6), (7.8, 3.4)], 'red')                    # 耳
    ay = -2 if f else 0
    c.rect(12, 2 + ay, 12, 12 + ay, 'wood')                                # つるはし
    c.poly([(9.4, 2.6 + ay), (12, 1.2 + ay), (15.6, 2.8 + ay), (12, 2.6 + ay)], 'steel')
    c.rect(10, 9, 11, 10, 'red')                                           # 腕
    g = grid(c.render(sep={('brown', 'red'), ('wood', 'red'), ('steel', 'red'), ('red', 'brown')}))
    put(g, [(9, 5)], 'K'); put(g, [(9, 4)], 'Y', only='RrqQ')
    put(g, [(14, 6)], 'K')
    put(g, [(12, 8), (13, 8)], 'W', only='RrqQ')
    put(g, [(6, 3)], 'S', only='RrqQ')
    put(g, [(5, 11), (6, 11), (7, 11), (8, 11), (9, 11)], 'O', only='Ttl')
    return ungrid(g)

def orecrab(f=0):
    c = Canvas()
    cy = -1 if f else 0
    c.ellipse(8, 10.2, 5.4, 3.2, 'gray')
    for x0 in (3, 5, 10, 12):
        c.rect(x0, 13, x0, 14, 'gray')
    c.ellipse(2.4, 6.6 + cy, 1.9, 1.7, 'gray'); c.ellipse(13.6, 6.6 + cy, 1.9, 1.7, 'gray')
    c.rect(3, 8, 3, 9, 'gray'); c.rect(12, 8, 12, 9, 'gray')
    c.poly([(5.6, 7.4), (6.6, 4.4), (7.6, 7.4)], 'slime'); c.poly([(8.0, 7.4), (9.2, 3.6), (10.4, 7.4)], 'slime')
    c.flat.add('slime')
    g = grid(c.render(sep={('slime', 'gray')}))
    put(g, [(9, 4), (6, 5)], 'A', only='aiI'); put(g, [(9, 5)], 'W', only='aiIA')
    for (x, y) in [(2, 5 + cy), (13, 5 + cy)]:
        g[y][x] = '.'
    g[5 + cy][2] = '#'; g[5 + cy][13] = '#'
    put(g, [(6, 9), (10, 9)], 'K'); put(g, [(6, 8), (10, 8)], 'W', only='mnNV')
    put(g, [(7, 11), (8, 11), (9, 11)], 'N', only='mnNV')
    return ungrid(reoutline(ungrid(g)))

def rockslime(f=0):
    base = recolor(EX['m_slime' + str(f)], {'slime': 'metal'})
    g = grid(base)
    for y in range(16):
        for x in range(16):
            if g[y][x] in 'MmnN' and (x * 7 + y * 3) % 11 == 0: g[y][x] = 'N'
    top = min(y for y in range(16) if any(c not in '.#' for c in g[y]))
    put(g, [(6, top), (7, top), (8, top)], 'g', only='MmnN'); put(g, [(7, top)], 'G')
    put(g, [(9, top + 1)], 'h', only='MmnN')
    return ungrid(g)

def minerghost(f=0):
    g = grid(EX['m_ghost' + str(f)])
    top = min(y for y in range(16) if any(c not in '.#' for c in g[y]))
    helm = ['..########...',
            '.#yYYYYYyy#..',
            '#yyyyyyyyyo#.',
            '############.']
    for yy, row in enumerate(helm):
        for xx, ch in enumerate(row):
            if ch != '.':
                y, x = top - 2 + yy, 3 + xx
                if 0 <= y < 16: g[y][x] = ch
    # ランプ
    y = top - 1
    if 0 <= y < 16:
        g[y][13] = 'W'; g[y][14] = '#'
        if y - 1 >= 0: g[y - 1][13] = '#'
    return ungrid(recolor(ungrid(g), {'ghost': 'ghost'}))

def cartmimic(f=0):
    c = Canvas()
    op = 1 if f else 0
    c.poly([(1.2, 5.4 - op), (14.8, 5.4 - op), (13.4, 8.4), (2.6, 8.4)], 'brown')   # ふた（上あご）
    c.poly([(2.6, 8.6), (13.4, 8.6), (12.6, 12.4), (3.4, 12.4)], 'brown')           # 下
    c.ellipse(5, 13.2, 1.6, 1.6, 'steel'); c.ellipse(11, 13.2, 1.6, 1.6, 'steel')
    g = grid(c.render(sep={('steel', 'brown')}))
    # 口の中・歯・舌
    for x in range(3, 13):
        g[8][x] = 'Q'
    for x in range(3, 13, 2):
        g[8 - op if op else 8][x] = 'E'
    if op:
        for x in range(3, 13):
            g[7][x] = 'Q'
        for x in range(3, 13, 2):
            g[7][x] = 'E'
        for x in range(4, 13, 2):
            g[8][x] = 'E'
    put(g, [(7, 9), (8, 9), (9, 10)], 'r', only='TtlL')
    # 金具と目
    for y in (6 - op, 10):
        for x in range(3, 13):
            if g[y][x] in 'Ttl': g[y][x] = 'n'
    put(g, [(5, 6 - op), (10, 6 - op)], 'Y')
    put(g, [(6, 4 - op), (9, 4 - op)], '.')
    return ungrid(reoutline(ungrid(g)))

def rockworm(f=0):
    import math
    c = Canvas()
    c.ellipse(8, 14.8, 6.8, 1.8, 'brown', clip=lambda x, y: y <= 14)
    ph = 0.9 if f else 0
    rings = []
    for i, y in enumerate([13.0, 11.4, 9.8, 8.2]):
        x = 7.4 + 1.6 * math.sin(i * 0.9 + ph)
        c.ellipse(x, y, 3.0, 1.6, 'gray', clip=lambda xx, yy: yy <= 13)
        rings.append((x, y))
    hx = 7.6 + 1.6 * math.sin(4 * 0.9 + ph)
    c.ellipse(hx, 4.6, 3.8, 3.4, 'gray')
    c.flat.add('gray')
    g = grid(c.render(sep={('gray', 'brown')}))
    # 左の縁を明るく、右の縁を暗く
    for y in range(16):
        xs = [x for x in range(16) if g[y][x] in 'mnNV']
        if xs:
            g[y][xs[0]] = 'm'
            if len(xs) > 2: g[y][xs[-1]] = 'N'
    # 節のすじ
    for (x, y) in rings:
        yy = int(y + 1)
        for xx in range(int(x - 2.4), int(x + 3)):
            if 0 <= yy < 16 and g[yy][xx] in 'mn': g[yy][xx] = 'N'
    # 丸い口と歯
    cx, cy = int(hx + 0.5), 5
    for (dx, dy) in [(-1, -1), (0, -1), (1, -1), (-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]:
        g[cy + dy][cx + dx] = 'Q'
    g[cy][cx] = 'r'
    for (dx, dy) in [(-2, 0), (2, 0), (0, -2), (0, 2), (-2, -1), (2, 1)]:
        g[cy + dy][cx + dx] = 'W'
    return reoutline(ungrid(g))

def crystalgolem(f=0):
    base = grid(EX['m_golem' + str(f)])
    for y in range(16):
        for x in range(16):
            if base[y][x] == 'B': base[y][x] = '1'
            elif base[y][x] == 'b': base[y][x] = '2'
    g = grid(recolor(ungrid(base), {'metal': 'ghost', 'green': 'blue'}))
    for y in range(16):
        for x in range(16):
            if g[y][x] == '1': g[y][x] = 'W'
            elif g[y][x] == '2': g[y][x] = 'P'
    top = min(y for y in range(16) if any(c not in '.#' for c in g[y]))
    # 肩の結晶
    for (x0, sgn) in ((2, 1), (13, -1)):
        y0 = top + 5
        for (dx, dy, ch) in [(0, -1, 'W'), (0, -2, 'B'), (sgn, -1, 'b'), (0, -3, '#'), (-sgn, -2, '#'), (sgn, -2, '#'), (-sgn, -1, '#'), (2 * sgn, -1, '#')]:
            x, y = x0 + dx, y0 + dy
            if 0 <= x < 16 and 0 <= y < 16 and (g[y][x] == '.' or ch != '#'): g[y][x] = ch
    return ungrid(g)

for name, fn in [('kinoko', kinoko), ('grizzly', grizzly), ('hornet', hornet), ('rat', rat), ('mole', mole), ('kobold', kobold),
                 ('orecrab', orecrab), ('rockslime', rockslime), ('minerghost', minerghost), ('cartmimic', cartmimic),
                 ('rockworm', rockworm), ('crystalgolem', crystalgolem)]:
    S['m_' + name + '0'] = fn(0); S['m_' + name + '1'] = fn(1)
check(S)
json.dump(S, open(sys.argv[1], 'w'))
