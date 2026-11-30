"""★★ 高品質版 第4弾（20×20）：火山・魔女の森"""
import json, sys, math
from hqlib import Spr, tube

N = 20

def ifrit(f=0):
    s = Spr(N); c = s.c
    sw = 1 if f else 0
    c.poly([(6.4, 11.0), (13.6, 11.0), (12.6, 14.0), (9.4 + sw, 16.4), (6.4 + sw * 2, 19.6), (5.0 - sw, 17.6), (7.0, 14.6)], 'fire')
    c.ellipse(10, 9.0, 4.2, 3.0, 'red')
    c.ellipse(4.6, 8.2, 1.8, 1.8, 'red2'); c.ellipse(15.4, 8.2, 1.8, 1.8, 'red2')
    c.rect(3, 9, 4, 12 - sw, 'red2'); c.rect(15, 9, 16, 12 - sw, 'red2')
    c.ellipse(3.6, 12.6 - sw, 1.4, 1.2, 'red2'); c.ellipse(15.4, 12.6 - sw, 1.4, 1.2, 'red2')
    c.ellipse(10.4, 4.6, 2.8, 2.6, 'red')
    c.poly([(9.0, 2.6), (8.4, -0.4 + sw), (10.4, 1.6), (11.6, -0.6), (12.6, 2.6)], 'fire')
    c.poly([(8.2, 3.6), (6.2, 0.8), (8.8, 2.4)], 'bone'); c.poly([(12.6, 3.6), (14.6, 0.8), (12.0, 2.4)], 'bone')
    s.render(sep={('red2', 'red'), ('bone', 'red'), ('red', 'fire')})
    s.grad('fire', 9.6, 11.6, [(2.4, '1'), (4.6, '2'), (6.6, '3'), (99, '4')])
    s.grad('fire', 10.2, 2.6, [(1.2, '1'), (2.4, '2'), (99, '3')]) if False else None
    for (x, y) in [(9, 1), (10, 2), (11, 1)]:
        s.P([(x, y)], '2' if (x + y) % 2 else '1', only='1234')
    # 顔：光る目、にやりと笑う口
    s.P([(9, 4), (12, 4)], 'Y'); s.P([(9, 3), (12, 3)], 'Q', only='RrqQ')
    s.H(9, 12, 6, 'Q', only='RrqQ'); s.P([(10, 6), (12, 6)], 'W')
    # 胸の筋肉・金の腕輪
    s.P([(8, 8), (11, 8), (9, 10), (10, 10)], 'q', only='Rr')
    s.P([(3, 11 - sw), (4, 11 - sw), (15, 11 - sw), (16, 11 - sw)], 'Y', only='RrqQ')
    return s.done()

from px2 import RAMPS as _R
_R['basalt'] = ('n', 'N', 'V', 'K'); _R['basalt2'] = _R['basalt']

def lavagolem(f=0):
    s = Spr(N); c = s.c
    a = -1 if f else 0
    c.rect(5, 16, 8, 19, 'basalt2'); c.rect(11, 16, 14, 19, 'basalt2')
    c.ellipse(10, 11.6, 6.4, 5.4, 'basalt')
    c.ellipse(10, 5.6, 3.0, 2.4, 'basalt')
    c.ellipse(2.6, 12.6 + a, 2.6, 3.6, 'basalt2'); c.ellipse(17.4, 12.6 + a, 2.6, 3.6, 'basalt2')
    s.render(sep={('basalt2', 'basalt'), ('basalt', 'basalt2')})
    # 溶岩のひび：胸の核から枝分かれする線
    def line(pts, ch='2'):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(abs(x1 - x0), abs(y1 - y0))
            for k in range(n + 1):
                x = round(x0 + (x1 - x0) * k / n); y = round(y0 + (y1 - y0) * k / n)
                s.P([(x, y)], ch, only='nNVK')
    line([(10, 11), (8, 9), (7, 7)]); line([(10, 11), (13, 9), (14, 8)]); line([(10, 11), (9, 14), (7, 16)])
    line([(10, 11), (12, 14), (13, 16)]); line([(10, 11), (5, 12)]); line([(10, 11), (15, 12)])
    line([(2, 10 + a), (3, 13 + a), (2, 15 + a)]); line([(18, 10 + a), (17, 13 + a), (18, 15 + a)])
    for (x, y) in [(9, 10), (10, 10), (11, 10), (9, 11), (10, 11), (11, 11), (10, 12)]:
        s.P([(x, y)], '1')
    s.P([(10, 11)], 'W')
    # 目と口（溶岩色）
    s.P([(8, 5), (9, 5), (11, 5), (12, 5)], '2'); s.P([(9, 5), (11, 5)], '1')
    s.H(9, 11, 7, '3', only='nNVK')
    # したたる溶岩
    for (x, y) in [(4, 16 + (1 if f else 0)), (16, 17 - (1 if f else 0))]:
        if s.g[y][x] in '.#': s.g[y][x] = '3'
    s.rim('NV', 'n')
    return s.done()

