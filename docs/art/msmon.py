"""節目の探索先の新しいモンスター（★★ 20×20・★★★ 24×24、2コマ）。左向き"""
import json, sys, math
from hqlib import Spr, tube

def abysshound(f=0):
    s = Spr(20); c = s.c
    st = 1 if f else 0
    # 足（歩き）
    legs = [(5, 15), (8, 15), (12, 15), (15, 15)] if not f else [(4, 15), (9, 15), (11, 15), (16, 15)]
    for i, (x, y) in enumerate(legs): c.rect(x, y, x + 1, 19, 'dark2' if i % 2 else 'dark')
    c.ellipse(11.5, 12.6, 6.4, 3.8, 'dark')                       # 胴
    c.poly([(17.0, 11.0), (19.6, 6.0 + st), (19.0, 10.4), (18.4, 13.0)], 'dark2')   # しっぽ
    c.ellipse(5.4, 8.6, 3.6, 3.2, 'dark')                         # 頭
    c.poly([(2.6, 8.6), (0.2, 10.2), (0.6, 11.6), (4.2, 11.4)], 'dark')   # 鼻先
    c.poly([(4.6, 6.0), (5.6, 2.4), (7.2, 5.8)], 'dark2'); c.poly([(2.6, 6.6), (2.4, 3.4), (4.4, 6.0)], 'dark2')  # 耳
    # 炎のたてがみ
    mane = [(6.4, 5.6), (8.0, 1.6 + st), (9.0, 5.0), (10.6, 2.0 - st), (11.4, 6.0), (13.4, 3.6 + st), (13.6, 8.6), (9.0, 9.4)]
    c.poly(mane, 'fire')
    c.poly([(19.0, 6.4 + st), (18.4, 3.0), (19.8, 4.6)], 'fire')
    s.render(sep={('dark', 'fire'), ('dark2', 'dark'), ('dark', 'dark2'), ('dark2', 'fire')})
    s.grad('fire', 9.6, 8.0, [(2.4, '1'), (4.2, '2'), (6.0, '3'), (99, '4')])
    s.P([(4, 8), (5, 8)], 'R'); s.P([(5, 8)], 'Y')                   # 目
    s.P([(1, 11), (2, 11), (3, 11)], 'W', only='puUV')                # 牙
    s.P([(1, 10)], 'K')
    for (x, y) in [(9, 11), (12, 12), (14, 11)]: s.P([(x, y)], 'q', only='puUV')   # 体のひび
    return s.done()

def archimp(f=0):
    s = Spr(20); c = s.c
    w = 1 if f else 0
    L = [(8.0, 8.0), (2.6, 3.0 - w), (0.4, 4.6 - w), (1.6, 8.0), (0.6, 11.0 + w), (3.6, 9.8), (4.4, 12.6), (8.0, 11.0)]
    c.poly(L, 'black'); c.poly([(20 - x, y) for (x, y) in L], 'black2')
    c.poly([(15.4, 15.6), (19.0, 18.0), (19.6, 15.6), (18.4, 14.6)], 'purple2')      # しっぽ
    c.ellipse(10, 12.4, 4.2, 4.4, 'purple')
    c.rect(7, 16, 8, 19, 'purple2'); c.rect(11, 16, 12, 19, 'purple2')
    c.ellipse(10, 6.4, 3.6, 3.4, 'purple')
    c.poly([(7.2, 4.8), (5.2, 0.6), (8.6, 3.6)], 'bone'); c.poly([(12.8, 4.8), (14.8, 0.6), (11.4, 3.6)], 'bone')
    c.poly([(4.4, 13.6), (3.0, 9.0), (5.6, 12.0)], 'purple2')          # 腕
    c.line(15.0, 18.0, 16.2, 6.0, 'metal', width=1)                  # 三叉の槍
    s.render(sep={('black', 'purple'), ('black2', 'purple'), ('purple', 'bone'), ('purple2', 'purple'), ('metal', 'purple')})
    s.P([(8, 6), (11, 6)], 'Y'); s.P([(9, 6), (12, 6)], 'K', only='RrqQ') if False else None
    s.P([(8, 6), (11, 6)], 'Y'); s.P([(9, 8), (10, 8), (11, 8)], 'K'); s.P([(9, 9), (11, 9)], 'W')
    s.P([(14, 4), (16, 4), (18, 4), (15, 5), (16, 5), (17, 5), (16, 3), (14, 3), (18, 3)], 'm')
    s.P([(16, 2), (14, 2), (18, 2)], 'M')
    for (x, y) in [(9, 13), (11, 13), (10, 15)]: s.P([(x, y)], 'q', only='Pp')
    return s.done()

