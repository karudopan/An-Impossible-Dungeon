# ch75 ★★の罠の描き直し（1）：森・廃坑・洞窟・沼地
import sys; sys.path.insert(0, '.')
from lib73 import C, fin, sheet
from t74a import icon
T = {}
def show(T, path):
    items = []
    for k, f in T.items():
        d = f(); items.append((k, [d['i'], d['t']] + ([d['on']] if 'on' in d else [])))
    sheet(items, path, k=7)

def sleepshroom():
    # 青い水玉のキノコが3本。胞子が舞う（発動中は胞子の雲）
    def draw(on):
        c = C(14, 11)
        for x, y, r, h in [(4, 4, 3, 5), (10, 5, 2, 4), (7, 7, 2, 3)]:
            c.part(lambda t, x=x, y=y, h=h: t.rect(x - 1, y, x, y + h, 'e'), 'e', 'f', 'E')   # 柄
            c.part(lambda t, x=x, y=y, r=r: (t.ell(x - .5, y, r, r - 1, 'B'), t.rect(x - r, y, x + r - 1, y, 'B')), 'B', 'b', 'j')   # かさ
            c.pts('W', (x - r + 1, y - 1), (x, y - r + 1)); c.pts('w', (x - 1, y))
        c.rect(0, 10, 13, 10, 'z'); c.pts('g', (1, 9), (12, 9), (6, 10)); c.pts('G', (2, 9))
        if on: c.pts('c', (1, 0), (6, 0), (12, 1), (13, 3), (0, 3)); c.pts('W', (3, 0), (9, 1))
        else: c.pts('c', (8, 1), (12, 2))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), dy=3))
T['sleepshroom'] = sleepshroom

def fallentree():
    # 天井の根からつる2本でぶら下がった太い丸太。折れた枝と葉
    c = C(16, 9)
    c.line(3, 0, 3, 2, 'z'); c.line(12, 0, 12, 2, 'z'); c.pts('g', (3, 1), (12, 0))   # つる
    c.part(lambda t: t.rect(1, 3, 14, 7, 't'), 't', 'l', 'T', 'O')   # 丸太
    c.part(lambda t: t.ell(1, 5, 1, 2, 'T'), 'T', 't', 'e')   # 切り口
    c.pts('O', (1, 5)); c.pts('l', (6, 4), (9, 6), (12, 4), (5, 6))   # 木目
    c.line(10, 3, 12, 1, 't'); c.part(lambda t: t.ell(13, 1, 2, 1, 'g'), 'g', 'z', 'G')   # 枝と葉
    c.part(lambda t: t.ell(6, 3, 2, 1, 'g'), 'g', 'z', 'G')
    c.pts('d', (15, 8), (0, 8))
    r = c.rows()
    return dict(t=fin(r), i=icon(r, dy=4, extra=lambda ic: (ic.pts('X', (4, 14), (12, 15)), ic.pts('g', (8, 15)))))
T['fallentree'] = fallentree

def whipvine():
    # 地面から伸びるとげのあるムチのつる。先が丸まっている
    c = C(14, 12)
    def main(t):
        t.line(3, 11, 3, 6, 'g', 2); t.line(4, 6, 7, 3, 'g', 2); t.line(7, 2, 10, 2, 'g', 2)
        t.line(11, 2, 12, 4, 'g', 2); t.pts('g', (11, 5), (10, 5), (12, 5))
    c.part(main, 'g', 'z', 'G')
    c.part(lambda t: (t.line(9, 11, 9, 8, 'z', 2), t.line(10, 8, 12, 9, 'z'), t.pts('z', (12, 10))), 'z', 'Z', 'g')   # 2本目
    for x, y in [(2, 8), (6, 6), (6, 2), (9, 1), (13, 3), (11, 9), (8, 9)]: c.px(x, y, 'e')   # とげ
    c.pts('R', (11, 4)); c.pts('r', (10, 4))
    c.part(lambda t: t.ell(6.5, 11, 5, 1, 'l'), 'l', 'L', 't')   # 土
    r = c.rows()
    return dict(t=fin(r), i=icon(r, dy=2))
T['whipvine'] = whipvine

