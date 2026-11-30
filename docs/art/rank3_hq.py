"""★★★モンスター 高品質版（24×24を直接描く。座標は24マス）"""
import json, sys, math
from mlib import Canvas, grid, ungrid, put, reoutline, compose

W = H = 24

def cv():
    return Canvas(W, H)

def P(g, pts, ch, only=None):
    put(g, pts, ch, only)

def hline(g, x0, x1, y, ch, only=None):
    put(g, [(x, y) for x in range(x0, x1 + 1)], ch, only)

def vline(g, x, y0, y1, ch, only=None):
    put(g, [(x, y) for y in range(y0, y1 + 1)], ch, only)

def bottom(rows):
    ys = [y for y, r in enumerate(rows) if r.strip('.')]
    d = H - 1 - ys[-1]
    if d <= 0: return rows
    return ['.' * W] * d + rows[:H - d]

def fin(g, re=False):
    rows = ungrid(g)
    if re: rows = reoutline(rows)
    return bottom(rows)

# =====================================================================
def dragonking(f=0):
    c = cv()
    up = -2 if f else 0
    # 翼（奥）：肩から左右上へ。膜は紫、骨は赤
    for s in (1, -1):
        X = lambda x: 12 + s * (x - 12)
        c.poly([(X(9), 10), (X(4), 5 + up), (X(1), 1 + up), (X(0.4), 6 + up), (X(0.6), 11 + up * .5), (X(2.4), 10.4), (X(3.4), 14), (X(6), 12.6), (X(8.6), 14.4)], 'purple')
    # 尾（右後ろから左下へ）
    c.poly([(16, 19), (20.6, 20.6), (22.8, 18.4), (23.6, 20.4), (21.4, 23), (16, 22.4)], 'red')
    # 脚
    c.ellipse(8, 20.6, 2.8, 2.6, 'red'); c.ellipse(16, 20.6, 2.8, 2.6, 'red')
    # 胴
    c.ellipse(12, 15.6, 5.6, 5.8, 'red')
    c.ellipse(12, 16.4, 3.2, 4.6, 'gold')
    # 腕（前に構える）
    c.poly([(7, 13), (4.4, 15.4), (5, 17.6), (7.6, 16.4)], 'red')
    c.poly([(17, 13), (19.6, 15.4), (19, 17.6), (16.4, 16.4)], 'red')
    # 首と頭
    c.ellipse(12, 10.4, 3.4, 2.6, 'red')
    c.ellipse(12, 6.6, 4.6, 3.8, 'red')
    c.ellipse(12, 9.4, 3.0, 2.0, 'red')            # 鼻先
    # 角（後ろへ曲がる）
    c.poly([(9.0, 4.8), (7.4, 3.0), (5.4, 0.2), (6.6, 3.4), (8.0, 5.4)], 'bone')
    c.poly([(15.0, 4.8), (16.6, 3.0), (18.6, 0.2), (17.4, 3.4), (16.0, 5.4)], 'bone')
    # 王冠
    c.poly([(9.8, 3.8), (9.8, 1.2), (10.9, 2.3), (12, 0.2), (13.1, 2.3), (14.2, 1.2), (14.2, 3.8)], 'gold')
    g = grid(c.render(sep={('purple', 'red'), ('gold', 'red'), ('bone', 'red'), ('red', 'gold')}))
    # 翼の骨
    for s in (1, -1):
        X = lambda x: int(round(12 + s * (x - 12) - (0.5 if s < 0 else 0)))
        for (x, y) in [(8, 10), (7, 9), (6, 8), (5, 7), (4, 6 + up), (3, 5 + up), (2, 4 + up), (2, 3 + up)]:
            P(g, [(X(x), y)], 'q', only='PpuU')
        for (x, y) in [(5, 9), (4, 10), (3, 11)]:
            P(g, [(X(x), y)], 'q', only='PpuU')
    # 目（黄色に縦長の瞳）と眉
    for ex in (9, 14):
        P(g, [(ex, 6), (ex + 1, 6), (ex, 7), (ex + 1, 7)], 'Y')
        P(g, [(ex + (1 if ex < 12 else 0), 6), (ex + (1 if ex < 12 else 0), 7)], 'K')
        P(g, [(ex - (0 if ex < 12 else -1), 5), (ex + 1 - (0 if ex < 12 else -1), 5)], 'Q')
    # 鼻の穴
    P(g, [(11, 9), (13, 9)], 'Q')
    # 口と牙／炎
    if f:
        hline(g, 10, 14, 11, 'Q'); hline(g, 11, 13, 12, '2'); P(g, [(12, 12)], '1')
        P(g, [(10, 11), (14, 11)], 'W'); P(g, [(10, 12), (14, 12)], 'Q')
    else:
        hline(g, 10, 14, 11, 'Q')
        P(g, [(10, 12), (14, 12)], 'W')
    # 王冠の宝石
    P(g, [(12, 2)], 'R'); P(g, [(10, 3), (14, 3)], 'B')
    # 腹のうろこの段
    for y in (13, 15, 17, 19):
        hline(g, 9, 15, y, 'o', only='Yy')
    # 爪
    P(g, [(4, 16), (5, 17), (19, 16), (18, 17)], 'W')
    P(g, [(6, 23), (8, 23), (10, 23), (14, 23), (16, 23), (18, 23)], 'W', only='RrqQ')
    # 胴のうろこ
    for (x, y) in [(7, 12), (16, 12), (7, 18), (17, 18), (6, 15)]:
        P(g, [(x, y)], 'q', only='Rr')
    return fin(g)

