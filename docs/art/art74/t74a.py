# ch74 昔の★★★罠の描き直し（前半）：大樹の根・大落盤・大振り子・猛毒の霧・冥府の門・断頭台・業火の炉
import sys; sys.path.insert(0, '.')
from lib73 import C, fin, sheet
T = {}
def icon(rows, dx=None, dy=None, extra=None):
    w, h = len(rows[0]), len(rows); ic = C(16, 16)
    ic.text((16 - w) // 2 if dx is None else dx, (16 - h) // 2 if dy is None else dy, rows)
    if extra: extra(ic)
    return fin(ic.rows())

def oldroot():
    # 床から盛り上がる太い根のアーチ。こぶと苔、根の間に光る樹液
    def draw(glow):
        c = C(18, 11)
        c.part(lambda t: (t.poly('t', [(0, 10), (2, 5), (5, 2), (9, 1), (13, 2), (16, 5), (17, 10), (14, 10), (13, 6), (10, 4), (7, 5), (4, 7), (3, 10)])), 't', 'l', 'T', 'O')
        c.part(lambda t: (t.line(6, 10, 8, 6, 't', 2), t.line(11, 10, 11, 6, 't', 2)), 't', 'l', 'T')
        c.part(lambda t: t.ell(9, 2, 2, 1, 't'), 't', 'l', 'T')   # こぶ
        for x, y in [(4, 5), (7, 3), (13, 3), (15, 7)]: c.px(x, y, 'L')   # 木目
        c.pts('l', (5, 4), (12, 2), (16, 8))
        c.pts('g', (8, 0), (9, 0), (10, 1), (3, 5), (2, 6), (14, 2), (15, 3)); c.pts('G', (9, 0), (3, 5), (14, 2))   # 苔
        c.rect(0, 10, 17, 10, 'z'); c.pts('Z', (0, 10), (5, 10), (10, 10), (17, 10)); c.pts('g', (2, 9), (15, 9), (8, 9))
        sap = 'D' if glow else 'd'
        c.pts(sap, (9, 6), (9, 7)); c.pts('G' if glow else 'z', (9, 8))
        if glow: c.pts('W', (9, 6))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), dy=3, extra=lambda ic: (ic.pts('G', (2, 1), (13, 0)), ic.pts('g', (1, 2), (14, 1)))))
T['oldroot'] = oldroot

def cavein():
    # 天井の割れ目から今にも落ちそうな岩のかたまり（落ちるときはこの絵ごと落ちる）
    c = C(16, 11)
    c.part(lambda t: t.rect(0, 0, 15, 1, 'L'), 'L', 'K', 'l')   # 天井の岩盤
    c.part(lambda t: t.ell(5, 5, 4, 4, 'F'), 'F', 'L', 'f', 'l')
    c.part(lambda t: t.ell(11, 4, 3, 3, 'X'), 'X', 'N', 'x')
    c.part(lambda t: t.ell(8, 8, 3, 2, 'F'), 'F', 'L', 'f')
    c.line(5, 2, 6, 5, 'L'); c.line(6, 5, 4, 7, 'L'); c.line(11, 2, 10, 5, 'N'); c.pts('L', (8, 7), (9, 8))   # ひび
    c.pts('e', (3, 3), (10, 2), (7, 7))   # 光る角
    c.pts('f', (2, 9), (14, 8)); c.pts('F', (1, 7), (13, 10), (3, 10))   # 落ちてくる小石
    c.pts('y', (12, 6)); c.pts('o', (4, 4))   # 鉱石のつぶ
    r = c.rows()
    return dict(t=fin(r), i=icon(r, dy=1, extra=lambda ic: (ic.pts('F', (4, 14), (11, 15), (7, 13)), ic.pts('f', (5, 14), (12, 15)))))
T['cavein'] = cavein

