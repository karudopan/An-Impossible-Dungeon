# ch75 ★★の罠の描き直し（2）：墓地・古城・火山・魔女の森
import sys; sys.path.insert(0, '.')
from lib73 import C, fin
from t74a import icon
from u75a import show
T = {}

def mirror():
    # 壁の呪いの鏡。ひびの入った鏡に亡霊の顔（発動中は顔が光る）
    def draw(on):
        c = C(12, 15)
        c.part(lambda t: (t.rect(0, 2, 11, 14, 'y'), t.ell(5.5, 2, 5.5, 2, 'y')), 'y', 'o', 'Y', 'O')
        c.part(lambda t: (t.rect(2, 3, 9, 12, 'J'), t.ell(5.5, 3, 3.5, 1, 'J')), 'J', 'v', 'j')
        c.part(lambda t: t.ell(5.5, 7, 2, 3, 'm' if not on else 'C'), 'm' if not on else 'C', 'n' if not on else 'c', 'w' if not on else 'W')   # 亡霊
        c.pts('K', (4, 6), (7, 6)); c.pts('K', (5, 9), (6, 9))
        if on: c.pts('B', (4, 6), (7, 6))
        c.line(8, 3, 6, 6, 'W'); c.pts('W', (3, 11), (7, 10))   # ひび
        c.pts('r', (5, 0), (6, 0)); c.pts('q', (0, 14), (11, 14))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True)))
T['mirror'] = mirror

def scythe():
    # 天井から吊るした死神の鎌（長い柄と三日月の刃）
    c = C(12, 17)
    c.part(lambda t: t.rect(4, 0, 7, 1, 'X'), 'X', 'N', 'x')
    c.line(5, 2, 5, 3, 'x'); c.line(6, 2, 6, 3, 'N')
    c.part(lambda t: t.rect(5, 4, 6, 16, 'l'), 'l', 'L', 't')   # 柄
    c.pts('O', (5, 8), (6, 12))
    def bl(t):
        t.ell(4, 6, 4, 3, 'm')
        for y in range(t.h):
            for x in range(t.w):
                if ((x - 4.5) / 3.5) ** 2 + ((y - 7.5) / 2.5) ** 2 <= 1: t.px(x, y, '.')
        for y in range(t.h):
            for x in range(5, t.w): t.px(x, y, '.')
    c.part(bl, 'm', 'n', 'W', 'x')
    c.pts('r', (0, 7), (1, 8)); c.pts('U', (7, 5), (7, 6))   # 刃の血・留め金
    c.part(lambda t: t.ell(5.5, 15, 1, 1, 'X'), 'X', 'N', 'x')
    r = c.rows()
    return dict(t=fin(r), i=icon(r))
T['scythe'] = scythe

def bell():
    # ひびの入った青銅の鐘。鎖で吊り、亡霊のもや（発動中は揺れて鳴り、もやが濃い）
    def draw(on):
        c = C(13, 15)
        c.line(6, 0, 6, 2, 'X'); c.pts('x', (6, 1))
        c.part(lambda t: (t.ell(6, 6, 4, 4, 'o'), t.rect(2, 6, 10, 11, 'o'), t.rect(1, 11, 11, 12, 'o')), 'o', 'O', 'y', 'l')
        c.line(4, 4, 5, 8, 'l'); c.pts('l', (6, 9))   # ひび
        c.rect(2, 10, 10, 10, 'O'); c.pts('Y', (3, 5), (4, 4))
        c.part(lambda t: t.ell(6, 13, 1, 1, 'X'), 'X', 'N', 'x')   # 舌
        w = 'P' if on else 'u'
        c.pts(w, (0, 9), (12, 8), (1, 13), (11, 13)); 
        if on: c.pts('P', (0, 5), (12, 4)); c.pts('W', (0, 9), (12, 8)); c.pts('y', (1, 1), (11, 2))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True)))
T['bell'] = bell

