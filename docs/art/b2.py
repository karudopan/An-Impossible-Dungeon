"""第2弾：洞窟・沼地の新モンスター（右向き）"""
import json, sys, math
from mlib import *

S = {}

def slug(f=0):
    c = Canvas()
    st = 1 if f else 0
    c.poly([(0.6, 14.6), (2.6, 11.4), (6, 9.6), (10.4, 9.8), (13.4 + st, 10.4), (15.2 + st, 12.4), (15 + st, 14.6)], 'gold')
    c.line(11.6 + st, 9.6, 11.0 + st, 6.4, 'gold'); c.line(13.6 + st, 9.8, 14.2 + st, 6.8, 'gold')
    g = grid(c.render())
    put(g, [(11 + st, 6), (14 + st, 7)], 'W'); put(g, [(11 + st, 5), (14 + st, 6)], 'K')
    for (x, y) in [(4, 12), (7, 11), (9, 13), (6, 13)]:
        put(g, [(x, y)], 'o', only='Yy')
    put(g, [(14 + st, 13)], 'O', only='Yyo')
    return reoutline(ungrid(g))

def lizardman(f=0):
    c = Canvas()
    c.poly([(5, 11), (0.6, 13.6), (0.8, 14.6), (5.6, 13.4)], 'green')       # しっぽ
    c.rect(5, 13, 6, 14, 'green'); c.rect(8, 13, 9, 14, 'green')
    c.ellipse(7.2, 10.4, 2.9, 3.0, 'green')
    c.ellipse(8.2, 10.8, 1.5, 2.0, 'gold')
    c.ellipse(8.2, 5.6, 2.6, 2.4, 'green')
    c.poly([(9.6, 4.6), (14.4, 5.6), (14.2, 7.4), (9.6, 7.6)], 'green')
    c.poly([(6, 3.6), (7.6, 1.4), (8.4, 3.4)], 'red')                         # とさか
    sx = 1 if f else 0
    c.rect(12 + sx, 1, 12 + sx, 13, 'wood')
    c.poly([(11.4 + sx, 1.6), (12.5 + sx, -0.6), (13.6 + sx, 1.6)], 'steel')
    c.rect(10, 9, 11 + sx, 10, 'green')
    g = grid(c.render(sep={('gold', 'green'), ('wood', 'green'), ('red', 'green')}))
    put(g, [(9, 5)], 'Y'); put(g, [(10, 5)], 'K')
    put(g, [(12, 7), (13, 7)], 'H', only='GghH')
    for (x, y) in [(5, 9), (6, 11), (4, 13)]:
        put(g, [(x, y)], 'h', only='Gg')
    return ungrid(g)

def glowmoth(f=0):
    c = Canvas()
    d = 1 if f else 0
    for sgn in (1, -1):
        cx = 8 + sgn * 3.6
        c.ellipse(cx, 6 + d, 3.4, 3.2 - d * .5, 'purple')
        c.ellipse(8 + sgn * 2.6, 10.6, 2.2, 1.9, 'purple')
    c.ellipse(8, 8.6, 1.3, 3.6, 'brown')
    g = grid(c.render(sep={('brown', 'purple')}))
    for sgn in (1, -1):
        x = int(8 + sgn * 3.6 - (1 if sgn < 0 else 0))
        put(g, [(x, 6 + d)], 'Y', only='PpuU'); put(g, [(x + (1 if sgn > 0 else 0), 6 + d)], 'y', only='PpuU')
    put(g, [(7, 6), (8, 6)], 'K', only='TtlL')
    put(g, [(6, 2), (5, 1), (9, 2), (10, 1)], '#')
    return ungrid(g)

