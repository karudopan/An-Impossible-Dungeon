"""★★ 高品質版 第3弾（20×20）：墓地・古城"""
import json, sys, math
from hqlib import Spr, tube

N = 20

def vampire(f=0):
    s = Spr(N); c = s.c
    # マント（1コマ目は広げる、2コマ目は持ち上げてたなびく）
    if f == 0:
        L = [(8.0, 8.0), (2.6, 6.2), (0.4, 9.0), (1.4, 12.6), (0.6, 16.6), (3.4, 15.4), (4.6, 18.6), (7.6, 17.0)]
    else:
        L = [(8.0, 8.0), (3.6, 4.0), (0.6, 5.0), (1.8, 9.4), (0.4, 12.6), (3.6, 12.0), (3.4, 16.0), (7.6, 15.4)]
    c.poly(L, 'red'); c.poly([(20 - x, y) for (x, y) in L], 'red2')
    c.poly([(8.4, 9.0), (4.6, 9.6), (4.0, 15.0), (8.4, 15.6)], 'dark2'); c.poly([(11.6, 9.0), (15.4, 9.6), (16.0, 15.0), (11.6, 15.6)], 'dark2')
    c.rect(8, 17, 9, 19, 'dark'); c.rect(11, 17, 12, 19, 'dark')
    c.rect(8, 8, 12, 17, 'dark')
    # 立ち襟
    c.poly([(6.8, 8.6), (5.6, 3.4), (8.4, 6.4), (11.6, 6.4), (14.4, 3.4), (13.2, 8.6)], 'red')
    s.render(sep={('dark', 'red'), ('dark2', 'red'), ('dark2', 'red2'), ('red2', 'red'), ('dark', 'dark2')})
    # 顔（手描き）
    head = ['.UUUUU.',
            'UUUuUUU',
            'UwwUwwU',
            'wRwwwRw',
            'wwwxwww',
            '.wKKKw.',
            '..WxW..']
    s.stamp(head, 7, 2)
    s.P([(6, 5), (14, 5)], 'w')
    # シャツ・宝石・ボタン
    s.P([(9, 9), (10, 10), (11, 9), (10, 9)], 'W'); s.P([(10, 11)], 'R')
    for y in (13, 15):
        s.P([(10, y)], 'Y', only='puUV')
    # マントのひだ
    for (x, y) in [(3, 10), (2, 13), (17, 10), (18, 13)]:
        s.P([(x, y)], 'q', only='Rr')
    return s.done()

def mummy(f=0):
    s = Spr(N); c = s.c
    y = 1 if f else 0
    if f == 0: c.rect(7, 15, 8, 19, 'bone'); c.rect(10, 15, 11, 19, 'bone')
    else: c.rect(6, 15, 7, 19, 'bone'); c.rect(11, 15, 12, 18, 'bone'); c.rect(12, 19, 12, 19, 'bone')
    c.rect(6, 8, 12, 15, 'bone')
    c.ellipse(9.6, 5.0, 3.2, 3.2, 'bone')
    c.rect(12, 8 + y, 17, 10 + y, 'bone2')
    c.poly([(16.4, 10.6 + y), (17.6, 10.6 + y), (18.6, 15.0 + y), (17.6, 15.4 + y)], 'bone2')     # ほどけた包帯
    s.render(sep={('bone2', 'bone'), ('bone', 'bone2')})
    # 包帯のななめの線と、すき間の暗がり
    for yy in range(N):
        for x in range(N):
            if s.g[yy][x] in 'Eef':
                if (x + 2 * yy) % 4 == 0: s.g[yy][x] = 'f'
                if (x * 3 + yy * 5) % 23 == 0: s.g[yy][x] = 'K'
    # 目のすき間と光る目
    s.H(8, 12, 4, 'K', only='EefF'); s.P([(11, 4)], 'Y'); s.P([(11, 5)], 'o')
    s.P([(17, 9 + y), (17, 10 + y)], 'F')
    return s.done()