def bolt():
    # 銅の線を巻いた雷の柱。下の玉が光る（発動中は玉がまぶしい）
    def draw(on):
        c = C(9, 13)
        c.part(lambda t: t.rect(2, 0, 6, 1, 'X'), 'X', 'N', 'x')
        c.part(lambda t: t.rect(3, 2, 5, 8, 'N'), 'N', 'K', 'n')
        for y in (3, 5, 7): c.rect(2, y, 6, y, 'o'); c.pts('y', (2, y)); c.pts('O', (6, y))   # 銅の線
        c.part(lambda t: t.ell(4, 10, 2.5, 2.5, 'B' if not on else 'Y'), 'B' if not on else 'Y', 'b' if not on else 'y', 'C' if not on else 'W')
        c.pts('W', (3, 9))
        if on: c.pts('Y', (0, 12), (8, 11), (0, 8), (8, 7))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), extra=lambda ic: (ic.line(8, 14, 6, 15, 'Y'), ic.pts('Y', (9, 13)))))
T['bolt'] = bolt

def tchest():
    # 金の縁どりの宝箱。ふたのすき間から牙と赤い目がのぞく
    c = C(14, 11)
    c.part(lambda t: (t.rect(1, 2, 12, 4, 't'), t.ell(6.5, 2, 5.5, 1, 't')), 't', 'l', 'T')   # ふた
    c.part(lambda t: t.rect(1, 6, 12, 10, 't'), 't', 'l', 'T', 'O')   # 箱
    c.rect(1, 5, 12, 5, '#'); c.pts('w', (2, 5), (4, 5), (9, 5), (11, 5)); c.pts('W', (3, 6), (10, 6))   # 牙
    c.pts('R', (5, 5), (8, 5))   # 目
    for x in (1, 12): c.line(x, 1, x, 10, 'y')
    c.rect(1, 7, 12, 7, 'y'); c.pts('Y', (1, 7))
    c.part(lambda t: t.rect(6, 7, 7, 9, 'y'), 'y', 'o', 'Y'); c.pts('K', (6, 8))   # 錠
    c.pts('Y', (0, 10), (13, 9))
    r = c.rows()
    return dict(t=fin(r), i=icon(r))
T['tchest'] = tchest

def cannon():
    # 木の台車に載った鉄の大砲。導火線つき（発動中は火花）
    def draw(on):
        c = C(14, 11)
        c.part(lambda t: (t.rect(3, 2, 12, 6, 'N'), t.ell(3, 4, 2, 2, 'N')), 'N', 'K', 'n', 'X')   # 砲身
        c.part(lambda t: t.rect(12, 1, 13, 7, 'X'), 'X', 'N', 'x')   # 砲口
        c.pts('K', (13, 4)); c.pts('#', (13, 3), (13, 5))
        c.rect(6, 2, 6, 6, 'X'); c.pts('x', (6, 2))
        c.part(lambda t: t.poly('t', [(2, 10), (3, 6), (10, 6), (11, 10)]), 't', 'l', 'T')   # 台
        for x in (4, 9): c.part(lambda t, x=x: t.ell(x, 9, 1.5, 1.5, 'l'), 'l', 'L', 'T'); c.px(x, 9, 'X')
        c.line(1, 3, 0, 1, 'f')
        c.pts('Y' if on else 'o', (0, 0))
        if on: c.pts('2', (1, 0)); c.pts('W', (0, 0))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True)))
T['cannon'] = cannon

def eruption():
    # 床の小さな火口。中で溶岩が煮えている（発動中は溶岩が噴き上がる）
    def draw(on):
        c = C(16, 9)
        if on:
            for x, y, r in [(7, 1, 1), (9, 0, 1), (8, 3, 2)]: c.ell(x, y, r, r, '3')
            c.pts('2', (8, 2), (8, 3), (9, 1)); c.pts('1', (8, 3))
        c.part(lambda t: t.poly('F', [(0, 8), (4, 4), (6, 3), (10, 3), (12, 4), (15, 8)]), 'F', 'L', 'f', 'l')
        c.part(lambda t: t.ell(8, 4, 2.5, 1, '3'), '3', '4', '2')
        c.pts('1', (8, 4)); c.pts('3', (5, 6), (11, 7)); c.pts('2', (5, 5))   # 溶岩のすじ
        c.pts('l', (3, 7), (13, 6))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), dy=4, extra=lambda ic: ic.pts('3', (5, 2), (11, 1))))
T['eruption'] = eruption