def cavefrog(f=0):
    c = Canvas()
    up = -2 if f else 0
    c.ellipse(7.6, 11.4 + up, 5.2, 3.0, 'teal')
    c.ellipse(10.2, 7.8 + up, 1.6, 1.6, 'teal'); c.ellipse(6.6, 7.8 + up, 1.6, 1.6, 'teal')
    c.ellipse(8.4, 12.4 + up, 3.2, 1.6, 'gold')
    if f == 0:
        c.ellipse(3.2, 13.4, 2.0, 1.4, 'teal'); c.rect(11, 14, 13, 14, 'teal')
    else:
        c.poly([(3.4, 11), (0.6, 14.6), (2.4, 14.8), (5, 12)], 'teal'); c.rect(11, 12, 12, 14, 'teal')
    g = grid(c.render(sep={('gold', 'teal')}))
    put(g, [(10, 7 + up), (6, 7 + up)], 'W'); put(g, [(11, 7 + up), (7, 7 + up)], 'K')
    for x in range(9, 13):
        put(g, [(x, 10 + up)], 'H', only='ghHV')
    for (x, y) in [(4, 10), (6, 11), (3, 12)]:
        put(g, [(x, y + up)], 'Y', only='ghH')
    return ungrid(g)

def troll(f=0):
    g = grid(recolor(EX['m_orc' + str(f)], {'green': 'zom', 'metal': 'brown'}))
    # 長い鼻
    for y in range(16):
        for x in range(15, 9, -1):
            if g[y][x] == 'r':
                pass
    return ungrid(g)

def basilisk(f=0):
    c = Canvas()
    up = -1 if f else 0
    c.poly([(4, 10.4), (1.2, 9.2), (0.4, 6.6), (1.6, 6.2), (2.4, 8.2), (4.6, 9.2)], 'dark')    # しっぽ（巻き上がる）
    c.ellipse(7.2, 11.2, 4.8, 2.6, 'dark')                                                      # 胴
    for x0 in (3, 5, 9, 11):
        c.rect(x0, 13, x0, 14, 'dark')
    c.ellipse(12.2, 8.8 + up, 2.8, 2.4, 'dark')                                                 # 頭
    c.poly([(13, 8 + up), (15.8, 9 + up), (15.8, 10.8 + up), (13, 11 + up)], 'dark')            # 口先
    c.poly([(10.0, 7.2 + up), (10.2, 4.8 + up), (11.2, 6.2 + up), (12.2, 4.2 + up), (13.0, 6.2 + up), (14.0, 5.0 + up), (14.2, 7.4 + up)], 'gold')
    c.ellipse(7.6, 12.2, 3.2, 1.0, 'teal')
    g = grid(c.render(sep={('gold', 'dark'), ('teal', 'dark')}))
    put(g, [(13, 8 + up)], 'R'); put(g, [(13, 7 + up)], 'Y', only='puUV')
    put(g, [(12, 5 + up)], 'R', only='Yyo')
    for x in range(13, 16):
        put(g, [(x, 10 + up)], 'Q' if f else 'V', only='puUV')
    if f:
        put(g, [(14, 9 + up)], 'W', only='puUV'); put(g, [(15, 11 + up)], 'W', only='puUV')
    for (x, y) in [(4, 9), (6, 9), (8, 9), (10, 10)]:
        put(g, [(x, y)], 'p', only='uU')
    put(g, [(3, 14), (5, 14), (9, 14), (11, 14)], 'W', only='puUV')
    return reoutline(ungrid(g))

def leech(f=0):
    c = Canvas()
    ph = 1.2 if f else 0
    pts = [(2 + i * 1.6, 11.6 + 1.6 * math.sin(i * 0.9 + ph)) for i in range(7)]
    for (x, y) in pts:
        c.ellipse(x, y, 1.9, 1.8, 'dark')
    hx, hy = pts[-1]
    c.ellipse(hx + 1.4, hy - 0.6, 2.0, 2.0, 'dark')
    g = grid(c.render())
    x0, y0 = int(hx + 2), int(hy - 1)
    for (dx, dy, ch) in [(0, 0, 'Q'), (1, 0, 'r'), (0, 1, 'Q'), (1, -1, 'W'), (1, 1, 'W')]:
        if 0 <= x0 + dx < 16 and 0 <= y0 + dy < 16: g[y0 + dy][x0 + dx] = ch
    for (x, y) in pts[1:-1:2]:
        put(g, [(int(x), int(y) - 1)], 'p', only='uUV')
    return reoutline(ungrid(g))