def pit():
    # 床の落とし戸が半分開き、奥にとげ
    c = C(16, 6)
    c.part(lambda t: t.rect(0, 1, 15, 4, 'K'), 'K', '#', 'U')   # 穴
    for x in range(2, 14, 3): c.pts('x', (x, 3)); c.pts('w', (x, 2))   # とげ
    c.part(lambda t: t.rect(0, 0, 6, 1, 't'), 't', 'l', 'T')   # 落とし戸（開いた板）
    c.part(lambda t: t.rect(10, 0, 15, 1, 't'), 't', 'l', 'T')
    c.pts('l', (3, 0), (12, 0)); c.pts('X', (6, 1), (10, 1))   # ちょうつがい
    c.rect(0, 5, 15, 5, 'N')
    r = c.rows()
    return dict(t=fin(r), i=icon(r, dy=7, extra=lambda ic: (ic.part(lambda t: t.poly('t', [(4, 7), (6, 2), (8, 2), (7, 7)]), 't', 'l', 'T'), ic.pts('r', (7, 9)))))
T['pit'] = pit

def saw():
    # 歯の並んだ回転のこぎり（回る）
    import math
    c = C(13, 13)
    for i in range(10):   # 歯（外向きの三角）
        a = i * math.pi / 5
        x, y = 6 + 5.6 * math.cos(a), 6 + 5.6 * math.sin(a)
        c.px(round(x), round(y), 'm'); c.px(round(6 + 4.6 * math.cos(a + .25)), round(6 + 4.6 * math.sin(a + .25)), 'm')
    c.part(lambda t: t.ell(6, 6, 4, 4, 'm'), 'm', 'n', 'W', 'x')
    c.part(lambda t: t.ell(6, 6, 1.5, 1.5, 'X'), 'X', 'N', 'x')
    c.pts('y', (6, 6)); c.pts('o', (7, 7))
    c.pts('N', (6, 3), (9, 6), (6, 9), (3, 6))   # 穴
    c.pts('r', (10, 3), (2, 9))
    r = c.rows()
    return dict(t=fin(r), i=icon(r))
T['saw'] = saw

def barrel():
    # 鉄のたがの火薬樽。どくろの印と導火線（発動中は火花が大きい）
    def draw(on):
        c = C(11, 14)
        c.part(lambda t: (t.ell(5, 8, 5, 5, 't'), t.rect(1, 4, 9, 12, 't')), 't', 'l', 'T', 'O')
        for y in (4, 8, 12): c.rect(1, y, 9, y, 'N'); c.pts('x', (2, y))
        c.part(lambda t: t.ell(5, 9.5, 1.5, 1, 'w'), 'w', 'x', 'W'); c.pts('K', (4, 9), (6, 9))   # どくろ
        c.line(5, 3, 6, 1, 'f')   # 導火線
        c.pts('Y' if on else 'o', (7, 0)); c.pts('2', (6, 0) if not on else (8, 0))
        if on: c.pts('W', (7, 0)); c.pts('2', (6, 0), (8, 1))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True)))
T['barrel'] = barrel

def blade():
    # 短い鎖に半月の斧の刃（振れる）
    c = C(10, 16)
    c.part(lambda t: t.rect(3, 0, 6, 1, 'X'), 'X', 'N', 'x')
    for y in range(2, 8): c.px(4 if y % 2 else 5, y, 'x' if y % 2 else 'X')
    c.part(lambda t: t.rect(4, 7, 5, 10, 'l'), 'l', 'L', 't')
    def bl(t):
        t.ell(4.5, 12, 4.5, 3.5, 'm')
        for x in range(t.w):
            for y in range(t.h):
                if y < 10: t.px(x, y, '.') if t.get(x, y) == 'm' else None
    c.part(bl, 'm', 'n', 'W', 'x')
    c.part(lambda t: t.rect(4, 9, 5, 11, 'N'), 'N', 'K', 'n')
    c.pts('r', (2, 15), (6, 15)); c.pts('W', (1, 13))
    r = c.rows()
    return dict(t=fin(r), i=icon(r))
T['blade'] = blade

def spikewall():
    # 石の壁板の両側に鉄のとげ（壁にかかって突き出る）
    c = C(12, 14)
    c.part(lambda t: t.rect(3, 0, 8, 13, 'X'), 'X', 'N', 'x', 'n')
    for y in (4, 9): c.rect(3, y, 8, y, 'N')
    c.pts('n', (5, 2), (6, 7), (4, 11))
    for y in (1, 4, 7, 10, 12):
        c.pts('w', (2, y), (9, y)); c.pts('m', (1, y), (10, y)); c.pts('W', (0, y), (11, y))
    c.pts('r', (0, 7), (11, 4))
    r = c.rows()
    return dict(t=fin(r), i=icon(r))
