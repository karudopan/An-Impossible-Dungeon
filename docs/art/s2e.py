"""★★ 高品質版 第5弾（20×20）：古代遺跡・竜の巣"""
import json, sys, math
from hqlib import Spr, tube

N = 20

def sphinx(f=0):
    s = Spr(N); c = s.c
    t = 1 if f else 0
    c.poly([(2.4, 15.0), (0.6, 11.6 - t), (1.2, 10.4 - t), (2.2, 11.6 - t), (3.6, 14.4)], 'gold2')      # しっぽ
    c.ellipse(4.6, 14.0, 3.4, 3.4, 'gold2')
    c.ellipse(9.0, 15.6, 6.4, 2.8, 'gold')
    c.ellipse(13.0, 13.2, 3.0, 3.6, 'gold')
    c.rect(12, 17, 19, 18, 'gold'); c.rect(12, 16, 13, 18, 'gold')
    # 頭巾（ネメス）と顔
    c.poly([(11.0, 4.0), (16.6, 4.0), (18.0, 13.0), (16.0, 12.0), (15.6, 9.0), (12.6, 9.0), (12.0, 12.4), (10.0, 13.0)], 'blue')
    c.ellipse(14.2, 7.6, 2.2, 2.8, 'skin')
    c.rect(14, 10, 15, 11, 'blue2')
    s.render(sep={('gold2', 'gold'), ('skin', 'blue'), ('blue', 'gold'), ('blue2', 'skin'), ('gold', 'gold2')})
    # 頭巾のしま
    for yy in range(4, 14):
        if yy % 2 == 0:
            for x in range(9, 19):
                s.P([(x, yy)], 'Y', only='BbvV')
    s.P([(14, 3), (14, 4)], 'Y'); s.P([(14, 4)], 'R')                  # 額のコブラ
    # 顔：くま取りの目
    s.P([(14, 7), (15, 7)], 'K'); s.P([(15, 7)], 'C' if f else 'K'); s.P([(16, 7)], 'K', only='Ssk')
    s.P([(15, 9)], 'q', only='Ssk')
    # 前足の指・たてがみの影
    for x in (14, 16, 18):
        s.P([(x, 18)], 'o', only='Yy')
    for (x, y) in [(6, 15), (9, 16), (12, 14), (4, 12)]:
        s.P([(x, y)], 'o', only='Yy')
    return s.done()

def ancientweapon(f=0):
    s = Spr(N); c = s.c
    r = -1 if f else 0
    c.rect(1, 16, 15, 19, 'black')
    c.poly([(3.0, 7.0), (13.6, 7.0), (15.0, 16.0), (1.6, 16.0)], 'orange')
    c.ellipse(8.4, 5.0, 4.0, 3.0, 'orange2')
    c.rect(13 + r, 9, 18 + r, 12, 'steel'); c.rect(18 + r, 8, 19 + r, 13, 'steel')
    s.render(sep={('black', 'orange'), ('orange2', 'orange'), ('steel', 'orange')})
    # 目のすき間と、動く青い目
    s.H(5, 12, 5, 'K'); s.P([(7 if f == 0 else 10, 5)], 'C'); s.P([(8 if f == 0 else 11, 5)], 'B')
    # 胸の核
    s.P([(8, 10), (9, 10), (7, 11), (10, 11), (8, 12), (9, 12)], 'B'); s.P([(8, 11), (9, 11)], 'W')
    # 古代文字の刻み
    for (x, y) in [(4, 9), (4, 10), (5, 13), (12, 9), (12, 13), (13, 14), (3, 14), (6, 8), (11, 8)]:
        s.P([(x, y)], 'L', only='yoO')
    # 無限軌道の車輪・砲口の光
    for x in range(2, 15, 3):
        s.P([(x, 17), (x, 18)], 'n', only='uUVK')
    s.P([(19 + r, 10), (19 + r, 11)], '1' if f else 'V')
    return s.done()