def phoenix(f=0):
    c = cv()
    # 尾：ひとつながりの炎の尾（先が分かれる）
    tail = [(9.4, 11.8), (4.6, 9.6), (0.4, 8.6), (2.8, 11.0), (0.2, 12.8), (3.2, 13.8), (0.4, 16.2), (3.6, 16.4),
            (1.6, 19.6), (5.6, 17.8), (4.6, 21.6), (8.2, 17.2), (10.6, 15.2)]
    c.poly(tail, 'orange')
    # 翼：大きな一枚（ふちが羽根の先でぎざぎざ）
    if f == 0:
        wing = [(10.0, 12.4), (6.2, 4.0), (7.8, 5.0), (8.2, 1.6), (10.0, 3.8), (11.2, 0.4), (12.8, 3.2), (14.4, 0.6),
                (15.0, 4.0), (16.4, 2.8), (15.8, 8.4), (14.6, 12.0)]
        tips = [(6, 4), (8, 2), (11, 1), (14, 1), (16, 3)]
        base = (12.4, 11.4)
    else:
        wing = [(10.0, 12.8), (6.2, 20.6), (7.8, 19.8), (8.2, 23.4), (10.0, 21.0), (11.2, 23.8), (12.8, 21.4), (14.4, 23.6),
                (15.0, 20.4), (16.4, 21.4), (15.8, 16.0), (14.6, 13.2)]
        tips = [(6, 20), (8, 22), (11, 23), (14, 23), (16, 21)]
        base = (12.4, 13.6)
    c.poly(wing, 'orange')
    # 体・首・頭
    c.ellipse(12.0, 13.0, 4.2, 3.0, 'red')
    c.ellipse(14.0, 14.0, 2.4, 1.8, 'gold')
    c.poly([(13.8, 11.6), (15.4, 8.8), (18.0, 10.4), (16.0, 13.4)], 'red')
    c.ellipse(17.0, 9.4, 2.4, 2.2, 'red')
    c.poly([(18.8, 8.8), (22.4, 9.8), (18.8, 10.8)], 'gold')
    c.poly([(15.4, 8.2), (13.0, 4.0), (16.2, 6.8)], 'fire')
    c.poly([(16.4, 7.6), (16.0, 2.8), (17.4, 6.6)], 'fire')
    c.poly([(17.4, 7.8), (19.2, 4.0), (18.4, 8.2)], 'fire')
    c.ellipse(base[0], base[1], 2.6, 1.8, 'red')                 # 翼のつけね（雨覆い）
    c.rect(10, 16, 10, 17, 'gold'); c.rect(13, 16, 13, 17, 'gold')
    c.flat.add('fire')
    g = grid(c.render(sep={('gold', 'red'), ('orange', 'red'), ('fire', 'red'), ('red', 'orange')}))
    # 翼と尾を、つけねの赤→橙→黄→先の白っぽい黄のグラデーションで塗り直す
    def grad(cx, cy, d1, d2, d3):
        for y in range(H):
            for x in range(W):
                if g[y][x] in 'yoOL':
                    d = math.hypot(x + .5 - cx, y + .5 - cy)
                    g[y][x] = 'r' if d < d1 else '3' if d < d2 else '2' if d < d3 else '1'
    grad(base[0], base[1], 3.0, 6.0, 9.0)
    grad(10.0, 13.6, 2.5, 5.5, 8.5)
    # 羽根のすじ（つけねから先へ、一段暗い色で）
    for (tx, ty) in tips:
        bx, by = base
        for i in range(3, 9):
            x = int(round(bx + (tx - bx) * i / 9)); y = int(round(by + (ty - by) * i / 9))
            P(g, [(x, y)], {'2': '3', '3': 'q', '1': '2', 'r': 'q'}.get(g[y][x], g[y][x]))
    for (x, y) in [(3, 10), (2, 13), (2, 16), (4, 18), (5, 12), (6, 15)]:
        P(g, [(x, y)], {'2': '3', '3': 'q', '1': '2'}.get(g[y][x], g[y][x]))
    # 目
    P(g, [(17, 9), (18, 9)], 'Y'); P(g, [(18, 9)], 'K'); P(g, [(17, 8)], 'q', only='Rr')
    P(g, [(20, 10), (21, 10)], 'o', only='Yy')
    P(g, [(14, 6), (16, 4), (18, 5)], '1', only='234')
    P(g, [(10, 18), (13, 18)], 'o')
    for (x, y) in [(10, 12), (12, 11), (11, 14)]:
        P(g, [(x, y)], 'y', only='Rr')
    return fin(g, re=True)

from px2 import RAMPS
RAMPS['dark2'] = RAMPS['dark']; RAMPS['teal2'] = RAMPS['teal']; RAMPS['red2'] = RAMPS['red']

RAMPS['black'] = ('u', 'U', 'V', 'K'); RAMPS['black2'] = ('u', 'U', 'V', 'K')

