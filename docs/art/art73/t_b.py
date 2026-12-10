from lib73 import *
T = {}
def lavageyser():
    c = C(16, 6)
    c.part(lambda t: t.ell(7.5, 4, 7, 1.5, 'l'), 'l', 'L', 't')
    c.part(lambda t: t.ell(7.5, 3.5, 4, 1, 'o'), 'o', '3', 'Y')
    c.pts('Y', (6, 3), (9, 3)); c.pts('3', (2, 4), (13, 4))
    c.pts('o', (7, 1), (8, 0)); c.pts('y', (7, 0))
    ic = C(16, 16)
    ic.part(lambda q: q.ell(7.5, 13, 7, 2, 'l'), 'l', 'L', 't')
    ic.part(lambda q: q.poly('o', [(5, 13), (6, 3), (8, 0), (10, 3), (11, 13)]), 'o', '3', 'y')
    ic.part(lambda q: q.poly('Y', [(7, 12), (7, 4), (8, 2), (9, 4), (9, 12)]), 'Y', 'y', 'W')
    ic.pts('o', (3, 4), (13, 3), (2, 7), (14, 6)); ic.pts('Y', (12, 2)); ic.pts('3', (4, 5))
    ic.ell(7.5, 13, 4, 0.5, 'o')
    return dict(t=fin(c.rows()), i=fin(ic.rows()))
T['lavageyser'] = lavageyser
def lunarcircle():
    def base(glow):
        c = C(20, 6)
        ring = 'c' if glow else 'j'; inner = 'W' if glow else 'J'
        c.ell(9.5, 3, 9, 2, ring); c.ell(9.5, 3, 7, 1, '.'); c.ell(9.5, 3, 6, 0.5, 'v' if not glow else 'b')
        # 三日月
        c.pts(inner, (8, 2), (9, 2), (8, 3), (9, 4), (10, 4)); c.pts('.' if True else '', )
        for x in (3, 16): c.pts(inner, (x, 3))
        for x in (6, 13): c.pts(inner, (x, 1), (x, 5))
        if glow: c.pts('C', (5, 0), (14, 0)); c.pts('W', (9, 0))
        return c.rows()
    ic = C(16, 16)
    ic.ell(7.5, 11, 7, 3.5, 'c'); ic.ell(7.5, 11, 5.5, 2.3, '.'); ic.ell(7.5, 11, 4.5, 1.5, 'b')
    ic.part(lambda q: (q.ell(7.5, 4.5, 3.5, 3.5, 'Y'), ), 'Y', 'y', 'W')
    ic.ell(9, 3.5, 3, 3, '.')
    ic.pts('W', (7, 10), (8, 11), (6, 12), (9, 12)); ic.pts('C', (1, 2), (14, 6), (13, 1))
    return dict(t=fin(base(False)), on=fin(base(True)), i=fin(ic.rows()))
T['lunarcircle'] = lunarcircle
def sandvortex():
    c = C(16, 5)
    c.part(lambda t: t.ell(7.5, 3, 7, 1.5, 'T'), 'T', 't', 'e')
    c.ell(7.5, 3, 4, 1, 't'); c.ell(7.5, 3, 2, 0.5, 'l')
    c.pts('e', (3, 3), (5, 2), (10, 4), (12, 3)); c.pts('L', (7, 3), (8, 3))
    ic = C(16, 16)
    ic.part(lambda q: q.ell(7.5, 10, 7.5, 5, 'T'), 'T', 't', 'e')
    import math
    for i in range(46):
        a = i * 0.42; r = 7 - i * 0.15
        if r < 0.5: break
        ic.px(round(7.5 + math.cos(a) * r), round(10 + math.sin(a) * r * 0.66), 't' if i % 2 else 'l')
    ic.ell(7.5, 10, 1.2, 0.8, 'L'); ic.pts('e', (2, 7), (12, 6), (4, 13)); ic.pts('y', (13, 2), (2, 3)); ic.pts('W', (14, 1))
    return dict(t=fin(c.rows()), i=fin(ic.rows()))
T['sandvortex'] = sandvortex
def scalestorm():
    c = C(9, 8)   # 壁に掛かる竜の頭の像（口から鱗を吹く）
    c.text(0, 0, ['xX..ee...', 'xX.rRe...', 'xXrRRRr..', 'xXRYRRRrr', 'xXrrqqqqW', 'xX.KKKK..', 'xXrrrrr.W', 'xX.qqq...'])
    p = C(5, 5)
    p.part(lambda t: t.poly('r', [(0, 2), (2, 0), (4, 2), (2, 4)]), 'r', 'q', 'R'); p.px(2, 2, 'y')
    ic = C(16, 16)
    ic.text(0, 4, fin(c.rows()))
    for x, y in [(11, 3), (13, 7), (11, 10), (14, 12)]:
        ic.part(lambda q, x=x, y=y: q.poly('r', [(x - 1, y), (x, y - 1), (x + 1, y), (x, y + 1)]), 'r', 'q', 'R'); ic.px(x, y, 'y')
    return dict(t=fin(c.rows()), p=fin(p.rows()), i=fin(ic.rows()))
