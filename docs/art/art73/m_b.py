from lib73 import *
M = {}
def centipede():
    c = C()
    seg = [(2, 21), (5, 21), (8, 21), (11, 20), (13, 18), (14, 15), (15, 12), (16, 9)]
    import math
    # 脚（体の両側に、外へ向かって）
    for i, (x, y) in enumerate(seg):
        px_, py_ = seg[max(0, i - 1)]; nx_, ny_ = seg[min(len(seg) - 1, i + 1)]
        dx, dy = nx_ - px_, ny_ - py_; L = math.hypot(dx, dy) or 1; ox, oy = -dy / L, dx / L
        for sgn in (1, -1):
            x1, y1 = round(x + ox * 4 * sgn), round(y + oy * 4 * sgn)
            c.line(x, y, x1, y1, 'y'); c.px(x1, y1, 'O')
    for i, (x, y) in enumerate(seg):
        c.part(lambda t, x=x, y=y: t.ell(x, y, 2, 2, 'r'), 'r', 'q', 'R')
        c.px(x - 1, y - 1, 'R'); c.px(x - 1, y - 2, 'W') if i % 2 == 0 else None
    # 頭（大あご）
    c.part(lambda t: t.ell(18, 6, 3, 2, 'q'), 'q', 'Q', 'r')
    c.part(lambda t: (t.line(20, 8, 23, 9, 'y'), t.line(21, 4, 23, 4, 'y')), 'y', 'O', 'Y')
    c.pts('Y', (19, 5), (20, 6)); c.pts('W', (19, 5))
    c.line(17, 4, 14, 0, 'o'); c.line(19, 4, 21, 0, 'o'); c.pts('Y', (14, 0), (21, 0))
    c.pts('y', (0, 22), (0, 23))
    return c
M['centipede'] = centipede
def arachne():
    c = C()
    # 奥の脚（暗い）
    for L in [[(13, 15), (17, 8), (21, 23)], [(11, 15), (8, 9), (4, 23)]]:
        c.line(*L[0], *L[1], 'U'); c.line(*L[1], *L[2], 'U')
    # 腹（黄と黒のしま、赤い紋）
    c.part(lambda t: t.ell(6, 12, 5, 5, 'y'), 'y', 'o', 'Y')
    for y in (10, 13, 16): c.line(2, y, 10, y, 'K')
    c.pts('q', (2, 10), (10, 13), (2, 16)); c.pts('r', (6, 8), (5, 11), (7, 11)); c.pts('R', (6, 11))
    # 頭胸
    c.part(lambda t: t.ell(14, 16, 4, 3, 'p'), 'p', 'u', 'P')
    c.pts('r', (16, 14), (17, 15), (18, 16), (15, 15)); c.pts('W', (17, 14))
    c.part(lambda t: (t.line(18, 18, 19, 20, 'q'), t.line(17, 19, 17, 21, 'q')), 'q', 'Q')
    # 手前の脚（ひざが黄）
    for L in [[(16, 17), (20, 10), (23, 23)], [(13, 18), (15, 11), (16, 23)], [(12, 18), (10, 11), (9, 23)]]:
        c.line(*L[0], *L[1], 'P'); c.line(*L[1], *L[2], 'p')
        c.px(*L[1], 'y'); c.px(*L[2], 'u')
    # 糸
    c.line(6, 0, 6, 6, 'x')
    return c
