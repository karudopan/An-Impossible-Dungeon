"""★★★モンスター（24×24）。大きくした分、細部（牙・うろこ・光）を足して迫力を出す"""
import json, sys
from bigbase import *
from big_a import golem_body

def treant(f=0):
    c = C()
    y = 1 if f else 0
    c.poly([(5, 12), (2.4, 14.9), (6, 14.9), (7, 12)], 'wood')
    c.poly([(9, 12), (10, 14.9), (13.6, 14.9), (11, 12)], 'wood')
    c.rect(5, 6, 10, 12, 'brown')
    c.line(5, 8, 2, 6 - y, 'wood'); c.line(2, 6 - y, 1, 4 - y, 'wood')
    c.line(10, 8, 13, 6 + y, 'wood'); c.line(13, 6 + y, 14, 4 + y, 'wood')
    c.ellipse(8, 3.6, 6.6, 3.4, 'green')
    c.ellipse(2, 4.4 - y, 1.6, 1.3, 'green'); c.ellipse(14, 4.4 + y, 1.6, 1.3, 'green')
    g = grid(c.render(sep={('green', 'brown'), ('green', 'wood'), ('brown', 'wood')}))
    for (x, yy) in [(4, 4), (5, 5), (8, 4), (9, 5), (11, 3), (12, 4), (6, 2), (2, 3), (10, 1.6), (3.6, 5.4), (13, 5)]:
        D(g, [(x, yy)], 'h', only='gG')
    for (x, yy) in [(5, 2), (9, 1), (3, 3), (7, 1.4)]:
        D(g, [(x, yy)], 'G', only='gh')
    for (x, yy) in [(4.4, 1.4), (11.6, 2.2)]:
        D(g, [(x, yy)], 'R', only='gGh')
    R(g, 6, 8, 6, 9, 'K'); R(g, 9, 8, 9, 9, 'K')
    D(g, [(6, 9), (9, 9)], 'Y')
    D(g, [(5, 7), (6, 7), (9, 7), (10, 7)], 'L')
    R(g, 6, 11, 9, 11, 'K')
    D(g, [(6.4, 11), (8.6, 11)], 'E')
    D(g, [(7, 12), (8, 12)], 'L')
    for (x, yy) in [(7, 7), (8, 10), (6, 10.6), (9.4, 7.4), (5.4, 9.4), (10, 11)]:
        D(g, [(x, yy)], 'l', only='Ttl')
    return finish(g, False)

def crystalgolem(f=0):
    g = golem_body(f, body='ghost', arm='blue', moss='white', eye='W', core=('W', 'P'))
    n = N()
    a = -1 if f else 0
    # 肩と頭の結晶
    for (x, yy, h) in [(2, 5 + a, 3), (13, 5 + a, 3), (6, 1, 2), (9, 1, 2)]:
        for i in range(int(h * Size.s)):
            X, Y = pt(x, yy)
            Y2 = Y - 1 - i
            if Y2 >= 0:
                g[Y2][X] = 'W' if i == int(h * Size.s) - 1 else 'B'
                if X + 1 < n and i < int(h * Size.s) - 1: g[Y2][X + 1] = 'b'
    return finish(g, True)

def basilisk(f=0):
    c = C()
    up = -1 if f else 0
    c.poly([(4, 10.4), (1.2, 9.2), (0.4, 6.6), (1.6, 6.2), (2.4, 8.2), (4.6, 9.2)], 'dark')
    c.ellipse(7.2, 11.2, 4.8, 2.6, 'dark')
    for x0 in (3, 5, 9, 11):
        c.rect(x0, 13, x0, 14, 'dark')
    c.ellipse(12.2, 8.8 + up, 2.8, 2.4, 'dark')
    c.poly([(13, 8 + up), (15.8, 9 + up), (15.8, 10.8 + up), (13, 11 + up)], 'dark')
    c.poly([(10.0, 7.2 + up), (10.2, 4.8 + up), (11.2, 6.2 + up), (12.2, 4.2 + up), (13.0, 6.2 + up), (14.0, 5.0 + up), (14.2, 7.4 + up)], 'gold')
    c.ellipse(7.6, 12.2, 3.2, 1.0, 'teal')
    g = grid(c.render(sep={('gold', 'dark'), ('teal', 'dark')}))
    D2(g, [(13, 7.8 + up)], 'R'); D(g, [(13.6, 7.8 + up)], 'Y')
    D(g, [(12.2, 5 + up), (10.4, 5.4 + up)], 'R', only='Yyo')
    for x in (13, 14, 15):
        D(g, [(x, 10 + up)], 'Q' if f else 'V', only='puUV')
    for x in (13.4, 14.6, 15.6):
        D(g, [(x, 9.6 + up)], 'W', only='puUVQ')
    for (x, y) in [(4, 9.2), (6, 9), (8, 9.2), (10, 10), (5, 10.4), (7, 10.2), (9, 10.6)]:
        D(g, [(x, y)], 'p', only='uU')
    D(g, [(3, 14), (5, 14), (9, 14), (11, 14)], 'W', only='puUV')
    return finish(g, True)

