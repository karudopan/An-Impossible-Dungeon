"""★★ 高品質版 第2弾（20×20）：洞窟・沼地"""
import json, sys, math
from hqlib import Spr, tube

N = 20

def orc(f=0):
    s = Spr(N); c = s.c
    y = 1 if f else 0
    # 斧（奥）
    c.line(16, 4 + y, 16, 17, 'wood')
    c.poly([(16.4, 3.0 + y), (19.8, 1.4 + y), (19.8, 8.2 + y), (16.4, 6.8 + y)], 'steel')
    # 脚とブーツ
    if f == 0: c.rect(6, 15, 7, 19, 'wood'); c.rect(10, 15, 11, 19, 'wood')
    else: c.rect(5, 15, 6, 19, 'wood'); c.rect(11, 15, 12, 19, 'wood')
    # 胴（革よろい）・肩当て・腕
    c.ellipse(8.6, 12.6, 4.8, 3.6, 'brown')
    c.ellipse(4.4, 9.8, 2.2, 1.7, 'steel')
    c.rect(13, 10, 15, 12, 'green')
    # 首まわり
    c.ellipse(9.0, 8.6, 3.6, 2.0, 'green')
    s.render(sep={('brown', 'green'), ('steel', 'brown'), ('wood', 'brown'), ('steel', 'green'), ('steel', 'wood')}, flat={'wood'})
    # 頭（手描き）：まげ・太い眉・赤い目・牙
    head = ['...KK.....',
            '..gGGGg...',
            '.gGGGGGgg.',
            'ggHHgHHHgg',
            'gggRggRggg',
            'gggggggggg',
            'ghEHHHHEhg',
            '.ghhhhhhg.']
    s.stamp(head, 4, 0 + (0 if f == 0 else 0))
    s.P([(3, 4)], 'g'); s.P([(3, 3)], 'G')
    # ベルト・びょう・刃の光
    s.H(5, 12, 14, 'O', only='TtlL'); s.P([(8, 14)], 'Y')
    s.P([(19, 3 + y), (19, 4 + y), (19, 5 + y), (19, 6 + y)], 'W', only='mnNV')
    s.P([(14, 11)], 'G')
    for (x, yy) in [(7, 12), (10, 13), (6, 11)]:
        s.P([(x, yy)], 'l', only='Tt')
    return s.done()