M['arachne'] = arachne
def toadking():
    c = C()
    # 後ろ足
    c.part(lambda t: t.ell(5, 19, 4, 3, 'd'), 'd', 'z', 'D')
    # 胴
    c.part(lambda t: t.ell(11, 16, 9, 6, 'd'), 'd', 'z', 'D', 'd')
    c.part(lambda t: t.ell(14, 19, 6, 3, 'e'), 'e', 'f', 'E')   # 腹
    # 頭の口
    c.line(13, 15, 22, 14, 'Z'); c.pts('q', (20, 15), (21, 15)); c.pts('Z', (22, 15))
    # 目（出っぱり）
    c.part(lambda t: (t.ell(14, 10, 2, 2, 'd'), t.ell(19, 10, 2, 2, 'd')), 'd', 'z', 'D')
    c.pts('y', (15, 10), (20, 10)); c.pts('K', (15, 11), (20, 11)); c.pts('Y', (14, 9), (19, 9))
    # いぼ
    c.pts('D', (6, 13), (9, 12), (4, 16), (8, 16), (11, 13)); c.pts('z', (7, 14), (10, 14))
    # 前足
    c.part(lambda t: (t.rect(18, 19, 20, 22, 'd'), t.rect(18, 23, 22, 23, 'd')), 'd', 'z', 'D')
    c.part(lambda t: t.rect(1, 22, 6, 23, 'd'), 'd', 'z', 'D')
    # 冠
    c.part(lambda t: (t.rect(15, 5, 19, 7, 'y'), t.pts('y', (15, 4), (17, 3), (19, 4))), 'y', 'o', 'Y')
    c.pts('r', (17, 6)); c.pts('B', (15, 6), (19, 6)); c.pts('W', (17, 3))
    # 毒の泡
    c.pts('P', (23, 12)); c.pts('p', (22, 11))
    return c
M['toadking'] = toadking
def dullahan():
    c = C()
    # 大剣（右手）
    c.part(lambda t: t.rect(19, 1, 20, 15, 'x'), 'x', 'X', 'W')
    c.part(lambda t: t.rect(17, 15, 22, 16, 'y'), 'y', 'O', 'Y')
    c.part(lambda t: t.rect(19, 17, 20, 19, 'l'), 'l', 'L')
    # マント
    c.part(lambda t: t.poly('q', [(5, 6), (12, 6), (13, 21), (3, 23)]), 'q', 'Q', 'r')
    # 脚
    c.part(lambda t: (t.rect(8, 17, 9, 22, 'n'), t.rect(12, 17, 13, 22, 'n')), 'n', 'N', 'm')
    c.part(lambda t: (t.rect(7, 23, 10, 23, 'N'), t.rect(12, 23, 15, 23, 'N')), 'N', 'V')
    # 胴の鎧
    c.part(lambda t: (t.rect(7, 7, 15, 16, 'n'), t.ell(6, 8, 2, 2, 'n'), t.ell(16, 8, 2, 2, 'n')), 'n', 'N', 'm')
    c.pts('B', (10, 10), (11, 11), (12, 10)); c.line(8, 14, 14, 14, 'y')
    # 首から立つ青い炎（頭がない）
    c.part(lambda t: (t.ell(11, 5, 2, 2, 'B'), t.pts('B', (10, 2), (12, 1), (11, 3))), 'B', 'b', 'C')
    c.pts('W', (11, 5))
    # 右腕（剣を持つ）
    c.part(lambda t: t.rect(16, 10, 18, 15, 'n'), 'n', 'N', 'm')
    # 左腕にかかえた兜（自分の頭）
    c.part(lambda t: t.ell(4, 13, 3, 3, 'n'), 'n', 'N', 'm')
    c.line(2, 13, 6, 13, 'K'); c.pts('B', (3, 13), (5, 13)); c.pts('r', (4, 9), (4, 10))
    c.part(lambda t: t.rect(5, 11, 8, 13, 'N'), 'N', 'V')
    return c
