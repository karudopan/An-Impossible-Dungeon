# ch75 ★★の罠の描き直し（3）：古代遺跡・竜の巣・魔界の門・魔王城・天空の神殿
import sys, math; sys.path.insert(0, '.')
from lib73 import C, fin
from t74a import icon
from u75a import show
T = {}

def laser():
    # 天井から下がる石の砲台。赤い水晶のレンズ（発動中は光る）
    def draw(on):
        c = C(9, 12)
        c.part(lambda t: t.rect(2, 0, 6, 1, 'f'), 'f', 'F', 'e')
        c.part(lambda t: (t.rect(1, 2, 7, 7, 'f'), t.ell(4, 7, 3, 2, 'f')), 'f', 'F', 'e', 'L')
        c.pts('F', (2, 4), (6, 4)); c.rect(1, 5, 7, 5, 'F'); c.pts('h', (4, 3))   # 模様
        c.part(lambda t: t.ell(4, 9, 1.5, 2, 'r' if not on else 'R'), 'r' if not on else 'R', 'q', 'R' if not on else 'Y')
        c.px(4, 9, 'W' if on else '9')
        if on: c.pts('R', (4, 11)); c.pts('Y', (3, 11), (5, 11))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), extra=lambda ic: ic.rect(7, 13, 8, 15, 'R')))
T['laser'] = laser

def bladecorridor():
    # 4枚の刃がついた石の車輪（回る）
    c = C(13, 13)
    for i in range(4):
        a = i * math.pi / 2 + .4
        def b(t, a=a):
            for r in range(3, 7): t.px(round(6 + r * math.cos(a)), round(6 + r * math.sin(a)), 'm'); t.px(round(6 + r * math.cos(a + .35)), round(6 + r * math.sin(a + .35)), 'm')
        c.part(b, 'm', 'n', 'W')
    c.part(lambda t: t.ell(6, 6, 3, 3, 'f'), 'f', 'F', 'e', 'L')
    c.part(lambda t: t.ell(6, 6, 1, 1, 'h'), 'h', 'H', 'i')
    c.pts('y', (6, 6))
    r = c.rows()
    return dict(t=fin(r), i=icon(r))
T['bladecorridor'] = bladecorridor

def crushceiling():
    # 鎖で吊った重い石の天井板。下にとげ（落ちてくる）
    c = C(16, 9)
    for x in (2, 13): c.px(x, 0, 'X'); c.px(x, 1, 'x')
    c.part(lambda t: t.rect(0, 2, 15, 5, 'f'), 'f', 'F', 'e', 'L')
    for x in (4, 8, 12): c.line(x, 2, x, 5, 'F')
    c.pts('h', (6, 3), (10, 4)); c.pts('y', (2, 3), (13, 3))
    for x in range(1, 15, 2): c.px(x, 6, 'm'); c.px(x, 7, 'w') if x % 4 == 1 else c.px(x, 6, 'x')
    r = c.rows()
    return dict(t=fin(r), i=icon(r, dy=3, extra=lambda ic: ic.rect(2, 14, 13, 14, 'X')))
T['crushceiling'] = crushceiling

