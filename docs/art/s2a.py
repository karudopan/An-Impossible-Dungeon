"""★★ 高品質版 第1弾（20×20）：森・廃坑"""
import json, sys, math
from hqlib import Spr, tube

N = 20

def mandrake(f=0):
    s = Spr(N); c = s.c
    a = -1 if f else 0
    # 葉（左右に広がる大きな葉と、真ん中の小さな葉）
    c.poly([(9.4, 7.4), (4.6, 4.6), (1.2, 2.0 + a), (2.6, 5.4), (6.4, 7.8)], 'green')
    c.poly([(10.6, 7.4), (15.4, 4.6), (18.8, 2.0 + a), (17.4, 5.4), (13.6, 7.8)], 'green2')
    c.poly([(9.4, 7.2), (9.6, 3.6), (10.6, 3.6), (10.6, 7.2)], 'green')
    c.ellipse(10, 2.6, 1.8, 1.6, 'purple')
    # 根の手足
    c.poly([(6.6, 11.0), (3.0, 8.0 + a * 2), (2.0, 8.6 + a * 2), (5.6, 12.4)], 'wood')
    c.poly([(13.4, 11.0), (17.0, 8.0 + a * 2), (18.0, 8.6 + a * 2), (14.4, 12.4)], 'wood')
    c.poly([(8.0, 15.6), (6.0, 19.0), (7.4, 19.0), (9.0, 16.4)], 'wood')
    c.poly([(12.0, 15.6), (14.0, 19.0), (12.6, 19.0), (11.0, 16.4)], 'wood')
    # 体（洋なし形の根）
    c.ellipse(10, 12.4, 4.4, 4.4, 'brown')
    c.poly([(8.0, 9.0), (12.0, 9.0), (11.0, 7.0), (9.0, 7.0)], 'brown')
    s.render(sep={('green', 'brown'), ('green2', 'green'), ('green2', 'brown'), ('wood', 'brown'), ('purple', 'green')})
    # 葉の葉脈・つぼみ
    s.P([(4, 4), (5, 5), (6, 6), (15, 4), (14, 5), (13, 6)], 'h', only='GghH')
    s.P([(10, 2)], 'P'); s.P([(9, 1), (11, 1)], 'p', only='PpuU')
    # 叫ぶ顔（手描き）：つり上がった眉、目、大きく開いた口
    m = 1 if f else 0
    face = ['L....L',
            '.LK.KL'[:6],
            '..K..K'[:6]]
    s.P([(7, 10), (8, 11), (13, 10), (12, 11)], 'L')
    s.P([(8, 12), (12, 12)], 'K')
    s.P([(8, 11), (12, 11)], 'L')
    mouth = [(9, 13), (10, 13), (11, 13), (9, 14), (10, 14), (11, 14)] + ([(9, 15), (10, 15), (11, 15)] if f else [])
    s.P(mouth, 'Q'); s.P([(10, 14 + m)], 'r')
    s.P([(9, 13), (11, 13)], 'W')
    s.P([(6, 11), (14, 11)], 'R', only='TtlL')    # ほお
    return s.done()

def grizzly(f=0):
    s = Spr(N); c = s.c
    # 奥の腕
    if f == 0: c.poly([(6.6, 9.0), (3.2, 5.4), (4.4, 4.4), (8.0, 8.0)], 'brown2')
    else: c.poly([(6.6, 9.6), (3.0, 11.6), (3.6, 13.0), (7.6, 11.0)], 'brown2')
    c.rect(5, 16, 7, 19, 'brown'); c.rect(10, 16, 12, 19, 'brown')
    c.ellipse(8.6, 12.2, 5.0, 5.0, 'brown')
    c.ellipse(9.6, 13.0, 2.8, 3.2, 'orange')
    c.ellipse(11.6, 7.4, 3.0, 2.6, 'brown')                 # 首
    if f == 0: c.poly([(11.4, 9.6), (16.8, 7.6), (17.6, 9.0), (12.4, 11.8)], 'brown')
    else: c.poly([(11.4, 10.0), (16.6, 12.6), (16.0, 14.0), (11.0, 12.4)], 'brown')
    s.render(sep={('brown2', 'brown'), ('orange', 'brown')})
    # 頭は手描き（右向き、口を閉じる／ほえる）
    head = ['.tt...tt..',
            'tLTttTTLt.',
            'tTTTTTTTt.',
            'tTWKttTyy.',
            'ttttttyyyK',
            'ltttttyyyy',
            '.lltttoooo' if f == 0 else '.lltttQWQW',
            '..llll....' if f == 0 else '..lllltrr.']
    s.stamp(head, 9, 1)
    claws = [(17, 7), (18, 8), (4, 4), (3, 5)] if f == 0 else [(16, 14), (17, 13), (3, 13), (2, 12)]
    s.P(claws, 'W')
    for (x, y) in [(6, 10), (5, 13), (11, 9)]:
        s.P([(x, y)], 'l', only='Tt')
    return s.done()

