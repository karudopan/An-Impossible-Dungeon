"""第4弾：火山・魔女の森の新モンスター（右向き）"""
import json, sys, math
from mlib import *

S = {}

def hellhound(f=0):
    g = grid(recolor(EX['m_wolf' + str(f)], {'metal': 'purple', 'white': 'fire'}))
    for y in range(16):
        for x in range(16):
            if g[y][x] == 'Y': g[y][x] = 'R'
            if g[y][x] == 'k': g[y][x] = 'Q'
    # 背中の炎のたてがみ
    for x in range(6, 10):
        for y in range(16):
            if g[y][x] not in '.#':
                if y - 1 >= 0 and g[y - 1][x] == '#':
                    g[y - 1][x] = '2' if x % 2 else '3'
                    if y - 2 >= 0 and g[y - 2][x] == '.': g[y - 2][x] = '#'
                    if x % 2 and y - 2 >= 0:
                        g[y - 2][x] = '1'
                        if y - 3 >= 0 and g[y - 3][x] == '.': g[y - 3][x] = '#'
                break
    return reoutline(ungrid(g))

def bird(f, body, beak='gold', tail=None, crest=None, eye='R'):
    c = Canvas()
    c.ellipse(7.2, 9.6, 3.6, 2.6, body)
    c.ellipse(11, 7.2, 2.2, 2.0, body)
    c.poly([(12.6, 6.6), (15.6, 7.4), (12.6, 8.2)], beak)
    c.poly(tail or [(4, 9), (0.4, 7.6), (1, 10.4), (3.8, 11)], body if tail is None else 'fire')
    if f == 0:
        c.poly([(5, 8.6), (6, 2.6), (8.4, 1.6), (9.4, 7.8)], body)
    else:
        c.poly([(5, 9.6), (3.4, 13.8), (7.6, 14.2), (9.4, 10.2)], body)
    if crest:
        c.poly(crest, 'fire')
    c.flat.add('fire')
    g = grid(c.render(sep={(beak, body), ('fire', body)}))
    put(g, [(11, 6)], eye)
    return g

def ashbird(f=0):
    g = bird(f, 'gray')
    for (x, y) in [(5, 9), (8, 10), (6, 11), (9, 8)]:
        put(g, [(x, y)], '3', only='mnNV')
    put(g, [(1, 8), (1, 9)], '2', only='mnNV')
    return reoutline(ungrid(g))

def phoenix(f=0):
    tail = [(4.4, 9.4), (0.2, 6.4), (1.6, 9.0), (0.2, 11.6), (2.4, 11.0), (1.4, 13.6), (4.6, 11.0)]
    crest = [(10, 5.6), (9.6, 2.4), (11, 4.4), (11.6, 1.6), (12.4, 5.2)]
    g = bird(f, 'red', 'gold', tail, crest, eye='Y')
    for (x, y) in [(6, 9), (8, 10)]:
        put(g, [(x, y)], 'y', only='RrqQ')
    return reoutline(ungrid(g))

def lavaturtle(f=0):
    c = Canvas()
    hx = 1 if f else 0
    c.ellipse(7, 10.4, 5.6, 4.0, 'gray', clip=lambda x, y: y <= 12)
    c.rect(2, 12, 12, 12, 'brown')
    c.ellipse(13.0 + hx, 10.4, 2.0, 1.7, 'brown')
    c.rect(3, 13, 4, 14, 'brown'); c.rect(9, 13, 10, 14, 'brown')
    g = grid(c.render(sep={('gray', 'brown')}))
    # 甲羅の溶岩のひび
    for (x, y) in [(4, 9), (5, 10), (6, 9), (7, 8), (8, 9), (9, 10), (10, 9), (6, 11), (9, 11), (5, 7), (8, 7)]:
        put(g, [(x, y)], '2' if (x + y) % 2 else '3', only='mnNV')
    put(g, [(7, 7)], '1', only='mnNV23')
    put(g, [(14 + hx, 10)], 'K'); put(g, [(14 + hx, 11)], 'L', only='Ttl')
    return ungrid(g)