def stonegargoyle(f=0):
    s = Spr(20); c = s.c
    w = 1 if f else 0
    c.rect(3, 17, 17, 19, 'steel')                                    # 台座
    L = [(9.0, 9.0), (4.0, 2.0 - w), (1.2, 3.6), (2.2, 7.0), (0.8, 11.0 + w), (4.0, 10.6), (5.0, 13.0), (8.4, 12.0)]
    c.poly(L, 'gray2'); c.poly([(20 - x, y) for (x, y) in L], 'gray2')
    c.ellipse(10, 12.6, 4.6, 4.0, 'gray')
    c.rect(6, 14, 8, 17, 'gray'); c.rect(12, 14, 14, 17, 'gray')
    c.ellipse(10, 7.0, 3.4, 3.2, 'gray')
    c.poly([(7.6, 5.4), (6.4, 2.2), (8.8, 4.6)], 'bone'); c.poly([(12.4, 5.4), (13.6, 2.2), (11.2, 4.6)], 'bone')
    s.render(sep={('gray2', 'gray'), ('gray', 'bone'), ('steel', 'gray'), ('gray', 'steel')})
    s.P([(8, 7), (11, 7)], 'R' if not f else '4'); s.P([(9, 9), (10, 9)], 'V')
    for (x, y) in [(9, 12), (11, 14), (5, 6), (15, 8)]: s.P([(x, y)], 'N', only='mnN')
    s.H(4, 16, 18, 'n', only='mnN')
    return s.done()

def shadowlord(f=0):
    s = Spr(20); c = s.c
    t = 1 if f else 0
    # 足のかわりに紫の影の炎
    c.poly([(5.0, 13.0), (15.0, 13.0), (16.0, 19.4), (13.0, 17.4 - t), (11.0, 19.6), (9.0, 17.6 + t), (7.0, 19.6), (4.0, 17.0)], 'purple')
    c.rect(6, 8, 14, 14, 'black')
    c.ellipse(10, 5.6, 3.6, 3.6, 'black2')
    c.poly([(8.6, 2.6), (10.0, -0.6 + t), (11.4, 2.6)], 'red')        # 兜の飾り
    c.rect(3, 8, 5, 13, 'black2')                                      # 肩・腕
    c.line(16.0, 16.0, 17.0, 2.0, 'metal', width=1)                     # 剣
    c.rect(14, 10, 18, 11, 'gold')
    s.render(sep={('black', 'purple'), ('black2', 'black'), ('red', 'black2'), ('metal', 'black'), ('gold', 'metal')})
    s.grad('purple', 10, 19, [(3.0, 'U'), (5.0, 'u'), (7.0, 'p'), (99, 'P')])
    s.H(8, 12, 5, 'K', only='uUVK'); s.P([(9, 5), (11, 5)], 'R')
    s.P([(10, 9), (10, 10), (10, 11)], 'p', only='uUV')
    s.P([(7, 9), (13, 9)], 'N', only='uUV')
    return s.done()

def valkyrie(f=0):
    s = Spr(20); c = s.c
    w = 1 if f else 0
    L = [(9.0, 8.0), (4.0, 3.0 - w * 2), (0.4, 4.0 - w), (2.0, 7.4), (0.6, 10.0), (3.6, 10.4), (4.0, 13.0), (8.4, 11.6)]
    c.poly(L, 'white2'); c.poly([(20 - x, y) for (x, y) in L], 'white2')   # 背中の翼（両方）
    c.poly([(7.0, 14.0), (13.0, 14.0), (14.4, 19.0), (5.6, 19.0)], 'blue')    # スカート
    c.rect(7, 9, 13, 14, 'metal')
    c.ellipse(10, 6.4, 3.4, 3.2, 'skin')
    c.poly([(6.6, 5.6), (7.0, 2.8), (10.0, 2.0), (13.0, 2.8), (13.4, 5.6), (12.4, 4.6), (7.6, 4.6)], 'gold')   # 兜
    c.poly([(6.8, 3.6), (4.4, 0.6), (6.0, 1.0), (7.8, 2.8)], 'white'); c.poly([(13.2, 3.6), (15.6, 0.6), (14.0, 1.0), (12.2, 2.8)], 'white')
    c.poly([(6.6, 6.4), (5.6, 12.0), (7.4, 10.0)], 'gold2')            # 金の髪
    c.line(17.4, 19.0, 17.4, 1.0, 'wood', width=1)                       # 槍
    c.poly([(16.4, 3.0), (17.4, -0.4), (18.4, 3.0)], 'metal')
    s.render(sep={('white2', 'metal'), ('blue', 'metal'), ('skin', 'gold'), ('white', 'gold'), ('gold2', 'skin'), ('wood', 'metal'), ('metal', 'wood'), ('white2', 'blue'), ('metal', 'skin'), ('gold2', 'metal')})
    s.P([(9, 6), (11, 6)], 'K'); s.P([(10, 8)], 'k', only='Ssk')
    s.H(7, 13, 9, 'y', only='MmnN'); s.P([(10, 11)], 'B', only='MmnN'); s.P([(9, 12), (11, 12)], 'n', only='Mm')
    return s.done()