def hornet(f=0):
    s = Spr(N); c = s.c
    c.ellipse(6.4, 11.0, 4.4, 3.0, 'gold')
    c.poly([(1.4, 12.4), (2.8, 11.0), (2.8, 13.2)], 'steel')
    c.ellipse(11.4, 9.6, 2.4, 2.4, 'brown')
    c.ellipse(15.0, 9.2, 2.6, 2.5, 'gold')
    c.line(15, 7, 17, 4, 'wood'); c.line(16, 7, 18.6, 5, 'wood')
    s.render(sep={('brown', 'gold'), ('gold', 'brown'), ('steel', 'gold')})
    # しま
    for x in (4, 7, 9):
        for y in range(7, 15):
            s.P([(x, y)], 'L', only='YyoO')
    # 複眼・あご
    s.P([(15, 8), (16, 8), (15, 9), (16, 9), (16, 10)], 'q', only='YyoO'); s.P([(15, 8)], 'R')
    s.P([(17, 11), (16, 11)], 'L', only='YyoO')
    # 脚
    for (x0, y0, x1, y1) in [(10, 12, 9, 15), (12, 12, 12, 15), (13, 11, 14, 14)]:
        for t in range(4):
            x = round(x0 + (x1 - x0) * t / 3); y = round(y0 + (y1 - y0) * t / 3)
            if s.g[y][x] == '.': s.g[y][x] = '#'
    # はね（半透明の白）
    if f == 0: wings = [(9, 4, 3.2, 2.0), (12.8, 4.2, 2.6, 1.8)]
    else: wings = [(8, 6.8, 3.4, 1.6), (12.2, 6.6, 2.8, 1.4)]
    for (cx, cy, rx, ry) in wings:
        for y in range(N):
            for x in range(N):
                if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1 and s.g[y][x] in '.#':
                    s.g[y][x] = 'w'
    s.done(re=False)
    rows = s.done()
    g = [list(r) for r in rows]
    for y in range(N):
        for x in range(N):
            if g[y][x] == 'w' and (y == 0 or g[y - 1][x] == '#'): g[y][x] = 'W'
            elif g[y][x] == 'w' and (x + y) % 5 == 0: g[y][x] = 'x'
    return [''.join(r) for r in g]

def minerghost(f=0):
    s = Spr(N); c = s.c
    y = -1 if f else 0
    wob = 1 if f else 0
    c.ellipse(10, 8.6 + y, 5.2, 5.0, 'ghost')
    c.poly([(5.0, 10 + y), (15, 10 + y), (13.6, 14 + y), (10.4, 15.4 + y + wob), (7.0, 17 + y - wob), (3.0, 18.6 + y), (2.4, 16.4 + y), (4.6, 14.6 + y)], 'ghost')
    # つるはし（腕で持つ）
    c.line(17, 6 + y, 17, 16 + y, 'wood')
    c.poly([(14.2, 6.2 + y), (17, 4.6 + y), (19.8, 6.4 + y), (17, 5.8 + y)], 'steel')
    c.poly([(13.8, 10.6 + y), (17.4, 10.0 + y), (17.4, 11.8 + y), (14.0, 12.4 + y)], 'ghost2')
    # ヘルメット
    c.ellipse(10, 4.8 + y, 5.2, 2.8, 'gold', clip=lambda xx, yy: yy <= 4 + y)
    c.rect(4, 5 + y, 16, 5 + y, 'gold')
    s.render(sep={('gold', 'ghost'), ('ghost2', 'ghost'), ('wood', 'ghost'), ('steel', 'wood')}, flat={'steel'})
    s.P([(15, 3 + y), (16, 3 + y)], 'W'); s.P([(16, 4 + y)], 'Y')
    s.P([(10, 2 + y)], 'Y', only='Yyo')
    # 悲しい顔
    s.P([(8, 8 + y), (8, 9 + y), (12, 8 + y), (12, 9 + y)], 'K')
    s.P([(7, 7 + y), (13, 7 + y)], 'j')
    s.P([(8, 10 + y)], 'B')
    s.P([(10, 11 + y), (11, 11 + y)], 'J')
    return s.done()

