"""案内役「ピコ」v2：会話用の顔 48×48（表情4種）と、ちびピコ 16×16（2コマ）
形を重ねて塗る → 左上からの光で陰影 → 奥の素材は境目を暗く → 外側は黒縁 → 顔のパーツを手で描く
usage: python3 pico2.py out.json [preview.png]
"""
import json, math, sys

N = 48
# 追加の色（index.html の SP_PAL にも同じものを足す）
EXTRA = {'%': '#ffe4f0', '&': '#d2548c', '~': '#f7c49c', '^': '#f2b8ff', '*': '#ff8f9c', '=': '#9a5ad0', '+': '#ffeef4'}
PAL = {
    '#': '#1a1c2c', 'K': '#26203a', 'S': '#ffdcb4', 's': '#f0a878', 'k': '#c0705c',
    'M': '#f4f4f4', 'm': '#b4c4d8', 'n': '#7484a8', 'N': '#4a5278',
    'R': '#ff8a6a', 'r': '#e04850', 'q': '#a02c50', 'Q': '#5d275d',
    'P': '#c47ae0', 'p': '#8a48b8', 'u': '#5d275d', 'U': '#3a1a48', 'V': '#1f2350',
    'W': '#ffffff', 'w': '#e4e6f0', 'x': '#a8b0cc', 'X': '#6c7090',
    'Y': '#fff09a', 'y': '#ffcd75', 'o': '#ef9d47', 'C': '#f0ffff', 'c': '#b4ecf4', 'j': '#7ab0d4',
    '9': '#ffc0da', '0': '#f27aaa', **EXTRA,
}
# 素材 -> 光・基本・中間・影・最暗
RAMP = {
    'hair': ('9', '0', '0', '&', 'q'), 'hairB': ('0', '&', '&', 'q', 'Q'),
    'skin': ('S', 'S', 'S', '~', 's'), 'dress': ('P', '=', 'p', 'u', 'U'), 'white': ('W', 'w', 'w', 'x', 'X'),
    'red': ('R', 'r', 'r', 'q', 'Q'), 'horn': ('P', 'p', 'u', 'U', 'V'), 'wing': ('P', 'p', 'p', 'u', 'U'),
    'tail': ('P', 'p', 'p', 'u', 'U'), 'gold': ('Y', 'y', 'y', 'o', 'o'), 'neck': ('~', '~', '~', 's', 'k'),
}
Z = {'hairB': 0, 'wing': 1, 'tail': 2, 'dress': 3, 'neck': 3.5, 'white': 4, 'red': 5, 'skin': 6, 'horn': 7, 'hair': 8, 'gold': 9}