def banshee(f=0):
    s = Spr(N); c = s.c
    y = -1 if f else 0
    hair = [(12.0, 2.0 + y), (6.4, 1.2 + y), (1.2, 4.6 + y), (3.0, 7.0 + y), (0.4, 10.4 + y), (3.6, 10.0 + y), (1.8, 14.2 + y + (1 if f else 0)), (6.2, 10.6 + y), (8.0, 8.0 + y)]
    c.poly(hair, 'white')
    c.poly([(8.0, 8.0 + y), (14.0, 8.0 + y), (15.0, 13.0 + y), (12.0, 15.6 + y), (9.4, 14.0 + y), (6.6, 17.8 + y), (5.0, 13.0 + y)], 'ghost')
    c.poly([(13.6, 8.6 + y), (17.6, 7.0 + y - (1 if f else 0)), (18.0, 8.4 + y), (14.0, 10.6 + y)], 'ghost2')
    c.ellipse(12.4, 5.4 + y, 2.6, 2.8, 'ghost')
    s.render(sep={('white', 'ghost'), ('ghost2', 'ghost')})
    # 髪のすじ
    for (x, yy) in [(4, 5), (6, 3), (3, 9), (5, 8), (3, 12)]:
        s.P([(x, yy + y)], 'x', only='Wwx')
    # 顔：くぼんだ目、叫ぶ口
    s.P([(12, 5 + y), (12, 4 + y), (14, 5 + y), (14, 4 + y)], 'K')
    mouth = [(13, 7 + y), (13, 8 + y)] + ([(12, 8 + y), (14, 8 + y), (13, 9 + y)] if f else [])
    s.P(mouth, 'K')
    s.P([(11, 6 + y)], 'j')
    # すそのぼろ
    for (x, yy) in [(7, 15), (10, 14), (12, 13)]:
        s.P([(x, yy + y)], 'j', only='Cc')
    return s.done()

def mimic(f=0):
    s = Spr(N); c = s.c
    op = 2 if f else 1
    c.rect(1, 11, 18, 18, 'brown')
    c.poly([(0.6, 3.6 - op), (19.4, 3.6 - op), (18.8, 8.4 - op), (1.2, 8.4 - op)], 'brown2')
    s.render(sep={('brown2', 'brown')})
    top = 8 - op
    for yy in range(top, 11):
        s.H(2, 17, yy, 'Q')
    # 歯（上下）
    for x in range(2, 18, 2):
        s.P([(x, top), (x + 1, top + 1)], 'E'); s.P([(x, top + 1)], 'e')
        s.P([(x + 1, 10), (x, 9)], 'E') if op == 2 else s.P([(x + 1, 10)], 'E')
    # 舌（2コマ目は垂れる）と目
    s.P([(8, 10), (9, 10), (10, 10)], 'r')
    if f: s.P([(9, 11), (9, 12), (10, 11)], 'r')
    s.P([(4, top + (2 if f else 1)), (15, top + (2 if f else 1))], 'Y')
    # 金の縁・帯・錠前
    for yy in (top - 1, 11, 18):
        s.H(1, 18, yy, 'y', only='TtlL')
    for x in (1, 18):
        for yy in range(2, 19):
            s.P([(x, yy)], 'o', only='TtlL')
    s.V(9, 12, 18, 'y', only='TtlL'); s.V(10, 12, 18, 'o', only='TtlL')
    s.V(9, 4 - op, top - 2, 'y', only='TtlL'); s.V(10, 4 - op, top - 2, 'o', only='TtlL')
    s.P([(9, 14), (10, 14), (9, 15), (10, 15)], 'Y'); s.P([(10, 15)], 'K')
    for (x, yy) in [(4, 13), (14, 16), (6, 16), (15, 13)]:
        s.P([(x, yy)], 'l', only='Tt')
    return s.done()