def gpendulum(L=10):
    # 長い鎖の先の三日月形の大きな刃（天井の留め具を中心に振れる）
    H = 12 + L; c = C(13, H); o = L - 10
    c.part(lambda t: t.rect(4, 0, 8, 1, 'X'), 'X', 'N', 'x')   # 留め具
    for y in range(2, 2 + L):
        c.px(6, y, 'x' if y % 2 else 'X'); c.px(5 if y % 2 else 7, y, 'N')
    c.part(lambda t: t.ell(6, 12 + o, 1, 1, 'X'), 'X', 'N', 'x')
    # 刃：下向きの三日月
    def blade(t):
        t.ell(6, 16 + o, 6, 5, 'm')
        for y in range(t.h):
            for x in range(t.w):
                if ((x - 6) / 5.5) ** 2 + ((y - 13.5 - o) / 4.5) ** 2 <= 1: t.px(x, y, '.')
    c.part(blade, 'm', 'n', 'W', 'x')
    c.part(lambda t: t.rect(5, 12 + o, 7, 15 + o, 'N'), 'N', 'K', 'n')
    c.pts('y', (6, 13 + o)); c.pts('W', (1, 17 + o), (11, 17 + o))
    for x in range(2, 11): 
        if c.get(x, H - 1) != '.': c.px(x, H - 1, 'r' if x % 3 == 0 else c.get(x, H - 1))
    r = c.rows()
    if L != 10: return r
    return dict(t=fin(r), i=icon(gpendulum(4), extra=lambda ic: ic.pts('r', (2, 14), (13, 13))))
T['gpendulum'] = gpendulum

def toxicfog():
    # ひびの入った毒の壺（どくろの印）から立ちのぼる緑の霧
    def draw(on):
        c = C(16, 13)
        fog = [(4, 3, 3, 2), (9, 1, 3, 2), (12, 4, 3, 2), (7, 4, 3, 2)] if on else [(6, 3, 2, 2), (9, 1, 2, 1), (10, 4, 2, 2)]
        for x, y, rx, ry in fog: c.part(lambda t, x=x, y=y, rx=rx, ry=ry: t.ell(x, y, rx, ry, 'a'), 'a', 'i', 'A')
        c.part(lambda t: (t.ell(8, 9, 6, 3, 'Q'), t.rect(4, 5, 12, 7, 'Q')), 'Q', 'U', 'p')   # 壺
        c.part(lambda t: t.rect(4, 5, 12, 5, 'p'), 'p', 'u', 'P')   # ふち
        c.part(lambda t: t.ell(8, 6, 3, 0, 'G'), 'G', 'g', 'D')   # 毒の水面
        c.part(lambda t: t.ell(8, 9, 2, 1, 'w'), 'w', 'x', 'W')   # どくろ
        c.pts('K', (7, 9), (9, 9)); c.pts('x', (8, 11)); c.px(8, 10, 'w')
        c.line(12, 7, 13, 10, 'U')   # ひび
        c.pts('g', (13, 11), (3, 12)); c.pts('G', (13, 10))   # しずく
        c.rect(1, 12, 14, 12, 'H')
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), dy=2))
T['toxicfog'] = toxicfog

def hellgate():
    # 骨の柱と頭骨でできた門。中は冥府の闇、亡者の顔と赤い目
    def draw(on):
        c = C(15, 17)
        c.part(lambda t: (t.rect(1, 4, 13, 16, 'e'), t.ell(7, 5, 6, 5, 'e')), 'e', 'f', 'E', 'F')   # 骨の門
        c.part(lambda t: (t.rect(4, 6, 10, 16, 'U'), t.ell(7, 6, 3, 3, 'U')), 'U', 'K', 'u')   # 闇
        c.pts('#', (6, 14), (7, 15), (8, 14), (7, 13))
        if on:
            c.part(lambda t: t.ell(7, 9, 2, 3, 'P'), 'P', 'p', '0')
            c.pts('0', (5, 12), (9, 12)); c.pts('W', (7, 8))
        face = 'm' if on else 'X'
        c.pts(face, (6, 10), (8, 10), (7, 11)); c.pts('r' if not on else 'R', (6, 10), (8, 10))
        for y in (8, 11, 14): c.pts('f', (2, y), (12, y)); c.pts('F', (3, y), (11, y))   # 骨のつなぎ目
        for x, y in [(2, 5), (12, 5)]:   # 柱の頭骨
            c.part(lambda t, x=x, y=y: t.ell(x, y, 1, 1, 'E'), 'E', 'e', 'W'); c.pts('K', (x, y)); c.px(x, y + 2, 'f')
        c.part(lambda t: t.ell(7, 1, 2, 1, 'E'), 'E', 'e', 'W')   # かなめの頭骨
        c.pts('K', (6, 1), (8, 1)); c.pts('e', (7, 2))
        c.pts('K', (0, 16), (14, 16))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True)))