def ifrit(f=0):
    c = Canvas()
    sw = 1 if f else 0
    c.poly([(5, 10), (11, 10), (10, 12.6), (7 + sw, 14.8), (5.6 - sw, 13.6), (6.4, 12.4)], 'fire')    # 炎のしっぽ
    c.ellipse(8, 8.4, 3.6, 2.6, 'red')                                                               # 胸
    c.ellipse(8.4, 4.4, 2.4, 2.3, 'red')
    c.ellipse(3.6, 7.6, 1.4, 1.8, 'red'); c.ellipse(12.6, 7.6, 1.4, 1.8, 'red')                     # 肩
    c.poly([(6.6, 3), (5, 0.4), (7.6, 2.2)], 'bone'); c.poly([(10.2, 3), (11.8, 0.4), (9.2, 2.2)], 'bone')
    c.rect(2, 9, 3, 10, 'red'); c.rect(13, 9, 14, 10, 'red')
    c.flat.add('fire')
    g = grid(c.render(sep={('fire', 'red'), ('bone', 'red')}))
    put(g, [(8, 4), (10, 4)], 'Y'); put(g, [(9, 6), (10, 6)], 'Q', only='RrqQ')
    put(g, [(7, 8), (9, 8)], 'q', only='Rr')
    put(g, [(2, 10), (3, 10), (13, 10), (14, 10)], 'Y', only='RrqQ')
    for (x, y) in [(7, 12), (8, 13)]:
        put(g, [(x, y)], '1', only='234')
    return ungrid(g)

def lavagolem(f=0):
    base = grid(EX['m_golem' + str(f)])
    for y in range(16):
        for x in range(16):
            if base[y][x] in 'Bb': base[y][x] = '1'
    g = grid(recolor(ungrid(base), {'metal': 'brown', 'green': 'fire'}))
    for y in range(16):
        for x in range(16):
            if g[y][x] in 'TtlL' and (x * 5 + y * 3) % 7 == 0: g[y][x] = '2'
            elif g[y][x] == 'T': g[y][x] = 't'
    return ungrid(g)

def firedrake(f=0):
    return recolor(EX['m_dragon' + str(f)], {'blue': 'red', 'purple': 'gold', 'gold': 'bone'})

def blackcat(f=0):
    c = Canvas()
    c.ellipse(6.6, 11.4, 3.6, 3.0, 'dark')
    c.ellipse(9.6, 6.6, 2.8, 2.6, 'dark')
    c.poly([(7.4, 5), (7.6, 2.0), (9.2, 4.2)], 'dark'); c.poly([(10.2, 4.2), (11.8, 2.0), (12.2, 5.2)], 'dark')
    c.rect(8, 13, 9, 14, 'dark'); c.rect(4, 14, 6, 14, 'dark')
    if f == 0:
        tail = [(3.4, 12), (1.4, 10), (1.2, 6.6), (2.4, 5.4)]
    else:
        tail = [(3.4, 12), (1.0, 11.6), (0.6, 8.4), (1.0, 6.8)]
    for (a, b) in zip(tail, tail[1:]):
        c.line(a[0], a[1], b[0], b[1], 'dark')
    g = grid(c.render())
    put(g, [(9, 6), (11, 6)], 'Y'); put(g, [(10, 6)], 'U', only='puUV')
    put(g, [(11, 6)], 'Y')
    put(g, [(10, 8)], 'R', only='puUV')
    put(g, [(8, 3), (11, 3)], 'S', only='puUV')
    put(g, [(9, 9), (9, 10)], 'R', only='puUV')
    put(g, [(9, 10)], 'Y', only='R')
    return reoutline(ungrid(g))