def pharaoh(f=0):
    s = Spr(N); c = s.c
    y = -1 if f else 0
    wob = 1 if f else 0
    c.poly([(5.6, 11.0 + y), (14.4, 11.0 + y), (13.6, 15.0 + y), (10.4, 16.6 + y + wob), (7.0, 18.6 + y - wob), (3.4, 19.4 + y), (3.6, 16.6 + y)], 'ghost')
    c.rect(6, 9 + y, 13, 13 + y, 'bone')
    c.poly([(5.4, 3.0 + y), (14.6, 3.0 + y), (16.4, 11.4 + y), (13.6, 10.4 + y), (13.4, 7.6 + y), (6.6, 7.6 + y), (6.4, 10.4 + y), (3.6, 11.4 + y)], 'blue')
    c.ellipse(10, 6.6 + y, 2.8, 3.0, 'gold')
    c.rect(9, 9 + y, 10, 10 + y, 'blue2')
    # 王笏（曲がった杖）
    c.line(15, 6 + y, 15, 16 + y, 'gold2'); c.poly([(14.6, 4.4 + y), (16.8, 4.4 + y), (17.2, 6.2 + y), (16.0, 6.0 + y)], 'gold2')
    s.render(sep={('bone', 'ghost'), ('blue', 'bone'), ('gold', 'blue'), ('blue2', 'gold'), ('gold2', 'bone'), ('gold2', 'blue')})
    for yy in range(3 + y, 12 + y):
        if yy % 2 == 1:
            for x in range(3, 18):
                s.P([(x, yy)], 'Y', only='BbvV')
    # 黄金の面：くま取りの目・光る瞳
    s.P([(8, 6 + y), (9, 6 + y), (11, 6 + y), (12, 6 + y)], 'K'); s.P([(9, 6 + y), (11, 6 + y)], 'C')
    s.P([(10, 8 + y)], 'o')
    # 包帯の線
    for (x, yy) in [(7, 10), (9, 11), (11, 12), (8, 12), (12, 10)]:
        s.P([(x, yy + y)], 'f', only='Ee')
    return s.done()

def wyvern(f=0):
    s = Spr(N); c = s.c
    if f == 0: c.poly([(7.0, 10.0), (2.4, 1.0), (6.4, 3.4), (8.4, 0.4), (10.4, 4.4), (11.6, 9.6)], 'teal')
    else: c.poly([(7.0, 11.0), (0.6, 8.6), (4.6, 7.4), (4.2, 4.0), (9.6, 7.6), (11.6, 10.6)], 'teal')
    c.poly([(5.0, 12.4), (0.4, 15.4), (1.6, 16.4), (5.6, 14.4)], 'green')
    c.poly([(0.0, 16.0), (1.8, 15.0), (1.4, 17.8)], 'red')
    c.ellipse(8.4, 12.4, 4.0, 2.6, 'green')
    c.poly([(10.6, 11.4), (13.0, 6.6), (14.8, 7.4), (12.6, 12.6)], 'green')
    c.ellipse(15.0, 5.8, 2.2, 1.8, 'green')
    c.poly([(16.0, 5.0), (19.6, 6.0), (19.4, 7.6), (16.0, 7.2)], 'green')
    c.poly([(14.0, 4.6), (12.6, 1.8), (15.0, 4.0)], 'bone')
    c.line(7, 14, 6, 17, 'green2'); c.line(10, 14, 11, 17, 'green2')
    c.ellipse(8.8, 13.4, 2.4, 1.2, 'gold')
    s.render(sep={('teal', 'green'), ('red', 'green'), ('bone', 'green'), ('gold', 'green'), ('green2', 'green')})
    for (x, y) in ([(4, 3), (5, 4), (6, 5), (7, 6), (8, 7), (8, 2), (9, 3)] if f == 0 else [(3, 8), (4, 8), (5, 9), (6, 9), (5, 6), (6, 7), (8, 9)]):
        s.P([(x, y)], 'H', only='ghHV')
    s.P([(15, 5)], 'Y'); s.P([(16, 5)], 'K')
    s.H(17, 19, 7, 'H', only='Ggh')
    s.P([(5, 17), (6, 17), (11, 17), (12, 17)], 'W')
    return s.done()

def earthdragon(f=0):
    s = Spr(N); c = s.c
    up = -1 if f else 0
    c.poly([(4.0, 12.0), (0.4, 14.6), (0.8, 16.4), (4.6, 15.0)], 'brown')
    c.rect(4, 15, 6, 19, 'brown2'); c.rect(11, 15, 13, 19, 'brown2')
    c.ellipse(9.0, 12.6, 5.8, 3.8, 'brown')
    c.ellipse(9.4, 14.6, 4.0, 1.8, 'gold')
    c.poly([(13.0, 11.6), (15.0, 8.6 + up), (17.6, 9.0 + up), (16.0, 13.0)], 'brown')
    c.ellipse(16.6, 8.4 + up, 2.4, 2.0, 'brown')
    c.poly([(17.4, 7.4 + up), (19.8, 8.4 + up), (19.6, 10.4 + up), (17.4, 10.4 + up)], 'brown')
    c.poly([(15.6, 7.0 + up), (14.6, 4.4 + up), (16.6, 6.4 + up)], 'bone'); c.poly([(17.0, 6.8 + up), (17.6, 4.2 + up), (18.0, 6.8 + up)], 'bone')
    # 背中の岩の板
    for (x, y, r) in [(5.0, 8.6, 1.8), (8.0, 7.8, 2.0), (11.0, 8.2, 1.8), (13.4, 9.2, 1.4)]:
        c.ellipse(x, y, r, r * 0.9, 'gray')
    s.render(sep={('gray', 'brown'), ('gold', 'brown'), ('bone', 'brown'), ('brown2', 'brown'), ('brown', 'brown2')})
    s.P([(17, 8 + up)], 'Y'); s.P([(18, 8 + up)], 'K')
    s.H(18, 19, 10 + up, 'L', only='Ttl')
    if f: s.P([(19, 10 + up)], 'Q'); s.P([(18, 11 + up)], 'W')
    for y in (14, 15):
        s.H(7, 12, y, 'o', only='Yy') if y == 15 else None
    for (x, y) in [(4, 18), (6, 18), (11, 18), (13, 18)]:
        s.P([(x, y)], 'W', only='TtlL')
    for (x, y) in [(5, 8), (8, 7), (11, 8)]:
        s.P([(x, y)], 'N', only='mn')
    return s.done()