T['hellgate'] = hellgate

def guillotine():
    # 天井から吊るした重りつきの斜めの大刃（綱・重り・刃）。振れて先頭を断つ
    c = C(12, 18)
    c.part(lambda t: t.rect(3, 0, 8, 1, 'l'), 'l', 'L', 't')   # 梁
    c.line(5, 2, 5, 6, 'T'); c.line(6, 2, 6, 6, 't')   # 綱
    c.pts('l', (5, 3), (6, 5))
    c.part(lambda t: t.rect(2, 7, 9, 10, 'N'), 'N', 'K', 'n')   # 重り
    c.pts('X', (3, 8), (8, 8)); c.pts('y', (5, 8), (6, 8))
    c.part(lambda t: t.poly('m', [(2, 11), (10, 11), (10, 13), (2, 17)]), 'm', 'n', 'W', 'x')   # 斜めの刃
    c.line(3, 16, 10, 12, 'W')
    c.pts('r', (3, 16), (4, 15), (2, 17)); c.pts('q', (2, 16))
    r = c.rows()
    return dict(t=fin(r), i=icon(r, extra=lambda ic: ic.pts('r', (4, 15), (5, 15))))
T['guillotine'] = guillotine

def furnace():
    # れんがの炉。鉄の格子の奥で炎が燃え、煙突から火の粉
    def draw(on):
        c = C(16, 15)
        c.part(lambda t: (t.rect(1, 4, 14, 14, 'O'), t.ell(7.5, 4, 6.5, 3, 'O')), 'O', 'l', 'o', 'L')   # れんが
        for y in (5, 8, 11):
            for x in range(2, 14, 4): c.px(x + (2 if y % 2 else 0), y, 'l')
        c.rect(1, 7, 14, 7, 'l'); c.rect(1, 10, 14, 10, 'l')
        c.part(lambda t: t.rect(10, 0, 12, 3, 'N'), 'N', 'K', 'n')   # 煙突
        mouth = lambda t: (t.rect(4, 8, 11, 13, 'K'), t.ell(7.5, 8, 3.5, 2, 'K'))
        c.part(mouth, 'K', '#', '#')
        fire = [(7, 11, 3, 2, '3'), (7, 11, 2, 1, '2'), (7, 12, 1, 0, '1')] if not on else [(7, 10, 4, 3, '3'), (7, 11, 3, 2, '2'), (7, 11, 2, 1, '1'), (7, 12, 1, 0, 'W')]
        for x, y, rx, ry, col in fire: c.ell(7.5, y, rx, ry, col)
        for x in (5, 7, 8, 10): c.line(x, 7, x, 13, 'N')   # 格子
        c.rect(4, 13, 11, 13, 'N')
        if on: c.pts('y', (11, 0), (9, 1)); c.pts('2', (12, 1))
        else: c.pts('X', (11, 0))
        c.rect(0, 14, 15, 14, 'L')
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), dy=1))
T['furnace'] = furnace

if __name__ == '__main__':
    items = []
    for k, f in T.items():
        d = f(); items.append((k, [d['i'], d['t']] + ([d['on']] if 'on' in d else [])))
    sheet(items, sys.argv[1] if len(sys.argv) > 1 else 'a.png', k=7)