def pumpkin(f=0):
    c = Canvas()
    up = -1 if f else 0
    c.ellipse(8, 10.4 + up, 6.4, 4.4, 'orange', clip=lambda x, y: y <= 14)
    c.rect(7, 4 + up, 8, 5 + up, 'green')
    c.poly([(8.6, 5 + up), (12, 3 + up), (11.4, 5.4 + up)], 'green')
    g = grid(c.render(sep={('green', 'orange')}))
    for x in (5, 8, 11):
        for y in range(7 + up, 15 + up):
            if 0 <= y < 16 and g[y][x] in 'yoO': g[y][x] = 'O'
    # 光る顔
    for (x, y) in [(5, 9), (6, 9), (6, 8), (10, 9), (11, 9), (10, 8)]:
        put(g, [(x, y + up)], '1')
    for (x, y) in [(5, 12), (6, 12), (7, 12), (8, 12), (9, 12), (10, 12), (11, 12), (6, 11), (8, 13), (10, 11)]:
        put(g, [(x, y + up)], '2' if x % 2 else '3')
    return ungrid(g)

def owl(f=0):
    c = Canvas()
    w = 1 if f else 0
    c.ellipse(8, 9.4, 4.4, 4.6, 'brown')
    c.ellipse(8, 6.0, 4.0, 3.2, 'brown')
    c.poly([(4.2, 4.4), (3.8, 1.8), (6.0, 3.4)], 'brown'); c.poly([(11.8, 4.4), (12.2, 1.8), (10, 3.4)], 'brown')
    c.ellipse(8, 10.6, 2.6, 2.8, 'bone')
    c.poly([(3.6 - w, 7), (1 - w, 11 + w), (4.4, 12.6)], 'brown'); c.poly([(12.4 + w, 7), (15 + w, 11 + w), (11.6, 12.6)], 'brown')
    c.rect(6, 14, 6, 14, 'gold'); c.rect(9, 14, 9, 14, 'gold')
    g = grid(c.render(sep={('bone', 'brown'), ('gold', 'brown')}))
    for cx in (6, 10):
        for (dx, dy) in [(-1, 0), (0, 0), (-1, 1), (0, 1)]:
            g[5 + dy][cx + dx] = 'Y'
        g[6][cx] = 'K'
    put(g, [(8, 7), (8, 8)], 'o')
    for (x, y) in [(7, 10), (9, 11), (7, 12)]:
        put(g, [(x, y)], 'l', only='Eef')
    return ungrid(g)

def broom(f=0):
    c = Canvas()
    t = 1 if f else 0
    c.line(14, 2 + t, 7, 9, 'wood', width=1)
    c.line(13, 2 + t, 6, 9, 'wood', width=1)
    c.poly([(7.6, 8.0), (4.4, 7.0 + t), (0.6, 10.6 + t), (1.6, 14.4 + t), (5.4, 13.6), (8.6, 10.4)], 'gold')
    c.rect(6, 8, 8, 10, 'red')
    c.flat.add('wood')
    g = grid(c.render(sep={('red', 'gold'), ('red', 'wood'), ('wood', 'gold')}))
    for (x, y) in [(3, 10 + t), (4, 12 + t), (2, 12 + t), (5, 11)]:
        put(g, [(x, y)], 'o', only='Yy')
    put(g, [(11, 4 + t), (12, 4 + t)], 'W'); put(g, [(12, 4 + t)], 'K')
    return reoutline(ungrid(g))

def cauldron(f=0):
    c = Canvas()
    b = 1 if f else 0
    c.ellipse(8, 10.6, 6.2, 4.0, 'dark', clip=lambda x, y: y >= 7)
    c.rect(1, 7, 14, 7, 'dark')
    c.ellipse(8, 7.0, 5.4, 1.1, 'slime')
    c.rect(4, 14, 4, 14, 'dark'); c.rect(11, 14, 11, 14, 'dark')
    c.ellipse(6 - b, 4.4 - b, 1.2, 1.2, 'slime'); c.ellipse(10, 5.0 + b * 0, 0.9, 0.9, 'slime')
    c.flat.add('slime')
    g = grid(c.render(sep={('slime', 'dark')}))
    put(g, [(6 - b, 4 - b)], 'A'); put(g, [(5, 7), (9, 7)], 'A', only='aiI')
    put(g, [(5, 10), (10, 10)], 'Y'); put(g, [(6, 12), (7, 12), (8, 12), (9, 12)], 'V', only='puU')
    return reoutline(ungrid(g))