def skygolem(f=0):
    s = Spr(20); c = s.c
    b = 1 if f else 0
    # 雲の上に浮かぶ
    for (cx, cy, r) in [(5, 18.4, 2.4), (9, 17.6, 3.0), (14, 18.0, 2.8), (17, 18.6, 2.0)]: c.ellipse(cx, cy, r, 1.8, 'ghost')
    c.rect(4, 7 + b, 16, 15 + b, 'white')
    c.rect(1, 8 + b, 4, 14 + b, 'white2'); c.rect(16, 8 + b, 19, 14 + b, 'white2')
    c.rect(7, 2 + b, 13, 7 + b, 'white')
    c.ellipse(10, 11 + b, 2.0, 2.0, 'blue')
    s.render(sep={('white', 'ghost'), ('white2', 'white'), ('blue', 'white'), ('white', 'white2')})
    s.H(4, 16, 7 + b, 'y', only='WwxX'); s.H(4, 16, 15 + b, 'o', only='WwxX')
    s.P([(8, 4 + b), (12, 4 + b)], 'B'); s.P([(9, 4 + b), (11, 4 + b)], 'b', only='WwxX')
    s.P([(10, 10 + b)], 'W'); s.P([(9, 11 + b)], 'C')
    s.H(8, 12, 0 + b, 'Y'); s.P([(7, 1 + b), (13, 1 + b)], 'y')          # 光の輪
    for (x, y) in [(6, 9), (14, 12), (2, 11), (17, 10)]: s.P([(x, y + b)], 'x', only='Ww')
    return s.done()

def archdemon(f=0):
    s = Spr(24); c = s.c
    w = 1 if f else 0
    L = [(10.0, 10.0), (4.0, 2.0 - w), (0.4, 4.0), (2.4, 8.4), (0.4, 12.6 + w), (4.2, 11.4), (4.4, 15.6), (9.0, 14.0)]
    c.poly(L, 'black'); c.poly([(24 - x, y) for (x, y) in L], 'black2')
    c.poly([(9.0, 16.0), (15.0, 16.0), (17.0, 23.6), (7.0, 23.6)], 'red2')      # 下半身
    c.ellipse(12, 13.0, 5.6, 5.0, 'red')
    c.ellipse(12, 7.0, 4.0, 3.8, 'red')
    c.poly([(8.6, 5.6), (4.6, 1.0), (4.0, 3.6), (7.6, 7.4)], 'bone'); c.poly([(15.4, 5.6), (19.4, 1.0), (20.0, 3.6), (16.4, 7.4)], 'bone')
    c.poly([(6.6, 11.6), (3.4, 17.0), (5.0, 18.0), (8.0, 14.0)], 'red2')       # 腕
    c.ellipse(3.6, 19.0 - w, 2.4, 2.6, 'fire')                                  # 手の炎
    s.render(sep={('black', 'red'), ('black2', 'red'), ('red', 'bone'), ('red2', 'red'), ('fire', 'red2'), ('red', 'red2')})
    s.grad('fire', 3.6, 19.6 - w, [(1.2, '1'), (2.0, '2'), (2.8, '3'), (99, '4')])
    s.P([(10, 7), (13, 7)], 'Y'); s.P([(10, 6), (13, 6)], 'q')
    s.H(10, 14, 9, 'K'); s.P([(10, 10), (14, 10)], 'W')
    for (x, y) in [(10, 13), (14, 13), (12, 15), (11, 11), (13, 11)]: s.P([(x, y)], 'q', only='Rr')
    s.P([(12, 12)], '2'); s.P([(12, 13)], '3')                                   # 胸の紋
    return s.done()

