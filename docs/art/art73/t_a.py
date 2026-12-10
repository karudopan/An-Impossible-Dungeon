from lib73 import *
T = {}   # id -> dict(t=rows, on=rows?, p=rows?, i=rows)
def mush(c, x, y, cap='r', dark='q', lt='R'):
    c.part(lambda t: t.rect(x, y + 1, x, y + 2, 'e'), 'e', 'f')
    c.part(lambda t: t.rect(x - 1, y, x + 1, y, cap), cap, dark, lt); c.px(x, y - 1, cap); c.px(x - 1, y, lt)
def fairyring():
    def base(glow):
        c = C(18, 7)
        c.part(lambda t: t.ell(8.5, 4.5, 8, 1.5, 'g'), 'g', 'h', 'G')
        c.ell(8.5, 4.5, 5, 0.5, 'z' if not glow else 'a')
        for x, y in [(1, 3), (4, 2), (8, 1), (13, 2), (16, 3), (3, 5), (8, 5), (14, 5)]:
            mush(c, x, y - 0 if y < 5 else 3, *(('r', 'q', 'R') if not glow else ('A', 'a', 'W')))
            if y < 5: c.px(x, y - 1, 'W' if not glow else 'C')
        if glow: c.pts('Y', (6, 0), (11, 0)); c.pts('W', (9, 0))
        return c.rows()
    t, on = fin(base(False)), fin(base(True))
    ic = C(16, 16)
    ic.part(lambda q: q.ell(7.5, 11, 7, 3, 'g'), 'g', 'h', 'G'); ic.ell(7.5, 11, 4, 1, 'a')
    for x, y in [(2, 9), (5, 8), (10, 8), (13, 9), (3, 13), (8, 13), (12, 13)]: mush(ic, x, y)
    ic.part(lambda q: q.pts('A', (7, 4), (6, 5), (8, 5), (7, 6)), 'A', 'a'); ic.pts('W', (7, 5)); ic.pts('Y', (3, 3), (12, 2)); ic.pts('9', (10, 5))
    return dict(t=t, on=on, i=fin(ic.rows()))
