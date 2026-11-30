"""第3弾：墓地・古城の新モンスター（右向き）"""
import json, sys, math
from mlib import *

S = {}

def ghoul(f=0):
    g = grid(recolor(EX['m_zombie' + str(f)], {'zom': 'ghost', 'blue': 'purple'}))
    # 爪
    for y in range(16):
        for x in range(15, 10, -1):
            if g[y][x] in 'CcjJ':
                if x + 1 < 16 and g[y][x + 1] == '#':
                    g[y][x + 1] = 'W'
                    if x + 2 < 16 and g[y][x + 2] == '.': g[y][x + 2] = '#'
                break
    return reoutline(ungrid(g))

def crow(f=0):
    c = Canvas()
    c.ellipse(7.2, 9.6, 3.6, 2.6, 'dark')
    c.ellipse(11, 7.2, 2.2, 2.0, 'dark')
    c.poly([(12.6, 6.6), (15.6, 7.4), (12.6, 8.2)], 'gold')
    c.poly([(4, 9), (0.4, 7.6), (1, 10.4), (3.8, 11)], 'dark')                # 尾
    if f == 0:
        c.poly([(5, 8.6), (6, 2.6), (8.4, 1.6), (9.4, 7.8)], 'dark')          # 翼（上）
    else:
        c.poly([(5, 9.6), (3.4, 13.8), (7.6, 14.2), (9.4, 10.2)], 'dark')     # 翼（下）
    c.rect(7, 12, 7, 13, 'gold') if f == 0 else None
    g = grid(c.render(sep={('gold', 'dark')}))
    put(g, [(11, 6)], 'R')
    return reoutline(ungrid(g))

def skelarcher(f=0):
    c = Canvas()
    y = 1 if f else 0
    c.ellipse(7.2, 4.6 + y, 3.4, 3.2, 'bone')
    c.rect(5, 7 + y, 9, 8 + y, 'bone')
    c.ellipse(7.2, 10.6, 2.6, 1.9, 'bone')
    c.rect(6, 12, 8, 12, 'bone')
    c.line(9.5, 10, 11.6, 9 + y, 'bone')
    c.rect(6, 13, 6, 14, 'bone'); c.rect(8, 13, 8, 14, 'bone')
    # 弓（右）と矢
    for i in range(11):
        yy = 3 + i
        xx = 13 + round(1.6 * math.sin(math.pi * i / 10))
        c.px(xx, yy, 'wood')
    c.line(12, 3, 12, 13, 'white')
    c.flat.update({'wood', 'white'})
    g = grid(c.render(sep={('wood', 'bone')}))
    for (x, ry) in [(5, 4), (6, 4), (5, 5), (8, 4), (9, 4), (8, 5)]:
        g[ry + y][x] = 'K'
    g[5 + y][6] = 'r'; g[5 + y][9] = 'r'
    g[6 + y][7] = 'K'
    for i, x in enumerate(range(5, 10)):
        g[8 + y][x] = 'e' if i % 2 == 0 else 'F'
    for x in (6, 8):
        if g[10][x] not in '.#': g[10][x] = 'F'
    # 矢筒（背中）
    put(g, [(3, 8), (3, 9), (3, 10)], 'l'); put(g, [(3, 7)], 'W')
    return reoutline(ungrid(g))

def mummy(f=0):
    g = grid(recolor(EX['m_zombie' + str(f)], {'zom': 'bone', 'blue': 'bone', 'brown': 'bone'}))
    for y in range(16):
        for x in range(16):
            if g[y][x] in 'Eef' and (x + 2 * y) % 5 == 0: g[y][x] = 'F'
            if g[y][x] == 'L': g[y][x] = 'f'
    # 光る片目
    for y in range(16):
        for x in range(16):
            if g[y][x] == 'r': g[y][x] = 'Y'
    return ungrid(g)

def banshee(f=0):
    g = grid(recolor(EX['m_ghost' + str(f)], {'ghost': 'white'}))
    top = min(y for y in range(16) if any(c not in '.#' for c in g[y]))
    # 長い髪（後ろに流れる）
    for y in range(top, top + 9):
        xs = [x for x in range(16) if g[y][x] not in '.#']
        if not xs: continue
        for x in xs[:3 if y < top + 6 else 2]:
            if x < 9: g[y][x] = 'u' if (x + y) % 3 else 'p'
    # 叫ぶ口
    for y in range(16):
        for x in range(16):
            if g[y][x] == 'J': g[y][x] = 'K'
    return reoutline(ungrid(g))