def nightmare(f=0):
    c = cv()
    t = 1 if f else 0
    # 尾（炎）
    c.poly([(5.0, 9.6), (1.6, 6.0 - t), (2.2, 8.8), (0.2, 10.6), (2.0, 11.8), (0.6, 15.4 + t), (3.8, 13.0), (5.4, 12.0)], 'purple')
    # 脚：奥の2本 → 胴 → 手前の2本
    if f == 0:
        far = [[(7.8, 13), (8.6, 17), (8.0, 21.4)], [(16.6, 13), (17.2, 17), (16.8, 21.4)]]
        near = [[(5.0, 13), (4.4, 17), (5.0, 21.4)], [(14.6, 13), (14.2, 17), (14.6, 21.4)]]
    else:
        far = [[(7.8, 13), (9.8, 16.6), (10.4, 20.6)], [(16.6, 12.6), (19.8, 14.4), (21.0, 12.8)]]
        near = [[(5.0, 13), (3.0, 16.6), (2.4, 20.6)], [(14.6, 12.8), (17.8, 15.6), (19.0, 14.0)]]
    for leg in far:
        for a2, b2 in zip(leg, leg[1:]):
            c.line(a2[0], a2[1], b2[0], b2[1], 'black2', width=2)
    c.ellipse(6.2, 11.0, 3.2, 3.2, 'black')
    c.ellipse(11.0, 11.4, 5.8, 2.8, 'black')
    c.ellipse(15.8, 10.8, 2.6, 3.0, 'black')
    for leg in near:
        for a2, b2 in zip(leg, leg[1:]):
            c.line(a2[0], a2[1], b2[0], b2[1], 'black', width=2)
    # 首（弓なり）と頭
    c.poly([(14.2, 10.6), (15.6, 6.4), (17.4, 3.6), (19.8, 3.4), (19.0, 7.0), (18.4, 10.8)], 'black')
    c.poly([(17.6, 3.2), (20.4, 2.0), (22.6, 4.6), (23.8, 7.6), (22.8, 9.2), (20.6, 8.6), (19.0, 6.4)], 'black')
    c.poly([(18.4, 2.8), (18.6, 0.4), (19.8, 2.4)], 'black')
    # たてがみ（炎）
    c.poly([(19.4, 2.6), (17.4, -0.4), (16.8, 2.2), (14.4, 0.4), (14.6, 3.6), (11.6, 3.0), (13.6, 5.8), (10.8, 7.0), (13.4, 8.2),
            (11.4, 10.6), (14.6, 9.8), (16.4, 6.2), (18.4, 4.0)], 'purple')
    c.flat.add('purple')
    g = grid(c.render(sep={('black', 'purple'), ('black2', 'black'), ('black', 'black2')}))
    for y in range(H):
        for x in range(W):
            if g[y][x] == 'p':
                nb = [g[y + dy][x + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + dx < W and 0 <= y + dy < H]
                if '#' in nb: g[y][x] = 'P'
    for (x, y) in [(17, 0), (14, 1), (12, 3), (11, 7), (2, 7), (1, 11), (1, 14)]:
        P(g, [(x, y)], 'W', only='Pp')
    for (x, y) in [(15, 4), (13, 6), (14, 8), (2, 10)]:
        P(g, [(x, y)], 'u', only='Pp')
    # 上の縁にだけ薄い光（暗い背景から形を浮かせる）
    for y in range(1, H):
        for x in range(W):
            if g[y][x] in 'UV' and g[y - 1][x] == '#': g[y][x] = 'u'
    # 頭は手で整える（目・鼻先・あご）
    head = ['u....', 'uu...', 'RYu..', 'UUuu.', 'UUUuu', 'UUUUu', 'VUUKU', '.VVV.', '.....']
    for i, row in enumerate(head):
        for j, ch in enumerate(row):
            g[2 + i][19 + j] = ch
    for y in range(2, 11):
        for x in range(19, 24):
            if g[y][x] == '#': g[y][x] = '.'
    # 筋肉の光
    for (x, y) in [(5, 9), (6, 9), (10, 9), (11, 9), (12, 9), (16, 8), (17, 5), (21, 5)]:
        P(g, [(x, y)], 'u', only='UV')
    # ひづめの炎
    feet = [(4, 21), (5, 21), (14, 21), (15, 21), (8, 21), (17, 21)] if f == 0 else [(2, 20), (3, 20), (10, 20), (11, 20), (19, 14), (21, 12)]
    P(g, feet, 'P', only='uUVK')
    return fin(g, re=True)

def basilisk(f=0):
    c = cv()
    up = -1 if f else 0
    # しっぽの先（左で巻き上がる）
    c.poly([(3.0, 20.0), (0.4, 16.4), (1.0, 14.0), (2.4, 16.6), (4.8, 18.4)], 'dark2')
    # とぐろ：下段（太い）・上段
    c.poly([(2.6, 21.0), (4.0, 18.6), (19.0, 18.6), (21.0, 20.6), (19.6, 23.6), (4.0, 23.6)], 'dark')
    c.poly([(4.6, 17.8), (6.0, 15.2), (15.6, 15.2), (17.4, 17.6), (16.2, 19.6), (5.4, 19.6)], 'dark2')
    # 太い首（S字）
    c.poly([(11.0, 16.4), (12.6, 12.4), (14.6, 9.8 + up), (19.4, 9.6 + up), (18.6, 12.8), (17.4, 17.4)], 'dark')
    # 大きな頭と口先
    # 扇のようなとさか（王冠）…頭の後ろ上
    c.poly([(15.2, 7.0 + up), (12.4, 3.8 + up), (15.2, 4.4 + up), (14.8, 1.2 + up), (16.8, 3.6 + up), (17.6, 0.2 + up),
            (18.8, 3.4 + up), (20.4, 1.4 + up), (20.0, 5.2 + up), (17.6, 5.6 + up)], 'gold')
    c.ellipse(18.4, 8.2 + up, 3.6, 3.0, 'dark')
    c.poly([(19.8, 6.4 + up), (23.8, 7.6 + up), (23.8, 10.8 + up), (19.8, 11.2 + up)], 'dark')
    g = grid(c.render(sep={('gold', 'dark'), ('dark2', 'dark'), ('dark', 'dark2')}))
    # 胴の上の縁に光、うろこのひし形もよう
    for y in range(1, H):
        for x in range(W):
            if g[y][x] in 'uU' and g[y - 1][x] == '#': g[y][x] = 'p'
    for y in range(H):
        for x in range(W):
            if g[y][x] == 'u' and (x + 2 * y) % 4 == 0 and c.mat[y][x] in ('dark', 'dark2'): g[y][x] = 'U'
    # 腹のうろこ（明るい帯）
    for x in range(4, 20):
        P(g, [(x, 22)], 'f' if x % 2 else 'e', only='puUV')
    for x in range(6, 16):
        P(g, [(x, 18)], 'f' if x % 2 else 'e', only='puUV')
    for (x, y) in [(16, 16), (16, 15), (17, 14), (17, 13), (18, 12), (18, 11)]:
        P(g, [(x, y)], 'e', only='puUV')
    # 目（にらむ黄色）・眉
    ey = 7 + up
    P(g, [(19, ey), (20, ey), (19, ey + 1), (20, ey + 1)], 'Y'); P(g, [(20, ey), (20, ey + 1)], 'Q')
    P(g, [(19, ey - 1), (20, ey - 1), (21, ey - 1)], 'V')
    # 口・牙・舌
    my = 10 + up
    if f:
        for x in range(20, 24): P(g, [(x, my)], 'Q')
        P(g, [(21, my - 1), (23, my - 1)], 'W'); P(g, [(22, my + 1)], 'W'); P(g, [(23, my + 1)], 'r')
    else:
        for x in range(20, 24): P(g, [(x, my)], 'V', only='puU')
        P(g, [(21, my + 1), (23, my + 1)], 'W', only='puUV')
    P(g, [(23, 8 + up)], 'K', only='puU')
    # とさかの宝石と筋
    P(g, [(17, 3 + up)], 'R', only='YyoO'); P(g, [(14, 4 + up), (20, 3 + up)], 'r', only='YyoO')
    for (x, y) in [(15, 6), (17, 5), (19, 5)]:
        P(g, [(x, y + up)], 'o', only='Yy')
    return fin(g, re=True)

def hydra(f=0):
    c = cv()
    sw = 1 if f else 0
    # しっぽ・脚・胴（小さめにして首を見せる）
    c.poly([(15.6, 19.4), (21.0, 18.6), (23.6, 20.4), (17.4, 22.6)], 'teal')
    c.ellipse(7.8, 21.8, 2.2, 1.8, 'teal2'); c.ellipse(14.2, 21.8, 2.2, 1.8, 'teal2')
    c.ellipse(11.0, 19.2, 6.0, 3.4, 'teal')
    # 首：太さが先へ細くなる帯。左右は少し奥（teal2）
    def neck(pts, w0, w1, m):
        n = len(pts)
        left, right = [], []
        for i, (x, y) in enumerate(pts):
            w = w0 + (w1 - w0) * i / (n - 1)
            if i < n - 1: dx, dy = pts[i + 1][0] - x, pts[i + 1][1] - y
            else: dx, dy = x - pts[i - 1][0], y - pts[i - 1][1]
            L = math.hypot(dx, dy) or 1
            nx, ny = -dy / L, dx / L
            left.append((x + nx * w, y + ny * w)); right.append((x - nx * w, y - ny * w))
        c.poly(left + right[::-1], m)
    neck([(8.0, 18.0), (5.6, 14.0), (4.2 - sw, 9.6)], 1.8, 1.2, 'teal2')
    neck([(14.0, 18.0), (16.6, 14.0), (18.6 + sw, 9.6)], 1.8, 1.2, 'teal2')
    neck([(11.0, 17.0), (11.0, 12.0), (11.4, 7.0 + sw)], 1.9, 1.3, 'teal')
    heads = [(3.8 - sw, 7.8, -1), (11.4, 5.0 + sw, 1), (19.0 + sw, 7.8, 1)]
    for (hx, hy, d) in heads:
        c.ellipse(hx, hy, 2.6, 2.2, 'teal')
        c.poly([(hx + d * 1.2, hy - 1.2), (hx + d * 4.6, hy - 0.2), (hx + d * 4.6, hy + 1.6), (hx + d * 1.2, hy + 1.8)], 'teal')
        c.poly([(hx - d * 0.8, hy - 1.6), (hx - d * 3.0, hy - 3.6), (hx - d * 0.0, hy - 2.0)], 'bone')
    g = grid(c.render(sep={('teal2', 'teal'), ('bone', 'teal')}))
    for (i, (hx, hy, d)) in enumerate(heads):
        ex = int(math.floor(hx + d * 0.8)); ey = int(math.floor(hy - 0.6))
        P(g, [(ex, ey)], 'Y'); P(g, [(ex, ey + 1)], 'R')
        my = int(math.floor(hy + 0.9))
        xs = sorted([int(math.floor(hx + d * 1.6)), int(math.floor(hx + d * 4.2))])
        openm = (i == 1 and f) or (i != 1 and not f and i == 2) or (i == 0 and f)
        for x in range(xs[0], xs[1] + 1):
            P(g, [(x, my)], 'Q' if openm else 'V', only='ghHV')
        tip = xs[1] if d > 0 else xs[0]
        P(g, [(tip - d, my - 1 if openm else my + 1)], 'W', only='ghHV')
        if openm: P(g, [(tip - 2 * d, my + 1)], 'W', only='ghHV')
    # 首の腹側の明るいうろこ
    for (x, y) in [(6, 15), (5, 13), (5, 11), (10, 15), (10, 13), (10, 11), (10, 9), (16, 15), (17, 13), (17, 11)]:
        P(g, [(x, y)], 'G', only='ghH')
    # 胴のうろこ・腹
    for x in range(7, 16):
        P(g, [(x, 21)], 'e' if x % 2 else 'f', only='ghH')
    for (x, y) in [(7, 18), (10, 17), (13, 18), (9, 20), (12, 20), (19, 20)]:
        P(g, [(x, y)], 'G', only='ghH')
    P(g, [(6, 23), (9, 23), (13, 23), (16, 23)], 'W', only='ghHV')
    return fin(g, re=True)

def lich(f=0):
    c = cv()
    fl = 1 if f else 0
    # 杖（右）：骨の飾りと緑の炎
    c.rect(19, 4, 19, 23, 'wood')
    c.ellipse(19.2, 3.6, 1.8, 1.6, 'bone')
    c.poly([(19.0, 2.2), (17.6 - fl, -0.4), (19.4, 0.6), (20.6 + fl, -0.6), (20.6, 2.2)], 'slime')
    # ローブ（すそはぼろぼろ）
    c.poly([(7.0, 9.6), (16.0, 9.6), (18.0, 23.0), (15.8, 21.8 + fl), (13.6, 23.4), (11.2, 22.0), (8.8, 23.4 - fl), (6.6, 21.8), (4.6, 23.0)], 'purple')
    # 高い襟と肩
    c.poly([(5.0, 10.6), (4.6, 5.0), (7.6, 8.4), (15.6, 8.4), (18.6, 5.0), (18.2, 10.6), (16.6, 12.4), (6.6, 12.4)], 'dark')
    # 頭蓋骨と王冠
    c.ellipse(11.6, 7.6, 3.0, 3.0, 'bone')
    c.rect(10, 10, 13, 10, 'bone')
    c.poly([(8.6, 5.4), (8.8, 2.0), (10.0, 3.6), (11.6, 0.6), (13.2, 3.6), (14.4, 2.0), (14.6, 5.4)], 'gold')
    # 左手：魔法の玉／右手：杖
    c.ellipse(4.0, 13.6 - fl, 1.2, 1.2, 'bone')
    c.ellipse(3.6, 11.4 - fl, 1.6 + fl * .4, 1.6 + fl * .4, 'slime')
    c.ellipse(18.0, 12.6, 1.0, 1.0, 'bone')
    c.flat.add('slime')
    g = grid(c.render(sep={('gold', 'bone'), ('bone', 'dark'), ('dark', 'purple'), ('wood', 'purple'), ('purple', 'dark')}))
    # 目のくぼみ（緑に光る）・鼻・歯
    for ex in (10, 13):
        P(g, [(ex, 7), (ex, 8)], 'K'); P(g, [(ex, 7)], 'G')
    P(g, [(11, 9), (12, 9)], 'K')
    for x in range(10, 14):
        P(g, [(x, 10)], 'F' if x % 2 else 'e', only='Eef')
    # 王冠の宝石
    P(g, [(11, 2)], 'R', only='YyoO'); P(g, [(9, 4), (14, 4)], 'B', only='YyoO')
    # ローブの金の縁と帯
    for y in range(13, 23):
        P(g, [(11, y), (12, y)], 'Y' if y % 3 else 'y', only='PpuU')
    for x in range(7, 17):
        P(g, [(x, 15)], 'o', only='PpuU')
    P(g, [(11, 15), (12, 15)], 'R')
    # 魔法の光
    P(g, [(3, 10 - fl)], 'A'); P(g, [(19, 0)], 'A', only='aiI')
    P(g, [(4, 12 - fl), (2, 11 - fl)], 'W', only='aiIA') if f else None
    return fin(g, re=True)

def darkknight(f=0):
    c = cv()
    # マント（奥）
    c.poly([(5.6, 8.6), (14.0, 8.6), (13.6, 22.8), (10.6, 21.4), (7.6, 23.2), (4.4, 21.8), (2.0, 23.0), (3.0, 14.0)], 'red')
    # 剣（奥の手前に構える）
    if f == 0:
        blade = [(18.6, 15.6), (22.6, 1.4)]; guard = [(16.8, 14.6), (20.6, 16.6)]; hilt = (18.4, 17.0)
    else:
        blade = [(18.0, 13.4), (23.6, 4.6)]; guard = [(16.8, 11.8), (19.6, 14.6)]; hilt = (17.2, 14.6)
    # 脚
    c.rect(8, 18, 10, 22, 'dark2'); c.rect(12, 18, 14, 22, 'dark')
    c.rect(7, 22, 10, 23, 'dark2'); c.rect(12, 22, 15, 23, 'dark')
    # 胴
    c.poly([(6.6, 9.0), (15.4, 9.0), (14.6, 17.8), (7.4, 17.8)], 'dark')
    c.rect(7, 16, 15, 17, 'gold')
    # 腕
    c.poly([(15.0, 10.6), (17.4, 12.6), (18.8, 15.6), (17.0, 16.4), (14.6, 13.4)], 'dark2')
    c.poly([(7.0, 10.6), (4.6, 13.4), (5.0, 17.0), (6.8, 16.6), (8.0, 13.0)], 'dark2')
    # 肩当て
    c.ellipse(6.4, 9.6, 2.8, 2.0, 'dark'); c.ellipse(15.6, 9.6, 2.8, 2.0, 'dark')
    c.poly([(4.0, 8.8), (2.6, 6.6), (5.2, 8.0)], 'bone'); c.poly([(18.0, 8.8), (19.4, 6.6), (16.8, 8.0)], 'bone')
    # かぶとと角
    c.ellipse(11.0, 5.6, 3.2, 3.4, 'dark')
    c.poly([(8.6, 4.0), (5.8, 2.6), (5.2, -0.2), (7.6, 1.8), (9.6, 3.0)], 'bone')
    c.poly([(13.4, 4.0), (16.2, 2.6), (16.8, -0.2), (14.4, 1.8), (12.4, 3.0)], 'bone')
    g = grid(c.render(sep={('dark', 'red'), ('dark2', 'dark'), ('dark', 'dark2'), ('gold', 'dark'), ('bone', 'dark'), ('dark2', 'red')}))
    # 剣は最後に上から描く（白い刃・金のつば）
    def seg(a, b2, ch, w=1):
        n = int(max(abs(b2[0] - a[0]), abs(b2[1] - a[1]))) + 1
        for i in range(n + 1):
            t = i / max(1, n)
            x = int(round(a[0] + (b2[0] - a[0]) * t)); y = int(round(a[1] + (b2[1] - a[1]) * t))
            for dx in range(w):
                if 0 <= x + dx < W and 0 <= y < H: g[y][x + dx] = ch if dx == 0 else 'x'
    seg(blade[0], blade[1], 'W', 2)
    seg(guard[0], guard[1], 'Y')
    P(g, [(int(hilt[0]), int(hilt[1]))], 'l')
    # 面頬の赤い光
    for x in range(9, 14):
        P(g, [(x, 6)], 'K')
    P(g, [(10, 6), (12, 6)], 'R')
    P(g, [(11, 3), (11, 4)], 'p', only='uUV')
    # よろいの光と飾り
    for (x, y) in [(9, 10), (10, 11), (12, 10), (8, 13), (13, 13), (5, 9), (16, 9), (9, 19), (13, 19)]:
        P(g, [(x, y)], 'p', only='uUV')
    P(g, [(11, 16), (11, 17)], 'R', only='YyoO')
    return fin(g, re=True)

RAMPS['orange2'] = RAMPS['orange']; RAMPS['gray2'] = RAMPS['gray']

def titan(f=0):
    c = cv()
    # 大槌（肩にかつぐ → 振り上げる）
    if f == 0:
        c.line(17, 21, 21, 5, 'wood', width=1)
        c.poly([(17.6, 1.6), (23.8, 2.6), (23.4, 7.2), (17.2, 6.2)], 'gray')
    else:
        c.line(17, 14, 20, 3, 'wood', width=1)
        c.poly([(15.6, 0.6), (22.4, 0.6), (22.4, 4.4), (15.6, 4.4)], 'gray')
    # 脚・すね当て
    c.rect(7, 17, 9, 21, 'orange2'); c.rect(13, 17, 15, 21, 'orange2')
    c.rect(6, 20, 9, 23, 'gold'); c.rect(13, 20, 16, 23, 'gold')
    # 腰布
    c.poly([(6.6, 15.4), (15.6, 15.4), (16.6, 19.6), (5.6, 19.6)], 'red')
    # 胴（逆三角）
    c.poly([(3.6, 8.0), (18.4, 8.0), (16.0, 16.0), (6.0, 16.0)], 'orange')
    # 腕
    c.poly([(3.6, 8.4), (1.2, 10.6), (1.0, 16.0), (3.4, 16.4), (5.0, 11.6)], 'orange2')
    c.ellipse(2.2, 17.2, 1.8, 1.6, 'orange2')
    if f == 0:
        c.poly([(18.4, 8.4), (20.8, 10.2), (19.6, 14.6), (17.4, 14.2), (16.8, 10.6)], 'orange2')
        c.ellipse(18.6, 15.0, 1.8, 1.6, 'orange2')
    else:
        c.poly([(18.0, 8.4), (20.4, 6.4), (20.6, 3.2), (18.6, 3.0), (16.8, 6.6)], 'orange2')
        c.ellipse(19.6, 3.0, 1.8, 1.6, 'orange2')
    # 肩当て
    c.ellipse(4.0, 8.4, 2.6, 1.8, 'gold'); c.ellipse(18.0, 8.4, 2.6, 1.8, 'gold')
    # かぶと（顔の下半分が見える）ととさか
    c.ellipse(11.0, 5.0, 3.4, 3.4, 'orange')
    c.poly([(7.4, 5.2), (7.6, 2.0), (11.0, 0.6), (14.4, 2.0), (14.6, 5.2), (13.2, 5.6), (13.0, 4.0), (9.0, 4.0), (8.8, 5.6)], 'gold')
    c.poly([(8.0, 1.6), (9.6, -0.6), (14.0, -0.6), (15.6, 1.6), (14.0, 1.2), (9.6, 1.2)], 'red')
    g = grid(c.render(sep={('gold', 'orange'), ('red', 'gold'), ('orange2', 'orange'), ('orange', 'orange2'), ('red', 'orange'),
                           ('gold', 'orange2'), ('wood', 'orange'), ('gray', 'orange2'), ('orange2', 'gold')}))
    # 顔：光る目、ひげのあご
    P(g, [(9, 5), (10, 5), (12, 5), (13, 5)], 'K', only='yoOL')
    P(g, [(10, 5), (12, 5)], 'Y')
    P(g, [(10, 7), (11, 7), (12, 7)], 'L', only='yoOL')
    # 胸と腹の筋肉
    for (x, y) in [(8, 10), (9, 11), (13, 10), (12, 11), (10, 12), (11, 12), (10, 14), (11, 14)]:
        P(g, [(x, y)], 'O', only='yo')
    P(g, [(11, 10), (11, 11), (11, 13)], 'O', only='yo')
    # 腰布の金具・すね当ての線
    P(g, [(11, 16)], 'Y', only='RrqQ')
    for x in (7, 8, 14, 15):
        P(g, [(x, 21)], 'o', only='Yy')
    # 槌の頭のひび
    for (x, y) in ([(19, 4), (21, 5), (22, 4)] if f == 0 else [(17, 2), (19, 3), (21, 2)]):
        P(g, [(x, y)], 'N', only='mnN')
    return fin(g, re=True)

def crystalgolem(f=0):
    c = cv()
    a = -1 if f else 0
    # 脚
    c.rect(7, 18, 10, 22, 'gray2'); c.rect(13, 18, 16, 22, 'gray2')
    # 胴
    c.poly([(5.6, 8.4), (18.4, 8.4), (17.0, 18.6), (7.0, 18.6)], 'gray')
    # 腕（太い岩）とこぶし
    c.poly([(5.6, 9.0), (2.4, 10.4 + a), (1.4, 16.6 + a), (4.6, 17.0 + a), (6.8, 12.0)], 'gray2')
    c.poly([(18.4, 9.0), (21.6, 10.4 + a), (22.6, 16.6 + a), (19.4, 17.0 + a), (17.2, 12.0)], 'gray2')
    c.ellipse(3.0, 18.4 + a, 2.2, 2.0, 'gray'); c.ellipse(21.0, 18.4 + a, 2.2, 2.0, 'gray')
    # 頭（肩にうまる）
    c.ellipse(12.0, 6.6, 3.4, 3.0, 'gray')
    # 結晶（肩・背中・頭）
    crystals = [[(2.0, 9.6), (0.6, 4.0 + a), (2.8, 0.8 + a), (5.2, 3.6 + a), (5.4, 9.0)], [(6.0, 9.0), (6.0, 5.6), (7.8, 3.6), (9.2, 5.4), (8.8, 8.8)],
                [(22.0, 9.6), (23.4, 4.0 + a), (21.2, 0.8 + a), (18.8, 3.6 + a), (18.6, 9.0)], [(18.0, 9.0), (18.0, 5.6), (16.2, 3.6), (14.8, 5.4), (15.2, 8.8)],
                [(10.4, 4.6), (10.6, 1.6), (12.0, 0.0), (13.4, 1.6), (13.6, 4.6)]]
    for cr in crystals:
        c.poly(cr, 'blue')
    c.flat.add('blue')
    g = grid(c.render(sep={('gray', 'blue'), ('gray2', 'blue'), ('gray2', 'gray'), ('gray', 'gray2')}))
    # 結晶の面：左は明るい水色、中は青、右は暗い青、先は白
    cm = lambda x, y: 0 <= x < W and 0 <= y < H and c.mat[y][x] == 'blue'
    for y in range(H):
        for x in range(W):
            if cm(x, y) and g[y][x] != '#':
                g[y][x] = 'C' if not cm(x - 1, y) else ('v' if not cm(x + 1, y) else 'b')
                if not cm(x, y - 1): g[y][x] = 'W'
    # 目と胸の核（水色に光る）
    P(g, [(10, 6), (11, 6), (13, 6), (14, 6)], 'K', only='mnNV')
    P(g, [(10, 6), (14, 6)], 'C')
    for (x, y) in [(11, 12), (12, 11), (13, 12), (12, 13)]:
        P(g, [(x, y)], 'C')
    P(g, [(12, 12)], 'W')
    for (x, y) in [(11, 11), (13, 11), (11, 13), (13, 13)]:
        P(g, [(x, y)], 'b', only='mnNV')
    # 岩のひびと小さな結晶
    for (x, y) in [(8, 10), (9, 15), (15, 10), (16, 15), (3, 13 + a), (21, 13 + a), (8, 20), (15, 20)]:
        P(g, [(x, y)], 'N', only='mn')
    for (x, y) in [(2, 18 + a), (22, 17 + a), (9, 9), (15, 9)]:
        P(g, [(x, y)], 'C', only='mnNV')
    return fin(g, re=True)

def treant(f=0):
    c = cv()
    y = 1 if f else 0
    # 根の足
    c.poly([(7.6, 18.0), (3.0, 23.0), (6.6, 23.0), (9.4, 19.6)], 'wood')
    c.poly([(14.4, 18.0), (19.0, 23.0), (15.4, 23.0), (12.6, 19.6)], 'wood')
    c.poly([(10.0, 19.0), (10.6, 23.0), (12.0, 23.0), (12.4, 19.0)], 'wood')
    # 幹
    c.poly([(7.0, 9.0), (15.0, 9.0), (16.0, 19.6), (6.0, 19.6)], 'brown')
    # 枝の腕と小枝の指
    for s2 in (1, -1):
        X = lambda x: 11 + s2 * (x - 11)
        pts = [(X(7.0), 12.0), (X(3.6), 10.4 - y * s2), (X(1.2), 7.2 - y * s2)]
        for a2, b2 in zip(pts, pts[1:]):
            c.line(a2[0], a2[1], b2[0], b2[1], 'wood', width=2)
        c.line(X(1.4), 7.4 - y * s2, X(0.4), 5.4 - y * s2, 'wood'); c.line(X(1.6), 7.4 - y * s2, X(2.8), 5.2 - y * s2, 'wood')
        c.ellipse(X(1.6), 5.0 - y * s2, 1.8, 1.4, 'green')
    # 葉の冠（3つのかたまり）
    c.ellipse(11.0, 6.2, 7.4, 3.4, 'green')
    c.ellipse(6.6, 4.4, 3.0, 2.4, 'green'); c.ellipse(11.0, 3.6, 3.2, 2.4, 'green'); c.ellipse(15.4, 4.4, 3.0, 2.4, 'green')
    c.ellipse(5.6, 7.0, 3.4, 2.4, 'green'); c.ellipse(16.4, 7.0, 3.4, 2.4, 'green')
    g = grid(c.render(sep={('green', 'brown'), ('green', 'wood'), ('brown', 'wood'), ('wood', 'brown')}))
    # 葉の重なり：暗い房と明るい房
    for (x, yy) in [(6, 5), (7, 6), (10, 6), (11, 7), (14, 5), (15, 6), (8, 3), (13, 3), (4, 7), (17, 8), (9, 8), (12, 8)]:
        P(g, [(x, yy)], 'h', only='gG')
    for (x, yy) in [(5, 4), (6, 4), (9, 2), (10, 2), (12, 2), (15, 3), (3, 6), (7, 3)]:
        P(g, [(x, yy)], 'G', only='gh')
    for (x, yy) in [(8, 5), (14, 7), (11, 3), (4, 5) if not f else (5, 7)]:
        P(g, [(x, yy)], 'R', only='gGh')
    # 顔：重いまぶたの下で光る目、ぎざぎざの口
    for ex in (8, 13):
        P(g, [(ex, 11), (ex + 1, 11)], 'L'); P(g, [(ex, 12), (ex + 1, 12)], 'K'); P(g, [(ex + (1 if ex < 11 else 0), 12)], 'Y')
    for x in range(8, 15):
        P(g, [(x, 15)], 'K')
    for x in (9, 11, 13):
        P(g, [(x, 14)], 'K')
    P(g, [(10, 16), (12, 16)], 'K')
    # 樹皮のすじ・こぶ・苔
    for (x, yy) in [(7, 10), (7, 13), (8, 17), (14, 10), (15, 14), (13, 18), (11, 18), (10, 13)]:
        P(g, [(x, yy)], 'l', only='Tt')
    P(g, [(15, 12), (15, 13)], 'L', only='Ttl')
    for (x, yy) in [(7, 18), (6, 19), (14, 17)]:
        P(g, [(x, yy)], 'h', only='Ttl')
    return fin(g, re=True)

def basilisk2(f=0):
    """正面向き：王冠の模様のフードを広げ、とぐろの上から睨む"""
    c = cv()
    fl = 0.8 if f else 0
    up = -1 if f else 0
    # しっぽの先・とぐろ（奥→手前）
    c.poly([(3.0, 21.4), (0.4, 18.0), (1.2, 16.4), (2.6, 18.6), (4.6, 20.0)], 'dark2')
    c.ellipse(11.6, 18.0, 7.6, 2.4, 'dark2')
    c.ellipse(11.8, 21.2, 9.8, 2.6, 'dark')
    # 胴（とぐろから立ち上がる）
    c.poly([(9.4, 18.6), (9.6, 12.0), (14.4, 12.0), (14.6, 18.6)], 'dark2')
    # 大きく広げたフード：外は暗い紫、内は赤
    hood = [(12, 1.4 + up), (17.2 + fl, 2.8 + up), (20.8 + fl, 6.6), (20.6 + fl, 11.6), (16.6, 14.2), (12, 13.2), (7.4, 14.2), (3.4 - fl, 11.6), (3.2 - fl, 6.6), (6.8 - fl, 2.8 + up)]
    c.poly(hood, 'dark')
    inner = [(12, 3.0 + up), (16.6 + fl, 4.2 + up), (19.2 + fl, 7.2), (19.0 + fl, 11.0), (16.0, 12.8), (12, 12.0), (8.0, 12.8), (5.0 - fl, 11.0), (4.8 - fl, 7.2), (7.4 - fl, 4.2 + up)]
    c.poly(inner, 'red')
    g = grid(c.render(sep={('red', 'dark'), ('dark2', 'dark'), ('dark', 'dark2'), ('dark', 'red'), ('dark2', 'red')}))
    # フードの金の目玉もようと縁取り
    for (cx, cy) in [(6, 8), (17, 8)]:
        P(g, [(cx, cy - 1), (cx - 1, cy), (cx + 1, cy), (cx, cy + 1)], 'Y', only='RrqQ')
        P(g, [(cx, cy)], 'K', only='RrqQ')
    for (x, y) in [(6, 11), (7, 12), (17, 11), (16, 12), (5, 6), (18, 6)]:
        P(g, [(x, y)], 'o', only='RrqQ')
    for y in range(1, H):
        for x in range(W):
            if g[y][x] in 'uU' and g[y - 1][x] == '#': g[y][x] = 'p'
    # 頭と王冠（手描き）
    crown = ['Y.YY.Y', 'YRYYBY', 'oooooo']
    head = ['.pPPPPp.',
            'UUPppPUU',
            'pYKppKYu',
            'pUppppUu',
            '.pppppu.',
            '.pUppUu.',
            '..WuuW..' if not f else '..WQQW..',
            '........' if not f else '...rr...',
            '........' if not f else '..r..r..']
    hx, hy = 8, 5 + up
    for yy, row in enumerate(crown):
        for xx, ch in enumerate(row):
            if ch != '.': g[hy - 3 + yy][hx + 1 + xx] = ch
    mask = set()
    for yy, row in enumerate(head):
        for xx, ch in enumerate(row):
            if ch != '.':
                g[hy + yy][hx + xx] = ch; mask.add((hx + xx, hy + yy))
    # 頭のまわりを暗い赤で縁取って、フードから浮かせる
    for (x, y) in list(mask):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            X, Y = x + dx, y + dy
            if (X, Y) not in mask and 0 <= X < W and 0 <= Y < H and g[Y][X] in 'RrqQ': g[Y][X] = 'Q'
    # 胴の腹板（正面）・とぐろの腹と背のうろこ
    for y in range(13, 19):
        P(g, [(11, y), (12, y)], 'e' if y % 2 else 'f', only='puUV')
    for x in range(3, 21):
        P(g, [(x, 22)], 'f' if x % 2 else 'e', only='puUV')
    for y in range(14, H):
        for x in range(W):
            if g[y][x] == 'u' and (x + 2 * y) % 4 == 0: g[y][x] = 'U'
    return fin(g, re=True)

# ヒドラの頭（右向き、塗りだけ）。左向きは左右反転
HEAD_CLOSED = [
    'EE......',
    '.EGGg...',
    'hgYKggg.',
    'hggggggg',
    'hhHHHHHh',
    '.hgggh..',
]
HEAD_OPEN = [
    'EE......',
    '.EGGg...',
    'hgYKgggg',
    'hggggggW',
    'hhQQQQQ.',
    '.hgWgWg.',
]

def stamp(g, rows, x0, y0, flip=False):
    for yy, row in enumerate(rows):
        if flip: row = row[::-1]
        for xx, ch in enumerate(row):
            if ch != '.' and 0 <= x0 + xx < W and 0 <= y0 + yy < H:
                g[y0 + yy][x0 + xx] = ch

def hydra2(f=0):
    c = cv()
    sw = 1 if f else 0
    # しっぽ・胴
    c.poly([(16.6, 19.2), (21.6, 17.6), (23.6, 19.6), (18.0, 22.6)], 'teal')
    c.ellipse(11.4, 20.0, 7.6, 3.6, 'teal')
    # 首：太さが先へ細くなる帯
    def neck(pts, w0, w1, m):
        L, Rr = [], []
        n = len(pts)
        for i, (x, y) in enumerate(pts):
            w = w0 + (w1 - w0) * i / (n - 1)
            dx, dy = (pts[i + 1][0] - x, pts[i + 1][1] - y) if i < n - 1 else (x - pts[i - 1][0], y - pts[i - 1][1])
            d = math.hypot(dx, dy) or 1
            nx, ny = -dy / d, dx / d
            L.append((x + nx * w, y + ny * w)); Rr.append((x - nx * w, y - ny * w))
        c.poly(L + Rr[::-1], m)
        return pts
    nl = neck([(8.4, 19.0), (6.0, 15.0), (5.0, 11.4 + sw)], 2.0, 1.5, 'teal2')
    nr = neck([(15.0, 19.0), (17.6, 15.0), (18.4, 11.4 - sw)], 2.0, 1.5, 'teal2')
    nm = neck([(11.6, 18.0), (11.6, 12.0), (12.0, 7.6 - sw)], 2.1, 1.6, 'teal')
    # 前足
    c.ellipse(7.0, 22.2, 1.8, 1.4, 'teal'); c.ellipse(16.0, 22.2, 1.8, 1.4, 'teal')
    g = grid(c.render(sep={('teal2', 'teal'), ('teal', 'teal2')}))
    # 首の腹側に、途切れない明るい帯（内側）
    def belly(pts, side):
        for i in range(len(pts) - 1):
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
            for k in range(n + 1):
                t = k / n
                x = x0 + (x1 - x0) * t + side * 0.9; y = y0 + (y1 - y0) * t
                P(g, [(int(x), int(y))], 'y' if int(y) % 2 else 'Y', only='ghHV')
    belly(nl, 1); belly(nr, -1); belly(nm, 0)
    # 胴の腹
    for x in range(6, 18):
        P(g, [(x, 22)], 'y' if x % 2 else 'o', only='ghHV')
    # 背中のうろこ
    for (x, y) in [(5, 19), (8, 18), (15, 18), (18, 19), (10, 20), (13, 20)]:
        P(g, [(x, y)], 'G', only='gh')
    # 頭（手描き）を首の先に置く
    hl = HEAD_OPEN if f else HEAD_CLOSED
    hm = HEAD_OPEN if f else HEAD_CLOSED
    hr = HEAD_CLOSED if f else HEAD_OPEN
    stamp(g, hl, 0, 6 + sw, flip=True)     # 左の頭：左向き
    stamp(g, hm, 10, 2 - sw)               # 真ん中：右向き
    stamp(g, hr, 16, 6 - sw)               # 右：右向き
    # 爪
    P(g, [(5, 23), (7, 23), (15, 23), (17, 23)], 'W', only='ghHV')
    return fin(g, re=True)

REG = {'basilisk2': basilisk2, 'hydra2': hydra2, 'dragonking': dragonking, 'phoenix': phoenix, 'nightmare': nightmare, 'basilisk': basilisk, 'hydra': hydra, 'lich': lich, 'darkknight': darkknight, 'titan': titan, 'crystalgolem': crystalgolem, 'treant': treant}

if __name__ == '__main__':
    names = sys.argv[2:] or list(REG)
    S = {}
    for n in names:
        S['m_' + n + '0'] = REG[n](0); S['m_' + n + '1'] = REG[n](1)
    for k, v in S.items():
        assert len(v) == H and all(len(r) == W for r in v), (k, len(v), [len(r) for r in v])
    json.dump(S, open(sys.argv[1], 'w'))
