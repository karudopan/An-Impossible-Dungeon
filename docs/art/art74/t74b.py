# ch74 昔の★★★罠の描き直し（後半）：大魔女の呪い・古代兵器の眼・竜王の炎・深淵の裂け目・終焉の時計・天罰
import sys; sys.path.insert(0, '.')
from lib73 import C, fin, sheet
from t74a import icon
T = {}

def grandcurse():
    # 壁にかかった呪いの鏡。紫の飾り枠、鏡の中に大魔女の顔（光ると目と口が光る）
    def draw(on):
        c = C(13, 17)
        c.part(lambda t: t.ell(6, 8, 6, 8, 'p'), 'p', 'u', 'P', 'U')   # 枠
        c.part(lambda t: t.ell(6, 8, 4, 6, 'V'), 'V', '#', 'v')   # 鏡面
        c.part(lambda t: t.poly('U', [(2, 6), (6, 1), (10, 6)]), 'U', 'K', 'p')   # とんがり帽子の影
        c.part(lambda t: t.ell(6, 9, 2, 3, 'z' if not on else 'g'), 'z' if not on else 'g', 'Z', 'd' if on else 'g')   # 顔
        eye = 'Y' if on else 'r'
        c.pts(eye, (5, 8), (7, 8)); c.pts('K', (6, 11)); c.pts('W' if on else 'q', (6, 11))
        c.pts('w', (3, 5), (4, 4))   # 鏡の光
        c.part(lambda t: t.ell(6, 0, 1, 1, 'y'), 'y', 'o', 'Y')   # 上の宝石
        c.pts('a' if on else 'i', (6, 0)); c.pts('P', (0, 8), (12, 8)); c.pts('y', (6, 16))
        if on: c.pts('P', (1, 2), (11, 13)); c.pts('W', (2, 2))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True)))
T['grandcurse'] = grandcurse

def ancienteye():
    # 天井から下がった古代の機械の眼。青銅の殻と管、レンズの奥で青い光
    def draw(on):
        c = C(15, 11)
        c.part(lambda t: t.rect(5, 0, 9, 1, 'O'), 'O', 'l', 'T')   # 留め具
        c.line(3, 0, 2, 4, 'N'); c.line(11, 0, 12, 4, 'N')   # 管
        c.part(lambda t: t.ell(7, 6, 6, 4, 'O'), 'O', 'l', 'T', 'L')   # 殻
        c.part(lambda t: t.ell(7, 6, 4, 3, 'f'), 'f', 'F', 'e')   # 石のまぶた
        c.part(lambda t: t.ell(7, 6, 3, 2, 'J' if not on else 'B'), 'J' if not on else 'B', 'v', 'c')   # 瞳
        c.ell(7, 6, 1, 1, 'V' if not on else 'C'); c.px(7, 6, 'c' if not on else 'W')
        c.pts('y', (1, 6), (13, 6), (7, 10)); c.pts('2', (2, 8), (12, 8))   # 鋲
        if on: c.pts('C', (7, 10)); c.pts('B', (6, 10), (8, 10))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), extra=lambda ic: (ic.line(7, 13, 6, 15, 'Y'), ic.pts('Y', (8, 14)))))
T['ancienteye'] = ancienteye

def kingflame():
    # 竜王の頭骨の火鉢。王冠をかぶった竜の口から炎
    def draw(on):
        c = C(16, 13)
        fl = [(8, 4, 4, 4, '3'), (8, 5, 3, 3, '2'), (8, 6, 1, 2, '1')] if on else [(8, 5, 3, 3, '3'), (8, 6, 2, 2, '2'), (8, 7, 1, 1, '1')]
        for x, y, rx, ry, col in fl: c.ell(x, y, rx, ry, col)
        if on: c.pts('2', (5, 1), (11, 0)); c.pts('3', (4, 2), (12, 1)); c.px(8, 6, 'W')
        c.part(lambda t: (t.poly('e', [(1, 12), (2, 7), (5, 6), (6, 9), (10, 9), (11, 6), (14, 7), (15, 12)])), 'e', 'f', 'E', 'F')   # 頭骨のあご
        c.part(lambda t: t.rect(4, 10, 11, 11, '#'), '#', '#', '#')   # 口
        c.pts('E', (5, 10), (7, 10), (9, 10), (11, 10)); c.pts('E', (6, 11), (10, 11))   # 牙
        c.pts('K', (3, 8), (13, 8)); c.pts('3' if on else 'r', (3, 8), (13, 8))   # 目
        c.part(lambda t: (t.rect(0, 5, 3, 6, 'y'), t.pts('y', (0, 4), (2, 4))), 'y', 'o', 'Y')   # 王冠
        c.part(lambda t: (t.rect(12, 5, 15, 6, 'y'), t.pts('y', (13, 4), (15, 4))), 'y', 'o', 'Y')
        c.pts('r', (1, 5), (14, 5))
        c.rect(1, 12, 14, 12, 'L')
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), dy=2))
T['kingflame'] = kingflame

