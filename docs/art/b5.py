"""第5弾：古代遺跡・竜の巣の新モンスター（右向き）"""
import json, sys, math
from mlib import *

S = {}
B3 = json.load(open('b3.json')); B4 = json.load(open('b4.json')); B2 = json.load(open('b2.json'))

def stonesoldier(f=0):
    g = grid(recolor(B3['m_livingarmor' + str(f)], {'metal': 'bone', 'blue': 'gold', 'white': 'metal'}))
    for y in range(16):
        for x in range(16):
            if g[y][x] == 'r': g[y][x] = 'Y'
            elif g[y][x] in 'Eef' and (x * 3 + y * 5) % 11 == 0: g[y][x] = 'F'
    return ungrid(g)

def scarab(f=0):
    c = Canvas()
    up = -1 if f else 0
    c.ellipse(7.2, 10.2 + up, 5.0, 3.6, 'teal')
    c.ellipse(12.4, 10.6 + up, 2.0, 1.8, 'dark')
    c.poly([(13, 9.4 + up), (14.6, 6.6 + up), (15.2, 7.6 + up), (14.2, 10 + up)], 'dark')
    for x0 in (4, 7, 10):
        c.line(x0, 13 + up, x0 - 1, 14, 'dark')
    g = grid(c.render(sep={('dark', 'teal')}))
    for y in range(6 + up, 14 + up):
        put(g, [(7, y)], 'V', only='ghH')
    put(g, [(5, 8 + up), (4, 9 + up), (9, 8 + up)], 'Y', only='ghH')
    put(g, [(13, 10 + up)], 'R')
    return reoutline(ungrid(g))

def mummycat(f=0):
    g = grid(recolor(B4['m_blackcat' + str(f)], {'purple': 'bone'}))
    for y in range(16):
        for x in range(16):
            if g[y][x] in 'Eef' and (x + y * 2) % 4 == 0: g[y][x] = 'F'
            if g[y][x] == 'Y': g[y][x] = 'B'
            if g[y][x] == 'R': g[y][x] = 'f'
    return ungrid(g)

def sandsnake(f=0):
    g = grid(recolor(B2['m_swampsnake' + str(f)], {'green': 'orange', 'gold': 'bone'}))
    for y in range(16):
        for x in range(16):
            if g[y][x] == 'L' and (x + y) % 2 == 0: g[y][x] = 'l'
    return ungrid(g)

def guardianorb(f=0):
    return recolor(EX['m_eye' + str(f)], {'white': 'gold', 'purple': 'metal', 'red': 'blue'})

def sphinx(f=0):
    c = Canvas()
    t = 1 if f else 0
    c.poly([(0.6, 12), (2, 9.6), (9, 9.2), (11, 11), (11.6, 14.6), (1, 14.6)], 'gold')           # 獅子の胴
    c.rect(11, 13, 14, 14, 'gold')                                                              # 前脚
    c.poly([(8.6, 2.4), (13.4, 2.4), (14.4, 9.6), (7.6, 9.6)], 'blue')                          # 頭巾
    c.ellipse(11.4, 5.8, 2.2, 2.6, 'skin')
    c.poly([(1.4, 10.4), (0.2, 7 - t), (1.2, 6.4 - t), (2.4, 9.6)], 'gold')                    # しっぽ
    g = grid(c.render(sep={('skin', 'blue'), ('blue', 'gold')}))
    for y in range(3, 10):
        for x in range(7, 15):
            if g[y][x] in 'BbvV' and y % 2 == 0: g[y][x] = 'Y'
    put(g, [(12, 5)], 'K'); put(g, [(11, 5)], 'O', only='Sk')
    put(g, [(12, 7)], 'q', only='Ssk')
    put(g, [(11, 1), (10, 1)], '#')
    put(g, [(13, 14), (14, 14)], 'o', only='Yy')
    return reoutline(ungrid(g))

def ancientweapon(f=0):
    c = Canvas()
    a = -1 if f else 0
    c.rect(3, 4, 11, 11, 'steel')
    c.poly([(11, 6 + a), (15.6, 5.4 + a), (15.6, 8.4 + a), (11, 8 + a)], 'steel')             # 砲身
    c.rect(2, 12, 12, 14, 'dark')                                                              # 無限軌道
    c.rect(5, 2, 9, 3, 'gold')
    g = grid(c.render(sep={('dark', 'steel'), ('gold', 'steel')}))
    for (dx, dy) in [(0, 0), (1, 0), (0, 1), (1, 1)]:
        g[7 + dy][6 + dx] = 'B'
    g[7][6] = 'W'
    for x in range(3, 12, 2):
        put(g, [(x, 13)], 'n', only='puUV')
    put(g, [(4, 5), (10, 5), (4, 10), (10, 10)], 'Y', only='mnNV')
    put(g, [(15, 6 + a), (15, 7 + a)], 'r') if f else put(g, [(15, 6), (15, 7)], 'V', only='mnN')
    return ungrid(g)