def dragonzombie(f=0):
    s = Spr(N); c = s.c
    up = -1 if f else 0
    # ぼろぼろの翼（骨＋破れた膜）
    if f == 0: c.poly([(7.0, 10.0), (2.0, 1.4), (5.0, 4.6), (6.6, 1.0), (8.6, 5.0), (11.0, 9.6)], 'dark')
    else: c.poly([(7.0, 11.0), (0.6, 7.6), (4.2, 7.0), (3.8, 4.0), (9.0, 7.4), (11.0, 10.4)], 'dark')
    c.poly([(4.6, 13.0), (0.4, 16.0), (1.4, 17.4), (5.4, 15.0)], 'zom')
    c.rect(5, 15, 6, 19, 'zom2'); c.rect(10, 15, 11, 19, 'zom2')
    c.ellipse(8.4, 12.6, 4.6, 3.2, 'zom')
    c.poly([(11.4, 11.0), (12.8, 7.4 + up), (15.0, 7.4 + up), (14.0, 11.6)], 'zom')
    c.ellipse(15.0, 6.4 + up, 2.6, 2.2, 'bone')
    c.poly([(16.0, 5.4 + up), (19.8, 6.4 + up), (19.6, 8.2 + up), (16.0, 8.4 + up)], 'bone')
    c.poly([(13.8, 4.6 + up), (12.4, 1.6 + up), (14.8, 4.0 + up)], 'bone')
    s.render(sep={('dark', 'zom'), ('bone', 'zom'), ('zom2', 'zom'), ('zom', 'zom2')})
    # 翼の骨と破れ穴
    bones = [(4, 3), (5, 4), (6, 5), (7, 6), (8, 7), (7, 2), (8, 3)] if f == 0 else [(3, 7), (4, 7), (5, 8), (6, 8), (5, 5), (6, 6), (8, 9)]
    s.P(bones, 'e', only='puUV')
    holes = [(4, 5), (9, 6)] if f == 0 else [(3, 8), (7, 9)]
    for (x, y) in holes:
        if s.g[y][x] in 'puUV': s.g[y][x] = '.'
    # むき出しの肋骨
    for x in (6, 8, 10):
        s.V(x, 11, 14, 'E', only='5678'); s.V(x + 1, 11, 14, 'K', only='5678')
    # 頭蓋骨の顔：光る目・牙
    s.P([(15, 6 + up), (16, 6 + up)], 'K'); s.P([(16, 6 + up)], 'A')
    s.P([(19, 7 + up)], 'K', only='Eef')
    if f:
        s.H(16, 19, 8 + up, 'K'); s.P([(17, 8 + up), (19, 9 + up)], 'W')
    else:
        s.H(16, 19, 8 + up, 'F', only='Eef'); s.P([(17, 9 + up), (19, 9 + up)], 'W', only='Eef')
    s.P([(5, 19), (6, 19), (10, 19), (11, 19)], 'e')
    # したたり
    s.P([(9, 16), (12, 15)], '7', only='5678')
    return s.done()

REG = {'sphinx': sphinx, 'ancientweapon': ancientweapon, 'pharaoh': pharaoh, 'wyvern': wyvern, 'earthdragon': earthdragon, 'dragonzombie': dragonzombie}
if __name__ == '__main__':
    S = {}
    for n, fn in REG.items():
        S['m_' + n + '0'] = fn(0); S['m_' + n + '1'] = fn(1)
    for k, v in S.items():
        assert len(v) == N and all(len(r) == N for r in v), (k, [len(r) for r in v])
    json.dump(S, open(sys.argv[1], 'w'))