T['spikewall'] = spikewall

def darkness():
    # 床にしみ出る黒い霧。奥で目が光る（発動中は霧が広がり目が赤く光る）
    def draw(on):
        c = C(20, 7)
        c.part(lambda t: t.ell(9.5, 4, 9 if on else 7, 2, 'U'), 'U', 'K', 'u')
        c.part(lambda t: t.ell(9.5, 4, 5, 1, 'K'), 'K', '#', 'U')
        for x, y in ([(3, 1), (16, 2), (8, 0), (12, 1)] if on else [(6, 2), (13, 2)]): c.part(lambda t, x=x, y=y: t.ell(x, y, 1, 1, 'u'), 'u', 'U', 'p')
        e = 'R' if on else 'q'
        c.pts(e, (7, 4), (12, 4)); 
        if on: c.pts('W', (7, 4), (12, 4)); c.pts('r', (6, 4), (13, 4))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True)))
T['darkness'] = darkness

def flower():
    # 大きな紫の眠りの花。花粉が舞う（発動中は花粉の雲）
    def draw(on):
        c = C(13, 12)
        c.line(6, 6, 6, 11, 'g'); c.part(lambda t: (t.ell(3, 9, 2, 1, 'g'), t.ell(10, 8, 2, 1, 'g')), 'g', 'z', 'G')
        for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2), (-2, -2), (2, -2), (-2, 2), (2, 2)]:
            pass
        c.part(lambda t: (t.ell(4, 4, 2, 2, 'P'), t.ell(8, 4, 2, 2, 'P'), t.ell(6, 2, 2, 2, 'P'), t.ell(6, 6, 2, 1, 'P')), 'P', 'p', '9', 'u')
        c.part(lambda t: t.ell(6, 4, 1, 1, 'y'), 'y', 'o', 'Y')
        c.rect(1, 11, 11, 11, 'z')
        if on: c.pts('Y', (1, 0), (11, 1), (12, 4), (0, 3)); c.pts('y', (3, 0), (10, 0))
        else: c.pts('y', (11, 2))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), dy=2))
T['flower'] = flower

def vine():
    # 赤い実をつけた吸血の蔦。口のような袋が開く
    c = C(14, 11)
    c.part(lambda t: (t.line(3, 10, 3, 5, 'g', 2), t.line(4, 5, 6, 3, 'g'), t.line(10, 10, 10, 6, 'g', 2), t.line(10, 6, 8, 4, 'g')), 'g', 'z', 'G')
    c.part(lambda t: t.ell(7, 3, 3, 2, 'q'), 'q', 'Q', 'r')   # 袋
    c.rect(5, 3, 9, 3, '#'); c.pts('w', (5, 2), (7, 2), (9, 2), (6, 4), (8, 4))   # 口と牙
    for x, y in [(1, 6), (12, 7)]: c.part(lambda t, x=x, y=y: t.ell(x, y, 1, 1, 'r'), 'r', 'q', 'R')   # 実
    c.part(lambda t: t.ell(6.5, 10, 5, 1, 'Z'), 'Z', 'H', 'z')
    r = c.rows()
    return dict(t=fin(r), i=icon(r, dy=3))
T['vine'] = vine

def acid():
    # 天井にはりついた酸の袋（苔のかたまり）から黄緑のしずく（発動中はしずくが増える）
    def draw(on):
        c = C(16, 9)
        c.part(lambda t: (t.ell(7.5, 1, 7, 2, 'i'), t.rect(0, 0, 15, 1, 'i')), 'i', 'I', 'a')
        c.part(lambda t: (t.ell(4, 3, 2, 1, 'D'), t.ell(10, 3, 3, 1, 'D')), 'D', 'd', 'Y')
        drops = [(3, 6), (7, 5), (11, 7), (13, 5), (5, 8)] if on else [(4, 5), (10, 6)]
        for x, y in drops: c.pts('D', (x, y - 1)); c.pts('d', (x, y))
        c.pts('I', (2, 1), (8, 2), (13, 1))
        return c.rows()
    return dict(t=fin(draw(False)), on=fin(draw(True)), i=icon(draw(True), dy=2, extra=lambda ic: ic.rect(3, 14, 12, 14, 'd')))
T['acid'] = acid

if __name__ == '__main__': show(T, sys.argv[1] if len(sys.argv) > 1 else 'a.png')