def hydra(f=0):
    c = C()
    sw = 1 if f else 0
    c.ellipse(7, 12.4, 5.2, 2.6, 'teal')
    necks = [((5, 11), (3 - sw, 5)), ((8, 10.6), (8, 3 + sw)), ((10, 11), (13 + sw, 6))]
    for (a, b) in necks:
        c.line(a[0], a[1], b[0], b[1], 'teal', width=1.6)
    heads = [(2.6 - sw, 4.2), (8.6, 2.4 + sw), (13.4 + sw, 5.0)]
    for (x, y) in heads:
        c.ellipse(x, y, 2.0, 1.6, 'teal')
    c.rect(3, 14, 4, 14, 'teal'); c.rect(9, 14, 10, 14, 'teal')
    c.ellipse(7, 13.2, 3.4, 1.0, 'gold')
    g = grid(c.render(sep={('gold', 'teal')}))
    for (x, y) in heads:
        D2(g, [(x + 0.4, y - 0.4)], 'R')
        D(g, [(x + 1.4, y + 0.8)], 'W', only='ghHV')
    for (x, y) in [(5, 12), (7, 11.6), (9, 12), (6, 10.8), (8, 11.0)]:
        D(g, [(x, y)], 'G', only='ghHV')
    D(g, [(3, 14), (4, 14), (9, 14), (10, 14)], 'W', only='ghHV')
    return finish(g, True)

def lich(f=0):
    c = C()
    y = 1 if f else 0
    c.rect(13, 3 + y, 13, 14, 'wood')
    c.ellipse(13.4, 2.0 + y, 1.7, 1.7, 'slime')
    c.poly([(4.6, 7.6), (10.8, 7.6), (12.4, 14.9), (2.8, 14.9)], 'purple')
    c.poly([(3.6, 7.2), (12, 7.2), (12.6, 9.4), (3.0, 9.4)], 'purple')
    c.ellipse(7.8, 5.0, 2.8, 2.6, 'bone')
    c.poly([(4.6, 3.4), (5, 0.8), (6.2, 2.4), (7.4, 0.4), (8.6, 2.4), (9.8, 0.8), (10.4, 3.4)], 'gold')
    c.rect(11, 9, 12, 10, 'purple')
    c.flat.add('slime')
    g = grid(c.render(sep={('gold', 'bone'), ('purple', 'bone'), ('wood', 'purple')}))
    R(g, 6.6, 4.6, 7.0, 5.4, 'K'); R(g, 9, 4.6, 9.4, 5.4, 'K')
    D(g, [(6.8, 5), (9.2, 5)], 'G')
    D(g, [(8, 6.2)], 'K'); D(g, [(7, 7), (8, 7.2), (9, 7)], 'F', only='Eef')
    D(g, [(12.4, 9.4)], 'E')
    D(g, [(13, 1.2 + y)], 'A')
    D(g, [(7.4, 1.6), (5.2, 2.2), (9.8, 2.2)], 'R', only='Yyo')
    for x in range(3, 13):
        D(g, [(x, 14.4)], 'U', only='Ppu')
    for yy in (9, 10.4, 11.8):
        D(g, [(7.6, yy)], 'Y', only='Ppu')
    return finish(g, False)