def demongeneral(f=0):
    s = Spr(24); c = s.c
    t = 1 if f else 0
    c.poly([(5.0, 9.0), (19.0, 9.0), (21.4, 23.6), (15.0, 22.0 + t), (9.0, 22.0 - t), (2.6, 23.6)], 'red')   # マント
    c.rect(8, 9, 16, 19, 'black')
    c.rect(8, 19, 10, 23, 'black2'); c.rect(14, 19, 16, 23, 'black2')
    c.ellipse(12, 6.0, 3.8, 3.6, 'black2')
    c.poly([(8.8, 4.6), (5.0, 0.4), (6.6, 4.8)], 'bone'); c.poly([(15.2, 4.6), (19.0, 0.4), (17.4, 4.8)], 'bone')
    c.rect(4, 9, 8, 12, 'black'); c.rect(16, 9, 20, 12, 'black')                 # 肩当て
    c.poly([(1.0, 1.0), (3.4, 0.6), (4.2, 17.4), (2.4, 17.6)], 'metal')         # 大剣
    c.rect(0, 16, 5, 17, 'gold')
    s.render(sep={('black', 'red'), ('black2', 'black'), ('bone', 'black2'), ('metal', 'black'), ('gold', 'metal'), ('black', 'black2'), ('metal', 'red')})
    s.H(10, 14, 6, 'K', only='uUVK'); s.P([(10, 6), (13, 6)], 'R')
    s.H(8, 16, 9, 'q', only='uUV'); s.H(8, 16, 14, 'q', only='uUV')
    s.P([(12, 11), (12, 12)], 'r', only='uUV')
    for (x, y) in [(4, 9), (20, 9)]: s.P([(x, y)], 'o')
    s.P([(2, 3), (2, 6), (3, 10)], 'W', only='MmnN')
    return s.done()

def seraph(f=0):
    s = Spr(24); c = s.c
    w = 1 if f else 0
    # 六枚の翼（上・中・下）
    for (ys, k) in [(4.0, 'white2'), (10.0, 'white2'), (16.0, 'white2')]:
        L = [(10.0, ys + 2), (2.0, ys - 3 - w), (0.2, ys + 1), (3.0, ys + 3.4), (9.6, ys + 4)]
        c.poly(L, k); c.poly([(24 - x, y) for (x, y) in L], k)
    c.poly([(8.6, 11.0), (15.4, 11.0), (17.4, 23.6), (6.6, 23.6)], 'white')        # 衣
    c.ellipse(12, 7.6, 3.4, 3.4, 'skin')
    c.poly([(8.4, 7.6), (8.6, 4.4), (12.0, 3.4), (15.4, 4.4), (15.6, 7.6), (16.6, 12.0), (14.4, 9.0), (9.6, 9.0), (7.4, 12.0)], 'gold2')  # 髪
    s.render(sep={('white2', 'white'), ('skin', 'gold2'), ('white', 'gold2'), ('white2', 'gold2'), ('white', 'skin')})
    s.H(9, 15, 1 - w, 'Y'); s.P([(8, 2 - w), (16, 2 - w)], 'y'); s.H(10, 14, 2 - w, 'o', only='.')       # 光の輪
    s.P([(11, 7), (13, 7)], 'K'); s.P([(12, 9)], 'k', only='Ssk')
    s.V(12, 12, 22, 'y', only='WwxX'); s.H(10, 14, 14, 'y', only='WwxX')
    for (x, y) in [(3, 4), (21, 4), (2, 11), (22, 11), (3, 17), (21, 17)]: s.P([(x, y)], 'C', only='WwxX')
    return s.done()

OUT = {}
for name, fn in [('abysshound', abysshound), ('archimp', archimp), ('stonegargoyle', stonegargoyle), ('shadowlord', shadowlord), ('valkyrie', valkyrie), ('skygolem', skygolem),
                 ('archdemon', archdemon), ('demongeneral', demongeneral), ('seraph', seraph)]:
    OUT['m_' + name + '0'] = fn(0); OUT['m_' + name + '1'] = fn(1)
json.dump(OUT, open(sys.argv[1], 'w'))
print(len(OUT))