def eye(f=0):
    s = Spr(N); c = s.c
    y = -1 if f else 0
    w = [(5.0, 8.0 + y), (0.4, 3.6 + y + (-1 if f else 1)), (1.6, 7.4 + y), (0.4, 9.6 + y), (2.6, 9.6 + y), (2.0, 12.0 + y), (5.4, 11.2 + y)]
    c.poly(w, 'purple'); c.poly([(20 - x, yy) for (x, yy) in w], 'purple2')
    for (x0, x1) in ((7, 6), (10, 10), (13, 14)):
        c.line(x0, 14 + y, x1, 17 + y, 'purple')
    c.ellipse(10, 9.2 + y, 5.6, 5.2, 'white')
    c.ellipse(11, 9.2 + y, 2.9, 2.9, 'red')
    c.flat.add('red')
    s.render(sep={('purple', 'white'), ('purple2', 'white'), ('purple2', 'purple')})
    n = N
    for yy in range(n):
        for x in range(n):
            if s.g[yy][x] == 'r' and any(0 <= x + dx < n and 0 <= yy + dy < n and s.g[yy + dy][x + dx] in 'WwxX' for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                s.g[yy][x] = 'q'
    s.P([(11, 9 + y), (12, 9 + y), (11, 10 + y), (12, 10 + y)], 'K')
    s.P([(10, 8 + y)], 'W')
    # 血管
    s.P([(5, 7 + y), (6, 8 + y), (5, 11 + y), (6, 12 + y), (15, 11 + y), (15, 7 + y)], 'R', only='WwxX')
    # まぶた（2コマ目は半分閉じる）
    lid = 5 + y if f == 0 else 7 + y
    for yy in range(4 + y, lid):
        for x in range(n):
            if s.g[yy][x] in 'WwxXRrqQK': s.g[yy][x] = 'u' if yy < lid - 1 else 'U'
    if f:
        s.H(6, 14, lid, 'U', only='WwxXRrqQK')
    # 翼の骨
    for (x, yy) in [(4, 7), (3, 6), (2, 5), (16, 7), (17, 6), (18, 5)]:
        s.P([(x, yy + y)], 'U', only='PpuU')
    return s.done()

def troll(f=0):
    s = Spr(N); c = s.c
    y = 1 if f else 0
    # こん棒（肩にかつぐ）
    if f == 0:
        c.line(13, 13, 17, 3, 'wood', width=1)
        c.ellipse(17.4, 2.6, 2.2, 2.0, 'wood')
    else:
        c.line(13, 13, 18, 8, 'wood', width=1)
        c.ellipse(18.4, 7.0, 2.2, 2.0, 'wood')
    c.rect(5, 16, 7, 19, 'zom'); c.rect(11, 16, 13, 19, 'zom')
    c.ellipse(9.0, 12.4, 5.6, 4.6, 'zom')
    c.poly([(5.0, 15.0), (13.6, 15.0), (13.0, 17.4), (5.4, 17.4)], 'brown')
    # 長い腕（地面近くまで）
    c.poly([(4.6, 10.0), (2.4, 13.0), (2.4, 17.6), (4.4, 17.6), (5.8, 13.0)], 'zom2')
    c.ellipse(3.4, 18.0, 1.6, 1.3, 'zom2')
    c.ellipse(12.8, 12.6, 1.6, 1.4, 'zom')
    s.render(sep={('zom2', 'zom'), ('brown', 'zom'), ('wood', 'zom'), ('zom', 'zom2')})
    # 頭（手描き）：前に突き出た顔・長い鼻・大きな耳・下あごの牙
    head = ['...6666...',
            '.6655566..',
            '6655555566',
            '.65K555K56',
            '.665557776',
            '..6555757.',
            '..6E777E6.',
            '...6666...']
    s.stamp(head, 7, 2 + y)
    s.P([(6, 4 + y), (5, 3 + y)], '6'); s.P([(17, 4 + y), (18, 3 + y)], '6')
    s.P([(8, 16), (10, 16)], 'Y', only='TtlL')
    s.P([(6, 11), (8, 13), (11, 11)], '7', only='56')
    return s.done()

def croc(f=0):
    s = Spr(N); c = s.c
    op = 1 if f else 0
    t = 1 if f else 0
    c.poly([(0.2, 12.6 - t), (4.0, 9.8), (11.0, 8.4), (12.8, 9.4), (12.8, 15.6), (3.0, 15.4)], 'green')
    c.poly([(11.0, 8.2), (19.8, 9.8 - op * 2.8), (19.8, 12.2 - op * 1.8), (12.0, 12.4)], 'green')
    c.poly([(11.6, 12.6), (19.4, 12.8 + op), (19.0, 14.8 + op), (11.6, 15.0)], 'green2')
    c.ellipse(12.4, 7.6, 2.0, 1.7, 'green')
    c.rect(4, 15, 6, 18, 'green2'); c.rect(9, 15, 11, 18, 'green2')
    c.poly([(3.0, 14.4), (12.0, 14.4), (12.0, 15.6), (3.0, 15.6)], 'gold')
    s.render(sep={('green2', 'green'), ('gold', 'green'), ('green', 'green2')})
    s.P([(12, 7)], 'Y'); s.P([(13, 7)], 'K'); s.P([(11, 6), (12, 6)], 'G', only='ghH')
    for x in range(2, 12, 2):
        yy = 9 if x > 4 else (10 if x > 2 else 11)
        s.P([(x, yy)], 'H', only='GghH'); s.P([(x + 1, yy)], 'G', only='ghH')
    for (x, y) in [(5, 11), (8, 11), (6, 13), (9, 12)]:
        s.P([(x, y)], 'h', only='Gg')
    if op:
        for x in range(13, 20):
            s.P([(x, 11), (x, 12)], 'Q', only='GghH')
        for x in range(13, 20, 2):
            s.P([(x, 10 - (1 if x > 16 else 0))], 'W', only='GghHQ'); s.P([(x + 1, 13)], 'W', only='GghHQ')
        s.P([(15, 12)], 'r')
    else:
        s.H(13, 19, 12, 'H', only='Ggh')
        for x in (14, 17):
            s.P([(x, 13)], 'W', only='GghH')
        s.P([(15, 11), (18, 11)], 'W', only='GghH')
    s.P([(19, 10 - op * 3)], 'K', only='GghH')
    s.P([(4, 18), (6, 18), (9, 18), (11, 18)], 'W', only='GghH')
    return s.done()

def wisp(f=0):
    s = Spr(N); c = s.c
    if f == 0:
        pts = [(10, 0.6), (12.6, 4.6), (12.0, 6.8), (14.6, 6.0), (15.0, 11.0), (13.4, 15.6), (10, 17.4), (6.6, 15.6), (5.0, 11.0), (6.2, 7.0), (8.0, 8.4), (7.6, 4.0)]
    else:
        pts = [(11.4, 1.2), (13.2, 5.6), (15.6, 5.2), (15.4, 11.4), (13.6, 15.8), (10, 17.4), (6.4, 15.6), (4.8, 11.0), (5.6, 6.0), (7.6, 8.0), (9.0, 3.6)]
    c.poly(pts, 'ghost')
    s.render()
    s.grad('ghost', 10, 12.0, [(2.6, 'W'), (4.0, 'C'), (5.4, 'c'), (99, 'B')])
    s.P([(8, 11), (8, 12), (12, 11), (12, 12)], 'v')
    s.P([(10, 14)], 'b')
    # 火の粉
    for (x, y) in ([(3, 4), (17, 2), (16, 15)] if f == 0 else [(4, 2), (17, 4), (3, 14)]):
        s.g[y][x] = 'C'
    return s.done()

def swampsnake(f=0):
    s = Spr(N)
    s.c.rect(0, 0, 0, 0, None) if False else None
    s.render()
    up = -1 if f else 0
    pal = dict(rim='h', hi='G', base='g', sh='h', b1='y', b2='o', deep='H')
    ctrl = [(1.0, 18.2), (5.0, 18.0), (11.0, 18.4), (15.6, 17.0), (16.6, 14.4), (13.6, 12.6), (10.4, 12.0), (9.2, 9.6), (11.0, 7.2 + up)]
    tube(s.g, ctrl, [0.5, 1.6, 2.2, 2.2, 2.0, 1.9, 1.7], pal)
    # 背のジグザグもよう
    for (x, y) in [(4, 17), (7, 17), (10, 17), (13, 16), (15, 15), (12, 12), (10, 10)]:
        s.P([(x, y)], 'H', only='Ggh')
    head = ['..GGGG...',
            '.GgggggG.',
            'GgYKggggG',
            'gggggggKg',
            'hggggKKKK' if f == 0 else 'hgggWQQQW',
            '.yyyggg..' if f == 0 else '.yyyQrQ..',
            '.........' if f == 0 else '....r.r..']
    s.stamp(head, 10, 3 + up)
    return s.done()

REG = {'orc': orc, 'eye': eye, 'troll': troll, 'croc': croc, 'wisp': wisp, 'swampsnake': swampsnake}
if __name__ == '__main__':
    S = {}
    for n, fn in REG.items():
        S['m_' + n + '0'] = fn(0); S['m_' + n + '1'] = fn(1)
    for k, v in S.items():
        assert len(v) == N and all(len(r) == N for r in v), (k, [len(r) for r in v])
    json.dump(S, open(sys.argv[1], 'w'))