def mosquito(f=0):
    c = Canvas()
    wy = 1 if f else 0
    c.ellipse(5.6, 9.4, 3.0, 1.9, 'red')
    c.ellipse(9.6, 8.4, 1.6, 1.6, 'gray')
    c.ellipse(11.8, 7.6, 1.6, 1.5, 'gray')
    c.line(13, 8, 15.6, 9.6, 'steel')
    c.flat.add('steel')
    g = grid(c.render(sep={('red', 'gray')}))
    put(g, [(12, 7)], 'R')
    for (x, y) in [(8, 10), (8, 11), (10, 10), (10, 11), (11, 12), (7, 12)]:
        if g[y][x] == '.': g[y][x] = '#'
    for (x, y, ch) in [(7, 5 + wy, 'W'), (8, 5 + wy, 'w'), (7, 6 + wy, 'x'), (8, 6 + wy, 'w'), (9, 5 + wy, 'x'), (9, 4 + wy, 'W'), (10, 4 + wy, 'w')]:
        g[y][x] = ch
    put(g, [(4, 9), (6, 10)], 'R', only='rqQ')
    return reoutline(ungrid(g))

def mudman(f=0):
    c = Canvas()
    up = -1 if f else 0
    c.ellipse(8, 14.4, 6.4, 1.8, 'brown', clip=lambda x, y: y <= 14)
    c.ellipse(8, 9.6 + up, 4.4, 4.8, 'brown', clip=lambda x, y: y <= 13)
    c.ellipse(3.0, 9.4 + up * 2, 1.6, 2.2, 'brown'); c.ellipse(13.0, 9.4 + up * 2, 1.6, 2.2, 'brown')
    g = grid(c.render())
    put(g, [(6, 8 + up), (10, 8 + up)], 'K'); put(g, [(6, 7 + up), (10, 7 + up)], 'Y')
    for x in range(6, 11):
        put(g, [(x, 11 + up)], 'L')
    put(g, [(7, 12 + up), (9, 12 + up)], 'L', only='Ttl')
    for (x, y) in [(4, 6), (11, 5), (8, 4)]:
        put(g, [(x, y + up)], 'T', only='tl')
    return ungrid(g)

def poisonslime(f=0):
    g = grid(recolor(EX['m_slime' + str(f)], {'slime': 'purple'}))
    top = min(y for y in range(16) if any(c not in '.#' for c in g[y]))
    for (x, y, ch) in [(5, top - 2, 'P'), (10, top - 3, 'P'), (11, top - 1, 'p')]:
        if 0 <= y < 16:
            g[y][x] = ch
    for y in range(16):
        for x in range(16):
            if g[y][x] == 'R': g[y][x] = 'G'
    return reoutline(ungrid(g))

def croc(f=0):
    c = Canvas()
    op = 1 if f else 0
    c.poly([(0.2, 11.6), (3, 9.6), (9, 8.6), (10.4, 9.4), (10.4, 13.6), (1.6, 13.4)], 'green')   # 胴としっぽ
    c.poly([(9.4, 8.8), (15.8, 9.8 - op * 2), (15.8, 11.4 - op), (10, 11.4)], 'green')            # 上あご
    c.poly([(9.8, 11.6), (15.4, 11.8 + op), (15.2, 13.2 + op), (9.8, 13.4)], 'green')              # 下あご
    c.ellipse(10.2, 8.2, 1.6, 1.4, 'green')
    c.rect(3, 13, 4, 14, 'green'); c.rect(7, 13, 8, 14, 'green')
    g = grid(c.render())
    put(g, [(10, 7)], 'Y'); put(g, [(11, 7)], 'K')
    put(g, [(15, 9 - op * 2)], 'H', only='GghH')
    for x in range(11, 16):
        put(g, [(x, 11 + (0 if not op else 0))], 'Q' if op else 'H', only='GghH')
    for x in range(11, 16, 2):
        put(g, [(x, 10 + (0 if not op else 0))], 'W', only='GghH')
        put(g, [(x + 1, 12 + op)], 'W', only='GghHQ')
    for (x, y) in [(2, 10), (4, 9), (6, 9), (8, 9)]:
        put(g, [(x, y)], 'H', only='GghH')
    for (x, y) in [(2, 10), (4, 9), (6, 9), (8, 9)]:
        if g[y - 1][x] == '#': pass
    put(g, [(3, 14), (7, 14)], 'W', only='GghH')
    return reoutline(ungrid(g))