T['fairyring'] = fairyring
def drill():
    c = C(14, 10)
    c.part(lambda t: t.rect(0, 2, 6, 8, 'o'), 'o', 'O', 'y')   # 機械の箱
    c.part(lambda t: t.rect(1, 3, 3, 5, 'X'), 'X', 'F', 'x'); c.pts('r', (5, 3)); c.pts('A', (5, 5))
    c.part(lambda t: t.rect(0, 9, 6, 9, 'N'), 'N', 'V'); c.pts('x', (1, 9), (5, 9))   # 車輪
    c.part(lambda t: t.poly('x', [(6, 2), (13, 5), (13, 6), (6, 8)]), 'x', 'X', 'W')   # 円すいのきり
    for x in (8, 10, 12): c.line(x, 3 + (x - 8) // 3, x - 1, 7 - (x - 8) // 3, 'X')
    c.part(lambda t: t.rect(2, 0, 3, 1, 'X'), 'X', 'F'); c.pts('w', (1, 0))   # 煙突
    t = fin(c.rows())
    ic = C(16, 16)
    ic.text(1, 4, [r for r in c.rows()])
    ic.pts('w', (2, 1), (4, 0), (3, 2)); ic.pts('x', (14, 9), (15, 11), (14, 12)); ic.pts('f', (15, 8))
    ic.part(lambda q: q.rect(0, 14, 15, 15, 'F'), 'F', 'L', 'f')
    return dict(t=t, i=fin(ic.rows()))
T['drill'] = drill
def frozenlake():
    c = C(16, 6)
    c.part(lambda t: t.ell(7.5, 4, 7, 1.5, 'c'), 'c', 'j', 'C')
    c.line(3, 4, 7, 3, 'W'); c.line(9, 5, 12, 4, 'j')
    for x, h in [(2, 3), (6, 4), (10, 3), (13, 4)]:
        c.part(lambda t, x=x, h=h: t.line(x, 4 - h, x, 3, 'C'), 'C', 'c', 'W'); c.px(x, 4 - h, 'W')
    t = fin(c.rows())
    ic = C(16, 16)
    ic.part(lambda q: q.ell(7.5, 12, 7, 3, 'c'), 'c', 'j', 'C'); ic.line(3, 12, 8, 11, 'W'); ic.line(9, 13, 13, 12, 'j')
    for x, h in [(2, 5), (5, 8), (8, 10), (11, 7), (13, 4)]:
        ic.part(lambda q, x=x, h=h: (q.line(x, 11 - h, x, 11, 'C'), q.line(x + 1, 12 - h + 2, x + 1, 11, 'C')), 'C', 'c', 'W'); ic.px(x, 11 - h, 'W')
    ic.pts('C', (1, 2), (14, 1)); ic.pts('W', (12, 3))
    return dict(t=t, i=fin(ic.rows()))
T['frozenlake'] = frozenlake
def bogmaw():
    c = C(16, 5)
    c.part(lambda t: t.ell(7.5, 3, 7, 1.5, 'z'), 'z', 'Z', 'd')
    c.ell(7.5, 3, 4, 0.5, 'K')
    for x in (4, 6, 8, 10, 11): c.px(x, 2, 'E')
    for x in (5, 7, 9): c.px(x, 4, 'E')
    c.pts('y', (1, 2), (14, 2)); c.pts('K', (1, 3), (14, 3)); c.pts('P', (3, 1)); c.pts('p', (12, 1))
    t = fin(c.rows())
    ic = C(16, 16)
    ic.part(lambda q: q.ell(7.5, 13, 7, 2, 'z'), 'z', 'Z', 'd')
    ic.part(lambda q: q.poly('q', [(2, 13), (4, 4), (8, 2), (12, 4), (14, 13)]), 'q', 'Q', 'r')
    ic.part(lambda q: q.poly('K', [(4, 12), (5, 6), (8, 5), (11, 6), (12, 12)]), 'K', 'K')
    for x in (5, 7, 9, 11): ic.pts('E', (x, 6), (x, 7))
    for x in (6, 8, 10): ic.pts('E', (x, 11), (x, 10))
    ic.pts('y', (4, 3), (12, 3)); ic.pts('K', (4, 4), (12, 4)); ic.pts('P', (1, 10), (15, 11)); ic.pts('p', (0, 8))
    return dict(t=t, i=fin(ic.rows()))
T['bogmaw'] = bogmaw
def cursedgrave():
    def base(glow):
        c = C(11, 16)
        c.part(lambda t: (t.rect(1, 4, 9, 14, 'X'), t.ell(5, 4, 4, 3, 'X')), 'X', 'F', 'x', 'X')
        c.part(lambda t: t.rect(0, 14, 10, 15, 'F'), 'F', 'L', 'f')
        c.line(2, 9, 3, 11, 'F'); c.line(7, 2, 8, 4, 'F')   # ひび
        rune = 'P' if glow else 'u'
        c.pts(rune, (5, 3), (4, 4), (6, 4), (5, 5), (5, 6), (3, 8), (4, 8), (6, 8), (7, 8), (5, 10), (4, 11), (6, 11), (5, 12))
        if glow: c.pts('W', (5, 4), (5, 11)); c.pts('A', (1, 0), (9, 1)); c.pts('a', (0, 2))
        c.pts('g', (1, 13), (8, 13), (9, 12))   # 苔
        return c.rows()
    ic = C(16, 16)
    ic.text(2, 0, base(True)); ic.pts('P', (0, 3), (15, 5)); ic.pts('U', (15, 15))
    return dict(t=fin(base(False)), on=fin(base(True)), i=fin(ic.rows()))
T['cursedgrave'] = cursedgrave
def ironmaiden():
    c = C(11, 15)
    c.part(lambda t: t.poly('n', [(1, 2), (5, 0), (9, 2), (10, 8), (9, 14), (1, 14), (0, 8)]), 'n', 'N', 'm', 'n')
    c.part(lambda t: t.ell(5, 4, 2, 2, 'm'), 'm', 'n', 'w')   # 顔
    c.pts('K', (4, 4), (6, 4)); c.pts('q', (5, 6))
    c.line(5, 7, 5, 13, 'N'); c.pts('y', (4, 9), (6, 9))   # 扉の合わせ目と金具
    for y in (8, 10, 12): c.pts('w', (2, y), (8, y)); c.pts('x', (1, y + 1), (9, y + 1))   # とげ
    c.pts('r', (5, 14), (4, 14))
    ic = C(16, 16)
    ic.text(2, 1, c.rows()); ic.pts('r', (6, 15), (8, 15), (7, 15)); ic.pts('x', (0, 6), (15, 7)); ic.pts('W', (1, 5))
    return dict(t=fin(c.rows()), i=fin(ic.rows()))
T['ironmaiden'] = ironmaiden
if __name__ == '__main__':
    items = []
    for k, f in T.items():
        d = f(); items.append((k, [d['i'], d['t']] + ([d['on']] if 'on' in d else []) + ([d['p']] if 'p' in d else [])))
    sheet(items, 'ta.png')