def lich(f=0):
    c = Canvas()
    y = 1 if f else 0
    c.rect(13, 3 + y, 13, 14, 'wood')
    c.ellipse(13.4, 2.0 + y, 1.6, 1.6, 'slime')
    c.poly([(4.6, 7.6), (10.8, 7.6), (12.4, 14.9), (2.8, 14.9)], 'purple')
    c.ellipse(7.8, 5.0, 2.8, 2.6, 'bone')
    c.poly([(4.6, 3.4), (5, 0.8), (6.2, 2.4), (7.4, 0.4), (8.6, 2.4), (9.8, 0.8), (10.4, 3.4)], 'gold')
    c.rect(11, 9, 12, 10, 'purple')
    c.flat.add('slime')
    g = grid(c.render(sep={('gold', 'bone'), ('purple', 'bone'), ('wood', 'purple')}))
    put(g, [(7, 5), (9, 5)], 'K'); put(g, [(7, 5)], 'G'); put(g, [(9, 5)], 'G')
    put(g, [(8, 6)], 'K'); put(g, [(7, 7), (9, 7)], 'F', only='Eef')
    put(g, [(12, 9)], 'E')
    put(g, [(13, 1 + y)], 'A')
    put(g, [(7, 2)], 'R', only='Yyo')
    for x in range(4, 12):
        put(g, [(x, 14)], 'U', only='Pp')
    put(g, [(7, 9), (7, 10), (7, 11)], 'Y', only='Ppu')
    return ungrid(g)

def armor_base(f, mat='steel', crest=None):
    c = Canvas()
    y = 1 if f else 0
    c.ellipse(3.6, 10.6, 2.4, 3.0, 'blue' if mat == 'steel' else 'red')        # 盾
    c.rect(12, 1 + y, 12, 9 + y, 'white')                                          # 剣
    c.rect(11, 10 + y, 13, 10 + y, 'gold')
    c.rect(12, 11 + y, 12, 11 + y, 'wood')
    c.rect(5, 13, 6, 14, mat); c.rect(8, 13, 9, 14, mat)
    c.ellipse(7.2, 10.2, 3.0, 2.8, mat)
    c.ellipse(7.4, 5.0, 2.8, 2.9, mat)
    c.rect(10, 9, 11, 10, mat)
    g = grid(c.render(sep={('blue', mat), ('red', mat), ('white', mat), ('gold', mat), ('wood', mat)}))
    for x in range(6, 10):
        g[5][x] = 'K'
    g[5][8] = 'r'; g[5][9] = 'r'
    put(g, [(7, 2), (7, 3)], 'm' if mat == 'steel' else 'P', only='mnNVpuU')
    for x in range(5, 10):
        put(g, [(x, 12)], 'O', only='mnNVpuU')
    put(g, [(3, 10)], 'Y', only='BbvVRrqQ')
    return g

def livingarmor(f=0):
    g = armor_base(f)
    return ungrid(g)

def darkknight(f=0):
    g = armor_base(f, 'dark')
    # 角つきかぶと
    for (x, y) in [(4, 1), (4, 2), (10, 1), (10, 2)]:
        g[y][x] = 'E'
    for (x, y) in [(4, 0), (3, 1), (3, 2), (10, 0), (11, 1), (11, 2)]:
        if g[y][x] == '.': g[y][x] = '#'
    for y in range(16):
        for x in range(16):
            if g[y][x] == 'r': g[y][x] = 'Y'
    return reoutline(ungrid(g))

def imp(f=0):
    c = Canvas()
    wy = -1 if f else 0
    c.poly([(5.6, 7.4), (1, 3 + wy), (2.4, 6.6 + wy), (0.8, 8 + wy), (5, 9)], 'purple')       # 翼
    c.poly([(5.4, 11.6), (2.6, 13.2), (1.8, 12), (1.0, 13.6), (3, 14.6), (6, 12.6)], 'red')    # しっぽ
    c.ellipse(7.8, 10.4, 2.4, 2.4, 'red')
    c.ellipse(8.6, 6.4, 2.6, 2.4, 'red')
    c.poly([(6.6, 4.6), (6.4, 1.8), (7.8, 4.2)], 'bone'); c.poly([(9.4, 4.2), (10.6, 1.8), (10.6, 4.6)], 'bone')
    c.rect(7, 13, 7, 13, 'red'); c.rect(9, 13, 9, 13, 'red')
    c.line(12, 3, 12, 13, 'wood')
    c.poly([(11, 3.2), (11, 1.4), (12, 2.4), (13, 0.8), (13.6, 2.4), (14.6, 1.4), (14.4, 3.2)], 'steel')
    c.rect(10, 9, 11, 9, 'red')
    c.flat.add('wood')
    g = grid(c.render(sep={('purple', 'red'), ('bone', 'red'), ('wood', 'red')}))
    put(g, [(9, 6), (10, 6)], 'Y'); put(g, [(10, 6)], 'K')
    put(g, [(9, 8), (10, 8)], 'Q', only='RrqQ'); put(g, [(10, 8)], 'W')
    return ungrid(g)