def pharaoh(f=0):
    g = grid(recolor(EX['m_ghost' + str(f)], {'ghost': 'gold'}))
    top = min(y for y in range(16) if any(c not in '.#' for c in g[y]))
    for y in range(top, top + 5):
        for x in range(16):
            if g[y][x] in 'YyoO' and y % 2 == 1: g[y][x] = 'b'
    for y in range(16):
        for x in range(16):
            if g[y][x] == 'K': g[y][x] = 'B'
            if g[y][x] == 'R': g[y][x] = 'o'
    return ungrid(g)

def titan(f=0):
    c = Canvas()
    y = 1 if f else 0
    c.rect(5, 12, 6, 14, 'orange'); c.rect(9, 12, 10, 14, 'orange')                          # 脚
    c.poly([(2.4, 6.0), (13.2, 6.0), (11.0, 11.6), (4.6, 11.6)], 'orange')                    # 逆三角の胴
    c.rect(4, 11, 11, 12, 'brown')                                                            # 腰布
    c.rect(1, 7, 2, 10 + y, 'orange'); c.rect(13, 7, 14, 10 - y, 'orange')                    # 腕
    c.ellipse(1.6, 11.4 + y, 1.3, 1.2, 'orange'); c.ellipse(13.6, 10.4 - y, 1.3, 1.2, 'orange')
    c.ellipse(7.8, 3.6, 2.6, 2.6, 'steel')                                                    # かぶと
    c.poly([(5.8, 1.6), (6.6, -0.6), (9.8, -0.6), (9.6, 1.6)], 'red')
    g = grid(c.render(sep={('steel', 'orange'), ('red', 'steel'), ('brown', 'orange'), ('orange', 'brown')}))
    for x in range(6, 10):
        put(g, [(x, 4)], 'K', only='mnNV')
    put(g, [(7, 4), (9, 4)], 'Y')
    put(g, [(7, 8), (8, 8), (7, 9)], 'O', only='yo')
    put(g, [(5, 7), (10, 7)], 'O', only='yo')
    put(g, [(7, 12)], 'Y', only='TtlL')
    return reoutline(ungrid(g))

def dragonegg(f=0):
    c = Canvas()
    w = 1 if f else 0
    c.ellipse(8, 14.4, 6.2, 1.8, 'gold', clip=lambda x, y: y <= 14)
    c.ellipse(8 + w * .6, 8.8, 4.2, 5.4, 'bone', clip=lambda x, y: y <= 13)
    g = grid(c.render(sep={('bone', 'gold')}))
    for (x, yy) in [(6, 6), (10, 8), (7, 11), (9, 4), (5, 9)]:
        put(g, [(x + w, yy)], 'g', only='Eef')
    # ひびと、のぞく目
    for (x, yy) in [(9, 7), (10, 6), (11, 7), (10, 8)]:
        put(g, [(x + w, yy)], 'F', only='Eefg')
    put(g, [(10 + w, 7)], 'Y')
    put(g, [(3, 14), (7, 15), (12, 14)], 'o', only='Yy')
    return reoutline(ungrid(g))

def dragonfly(f=0):
    c = Canvas()
    wy = 1 if f else 0
    c.line(1, 9, 9, 9, 'teal', width=1)
    c.line(1, 10, 9, 10, 'teal', width=1)
    c.ellipse(10.6, 9.0, 1.6, 1.6, 'teal')
    c.ellipse(13.0, 8.6, 1.8, 1.8, 'blue')
    g = grid(c.render(sep={('blue', 'teal')}))
    for x in range(2, 9, 2):
        put(g, [(x, 10)], 'Y', only='ghHV')
    put(g, [(13, 8), (14, 8)], 'W', only='BbvV')
    wings = []
    for (x0, x1) in ((5, 9), (9, 13)):
        for x in range(x0, x1):
            wings.append((x, 6 + wy, 'W' if x == x0 else 'w'))
            wings.append((x, 7 + wy, 'x'))
    for (x, y, ch) in wings:
        if g[y][x] in '.#': g[y][x] = ch
    return reoutline(ungrid(g))

def dragonewt(f=0):
    g = grid(recolor(B2['m_lizardman' + str(f)], {'green': 'blue', 'red': 'gold', 'gold': 'bone'}))
    # 小さな翼（背中）
    for (x, y, ch) in [(3, 7, 'p'), (2, 6, 'p'), (2, 7, 'u'), (3, 8, 'u'), (1, 5, 'P')]:
        if g[y][x] in '.#': g[y][x] = ch
    return reoutline(ungrid(g))