class Pic:
    def __init__(self, n=N):
        self.n = n
        self.mat = [[None] * n for _ in range(n)]

    def fill(self, test, m):
        for y in range(self.n):
            for x in range(self.n):
                if test(x + .5, y + .5): self.mat[y][x] = m

    def ellipse(self, cx, cy, rx, ry, m, clip=None):
        self.fill(lambda x, y: ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1 and (clip is None or clip(x, y)), m)

    def poly(self, pts, m):
        def inside(px, py):
            c, j = False, len(pts) - 1
            for i in range(len(pts)):
                xi, yi = pts[i]; xj, yj = pts[j]
                if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi + 1e-9) + xi: c = not c
                j = i
            return c
        self.fill(inside, m)

    def tube(self, pts, w0, w1, m):
        """太さが w0→w1 に変わる線（なめらかな折れ線）"""
        seg = []
        for i in range(len(pts) - 1):
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            k = max(2, int(math.hypot(x1 - x0, y1 - y0) * 3))
            seg += [(x0 + (x1 - x0) * t / k, y0 + (y1 - y0) * t / k) for t in range(k)]
        seg.append(pts[-1])
        for i, (sx, sy) in enumerate(seg):
            r = w0 + (w1 - w0) * i / max(1, len(seg) - 1)
            self.ellipse(sx, sy, r, r, m)

    def render(self):
        n, M = self.n, self.mat
        get = lambda x, y: M[y][x] if 0 <= x < n and 0 <= y < n else None
        def run(x, y, dx, dy, lim=6):
            m = M[y][x]
            for k in range(1, lim + 1):
                if get(x + dx * k, y + dy * k) != m: return k
            return lim + 1
        g = [['.'] * n for _ in range(n)]
        for y in range(n):
            for x in range(n):
                m = M[y][x]
                if not m: continue
                hi, base, mid, sh, deep = RAMP[m]
                dl = min(run(x, y, -1, -1), run(x, y, 0, -1) + 1)        # 光の側（左上）までの距離
                dd = min(run(x, y, 1, 1), run(x, y, 0, 1) + 1, run(x, y, 1, 0) + 1)   # 影の側（右下）までの距離
                c = base
                if dd <= 1: c = sh
                elif dd <= 2: c = mid if mid != base else sh if m in ('dress', 'hairB', 'wing') else base
                elif dl <= 1: c = hi
                g[y][x] = c
        # 奥の素材は、手前の素材との境目を最暗色に（重なりの線）
        for y in range(n):
            for x in range(n):
                m = M[y][x]
                if not m: continue
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    o = get(x + dx, y + dy)
                    if o and o != m and Z[o] > Z[m]:
                        g[y][x] = RAMP[m][4]
        # 外側の黒縁
        out = [r[:] for r in g]
        for y in range(n):
            for x in range(n):
                if g[y][x] == '.' and any(get(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    out[y][x] = '#'
        self.g = out
        return out

    def P(self, pts, ch, only=None):
        for (x, y) in pts:
            x, y = int(round(x)), int(round(y))
            if 0 <= x < self.n and 0 <= y < self.n and (only is None or self.g[y][x] in only):
                self.g[y][x] = ch

    def stamp(self, rows, x0, y0, flip=False):
        for yy, row in enumerate(rows):
            if flip: row = row[::-1]
            for xx, ch in enumerate(row):
                if ch != '.': self.P([(x0 + xx, y0 + yy)], ch)

    def rows(self):
        return [''.join(r) for r in self.g]


def mirror(pts, cx=24):
    return [(2 * cx - x, y) for (x, y) in pts]


def line(x0, y0, x1, y1):
    k = max(1, max(abs(x1 - x0), abs(y1 - y0)))
    return [(round(x0 + (x1 - x0) * t / k), round(y0 + (y1 - y0) * t / k)) for t in range(k + 1)]


def portrait(expr='normal'):
    p = Pic()
    # ツインテール（後ろ）：外へふくらんで、毛先が内にはねる
    for s in (1, -1):
        cx = 24 - s * 18.0
        p.ellipse(cx + s * 0.6, 22.5, 4.4, 9.0, 'hairB')
        p.poly([(cx + s * 3.6, 12.6), (cx - s * 2.6, 14.6), (cx - s * 4.6, 24.0), (cx + s * 2.0, 22.0)], 'hairB')
        p.poly([(cx - s * 4.4, 24.0), (cx - s * 4.8, 33.0), (cx - s * 3.0, 40.0), (cx + s * 0.6, 44.6), (cx + s * 1.8, 42.6), (cx + s * 0.2, 38.6), (cx + s * 0.2, 32.0), (cx + s * 3.6, 26.0)], 'hairB')
    # 羽：肩の後ろから外へ（ツインテールの手前）
    # 後ろ髪（頭のうしろ・あごの横を埋める）
    p.ellipse(24.0, 22.0, 15.0, 15.0, 'hairB', clip=lambda x, y: y <= 37.5)
    # しっぽ（右下から）：先はハート
    p.tube([(35.0, 47.5), (39.6, 46.0), (42.6, 43.0), (43.4, 39.6)], 0.9, 0.7, 'tail')
    p.poly([(43.4, 39.8), (40.8, 37.6), (40.8, 35.4), (42.6, 34.8), (43.6, 36.0), (44.6, 34.8), (46.4, 35.4), (46.4, 37.6)], 'tail')
    # 体（ドレス）・肩
    p.poly([(13.5, 40.0), (34.5, 40.0), (38.0, 48.0), (10.0, 48.0)], 'dress')
    p.ellipse(15.6, 42.2, 4.2, 3.0, 'dress'); p.ellipse(32.4, 42.2, 4.2, 3.0, 'dress')
    # 首（顔より奥。あごの下に影）
    p.poly([(21.0, 31.0), (27.0, 31.0), (27.2, 40.4), (20.8, 40.4)], 'neck')
    # えり（白）・胸のリボン
    C = [(19.0, 39.2), (24.0, 42.0), (21.2, 45.4), (15.6, 42.2)]
    p.poly(C, 'white'); p.poly(mirror(C), 'white')
    B = [(24.0, 42.2), (20.2, 40.0), (19.8, 44.2)]
    p.poly(B, 'red'); p.poly(mirror(B), 'red')
    T = [(23.2, 42.6), (21.8, 47.0), (23.4, 46.4)]
    p.poly(T, 'red'); p.poly(mirror(T), 'red')
    p.ellipse(24.0, 42.4, 1.3, 1.3, 'red')
    # 顔：たまご形（ほおはふっくら、あごは小さく）
    p.ellipse(24.0, 21.0, 12.3, 11.4, 'skin')
    p.poly([(11.9, 23.0), (36.1, 23.0), (35.0, 28.6), (31.4, 32.4), (27.4, 34.6), (24.0, 35.2), (20.6, 34.6), (16.6, 32.4), (13.0, 28.6)], 'skin')
    # 角：外へそって、先は少し内へ
    for s in (1, -1):
        p.tube([(24 - s * 8.4, 10.0), (24 - s * 11.0, 6.6), (24 - s * 12.0, 3.6), (24 - s * 11.0, 1.2)], 2.6, 0.7, 'horn')
    # 髪：頭の上（少し丸く盛り上がる）
    p.ellipse(24.0, 17.0, 15.4, 12.6, 'hair', clip=lambda x, y: y <= 19.0)
    # 前髪：房ごとのぎざぎざ（真ん中は短く、外ほど長い）
    bang = [(8.8, 15.0), (39.2, 15.0), (38.0, 24.4), (36.4, 20.2), (34.6, 23.4), (32.4, 18.4), (30.4, 21.6), (28.2, 17.4), (26.2, 20.6),
            (24.0, 17.0), (21.8, 20.6), (19.8, 17.4), (17.6, 21.6), (15.6, 18.4), (13.4, 23.4), (11.6, 20.2), (10.0, 24.4)]
    p.poly(bang, 'hair')
    # 横の髪（顔の両わきに垂れて、毛先がはねる）
    for s in (1, -1):
        p.poly([(24 - s * 15.6, 14.0), (24 - s * 11.6, 16.0), (24 - s * 11.2, 25.0), (24 - s * 11.6, 32.0), (24 - s * 12.4, 37.0),
                (24 - s * 14.0, 35.0), (24 - s * 15.2, 37.4), (24 - s * 15.6, 30.0), (24 - s * 16.0, 22.0)], 'hair')
    # 髪どめのリボン（ツインテールの根もと）
    for s in (1, -1):
        cx = 24 - s * 15.6
        p.poly([(cx, 12.4), (cx - 3.0, 10.2), (cx - 3.2, 14.6)], 'red'); p.poly([(cx, 12.4), (cx + 3.0, 10.2), (cx + 3.2, 14.6)], 'red')
        p.ellipse(cx, 12.4, 1.2, 1.2, 'red')
    p.render()
    P, g = p.P, p.g
    # 丸みの陰影：頭は球、ツインテールは筒（光は左上から）
    L = (-0.55, -0.62, 0.56)
    for y in range(N):
        for x in range(N):
            m = p.mat[y][x]
            if g[y][x] in '#.' or g[y][x] in 'qQs' and m != 'hairB': continue
            if m == 'hair':
                if 13 <= y and (x < 12.5 or x > 35.5): cx, cy, r = (8.0 if x < 24 else 40.0), 26.0, 9.0   # 横の髪：細い筒
                else: cx, cy, r = 24.0, 19.0, 16.5
                nx, ny = (x + .5 - cx) / r, (y + .5 - cy) / r
                if 13 <= y and (x < 12.5 or x > 35.5): ny = 0.0
                nz = math.sqrt(max(0.0, 1 - nx * nx - ny * ny)); v = nx * L[0] + ny * L[1] + nz * L[2]
                if g[y][x] in '90':
                    g[y][x] = '9' if v > 0.88 else '0' if v > 0.25 else '&'
            elif m == 'hairB' and 12 < x < 36:
                if g[y][x] not in 'Q#': g[y][x] = 'q' if y > 30 else '&'
            elif m == 'hairB':
                cx = 6.6 if x < 24 else 41.4
                nx = max(-1.0, min(1.0, (x + .5 - cx) / 4.6)); v = nx * L[0] + math.sqrt(max(0.0, 1 - nx * nx)) * 0.7
                if g[y][x] not in 'Q#': g[y][x] = '0' if v > 0.62 else '&' if v > 0.05 else 'q'
            elif m == 'skin':
                nx, ny = (x + .5 - 22.0) / 14.0, (y + .5 - 23.0) / 15.0
                nz = math.sqrt(max(0.0, 1 - nx * nx - ny * ny)); v = nx * L[0] + ny * L[1] + nz * L[2]
                if g[y][x] in 'S~': g[y][x] = 'S' if v > 0.12 else '~'
    # --- 髪の仕上げ ---
    ring = [(11, 12), (12, 11), (13, 10), (14, 10), (15, 9), (16, 9), (17, 9), (19, 8), (20, 8), (21, 8), (27, 8), (28, 8), (29, 8), (31, 9), (32, 9), (33, 9), (34, 10), (35, 10), (36, 11), (37, 12)]
    P(ring, '9', only='0&9')
    P([(15, 8), (16, 8), (20, 7), (21, 7), (27, 7), (28, 7)], '%', only='09&')
    # 前髪の房の境目（すきまから上へ、暗い線）
    for (x, y) in [(15.6, 18.4), (19.8, 17.4), (24.0, 17.0), (28.2, 17.4), (32.4, 18.4), (11.6, 20.2), (36.4, 20.2)]:
        x = round(x)
        P(line(x, int(y) - 1, x + (1 if x < 24 else -1 if x > 24 else 0), int(y) - 4), '&', only='09')
        P([(x, int(y))], 'q', only='09&')
    # 房のつや（毛先の少し上）
    for x in (13, 17, 21, 27, 31, 35):
        P([(x, 18), (x, 19)], '9', only='0')
    # ツインテール：つやの筋と、内側の影
    for s in (1, -1):
        cx = 24 - s * 17
        P(line(cx - s * 2, 17, cx - s * 3, 27), '0', only='&')
        P(line(cx - s * 3, 28, cx - s * 2, 36), '0', only='&')
        P(line(cx + s * 1, 18, cx + s * 2, 30), 'q', only='&0')
    # 横の髪の筋
    for s in (1, -1):
        P(line(24 - s * 13, 18, 24 - s * 13, 33), '&', only='09')
    # 前髪の下の影（おでこ）
    for x in range(12, 37):
        for y in range(14, 27):
            if g[y][x] in 'S~' and g[y - 1][x] in '90&q%':
                g[y][x] = '~'; break
    # 角のつや
    for s in (1, -1):
        P(line(24 - s * 9, 8, 24 - s * 11, 4), 'P', only='pu')
    # --- ドレス ---
    P([(x, 47) for x in range(10, 39)], 'P', only='=puU')
    P([(24, 45), (24, 47)], 'y', only='=puUP')
    # しっぽのハートのつや
    P([(41, 36), (42, 36), (41, 37)], 'W', only='Pp=uU')
    # --- 顔 ---
    ey = 22
    def eye(x0, kind, right):
        if kind == 'closed':      # ^ ^ の笑い目
            p.stamp(['..KKK..', '.K...K.', 'K.....K'], x0, ey + 3)
            return
        rows = {
            'open': ['KKKKKKK', 'KUUUUUK', 'UuWWuuU', 'UuWWuuU', 'upUUupu', 'ppUUppp', 'pPpppPp', 'P^PPP^P', '.^^^^^.'],
            'side': ['KKKKKKK', 'KUUUUUK', 'UuuWWuU', 'UuuWWuU', 'uupUUpu', 'pppUUpp', 'pPpppPp', 'P^PPP^P', '.^^^^^.'],
            'round': ['.KKKKK.', 'KUUUUUK', 'UuuuuuU', 'uuWUuuu', 'ppUUUpp', 'ppUUUpp', 'pPpppPp', 'P^PPP^P', '.^^^^^.'],
        }[kind]
        p.stamp(rows, x0, ey - (1 if kind == 'round' else 0), flip=right)
        top = ey - (1 if kind == 'round' else 0)
        if right: P([(x0 + 7, top), (x0 + 8, top - 1)], 'K')
        else: P([(x0 - 1, top), (x0 - 2, top - 1)], 'K')
        if kind != 'round': P([(x0 + (1 if right else 5), ey + 6)], 'W')
    kind = {'normal': 'open', 'happy': 'closed', 'worried': 'side', 'surprised': 'round'}[expr]
    eye(14, kind, False); eye(27, kind, True)
    # まゆ（前髪のすきまから少し見える）
    if expr == 'worried':
        P([(15, 20), (16, 20), (17, 19), (18, 19)], 'q', only='S~'); P([(29, 19), (30, 19), (31, 20), (32, 20)], 'q', only='S~')
    elif expr == 'surprised':
        P([(15, 19), (16, 18), (17, 18), (18, 18)], 'q', only='S~'); P([(29, 18), (30, 18), (31, 18), (32, 19)], 'q', only='S~')
    # ほお
    blush = {'normal': 1, 'happy': 2, 'worried': 1, 'surprised': 0}[expr]
    if blush:
        for cx in (14, 30):
            P([(cx, 31), (cx + 1, 31), (cx + 2, 31), (cx + 3, 31)], '*', only='S~')
            if blush > 1: P([(cx + 1, 30), (cx + 2, 30)], '*', only='S~')
            P([(cx + 1, 31), (cx + 3, 31)], '9', only='*')
    # 鼻
    P([(23, 29)], '~')
    # 口（小悪魔のきば）
    if expr == 'normal':
        p.stamp(['K...K', '.KKK.', '..W..'], 21, 31)
    elif expr == 'happy':
        p.stamp(['KKKKKKK', 'KqqqqqK', '.KrrrK.', '..KKK..'], 20, 31)
        P([(21, 32)], 'W')
    elif expr == 'worried':
        p.stamp(['.KKK.', 'K...K'], 21, 32)
        p.stamp(['.c.', 'cCc', 'cWc', '.c.'], 37, 21)
    else:
        p.stamp(['.KKK.', 'KqqqK', 'KrrrK', '.KKK.'], 21, 31)
    if expr == 'surprised':
        P([(41, 5), (42, 6), (44, 8), (45, 8), (43, 11), (44, 12)], 'Y')
    if expr == 'happy':
        P([(42, 5), (41, 6), (42, 6), (43, 6), (42, 7)], 'Y'); P([(42, 6)], 'W')
        P([(5, 8), (4, 9), (5, 9), (6, 9), (5, 10)], 'Y'); P([(5, 9)], 'W')
    return p.rows()


def chibi(f=0):
    """地上で手を振るちびピコ 20×20。f=1 で少し浮いて、羽が上がり、手を高く振る"""
    n = 20
    p = Pic(n)
    y = -1 if f else 0
    # 後ろ髪・ツインテール
    p.ellipse(10.0, 10.0 + y, 7.0, 6.2, 'hairB')
    for s in (1, -1):
        cx = 10 - s * 6.6
        p.ellipse(cx, 11.8 + y, 2.1, 5.0, 'hairB')
        p.poly([(cx + s * 0.4, 15.0 + y), (cx - s * 1.8, 17.6 + y), (cx + s * 1.4, 16.4 + y)], 'hairB')
    # 羽
    up = 1.6 if f else 0
    LW = [(7.0, 15.4 + y), (3.4, 13.4 + y - up), (1.0, 12.4 + y - up * 1.5), (1.4, 15.0 + y), (2.4, 14.8 + y), (2.4, 17.0 + y), (4.2, 16.4 + y), (5.0, 18.0 + y), (7.0, 17.6 + y)]
    p.poly(LW, 'wing'); p.poly([(20 - x, yy) for (x, yy) in LW], 'wing')
    # 体
    p.poly([(6.8, 14.6 + y), (13.2, 14.6 + y), (14.4, 20.0), (5.6, 20.0)], 'dress')
    # 顔
    p.ellipse(10.0, 10.2 + y, 5.6, 5.0, 'skin')
    # 角
    for s in (1, -1):
        p.tube([(10 - s * 3.8, 4.8 + y), (10 - s * 5.0, 2.4 + y), (10 - s * 4.6, 0.8 + y)], 1.1, 0.45, 'horn')
    # 髪
    p.ellipse(10.0, 7.4 + y, 6.4, 4.6, 'hair', clip=lambda x, yy: yy <= 8.0 + y)
    p.poly([(3.6, 7.0 + y), (16.4, 7.0 + y), (16.2, 11.4 + y), (14.8, 9.2 + y), (13.4, 10.4 + y), (11.8, 8.6 + y), (10.0, 9.8 + y),
            (8.2, 8.6 + y), (6.6, 10.4 + y), (5.2, 9.2 + y), (3.8, 11.4 + y)], 'hair')
    for s in (1, -1):
        p.poly([(10 - s * 6.4, 8.0 + y), (10 - s * 4.8, 9.0 + y), (10 - s * 4.8, 13.0 + y), (10 - s * 5.6, 14.6 + y), (10 - s * 6.6, 12.0 + y)], 'hair')
        cx = 10 - s * 6.4
        p.poly([(cx, 6.6 + y), (cx - 1.6, 5.4 + y), (cx - 1.6, 7.8 + y)], 'red'); p.poly([(cx, 6.6 + y), (cx + 1.6, 5.4 + y), (cx + 1.6, 7.8 + y)], 'red')
    p.render()
    P = p.P
    yi = y
    # ツインテールは明るめに（外側の筒）
    for yy in range(n):
        for x in list(range(0, 5)) + list(range(15, 20)):
            if p.mat[yy][x] == 'hairB' and p.g[yy][x] in '&q': p.g[yy][x] = {'&': '0', 'q': '&'}[p.g[yy][x]]
    # 髪のつや
    P([(6, 5 + yi), (7, 4 + yi), (8, 4 + yi), (9, 4 + yi)], '9', only='0&')
    P([(7, 5 + yi), (8, 5 + yi)], '%', only='09&')
    # 目：上まつげ・瞳・光
    for x in (6, 12):
        P([(x, 10 + yi), (x + 1, 10 + yi)], 'K')
        P([(x, 11 + yi)], 'W'); P([(x + 1, 11 + yi)], 'p'); P([(x, 12 + yi)], 'p'); P([(x + 1, 12 + yi)], '^')
    P([(5, 10 + yi)], 'K'); P([(14, 10 + yi)], 'K')
    # ほお・口（きば）
    P([(5, 13 + yi), (14, 13 + yi)], '*', only='S~s')
    P([(9, 13 + yi)], 'K'); P([(10, 13 + yi)], 'K'); P([(10, 14 + yi)], 'W', only='S~s')
    # えり・リボン
    P([(8, 15 + yi), (11, 15 + yi)], 'w', only='=puUPp'); P([(9, 15 + yi), (10, 15 + yi)], 'r', only='=puUPpw')
    # 手を振る（右手）
    hx, hy = (16, 11 + yi) if f else (15, 13 + yi)
    for (x, yy) in [(hx, hy), (hx + 1, hy), (hx, hy + 1), (hx + 1, hy + 1)]: P([(x, yy)], 'S')
    for (x, yy) in [(hx - 1, hy), (hx, hy - 1), (hx + 1, hy - 1), (hx + 2, hy), (hx + 2, hy + 1), (hx, hy + 2), (hx + 1, hy + 2)]:
        if p.g[yy][x] == '.': P([(x, yy)], '#')
    P([(hx + 1, hy + 1)], '~')
    return p.rows()


def preview(S, path):
    from PIL import Image, ImageDraw
    keys = list(S)
    sc = 6
    W = sum(len(S[k][0]) * sc * (2 if len(S[k][0]) < 32 else 1) + 16 for k in keys) + 16
    im = Image.new('RGB', (W, 48 * sc + 32), '#15121f')
    x = 16
    for k in keys:
        rows = S[k]
        sc = 12 if len(rows[0]) < 32 else 6
        for yy, r in enumerate(rows):
            for xx, ch in enumerate(r):
                if ch != '.':
                    ImageDraw.Draw(im).rectangle([x + xx * sc, 16 + yy * sc, x + xx * sc + sc - 1, 16 + yy * sc + sc - 1], fill=PAL.get(ch, '#ff00ff'))
        x += len(rows[0]) * sc + 16
    im.save(path)


if __name__ == '__main__':
    S = {}
    for e in ('normal', 'happy', 'worried', 'surprised'):
        S['pico_' + e] = portrait(e)
    S['pico0'] = chibi(0); S['pico1'] = chibi(1)
    json.dump(S, open(sys.argv[1], 'w'))
    if len(sys.argv) > 2: preview(S, sys.argv[2])
    bad = {ch for rows in S.values() for r in rows for ch in r if ch != '.' and ch not in PAL}
    print('ok', 'unknown colors:', bad or 'none')