def darkknight(f=0):
    c = C()
    y = 1 if f else 0
    c.poly([(2, 7), (9, 7), (10, 14.9), (0.6, 14.9)], 'red')                         # マント
    c.ellipse(3.6, 10.6, 2.4, 3.0, 'red')
    c.rect(12, 0 + y, 12, 9 + y, 'white')
    c.poly([(11.4, 0.6 + y), (12.5, -1.0 + y), (13.6, 0.6 + y)], 'white')
    c.rect(10.6, 10 + y, 13.4, 10 + y, 'gold')
    c.rect(12, 11 + y, 12, 11 + y, 'wood')
    c.rect(5, 13, 6, 14, 'dark'); c.rect(8, 13, 9, 14, 'dark')
    c.ellipse(7.2, 10.2, 3.0, 2.8, 'dark')
    c.ellipse(7.4, 5.0, 2.8, 2.9, 'dark')
    c.rect(10, 9, 11, 10, 'dark')
    c.poly([(4.6, 3.4), (3.0, 0.2), (5.8, 2.4)], 'bone'); c.poly([(10.2, 3.4), (11.8, 0.2), (9.0, 2.4)], 'bone')
    g = grid(c.render(sep={('dark', 'red'), ('white', 'dark'), ('gold', 'dark'), ('bone', 'dark'), ('red', 'dark')}))
    R(g, 6, 5, 9, 5, 'K')
    D(g, [(8, 5), (9, 5)], 'Y')
    D(g, [(7, 2.4), (7, 3.4)], 'P', only='puUV')
    for x in range(5, 10):
        D(g, [(x, 12)], 'O', only='puUV')
    D(g, [(7, 9), (7.6, 10)], 'P', only='puUV')
    for yy in range(1, 9):
        D(g, [(12, yy + y)], 'w' if yy % 3 else 'W')
    return finish(g, True)

def phoenix(f=0):
    c = C()
    tail = [(4.4, 9.4), (0.2, 6.4), (1.6, 9.0), (0.2, 11.6), (2.4, 11.0), (1.4, 13.6), (4.6, 11.0)]
    c.ellipse(7.2, 9.6, 3.6, 2.6, 'red')
    c.ellipse(11, 7.2, 2.2, 2.0, 'red')
    c.poly([(12.6, 6.6), (15.6, 7.4), (12.6, 8.2)], 'gold')
    c.poly(tail, 'fire')
    if f == 0:
        c.poly([(5, 8.6), (5.6, 1.6), (8.8, 0.4), (9.4, 7.8)], 'fire')
        c.poly([(6, 8.6), (6.8, 3.4), (8.4, 2.8), (9, 8)], 'red')
    else:
        c.poly([(5, 9.6), (2.4, 14.4), (8, 14.8), (9.4, 10.2)], 'fire')
        c.poly([(6, 9.8), (4.6, 13), (8, 13.4), (9, 10.4)], 'red')
    c.poly([(10, 5.6), (9.4, 2.0), (11, 4.4), (11.8, 1.2), (12.4, 5.2)], 'fire')
    c.flat.add('fire')
    g = grid(c.render(sep={('gold', 'red'), ('fire', 'red'), ('red', 'fire')}))
    D2(g, [(11.4, 6.4)], 'Y')
    for (x, y) in [(6, 9), (8, 10), (7, 11)]:
        D(g, [(x, y)], 'y', only='RrqQ')
    for (x, y) in [(1, 8), (1.6, 12.6), (10.4, 2.6)]:
        D(g, [(x, y)], '1', only='234')
    return finish(g, False)

def nightmare(f=0):
    c = C()
    t = 1 if f else 0
    c.ellipse(6.4, 8.4, 4.6, 2.3, 'dark')
    c.poly([(9.2, 8.4), (10.6, 3.6), (12.8, 3.0), (12.6, 8.6)], 'dark')
    c.poly([(11.2, 2.8), (13.4, 1.8), (15.8, 6.0), (14.8, 7.4), (12.4, 5.4)], 'dark')
    legs = [(3, 10, 3, 14), (5, 10, 5, 14), (8, 10, 8, 14), (10, 10, 10, 14)] if f == 0 else \
           [(3, 10, 2, 14), (5, 10, 5, 14), (8, 10, 9, 14), (10, 10, 11, 13)]
    for (x0, y0, x1, y1) in legs:
        c.line(x0, y0, x1, y1, 'dark', width=1.2)
    c.poly([(11, 2.6), (8.6 - t, 1.8), (9.4, 4.2), (8.2, 6.4), (10.2, 7.6)], 'purple')
    c.poly([(2.2, 7.6), (0.2, 6 - t), (0.4, 9), (1.0, 12.4 + t), (2.6, 9.6)], 'purple')
    c.flat.add('purple')
    g = grid(c.render(sep={('purple', 'dark')}))
    D2(g, [(13, 3.4)], 'R'); D(g, [(12, 1.2)], 'E'); D(g, [(12.6, 0.6)], 'E')
    D(g, [(15.2, 6.2)], 'V', only='puU')
    feet = [(3, 14), (5, 14), (8, 14), (10, 14)] if f == 0 else [(2, 14), (5, 14), (9, 14), (11, 13)]
    D(g, feet, 'Y', only='puUV')
    for (x, y) in [(9, 3), (1, 9), (9.6, 5.4), (1.4, 11)]:
        D(g, [(x, y)], 'P', only='pu')
    for (x, y) in [(4, 7.2), (6, 7), (8, 7.4)]:
        D(g, [(x, y)], 'p', only='uU')
    return finish(g, True)