def gemlizard(f=0):
    g = grid(recolor(EX['m_salamander' + str(f)], {'red': 'teal', 'fire': 'slime', 'gold': 'gold'}))
    for y in range(16):
        for x in range(16):
            if g[y][x] == 'A': g[y][x] = 'W'
    return ungrid(g)

def wyvern(f=0):
    c = Canvas()
    w = 1 if f else 0
    c.ellipse(7, 9.6, 3.6, 2.2, 'green')
    c.poly([(3.6, 9.4), (0.2, 12.4), (1.6, 13), (4.4, 11)], 'green')                           # 尾
    c.poly([(0, 13.2), (1.6, 12.4), (1.2, 14.4)], 'red')                                       # 毒針
    c.poly([(9.6, 9), (11.6, 5.6), (13, 6.2), (11.2, 10.4)], 'green')
    c.ellipse(13, 5.2, 1.8, 1.5, 'green')
    c.poly([(13.6, 4.6), (15.8, 5.4), (15.6, 6.6), (13.6, 6.2)], 'green')
    if f == 0:
        c.poly([(6, 8.4), (2.6, 1.4), (6.4, 3.4), (8, 0.8), (9.6, 7.8)], 'teal')
    else:
        c.poly([(6, 9.2), (1.2, 6.4), (4.8, 6.0), (5.4, 3.8), (9.4, 8.8)], 'teal')
    c.rect(6, 12, 6, 13, 'green'); c.rect(9, 12, 9, 13, 'green')
    g = grid(c.render(sep={('teal', 'green'), ('red', 'green')}))
    put(g, [(13, 4)], 'Y'); put(g, [(14, 4)], 'K')
    put(g, [(6, 11), (7, 11), (8, 11)], 'y', only='GghH')
    return reoutline(ungrid(g))

def earthdragon(f=0):
    g = grid(recolor(EX['m_dragon' + str(f)], {'blue': 'brown', 'purple': 'green', 'gold': 'gold'}))
    # 背中の岩のとげ
    for x in range(3, 9):
        for y in range(16):
            if g[y][x] in 'TtlL':
                if y - 1 >= 0 and g[y - 1][x] == '#' and x % 2 == 1:
                    g[y - 1][x] = 'n'
                    if y - 2 >= 0 and g[y - 2][x] == '.': g[y - 2][x] = '#'
                break
    return reoutline(ungrid(g))

def dragonzombie(f=0):
    g = grid(recolor(EX['m_dragon' + str(f)], {'blue': 'zom', 'purple': 'bone', 'gold': 'bone'}))
    for y in range(16):
        for x in range(16):
            if g[y][x] in 'EefF' and y > 8: g[y][x] = 'F' if x % 2 else 'e'      # むき出しの肋骨
            if g[y][x] == 'W': g[y][x] = 'R'
    # 翼の穴
    for (x, y) in [(5, 5), (6, 4)]:
        if g[y][x] in 'EefF': g[y][x] = '.'
    return reoutline(ungrid(g))

def dragonking(f=0):
    c = Canvas()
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
    put(g, [(6, 5), (9, 5)], 'Y'); put(g, [(7, 8), (8, 8)], 'Q', only='RrqQ')
    put(g, [(8, 1)], 'R', only='Yyo')
    for y in (11, 13):
        for x in range(7, 10):
            put(g, [(x, y)], 'o', only='Yy')
    for (x, y) in [(2, 5), (13, 5), (3, 8), (12, 8)]:
        put(g, [(x, y)], 'P', only='pu')
    put(g, [(4, 14), (12, 14)], 'W', only='RrqQ')
    return reoutline(ungrid(g))

for name, fn in [('stonesoldier', stonesoldier), ('scarab', scarab), ('mummycat', mummycat), ('sandsnake', sandsnake),
                 ('guardianorb', guardianorb), ('sphinx', sphinx), ('ancientweapon', ancientweapon), ('pharaoh', pharaoh),
                 ('titan', titan), ('dragonegg', dragonegg), ('dragonfly', dragonfly), ('dragonewt', dragonewt),
                 ('gemlizard', gemlizard), ('wyvern', wyvern), ('earthdragon', earthdragon), ('dragonzombie', dragonzombie),
                 ('dragonking', dragonking)]:
    S['m_' + name + '0'] = fn(0); S['m_' + name + '1'] = fn(1)
check(S)
json.dump(S, open(sys.argv[1], 'w'))