def cartmimic(f=0):
    s = Spr(N); c = s.c
    op = 2 if f else 1
    b = -1 if f else 0
    c.rect(0, 19, 19, 19, 'steel')
    c.ellipse(5, 16.6, 1.8, 1.8, 'steel'); c.ellipse(14.6, 16.6, 1.8, 1.8, 'steel')
    c.poly([(2.2, 9.0 + b), (17.8, 9.0 + b), (16.4, 15.8), (3.6, 15.8)], 'brown')
    c.poly([(1.4, 6.0 - op + b), (18.6, 6.0 - op + b), (18.0, 9.0 - op + b), (2.0, 9.0 - op + b)], 'brown2')
    s.render(sep={('steel', 'brown'), ('brown2', 'brown'), ('steel', 'brown2')})
    # 口の中・歯・舌・目
    top = 9 - op + b
    for yy in range(top, 9 + b + 1):
        s.H(3, 16, yy, 'Q')
    for x in range(3, 17, 2):
        s.P([(x, top)], 'E'); s.P([(x + 1, 9 + b)], 'E')
    s.P([(8, 9 + b), (9, 9 + b), (10, 9 + b)], 'r'); s.P([(9, 10 + b)], 'r')
    if op == 2: s.P([(5, top + 1), (14, top + 1)], 'Y')
    # 鉄の帯とびょう
    for yy in (11 + b, 14):
        s.H(3, 16, yy, 'n', only='TtlL')
    s.P([(4, 11 + b), (15, 11 + b), (4, 14), (15, 14)], 'M')
    s.P([(5, 17), (14, 17)], 'N'); s.P([(5, 16), (14, 16)], 'M')
    for x in range(1, 19, 4):
        s.P([(x, 19)], 'L')
    return s.done()

def rockworm(f=0):
    s = Spr(N); c = s.c
    sw = 1 if f else 0
    # がれき
    c.ellipse(4.2, 18.4, 2.6, 1.6, 'gray'); c.ellipse(15.6, 18.6, 2.4, 1.4, 'gray')
    s.render()
    pal = dict(rim='m', hi='m', base='n', sh='N', b1='e', b2='f', deep='V')
    ctrl = [(9.6, 20.6), (9.0, 16.4), (10.6 + sw, 12.2), (12.0 + sw, 8.4), (12.6 + sw, 6.0)]
    tube(s.g, ctrl, [3.2, 3.0, 2.8, 2.6, 2.6], pal, rings=1.9)
    # 頭：丸い口と歯
    hx, hy = 12 + sw, 4
    head = ['.mmmmmm.',
            'mNWNWNWn',
            'mWQQQQWn',
            'mNQQQQNn',
            'mWQQQQWn',
            'mNWNWNWn',
            '.nnnnnn.']
    if f:
        head = ['.mmmmmm.',
                'mmmmmmmn',
                'mNWNWNNn',
                'mNQQQQNn',
                'mNWNWNNn',
                'nnnnnnnn',
                '.nnnnnn.']
    s.stamp(head, hx - 3, hy - 3)
    return s.done()

REG = {'mandrake': mandrake, 'grizzly': grizzly, 'hornet': hornet, 'minerghost': minerghost, 'cartmimic': cartmimic, 'rockworm': rockworm}
if __name__ == '__main__':
    S = {}
    for n, fn in REG.items():
        S['m_' + n + '0'] = fn(0); S['m_' + n + '1'] = fn(1)
    for k, v in S.items():
        assert len(v) == N and all(len(r) == N for r in v), (k, [len(r) for r in v])
    json.dump(S, open(sys.argv[1], 'w'))