def wisp(f=0):
    c = Canvas()
    if f == 0:
        pts = [(8, 1.2), (10.6, 5), (12, 9), (11, 12.6), (8, 14), (5, 12.6), (4, 9), (5.6, 6), (6.6, 7.6)]
    else:
        pts = [(9.4, 1.6), (11, 5.4), (12, 9.4), (10.8, 12.8), (8, 14), (5.2, 12.6), (4.2, 9), (6, 4.6), (7, 7)]
    c.poly(pts, 'ghost')
    c.ellipse(8, 10.2, 2.6, 2.8, 'white')
    c.flat.add('white')
    g = grid(c.render(sep={('white', 'ghost')}))
    put(g, [(7, 10), (9, 10)], 'B'); put(g, [(8, 12)], 'b')
    return ungrid(g)

def swampsnake(f=0):
    c = Canvas()
    up = -1 if f else 0
    c.ellipse(6.4, 12.4, 5.4, 2.4, 'green')
    c.ellipse(6.4, 12.6, 3.0, 1.0, 'green')
    c.poly([(8, 12), (10, 8 + up), (12.4, 7 + up), (12.6, 10), (10.6, 12.6)], 'green')
    c.ellipse(12.4, 6 + up, 2.4, 1.9, 'green')
    c.poly([(13, 5.2 + up), (15.6, 6 + up), (15.4, 7.4 + up), (13, 7.2 + up)], 'green')
    g = grid(c.render())
    put(g, [(13, 5 + up)], 'Y'); put(g, [(14, 5 + up)], 'K')
    tg = [(16, 7 + up)] if False else []
    if f == 0:
        put(g, [(15, 8 + up)], 'r')
    for (x, y) in [(3, 13), (5, 14), (7, 13), (9, 14), (11, 10)]:
        put(g, [(x, y)], 'y', only='GghH')
    for (x, y) in [(2, 11), (5, 11), (8, 11), (11, 8 + up)]:
        put(g, [(x, y)], 'H', only='Ggh')
    return reoutline(ungrid(g))

def hydra(f=0):
    c = Canvas()
    sw = 1 if f else 0
    c.ellipse(7, 12.4, 5.2, 2.6, 'teal')
    necks = [((5, 11), (3 - sw, 5)), ((8, 10.6), (8, 3 + sw)), ((10, 11), (13 + sw, 6))]
    for (a, b) in necks:
        c.line(a[0], a[1], b[0], b[1], 'teal', width=2)
    heads = [(2.6 - sw, 4.2), (8.6, 2.4 + sw), (13.4 + sw, 5.0)]
    for (x, y) in heads:
        c.ellipse(x, y, 1.9, 1.5, 'teal')
    c.rect(3, 14, 4, 14, 'teal'); c.rect(9, 14, 10, 14, 'teal')
    g = grid(c.render())
    for (x, y) in heads:
        put(g, [(int(x + 0.5), int(y))], 'R')
    put(g, [(15, 6)], 'r') if sw else None
    for (x, y) in [(5, 13), (7, 12), (9, 13)]:
        put(g, [(x, y)], 'Y', only='ghHV')
    return reoutline(ungrid(g))

for name, fn in [('slug', slug), ('lizardman', lizardman), ('glowmoth', glowmoth), ('cavefrog', cavefrog), ('troll', troll),
                 ('basilisk', basilisk), ('leech', leech), ('mosquito', mosquito), ('mudman', mudman), ('poisonslime', poisonslime),
                 ('croc', croc), ('wisp', wisp), ('swampsnake', swampsnake), ('hydra', hydra)]:
    S['m_' + name + '0'] = fn(0); S['m_' + name + '1'] = fn(1)
check(S)
json.dump(S, open(sys.argv[1], 'w'))