def firedrake(f=0):
    s = Spr(N); c = s.c
    # 翼（奥）
    if f == 0:
        c.poly([(8.0, 10.0), (2.4, 1.2), (5.6, 3.0), (6.6, 0.4), (9.4, 4.0), (11.0, 9.0)], 'orange')
    else:
        c.poly([(8.0, 10.6), (1.2, 7.6), (4.8, 6.6), (4.4, 3.6), (9.0, 6.4), (11.0, 10.0)], 'orange')
    c.poly([(4.6, 13.4), (0.4, 16.0), (1.0, 17.6), (3.0, 16.4), (5.6, 15.2)], 'red')
    c.rect(6, 15, 7, 18, 'red2'); c.rect(10, 15, 11, 18, 'red2')
    c.ellipse(8.6, 12.6, 4.6, 3.2, 'red')
    c.ellipse(9.6, 13.6, 2.8, 2.0, 'gold')
    c.poly([(11.4, 11.0), (12.6, 7.6), (15.0, 7.4), (14.0, 11.6)], 'red')
    c.ellipse(14.6, 6.4, 2.6, 2.2, 'red')
    c.poly([(15.6, 5.4), (19.6, 6.4), (19.4, 8.4 + (1 if f else 0)), (15.6, 8.4)], 'red')
    c.poly([(13.4, 4.6), (12.0, 1.6), (14.4, 4.0)], 'bone'); c.poly([(15.0, 4.4), (15.6, 1.4), (16.2, 4.4)], 'bone')
    s.render(sep={('orange', 'red'), ('gold', 'red'), ('bone', 'red'), ('red2', 'red'), ('red', 'red2')})
    # 翼の骨
    for (x, y) in ([(4, 3), (5, 4), (6, 5), (7, 6), (8, 7), (7, 2), (8, 3)] if f == 0 else [(3, 7), (4, 7), (5, 8), (6, 8), (7, 9), (5, 5), (6, 6)]):
        s.P([(x, y)], 'q', only='yoOL')
    # 目・鼻・牙
    s.P([(15, 6)], 'Y'); s.P([(16, 6)], 'K'); s.P([(14, 5)], 'q', only='Rr')
    s.P([(19, 7)], 'q', only='RrqQ')
    if f:
        s.H(16, 19, 8, 'Q'); s.P([(17, 7), (19, 9)], 'W')
        # 炎の息
        for (x, y, ch) in [(19, 8, '2')]:
            s.g[y][x] = ch
    else:
        s.H(16, 19, 8, 'q', only='Rr'); s.P([(17, 9)], 'W')
    for y in (12, 14):
        s.H(8, 11, y, 'o', only='Yy')
    s.P([(6, 18), (7, 18), (10, 18), (11, 18)], 'W', only='RrqQ')
    return s.done()

def witch(f=0):
    s = Spr(N); c = s.c
    y = 1 if f else 0
    c.line(16, 3 - y, 16, 19, 'wood')
    c.ellipse(16.4, 2.0 - y, 1.8, 1.8, 'slime')
    c.poly([(4.6, 11.6), (13.0, 11.6), (14.6, 19.4), (2.8, 19.4)], 'purple')
    c.rect(13, 12 - y, 15, 13 - y, 'purple2')
    c.ellipse(4.6, 10.0, 2.2, 3.2, 'orange')
    c.rect(5, 7, 12, 11, 'gob')
    c.poly([(12.0, 8.6), (15.4, 9.8), (12.0, 10.8)], 'gob')
    c.poly([(1.6, 7.0), (14.4, 7.0), (14.0, 8.0), (2.0, 8.0)], 'purple2')                    # つば
    c.poly([(4.6, 7.0), (6.6, 2.6), (4.4, 1.2), (8.4, 0.6), (11.0, 7.0)], 'purple')           # 帽子（先が曲がる）
    c.rect(5, 5, 10, 6, 'gold')
    c.flat.add('slime')
    s.render(sep={('gob', 'purple'), ('gob', 'purple2'), ('orange', 'gob'), ('orange', 'purple'), ('wood', 'purple'), ('purple2', 'gold'),
                  ('purple', 'gold'), ('purple2', 'purple'), ('purple', 'purple2'), ('purple2', 'gob')})
    # 顔（手描き）：つばの影・目・いぼ・にやり口
    s.H(5, 12, 8, 'z', only='DdzZ')
    s.P([(9, 9), (10, 9)], 'W'); s.P([(10, 9)], 'K')
    s.P([(13, 9)], 'z'); s.P([(14, 10)], 'Z', only='DdzZ')
    s.H(8, 11, 11, 'Z', only='DdzZ'); s.P([(9, 11)], 'W')
    s.P([(7, 10)], 'Z', only='Dd')
    s.P([(15, 12 - y), (16, 12 - y)], 'd')
    s.P([(16, 1 - y)], 'A'); s.P([(15, 2 - y)], 'W')
    s.P([(7, 5), (9, 5)], 'R', only='Yyo')
    for x in range(3, 15):
        s.P([(x, 19)], 'U', only='Ppu')
    for (x, yy) in [(6, 14), (9, 16), (12, 14)]:
        s.P([(x, yy)], 'Y', only='Ppu')
    return s.done()