def golem(f=0):
    s = Spr(N); c = s.c
    a = -1 if f else 0
    c.rect(6, 15, 8, 19, 'steel2'); c.rect(11, 15, 13, 19, 'steel2')
    c.rect(5, 7, 14, 15, 'gray')
    c.rect(1, 7 + a, 4, 14 + a, 'steel'); c.rect(15, 7 + a, 18, 14 + a, 'steel')
    c.rect(0, 14 + a, 4, 16 + a, 'steel'); c.rect(15, 14 + a, 19, 16 + a, 'steel')
    c.rect(6, 2, 13, 6, 'gray')
    c.rect(6, 1, 13, 2, 'green'); c.rect(1, 6 + a, 4, 7 + a, 'green'); c.rect(15, 6 + a, 18, 7 + a, 'green')
    s.render(sep={('steel', 'gray'), ('steel2', 'gray'), ('gray', 'green'), ('steel', 'green'), ('gray', 'steel')})
    # 苔のもこもこ
    for (x, y) in [(7, 1), (10, 1), (12, 1), (2, 6 + a), (16, 6 + a)]:
        s.P([(x, y)], 'G', only='ghH')
    for (x, y) in [(8, 3), (11, 3), (3, 8 + a), (16, 8 + a)]:
        s.P([(x, y)], 'h', only='mnNV')
    # 目（青く光る）・胸のルーン
    s.P([(7, 4), (8, 4), (11, 4), (12, 4)], 'B'); s.P([(7, 4), (11, 4)], 'W')
    s.P([(9, 9), (10, 9), (8, 10), (11, 10), (9, 11), (10, 11), (9, 12), (10, 12)], 'B'); s.P([(9, 10), (10, 10)], 'C')
    # 石の継ぎ目・ひび
    s.H(5, 14, 13, 'N', only='mn'); s.V(9, 13, 15, 'N', only='mn')
    s.H(1, 4, 11 + a, 'N', only='mn'); s.H(15, 18, 11 + a, 'N', only='mn')
    for (x, y) in [(6, 9), (13, 11), (12, 3), (7, 14), (12, 14)]:
        s.P([(x, y)], 'N', only='mn')
    for (x, y) in [(6, 8), (13, 8), (2, 8 + a), (17, 8 + a)]:
        s.P([(x, y)], 'm', only='nN')
    return s.done()

def gargoyle(f=0):
    s = Spr(N); c = s.c
    w = -1 if f else 0
    c.poly([(7.0, 9.6), (0.4, 2.4 + w), (1.0, 7.0 + w), (0.4, 11.4), (3.2, 10.6), (4.4, 12.8), (6.8, 12.4)], 'steel')
    c.poly([(13.0, 9.6), (19.6, 2.4 + w), (19.0, 7.0 + w), (19.6, 11.4), (16.8, 10.6), (15.6, 12.8), (13.2, 12.4)], 'steel2')
    c.poly([(6.0, 15.0), (2.4, 17.0), (1.6, 15.6)], 'gray')       # しっぽ
    c.rect(6, 15, 8, 18, 'gray'); c.rect(11, 15, 13, 18, 'gray')
    c.ellipse(10, 12.6, 4.2, 3.6, 'gray')
    c.ellipse(10, 7.0, 3.6, 3.0, 'gray')
    c.poly([(7.4, 5.2), (5.6, 1.2), (8.6, 4.2)], 'bone'); c.poly([(12.6, 5.2), (14.4, 1.2), (11.4, 4.2)], 'bone')
    s.render(sep={('steel', 'gray'), ('steel2', 'gray'), ('bone', 'gray'), ('steel2', 'steel')})
    s.P([(8, 7), (12, 7)], 'B'); s.P([(8, 6), (12, 6)], 'N')
    s.P([(9, 9), (10, 9), (11, 9)], 'K'); s.P([(9, 9), (11, 9)], 'W')
    s.P([(6, 18), (8, 18), (11, 18), (13, 18)], 'e')
    for (x, y) in [(2, 4 + w), (17, 4 + w), (3, 7), (16, 7), (2, 9), (17, 9)]:
        s.P([(x, y)], 'm', only='mnNV')
    s.P([(8, 12), (9, 13), (11, 11)], 'N', only='mn')
    return s.done()

REG = {'vampire': vampire, 'mummy': mummy, 'banshee': banshee, 'mimic': mimic, 'golem': golem, 'gargoyle': gargoyle}
if __name__ == '__main__':
    S = {}
    for n, fn in REG.items():
        S['m_' + n + '0'] = fn(0); S['m_' + n + '1'] = fn(1)
    for k, v in S.items():
        assert len(v) == N and all(len(r) == N for r in v), (k, [len(r) for r in v])
    json.dump(S, open(sys.argv[1], 'w'))