def dragontail():
    # 天井から垂れる、とげの並んだ竜の尾。先は矢じり（振れる）
    c = C(9, 16)
    def tail(t):
        for y in range(0, 13):
            x = 4 + round(1.3 * math.sin(y / 2.2)); w = 2 if y < 9 else 1
            t.rect(x - w // 2 - (1 if y < 5 else 0), y, x + w // 2, y, 'r')
    c.part(tail, 'r', 'q', 'R', 'Q')
    for y in range(1, 12, 3):
        x = 4 + round(1.3 * math.sin(y / 2.2)); c.px(x + 2, y, 'y'); c.px(x - 2, y + 1, 'y')   # とげ
    c.part(lambda t: t.poly('y', [(4, 12), (7, 14), (4, 15), (1, 14)]), 'y', 'o', 'Y')   # 矢じり
    c.pts('Q', (4, 3), (5, 6), (4, 9))   # うろこ
    r = c.rows()
    return dict(t=fin(r), i=icon(r))
T['dragontail'] = dragontail

def goldslide():
    # 天井の穴からあふれる金貨と杯（崩れ落ちる）
    c = C(16, 9)
    c.part(lambda t: t.rect(0, 0, 15, 1, 'L'), 'L', 'K', 'l')
    c.part(lambda t: (t.ell(7.5, 3, 6, 2, 'y'), t.ell(5, 5, 3, 1, 'y'), t.ell(10, 5, 3, 2, 'y')), 'y', 'o', 'Y', 'O')
    for x, y in [(4, 3), (8, 2), (11, 4), (6, 5), (9, 6)]: c.px(x, y, 'O'); c.px(x - 1, y, 'Y')   # 金貨のふち
    c.part(lambda t: (t.rect(12, 2, 14, 3, 'X'), t.px(13, 4, 'X')), 'X', 'N', 'x')   # 銀の杯
    c.pts('r', (3, 4)); c.pts('B', (10, 3))   # 宝石
    for x, y in [(2, 8), (7, 8), (13, 7)]: c.part(lambda t, x=x, y=y: t.ell(x, y, 1, 0, 'y'), 'y', 'o', 'Y')
    r = c.rows()
    return dict(t=fin(r), i=icon(r, dy=3, extra=lambda ic: (ic.rect(2, 14, 13, 15, 'y'), ic.pts('Y', (3, 14), (8, 14)), ic.pts('o', (5, 15), (11, 15)))))
T['goldslide'] = goldslide

def roar():
    # 床に据えた竜の頭像。口を開けて吠える（発動中は口が光り、声の波が出る）
    def draw(on):
        c = C(14, 12)
        c.part(lambda t: t.poly('g', [(0, 2), (4, 0), (8, 1), (11, 3), (8, 4), (11, 6), (8, 8), (2, 9), (0, 6)]), 'g', 'z', 'G', 'Z')
        c.rect(7, 4, 10, 5, '#' if not on else '3'); c.pts('w', (8, 3), (10, 3), (8, 6), (10, 6))   # 口と牙
        if on: c.pts('2', (8, 4), (9, 5))
        c.pts('Y' if on else 'y', (5, 2)); c.pts('K', (6, 2))   # 目
        c.pts('e', (1, 0), (2, 0)); c.pts('E', (3, 0))   # 角
        c.part(lambda t: t.rect(0, 10, 10, 11, 'X'), 'X', 'N', 'x')   # 台座
        c.pts('z', (3, 5), (5, 7))
        if on:
            for x in (12, 13): c.line(x, 2 + (x - 12), x, 7 - (x - 12), 'C' if x == 12 else 'c')
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True)))
T['roar'] = roar

def soulchain():
    # 床から伸びる亡霊の鎖。先に手かせ、紫の魂の火
    c = C(14, 11)
    for i, (x, y) in enumerate([(3, 10), (3, 8), (4, 6), (5, 4), (7, 3), (9, 3)]):
        c.part(lambda t, x=x, y=y: t.rect(x, y, x + 1, y + 1, 'x'), 'x', 'X', 'w'); 
        if i % 2: c.px(x, y + 1, 'N')
    c.part(lambda t: t.ell(11, 4, 2, 2, 'X'), 'X', 'N', 'x'); c.px(11, 4, 'K')   # 手かせ
    c.part(lambda t: (t.ell(11, 1, 1, 1, 'P'), t.px(11, 0, 'P')), 'P', 'p', '9')   # 魂の火
    c.pts('P', (2, 5), (6, 1)); c.pts('p', (1, 6))
    c.part(lambda t: t.ell(4, 10, 3, 1, 'U'), 'U', 'K', 'p')
    r = c.rows()
    return dict(t=fin(r), i=icon(r, dy=2))
T['soulchain'] = soulchain

def demonmaw():
    # 床に開いた魔獣の口。牙と舌
    c = C(16, 6)
    c.part(lambda t: t.ell(7.5, 2.5, 7.5, 2.5, 'q'), 'q', 'Q', 'r')   # 唇
    c.part(lambda t: t.ell(7.5, 2.5, 5.5, 1.5, '#'), '#', '#', '#')
    c.part(lambda t: t.ell(8, 3, 2, 0.6, 'r'), 'r', 'q', '0')   # 舌
    for x in (3, 5, 7, 9, 11): c.px(x, 1, 'E')
    for x in (4, 6, 10, 12): c.px(x, 4, 'e')
    r = c.rows()
    return dict(t=fin(r), i=icon(r, dy=6, extra=lambda ic: (ic.pts('R', (5, 3), (10, 3)), ic.pts('K', (5, 4), (10, 4)))))