def titan(f=0):
    c = C()
    y = 1 if f else 0
    c.rect(5, 12, 6, 14, 'orange'); c.rect(9, 12, 10, 14, 'orange')
    c.poly([(2.4, 6.0), (13.2, 6.0), (11.0, 11.6), (4.6, 11.6)], 'orange')
    c.rect(4, 11, 11, 12, 'brown')
    c.rect(1, 7, 2, 10 + y, 'orange'); c.rect(13, 7, 14, 10 - y, 'orange')
    c.ellipse(1.6, 11.4 + y, 1.3, 1.2, 'orange'); c.ellipse(13.6, 10.4 - y, 1.3, 1.2, 'orange')
    c.ellipse(7.8, 3.6, 2.6, 2.6, 'steel')
    c.poly([(5.8, 1.6), (6.6, -0.6), (9.8, -0.6), (9.6, 1.6)], 'red')
    c.rect(2, 6, 4, 7, 'steel'); c.rect(11, 6, 13, 7, 'steel')
    g = grid(c.render(sep={('steel', 'orange'), ('red', 'steel'), ('brown', 'orange'), ('orange', 'brown')}))
    R(g, 6, 4, 9, 4, 'K')
    D(g, [(7, 4), (9, 4)], 'Y')
    D(g, [(7, 8), (8, 8), (7.4, 9)], 'O', only='yo')
    D(g, [(5, 7.6), (10, 7.6), (6, 10), (9, 10)], 'O', only='yo')
    D(g, [(7.5, 12)], 'Y', only='TtlL')
    D(g, [(3, 6.4), (12, 6.4)], 'M', only='mnNV')
    return finish(g, True)

def dragonking(f=0):
    c = C()
    w = 1 if f else 0
    c.poly([(5, 8), (0.2, 2.4 - w), (1.4, 6), (0.2, 9.4), (4.6, 11)], 'purple')
    c.poly([(11, 8), (15.8, 2.4 - w), (14.6, 6), (15.8, 9.4), (11.4, 11)], 'purple')
    c.ellipse(8, 11, 4.4, 3.8, 'red')
    c.ellipse(8, 11.8, 2.4, 2.6, 'gold')
    c.ellipse(8, 5.4, 3.4, 2.8, 'red')
    c.ellipse(8, 7.6, 2.2, 1.3, 'red')
    c.poly([(5.2, 4.4), (3.6, 1.6), (6.4, 3.4)], 'bone'); c.poly([(10.8, 4.4), (12.4, 1.6), (9.6, 3.4)], 'bone')
    c.poly([(6.0, 3.4), (6.2, 0.8), (7.2, 2.0), (8, 0.2), (8.8, 2.0), (9.8, 0.8), (10.0, 3.4)], 'gold')
    c.rect(4, 14, 6, 14, 'red'); c.rect(10, 14, 12, 14, 'red')
    g = grid(c.render(sep={('purple', 'red'), ('gold', 'red'), ('bone', 'red')}))
    D2(g, [(6.4, 5), (9.6, 5)], 'Y')
    D(g, [(6.8, 8), (7.6, 8), (8.4, 8), (9.2, 8)], 'Q', only='RrqQ')
    D(g, [(7, 8.4), (9, 8.4)], 'W', only='RrqQ')
    D(g, [(8, 1)], 'R', only='Yyo'); D(g, [(6.4, 1.6), (9.6, 1.6)], 'B', only='Yyo')
    for y in (10.4, 11.8, 13.2):
        for x in (7, 8, 9):
            D(g, [(x, y)], 'o', only='Yy')
    for (x, y) in [(2, 5), (13, 5), (3, 8), (12, 8), (1.4, 3.6), (14.6, 3.6)]:
        D(g, [(x, y)], 'P', only='pu')
    D(g, [(4, 14), (12, 14), (5, 14), (11, 14)], 'W', only='RrqQ')
    return finish(g, True)

ALL = [('treant', treant), ('crystalgolem', crystalgolem), ('basilisk', basilisk), ('hydra', hydra), ('lich', lich),
       ('darkknight', darkknight), ('phoenix', phoenix), ('nightmare', nightmare), ('titan', titan), ('dragonking', dragonking)]

if __name__ == '__main__':
    set_size(24)
    S = {}
    for name, fn in ALL:
        S['m_' + name + '0'] = fn(0); S['m_' + name + '1'] = fn(1)
    for k, v in S.items():
        assert len(v) == 24 and all(len(r) == 24 for r in v), k
    json.dump(S, open(sys.argv[1], 'w'))
    print(len(S))