def shadow(f=0):
    s = Spr(N); c = s.c
    y = -1 if f else 0
    c.poly([(10, 0.4 + y), (14.6, 5.4 + y), (15.0, 9.6 + y), (5.0, 9.6 + y), (5.4, 5.4 + y)], 'black')
    tail = [(5.2, 8.4 + y), (14.8, 8.4 + y), (15.6, 12.6 + y), (14.0, 17.6 + y), (12.4, 15.4 + y), (10, 19.0 + y), (7.8, 15.4 + y), (6.0, 17.6 + y), (4.4, 12.6 + y)]
    if f:
        tail = [(5.2, 8.4 + y), (14.8, 8.4 + y), (15.6, 12.6 + y), (13.0, 18.0 + y), (11.6, 15.6 + y), (9.0, 19.0 + y), (7.2, 15.8 + y), (5.0, 17.0 + y), (4.4, 12.6 + y)]
    c.poly(tail, 'black')
    c.poly([(5.6, 9.6 + y), (1.6, 13.4 + y), (2.4, 15.6 + y), (4.0, 14.0 + y), (6.6, 12.0 + y)], 'black2')
    c.poly([(14.4, 9.6 + y), (18.4, 13.4 + y - (1 if f else 0)), (17.6, 15.6 + y), (16.0, 14.0 + y), (13.4, 12.0 + y)], 'black2')
    c.ellipse(10, 6.6 + y, 3.0, 2.0, 'red')
    s.render(sep={('black2', 'black'), ('black', 'black2')})
    for yy in range(N):
        for x in range(N):
            if s.g[yy][x] in 'RrqQ': s.g[yy][x] = 'K'
    s.rim('UV', 'u')
    s.P([(8, 6 + y), (9, 6 + y), (11, 6 + y), (12, 6 + y)], 'Y'); s.P([(9, 6 + y), (11, 6 + y)], '1')
    s.P([(2, 15 + y), (3, 16 + y), (17, 15 + y), (16, 16 + y)], 'x')
    for (x, yy) in [(8, 11), (11, 12), (9, 14)]:
        s.P([(x, yy + y)], 'u', only='UV')
    return s.done()

def dryad(f=0):
    s = Spr(N); c = s.c
    y = 1 if f else 0
    # つるの腕（ムチ）
    if f == 0: c.line(13, 11, 18, 6, 'green2'); c.line(18, 6, 19, 3, 'green2')
    else: c.line(13, 11, 18, 13, 'green2'); c.line(18, 13, 19, 16, 'green2')
    c.poly([(6.0, 10.6), (13.4, 10.6), (15.6, 19.4), (4.0, 19.4)], 'brown')
    c.ellipse(6.6, 8.6, 4.0, 4.6, 'green')
    c.ellipse(10.6, 7.6, 2.8, 2.8, 'skin')
    c.ellipse(9.0, 4.0, 4.6, 2.8, 'green')
    s.render(sep={('skin', 'brown'), ('green', 'skin'), ('green', 'brown'), ('skin', 'green'), ('green2', 'brown')})
    # 顔（手描き）
    s.P([(10, 7), (11, 7)], 'K'); s.P([(10, 6)], 'k'); s.P([(12, 9)], 'q', only='Ssk')
    s.P([(13, 8)], 'R', only='Ssk')
    # 髪の花と葉
    for (x, yy) in [(4, 3), (11, 2), (3, 8), (6, 1)]:
        s.P([(x, yy)], 'S'); s.P([(x + 1, yy)], 'R', only='GghH')
    for (x, yy) in [(7, 3), (2, 6), (5, 10), (9, 2)]:
        s.P([(x, yy)], 'G', only='gh')
    # 樹皮のドレスの模様と葉
    for (x, yy) in [(7, 13), (10, 15), (6, 17), (12, 17), (9, 12)]:
        s.P([(x, yy)], 'l', only='Tt')
    for (x, yy) in [(8, 14), (11, 12)]:
        s.P([(x, yy)], 'g', only='TtlL')
    leaf = (19, 3) if f == 0 else (19, 16)
    s.P([leaf], 'G')
    return s.done()

REG = {'ifrit': ifrit, 'lavagolem': lavagolem, 'firedrake': firedrake, 'witch': witch, 'shadow': shadow, 'dryad': dryad}
if __name__ == '__main__':
    S = {}
    for n, fn in REG.items():
        S['m_' + n + '0'] = fn(0); S['m_' + n + '1'] = fn(1)
    for k, v in S.items():
        assert len(v) == N and all(len(r) == N for r in v), (k, [len(r) for r in v])
    json.dump(S, open(sys.argv[1], 'w'))