T['scalestorm'] = scalestorm
def hellfire():
    c = C(16, 6)
    c.part(lambda t: t.ell(7.5, 4.5, 7, 1, 'U'), 'U', 'K', 'u')
    for x, h in [(2, 2), (5, 4), (8, 5), (11, 3), (13, 2)]:
        c.part(lambda t, x=x, h=h: t.poly('p', [(x - 1, 4), (x, 4 - h), (x + 1, 4)]), 'p', 'u', 'P'); c.px(x, 3, 'P')
    c.pts('0', (8, 3), (5, 3)); c.pts('W', (8, 2))
    ic = C(16, 16)
    ic.part(lambda q: q.ell(7.5, 14, 7, 1.5, 'U'), 'U', 'K', 'u')
    ic.part(lambda q: q.poly('p', [(1, 14), (3, 6), (5, 9), (8, 0), (11, 8), (13, 5), (14, 14)]), 'p', 'u', 'P')
    ic.part(lambda q: q.poly('0', [(4, 14), (6, 8), (8, 4), (10, 9), (11, 14)]), '0', 'q', '9')
    ic.part(lambda q: q.poly('W', [(6, 14), (7, 10), (8, 8), (9, 11), (9, 14)]), 'W', '9')
    ic.pts('P', (1, 2), (14, 1)); ic.pts('0', (15, 4))
    return dict(t=fin(c.rows()), i=fin(ic.rows()))
T['hellfire'] = hellfire
def blacklightning():
    c = C(12, 10)   # 天井につく黒い雷雲
    c.part(lambda t: (t.ell(3, 3, 3, 2, 'X'), t.ell(8, 3, 3, 3, 'X'), t.ell(5, 5, 4, 2, 'X')), 'X', 'F', 'x', 'X')
    c.pts('F', (4, 3), (5, 4), (8, 4), (9, 5)); c.pts('r', (3, 4), (8, 3)); c.pts('R', (8, 2))
    c.part(lambda t: t.pts('r', (6, 7), (5, 8), (6, 9), (7, 8)), 'r', 'q')
    c.pts('R', (6, 7))
    ic = C(16, 16)
    ic.part(lambda q: (q.ell(4, 3, 4, 3, 'X'), q.ell(11, 3, 4, 3, 'X'), q.ell(7.5, 5, 5, 2, 'X')), 'X', 'F', 'x', 'X'); ic.pts('F', (5, 4), (9, 5), (12, 4))
    ic.pts('r', (4, 3), (11, 2)); ic.pts('R', (10, 3))
    ic.part(lambda q: q.pts('r', (8, 8), (7, 9), (6, 10), (7, 10), (8, 11), (7, 12), (6, 13), (5, 14), (9, 9)), 'r', 'q', 'R')
    ic.pts('R', (8, 8), (7, 10)); ic.pts('W', (6, 10)); ic.pts('r', (12, 9), (13, 10), (12, 11))
    return dict(t=fin(c.rows()), i=fin(ic.rows()))
T['blacklightning'] = blacklightning
def skyhammer():
    c = C(9, 15)   # 天井から鎖でつるした黄金の槌
    for y in range(0, 7): c.px(4, y, 'x' if y % 2 else 'X')
    c.part(lambda t: t.rect(4, 7, 4, 9, 't'), 't', 'l')
    c.part(lambda t: t.rect(1, 10, 7, 14, 'y'), 'y', 'o', 'Y', 'y')   # 槌の頭（横向きの円柱）
    c.part(lambda t: (t.rect(0, 9, 0, 14, 'O'), t.rect(8, 9, 8, 14, 'O')), 'O', 'l', 'o')   # 両端
    c.line(1, 12, 7, 12, 'B'); c.pts('W', (4, 12), (2, 11)); c.pts('2', (3, 14), (5, 14))
    c.part(lambda t: (t.poly('W', [(1, 10), (2, 7), (3, 10)]), t.poly('W', [(5, 10), (6, 7), (7, 10)])), 'W', 'x')   # 翼の飾り
    ic = C(16, 16)
    ic.part(lambda q: q.rect(0, 0, 15, 1, 'm'), 'm', 'n', 'w')
    ic.text(4, 1, fin(c.rows()))
    ic.pts('Y', (1, 9), (14, 10)); ic.pts('W', (2, 8))
    return dict(t=fin(c.rows()), i=fin(ic.rows()))
T['skyhammer'] = skyhammer
if __name__ == '__main__':
    items = []
    for k, f in T.items():
        d = f(); items.append((k, [d['i'], d['t']] + ([d['on']] if 'on' in d else []) + ([d['p']] if 'p' in d else [])))
    sheet(items, 'tb.png')