def cursedoll(f=0):
    c = Canvas()
    t = 1 if f else 0
    c.poly([(4.4, 9), (11, 9), (12.6, 14.6), (2.8, 14.6)], 'pink')               # ドレス
    c.ellipse(7.6, 5.2, 3.4, 3.4, 'skin')
    c.rect(2, 9 + t, 3, 10 + t, 'skin'); c.rect(12, 9 - t, 13, 10 - t, 'skin')
    c.ellipse(5, 3, 2.2, 2.2, 'brown'); c.ellipse(10, 3, 2.2, 2.2, 'brown')       # 毛糸の髪
    g = grid(c.render(sep={('skin', 'pink'), ('brown', 'skin')}))
    # ボタンの目と縫い目の口
    put(g, [(6, 5), (9, 5)], 'K'); put(g, [(6, 4), (9, 4)], '#')
    for (x, yy) in [(6, 7), (7, 7), (8, 7), (9, 7)]:
        g[yy][x] = 'q'
    put(g, [(7, 8), (9, 8)], 'q')
    put(g, [(5, 11), (7, 12), (9, 11), (10, 13)], 'W', only='SRqQ')
    put(g, [(10, 6)], 'q')
    return ungrid(g)

def candleghost(f=0):
    c = Canvas()
    fl = 1 if f else 0
    c.ellipse(8, 14.4, 5, 1.4, 'gold', clip=lambda x, y: y <= 14)                 # 燭台の皿
    c.rect(5, 6, 10, 13, 'white')                                                  # ろうそく
    c.poly([(7.8 - fl, 0.4), (10, 3.4), (9.6, 5.4), (6.2, 5.4), (6, 3.6)], 'fire')
    c.flat.add('fire')
    g = grid(c.render(sep={('white', 'gold')}))
    put(g, [(8, 3), (8, 4)], '1'); put(g, [(7, 4)], '2')
    # ろうのしずくと顔
    put(g, [(5, 7), (5, 8), (10, 7)], 'W')
    put(g, [(6, 9), (9, 9)], 'K'); put(g, [(7, 11), (8, 11)], 'K'); put(g, [(7, 12)], 'q')
    return ungrid(g)

def jester(f=0):
    c = Canvas()
    y = 1 if f else 0
    c.rect(5, 13, 6, 14, 'purple'); c.rect(8, 13, 9, 14, 'red')
    c.ellipse(7.4, 10.4, 3.0, 2.8, 'red')
    c.ellipse(7.6, 6.0, 2.6, 2.4, 'white')
    c.poly([(4.4, 4.6), (1.0, 1.6 + y), (6.6, 3.4), (8.6, 3.4), (14.2, 1.0 - y), (10.8, 4.8)], 'purple')
    c.rect(10, 9, 11, 10, 'red')
    g = grid(c.render(sep={('white', 'purple'), ('white', 'red'), ('purple', 'red')}))
    # ひし形もよう
    for (x, yy) in [(6, 9), (8, 11), (6, 11), (8, 9), (7, 10)]:
        put(g, [(x, yy)], 'p', only='RrqQ')
    put(g, [(1, 1 + y), (14, 0 - y if y == 0 else 0)], 'Y')
    put(g, [(7, 6), (9, 6)], 'K'); put(g, [(7, 5), (9, 5)], 'p', only='Wwx')
    put(g, [(7, 8), (8, 8), (9, 7)], 'R', only='Wwx')
    put(g, [(12, 9 - y)], 'Y'); put(g, [(12, 8 - y)], 'Y')
    return reoutline(ungrid(g))

for name, fn in [('ghoul', ghoul), ('crow', crow), ('skelarcher', skelarcher), ('mummy', mummy), ('banshee', banshee), ('lich', lich),
                 ('livingarmor', livingarmor), ('imp', imp), ('cursedoll', cursedoll), ('candleghost', candleghost), ('jester', jester),
                 ('darkknight', darkknight)]:
    S['m_' + name + '0'] = fn(0); S['m_' + name + '1'] = fn(1)
check(S)
json.dump(S, open(sys.argv[1], 'w'))