def dryad(f=0):
    c = Canvas()
    y = 1 if f else 0
    c.poly([(5, 8.4), (10.4, 8.4), (12, 14.9), (3.2, 14.9)], 'brown')
    c.ellipse(5.8, 6.4, 3.4, 3.8, 'green')                                     # 葉の髪（後ろ）
    c.ellipse(8.6, 5.6, 2.4, 2.3, 'skin')
    c.ellipse(7.0, 2.8, 3.6, 2.0, 'green')
    c.rect(11, 9 + y, 12, 10 + y, 'skin')
    g = grid(c.render(sep={('skin', 'brown'), ('green', 'skin'), ('green', 'brown'), ('skin', 'green')}))
    put(g, [(9, 5)], 'K'); put(g, [(10, 7)], 'q', only='Ssk')
    for (x, yy) in [(4, 3), (9, 2), (3, 6)]:
        put(g, [(x, yy)], 'R')
    put(g, [(5, 3)], 'W')
    for (x, yy) in [(6, 10), (8, 12), (5, 13), (9, 10)]:
        put(g, [(x, yy)], 'g', only='TtlL')
    return ungrid(g)

def nightmare(f=0):
    c = Canvas()
    t = 1 if f else 0
    c.ellipse(6.4, 8.4, 4.6, 2.3, 'dark')
    c.poly([(9.2, 8.4), (10.6, 3.6), (12.8, 3.0), (12.6, 8.6)], 'dark')               # 首
    c.poly([(11.2, 2.8), (13.4, 1.8), (15.8, 6.0), (14.8, 7.4), (12.4, 5.4)], 'dark')  # 頭（下向きの長い鼻）
    legs = [(3, 10, 3, 14), (5, 10, 5, 14), (8, 10, 8, 14), (10, 10, 10, 14)] if f == 0 else \
           [(3, 10, 2, 14), (5, 10, 5, 14), (8, 10, 9, 14), (10, 10, 11, 13)]
    for (x0, y0, x1, y1) in legs:
        c.line(x0, y0, x1, y1, 'dark')
    c.poly([(11, 2.6), (8.6 - t, 1.8), (9.4, 4.2), (8.2, 6.4), (10.2, 7.6)], 'purple')
    c.poly([(2.2, 7.6), (0.2, 6 - t), (0.4, 9), (1.0, 12.4 + t), (2.6, 9.6)], 'purple')
    c.flat.add('purple')
    g = grid(c.render(sep={('purple', 'dark')}))
    put(g, [(13, 3)], 'R'); put(g, [(12, 1)], 'E')
    put(g, [(15, 6)], 'V', only='puU')
    feet = [(3, 14), (5, 14), (8, 14), (10, 14)] if f == 0 else [(2, 14), (5, 14), (9, 14), (11, 13)]
    put(g, feet, 'Y', only='puUV')
    for (x, y) in [(9, 3), (1, 9)]:
        put(g, [(x, y)], 'P', only='pu')
    return reoutline(ungrid(g))

for name, fn in [('hellhound', hellhound), ('ashbird', ashbird), ('lavaturtle', lavaturtle), ('ifrit', ifrit), ('lavagolem', lavagolem),
                 ('firedrake', firedrake), ('phoenix', phoenix), ('blackcat', blackcat), ('pumpkin', pumpkin), ('owl', owl),
                 ('broom', broom), ('cauldron', cauldron), ('dryad', dryad), ('nightmare', nightmare)]:
    S['m_' + name + '0'] = fn(0); S['m_' + name + '1'] = fn(1)
check(S)
json.dump(S, open(sys.argv[1], 'w'))