def abyssrift():
    # 空間のぎざぎざの裂け目。奥は星の散る深淵で、大きな目がのぞく。ふちには浮かぶ石
    def draw(on):
        c = C(14, 18)
        rift = [(7, 0), (9, 3), (8, 5), (11, 8), (9, 11), (10, 14), (7, 17), (5, 14), (4, 11), (2, 8), (5, 5), (4, 2)]
        c.part(lambda t: t.poly('p', rift), 'p', 'u', 'P')
        inner = [(7, 2), (8, 4), (7, 5), (10, 8), (8, 11), (9, 13), (7, 15), (5, 13), (5, 11), (3, 8), (6, 5), (5, 3)]
        c.part(lambda t: t.poly('U', inner), 'U', '#', 'K')
        c.pts('w', (6, 4), (7, 13)); c.pts('P', (6, 12))
        c.part(lambda t: t.ell(6.5, 8, 2.5, 1.5, 'R' if on else 'r'), 'R' if on else 'r', 'q', 'Y' if on else 'R')   # 目
        c.rect(6, 7, 7, 9, '#'); c.px(5, 7, 'W' if on else 'R')
        for x, y in [(1, 4), (11, 12)]:
            c.part(lambda t, x=x, y=y: t.rect(x, y, x + 1, y + 1, 'X'), 'X', 'N', 'x')   # 浮かぶ石
        if on: c.pts('0', (11, 3), (2, 13)); c.pts('W', (4, 6))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True)))
T['abyssrift'] = abyssrift

def doomclock(L=5):
    # 鎖で吊るした金の大時計。12時の直前を指し、下に振り子
    H = 14 + L + 6; c = C(13, H); o = L
    c.part(lambda t: t.rect(4, 0, 8, 1, 'X'), 'X', 'N', 'x')
    for y in range(2, 2 + L): c.px(6, y, 'x' if y % 2 else 'X')
    def body(t): t.ell(6, 7 + o, 6, 6, 'y'); t.rect(2, 12 + o, 10, 14 + o, 'y')
    c.part(body, 'y', 'o', 'Y', 'O')
    c.part(lambda t: t.ell(6, 7 + o, 4, 4, 'E'), 'E', 'e', 'W')   # 文字盤
    for dx, dy in [(0, -4), (4, 0), (0, 4), (-4, 0)]: c.px(6 + dx, 7 + o + dy, 'L')
    for dx, dy in [(3, -3), (3, 3), (-3, 3), (-3, -3)]: c.px(6 + dx, 7 + o + dy, 'f')
    c.line(6, 7 + o, 6, 4 + o, 'K'); c.line(6, 7 + o, 5, 5 + o, 'q')   # 針（12時の直前）
    c.px(6, 7 + o, 'r')
    c.part(lambda t: t.rect(4, 12 + o, 8, 14 + o, 'K'), 'K', '#', 'U')   # 振り子の窓
    c.line(6, 12 + o, 6, H - 3, 'o')
    c.part(lambda t: t.ell(6, H - 2, 1, 1, 'y'), 'y', 'o', 'Y')
    c.pts('r', (1, 4 + o), (11, 4 + o)); c.pts('y', (0, 7 + o), (12, 7 + o))
    r = c.rows()
    if L != 5: return r
    return dict(t=fin(r), i=icon(doomclock(0)))
T['doomclock'] = doomclock

def judgment():
    # 天の裁きの紋章。金の翼をもつ太陽の円盤が床に刻まれ、光が立ちのぼる
    def draw(on):
        c = C(18, 12)
        if on:
            for x in (7, 8, 9, 10): c.line(x, 0, x, 7, 'Y' if x in (8, 9) else '1')
            c.pts('W', (8, 1), (9, 3), (8, 5))
        else:
            c.pts('1', (8, 4), (9, 4), (8, 5), (9, 5)); c.pts('Y', (8, 3), (9, 6), (7, 5), (10, 4))
        c.part(lambda t: t.poly('y', [(0, 6), (5, 7), (7, 9), (2, 10)]), 'y', 'o', 'Y')   # 左の翼
        c.part(lambda t: t.poly('y', [(17, 6), (12, 7), (10, 9), (15, 10)]), 'y', 'o', 'Y')
        c.pts('o', (2, 8), (4, 9), (15, 8), (13, 9))
        c.part(lambda t: t.ell(8.5, 9, 3, 2, '2'), '2', 'o', 'Y')   # 太陽の円盤
        c.part(lambda t: t.ell(8.5, 9, 1, 1, '1'), '1', 'Y', 'W')
        c.rect(1, 11, 16, 11, 'O'); c.pts('y', (3, 11), (8, 11), (9, 11), (14, 11))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), dy=2))
T['judgment'] = judgment

if __name__ == '__main__':
    items = []
    for k, f in T.items():
        d = f(); items.append((k, [d['i'], d['t']] + ([d['on']] if 'on' in d else [])))
    sheet(items, sys.argv[1] if len(sys.argv) > 1 else 'b.png', k=7)