def firepillar():
    # 床の石の火格子。すき間から炎がのぞく（発動中は炎の柱）
    def draw(on):
        c = C(14, 12)
        if on:
            c.part(lambda t: (t.ell(7, 5, 3, 5, '3'), t.ell(7, 2, 2, 2, '3')), '3', '4', '2')
            c.ell(7, 6, 2, 3, '2'); c.ell(7, 7, 1, 2, '1'); c.px(7, 8, 'W')
        else:
            for x in (4, 7, 10): c.pts('3', (x, 8)); c.pts('2', (x, 9))
            c.pts('3', (7, 7))
        c.part(lambda t: t.rect(1, 9, 12, 11, 'X'), 'X', 'N', 'x', 'n')
        for x in (3, 6, 9): c.line(x, 9, x + 1, 9, 'K')
        c.pts('o', (2, 10), (11, 10))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), dy=2))
T['firepillar'] = firepillar

def magmarain():
    # 天井の赤く光る岩盤から溶岩がしたたる（発動中はしずくが増える）
    def draw(on):
        c = C(14, 9)
        c.part(lambda t: (t.rect(0, 0, 13, 1, 'L'), t.ell(4, 2, 3, 1, 'L'), t.ell(10, 2, 3, 1, 'L')), 'L', 'K', 'l')
        c.pts('3', (2, 1), (6, 2), (9, 1), (12, 2)); c.pts('2', (3, 1), (10, 2))   # ひびの光
        drops = [(2, 6), (5, 4), (8, 7), (11, 5), (6, 8)] if on else [(4, 4), (10, 5)]
        for x, y in drops: c.pts('3', (x, y - 1)); c.pts('2', (x, y))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), dy=3, extra=lambda ic: ic.rect(3, 14, 12, 14, '3')))
T['magmarain'] = magmarain

def incense():
    # 金の香炉から紫の煙がうずを巻く（発動中は煙が大きい）
    def draw(on):
        c = C(12, 13)
        sm = [(5, 5), (6, 4), (7, 3), (6, 2), (5, 1), (6, 0)] if not on else [(5, 5), (6, 4), (7, 3), (6, 2), (5, 1), (6, 0), (3, 3), (2, 2), (9, 2), (10, 1), (8, 0), (4, 0)]
        for x, y in sm: c.px(x, y, 'P' if (x + y) % 2 else 'p')
        if on: c.pts('9', (6, 2), (2, 2), (10, 1))
        c.part(lambda t: (t.ell(5.5, 8, 4, 2, 'y'), t.rect(3, 10, 8, 10, 'y'), t.rect(2, 11, 9, 12, 'y')), 'y', 'o', 'Y', 'O')
        c.part(lambda t: t.ell(5.5, 6, 3, 0, 'O'), 'O', 'l', 'o')   # ふち
        for x in (3, 5, 7): c.px(x, 8, 'O')   # 穴の帯
        c.rect(3, 10, 8, 10, 'O'); c.pts('Y', (4, 7))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True)))
T['incense'] = incense

def thundercloud():
    # 紫の雷雲。下から稲妻がのぞく（発動中は稲妻が光る）
    def draw(on):
        c = C(14, 11)
        c.part(lambda t: (t.ell(4, 4, 3, 2, 'X'), t.ell(8, 3, 4, 3, 'X'), t.ell(11, 5, 2, 2, 'X'), t.rect(2, 5, 12, 6, 'X')), 'X', 'N', 'x', 'n')
        c.pts('p', (5, 6), (9, 6)); c.pts('m', (7, 1), (3, 3))
        y = 'Y' if on else 'y'
        c.pts(y, (7, 7), (6, 8), (7, 8), (8, 9), (7, 10))
        if on: c.pts('W', (7, 8)); c.pts('Y', (3, 8), (11, 8)); c.pts('y', (2, 9), (12, 9))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True)))
T['thundercloud'] = thundercloud

def shadowhand():
    # 床の影だまりから伸びる黒い手。手のひらに赤い目
    c = C(15, 12)
    c.text(0, 0, [
        '.....P.P.......',
        '....pU.Up.P....',
        '..P.pU.UpPU....',
        '..UppU.UpUU....',
        '..UUpUUUpU.....',
        '...UUUUUUU..P..',
        '...UUUWRUU.pU..',
        '....UUUUU..UU..',
        '....UUUUU.UU...',
        '..p.UUUUUUU..p.',
        '.ppPPPPPPPPPPp.',
        'pPPpppppppppPPp'])
    c.pts('u', (5, 3), (8, 3), (4, 5), (5, 8), (5, 7))
    r = c.rows()
    return dict(t=fin(r), i=icon(r, dy=2))
T['shadowhand'] = shadowhand

if __name__ == '__main__': show(T, sys.argv[1] if len(sys.argv) > 1 else 'b.png')