T['demonmaw'] = demonmaw

def blackflame():
    # 天井の黒い鉄の火皿で燃える黒い炎。紫の火の粉がしたたる（発動中は炎が大きい）
    def draw(on):
        c = C(14, 9)
        c.part(lambda t: (t.rect(0, 0, 13, 1, 'N'), t.ell(6.5, 2, 5.5, 1, 'N')), 'N', 'K', 'n')
        fl = [(3, 5, 2, 2), (7, 6, 2, 3), (11, 5, 2, 2)] if on else [(4, 4, 2, 1), (9, 4, 2, 1)]
        for x, y, rx, ry in fl: c.part(lambda t, x=x, y=y, rx=rx, ry=ry: t.ell(x, y, rx, ry, 'U'), 'U', 'K', 'p')
        c.pts('P', (4, 4), (9, 4)); 
        if on: c.pts('P', (3, 6), (7, 7), (11, 6)); c.pts('9', (7, 8))
        else: c.pts('p', (6, 6), (11, 7))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), dy=3))
T['blackflame'] = blackflame

def execblade():
    # 処刑人の大斧（黒い柄と血の付いた広い刃）を吊るす（振れる）
    c = C(10, 16)
    c.part(lambda t: t.rect(3, 0, 6, 1, 'X'), 'X', 'N', 'x')
    c.part(lambda t: t.rect(4, 2, 5, 15, 'L'), 'L', 'K', 'l')   # 柄
    c.part(lambda t: t.poly('m', [(5, 8), (9, 6), (9, 14), (5, 12)]), 'm', 'n', 'W', 'x')   # 刃
    c.part(lambda t: t.poly('m', [(4, 9), (1, 8), (1, 12), (4, 11)]), 'm', 'n', 'W')
    c.pts('r', (9, 12), (8, 13), (9, 13), (1, 11)); c.pts('q', (9, 14))
    c.pts('y', (4, 10), (5, 10)); c.pts('U', (4, 15), (5, 15))
    r = c.rows()
    return dict(t=fin(r), i=icon(r))
T['execblade'] = execblade

def holylight():
    # 天井から下がる金の光輪と水晶。下へ聖なる光（発動中はまぶしい）
    def draw(on):
        c = C(11, 13)
        c.line(5, 0, 5, 2, 'y')
        c.part(lambda t: t.ell(5, 4, 4, 1.5, 'y'), 'y', 'o', 'Y')
        c.ell(5, 4, 2.5, 0.5, '.')   # 輪の中
        c.part(lambda t: t.poly('C', [(5, 4), (7, 7), (5, 10), (3, 7)]), 'C', 'c', 'W')   # 水晶
        if on:
            for y in (11, 12): c.pts('1', (4, y), (6, y)); c.px(5, y, 'W')
            c.pts('Y', (0, 7), (10, 7), (1, 10), (9, 10))
        else: c.pts('1', (5, 11))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True)))
T['holylight'] = holylight

def angelfeather():
    # 天井から吊るした大きな白い羽根の刃（先がとがり、羽に切れ目。振れる）
    c = C(9, 17)
    c.text(0, 0, [
        '....y....',
        '....y....',
        '....yW...',
        '....yWW..',
        '...wyWWx.',
        '...wyWWWx',
        '..wwyWWWx',
        '..wwyWWx.',
        '..wwyWWWx',
        '...wyWWWx',
        '..wwyWWx.',
        '..wwyWWx.',
        '...wyWx..',
        '...wyx...',
        '....yx...',
        '....o....',
        '....o....'])
    c.pts('m', (2, 7), (2, 11), (3, 12)); c.pts('c', (6, 5))
    r = c.rows()
    return dict(t=fin(r), i=icon(r))
T['angelfeather'] = angelfeather

if __name__ == '__main__': show(T, sys.argv[1] if len(sys.argv) > 1 else 'c.png')