M['dullahan'] = dullahan
def puppetmaster():
    c = C()
    # 操り木（十字）と糸
    c.part(lambda t: (t.rect(14, 2, 22, 2, 't'), t.rect(18, 0, 18, 5, 't')), 't', 'l', 'T')
    for x in (14, 22): c.line(x, 3, x, 13, 'x')
    c.line(18, 6, 18, 12, 'x')
    # 小さな人形（右下）
    c.part(lambda t: t.rect(15, 15, 21, 20, 'r'), 'r', 'q', 'R')
    c.part(lambda t: t.ell(18, 13, 2, 2, 'w'), 'w', 'x', 'W')
    c.pts('K', (17, 13), (19, 13)); c.pts('r', (18, 14))
    c.pts('t', (14, 14), (22, 14), (16, 21), (20, 21), (16, 22), (20, 22)); c.pts('y', (18, 16), (18, 18))
    # 本体：浮かぶ道化の王
    c.part(lambda t: t.poly('p', [(3, 9), (11, 9), (13, 20), (1, 20)]), 'p', 'u', 'P')
    c.part(lambda t: t.poly('y', [(7, 9), (11, 9), (12, 20), (7, 20)]), 'y', 'o', 'Y')
    for y in (11, 14, 17): c.pts('Q', (5, y), (9, y)); c.pts('2', (9, y))
    c.part(lambda t: t.ell(7, 6, 3, 3, 'W'), 'W', 'x', 'W')   # 仮面
    c.pts('K', (6, 6), (8, 6)); c.pts('r', (6, 8), (7, 8), (8, 8)); c.pts('B', (6, 5), (8, 5))
    # 帽子（2つにわかれ鈴）
    c.part(lambda t: (t.poly('p', [(4, 4), (1, 0), (7, 3)]), t.poly('y', [(7, 3), (13, 0), (10, 4)])), 'p', 'u', 'P')
    c.pts('Y', (1, 0), (13, 0)); c.pts('y', (8, 3), (9, 3), (10, 2), (11, 1))
    # 腕（糸を操る）
    c.part(lambda t: t.line(11, 11, 14, 4, 'p', 2), 'p', 'u', 'P'); c.pts('W', (14, 3), (15, 3))
    # すその炎のような影
    c.pts('u', (2, 21), (4, 22), (6, 21), (8, 22), (10, 21), (12, 21))
    return c
M['puppetmaster'] = puppetmaster
def firegiant():
    c = C()
    # 炎の髪とひげ
    c.part(lambda t: (t.ell(12, 5, 6, 4, 'o'), t.pts('o', (7, 1), (10, 0), (14, 0), (17, 1), (12, 0))), 'o', '3', 'y')
    c.pts('Y', (10, 2), (12, 1), (14, 2)); c.pts('y', (9, 3), (15, 3))
    # 体（黒い岩と溶岩のひび）
    c.part(lambda t: (t.rect(5, 9, 18, 18, 'l'), t.ell(4, 10, 3, 2, 'l'), t.ell(19, 10, 3, 2, 'l')), 'l', 'L', 't')
    c.part(lambda t: t.ell(12, 6, 3, 3, 'l'), 'l', 'L', 't')   # 顔
    c.pts('Y', (11, 6), (14, 6)); c.pts('o', (11, 7), (14, 7))
    c.part(lambda t: t.poly('o', [(9, 8), (16, 8), (15, 12), (12, 14), (10, 12)]), 'o', '3', 'y')   # ひげの炎
    for p in [(7, 11), (8, 12), (8, 13), (16, 12), (15, 13), (16, 14), (11, 16), (12, 15), (13, 16)]: c.px(*p, 'o')
    c.pts('y', (8, 12), (15, 13), (12, 15))
    # 腕
    c.part(lambda t: (t.rect(1, 11, 3, 18, 'l'), t.rect(20, 11, 22, 18, 'l')), 'l', 'L', 't')
    c.pts('o', (2, 14), (21, 15))
    # こぶし
    c.part(lambda t: (t.ell(2, 19, 2, 2, 'l'), t.ell(21, 19, 2, 2, 'l')), 'l', 'L', 't')
    # 腰と脚
    c.part(lambda t: t.rect(6, 18, 17, 19, 'q'), 'q', 'Q', 'r')
    c.part(lambda t: (t.rect(6, 20, 10, 23, 'l'), t.rect(13, 20, 17, 23, 'l')), 'l', 'L', 't')
    c.pts('o', (8, 21), (15, 22))
    return c
M['firegiant'] = firegiant
if __name__ == '__main__':
    items = [(k, [fin(f().rows()), fin(bob(f().rows(), 18))]) for k, f in M.items()]
    sheet(items, 'pb.png')
