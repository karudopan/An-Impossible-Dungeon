"""ドット絵ツール v2：形で塗る→ルールに沿った陰影→内側の境目は暗い同系色→外側だけ黒縁"""
import math

# 素材 -> (明, 基本, 影, 最暗)
RAMPS = {
    'skin': ('S', 's', 'k', 'k'), 'metal': ('M', 'm', 'n', 'N'), 'red': ('R', 'r', 'q', 'Q'),
    'green': ('G', 'g', 'h', 'H'), 'blue': ('B', 'b', 'v', 'V'), 'purple': ('P', 'p', 'u', 'U'),
    'white': ('W', 'w', 'x', 'X'), 'gold': ('Y', 'y', 'o', 'O'), 'brown': ('T', 't', 'l', 'L'),
    'bone': ('E', 'e', 'f', 'F'), 'slime': ('A', 'a', 'i', 'I'), 'ghost': ('C', 'c', 'j', 'J'),
    'gob': ('D', 'd', 'z', 'Z'), 'fire': ('1', '2', '3', '4'), 'gray': ('m', 'n', 'N', 'V'),
    'dark': ('p', 'u', 'U', 'V'), 'teal': ('g', 'h', 'H', 'V'), 'wood': ('t', 'l', 'L', 'L'),
    'steel': ('m', 'n', 'N', 'V'), 'pale': ('w', 'x', 'X', 'V'), 'orange': ('y', 'o', 'O', 'L'),
    'pink': ('S', 'R', 'q', 'Q'),
    'zom': ('5', '6', '7', '8'),
}
CHAR_RAMP = {}
for name, r in RAMPS.items():
    for c in r:
        CHAR_RAMP.setdefault(c, r)


class Canvas:
    def __init__(self, w=16, h=16):
        self.w, self.h = w, h
        self.mat = [[None] * w for _ in range(h)]
        self.over = [[None] * w for _ in range(h)]
        self.flat = set()
        self.noshade_hi = set()

    def inside(self, x, y):
        return 0 <= x < self.w and 0 <= y < self.h

    def px(self, x, y, m):
        x, y = int(round(x)), int(round(y))
        if self.inside(x, y):
            self.mat[y][x] = m

    def ellipse(self, cx, cy, rx, ry, m, clip=None):
        for y in range(self.h):
            for x in range(self.w):
                if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1 and (clip is None or clip(x, y)):
                    self.mat[y][x] = m

    def rect(self, x0, y0, x1, y1, m):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.px(x, y, m)

    def poly(self, pts, m):
        for y in range(self.h):
            for x in range(self.w):
                px_, py_ = x + .5, y + .5
                inside, j = False, len(pts) - 1
                for i in range(len(pts)):
                    xi, yi = pts[i]; xj, yj = pts[j]
                    if (yi > py_) != (yj > py_) and px_ < (xj - xi) * (py_ - yi) / (yj - yi + 1e-9) + xi:
                        inside = not inside
                    j = i
                if inside:
                    self.mat[y][x] = m

    def line(self, x0, y0, x1, y1, m, width=1):
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n):
            t = i / max(1, n - 1)
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            for dx in range(width):
                self.px(x + dx, y, m)

    def erase(self, x, y):
        if self.inside(x, y):
            self.mat[y][x] = None

    def o(self, x, y, ch):
        if self.inside(x, y):
            self.over[y][x] = ch

    def ostr(self, x, y, s):
        for i, ch in enumerate(s):
            if ch != ' ':
                self.o(x + i, y, ch)

    def render(self, sep=(), black=()):
        """sep: 境目を暗い同系色で分ける素材の組。black: 境目を黒線で分ける組"""
        w, h = self.w, self.h
        M = self.mat
        get = lambda x, y: M[y][x] if self.inside(x, y) else None
        out = [['.'] * w for _ in range(h)]

        def run(x, y, dx, dy):
            m, n = M[y][x], 1
            for s in (1, -1):
                k = 1
                while get(x + dx * k * s, y + dy * k * s) == m:
                    n += 1; k += 1
            return n

        for y in range(h):
            for x in range(w):
                m = M[y][x]
                if not m:
                    continue
                hi, base, sh, deep = RAMPS[m]
                c = base
                if m not in self.flat:
                    vr, hr = run(x, y, 0, 1), run(x, y, 1, 0)
                    up, dn, lf, rt = get(x, y - 1), get(x, y + 1), get(x - 1, y), get(x + 1, y)
                    if vr >= 3 and hr >= 3 and (dn != m or rt != m):
                        c = sh
                    elif vr >= 3 and up != m and m not in self.noshade_hi:
                        c = hi
                    elif hr >= 4 and vr >= 3 and lf != m and up == m and dn == m and m not in self.noshade_hi:
                        c = hi
                out[y][x] = c
        # 孤立したハイライトは元に戻す
        for y in range(h):
            for x in range(w):
                m = M[y][x]
                if not m or m in self.flat:
                    continue
                hi, base, sh, deep = RAMPS[m]
                if out[y][x] == hi:
                    nb = [out[y + dy][x + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if self.inside(x + dx, y + dy)]
                    if hi not in nb:
                        out[y][x] = base
        # 素材の境目
        for y in range(h):
            for x in range(w):
                m = M[y][x]
                if not m:
                    continue
                for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                    n = get(x + dx, y + dy)
                    if n and n != m:
                        if (m, n) in black or (n, m) in black:
                            if dx > 0 or dy > 0:
                                out[y][x] = '#'
                        elif (m, n) in sep:
                            # m が「奥・下」側：自分の最暗色で縁取る
                            out[y][x] = RAMPS[m][3]
        for y in range(h):
            for x in range(w):
                if self.over[y][x]:
                    out[y][x] = self.over[y][x]
        filled = lambda x, y: self.inside(x, y) and out[y][x] not in ('.', '#')
        res = [row[:] for row in out]
        for y in range(h):
            for x in range(w):
                if out[y][x] == '.' and any(filled(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    res[y][x] = '#'
        for y in range(h):
            for x in range(w):
                if self.over[y][x] == '.':
                    res[y][x] = '.'
        return [''.join(r) for r in res]


def shift(rows, dx=0, dy=0):
    h, w = len(rows), len(rows[0])
    out = [['.'] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            sx, sy = x - dx, y - dy
            if 0 <= sx < w and 0 <= sy < h:
                out[y][x] = rows[sy][sx]
    return [''.join(r) for r in out]


def selout(rows, keep='K'):
    """手描きの絵の内側の黒線を、隣の色の最暗色に置き換える（外周の黒はそのまま）"""
    h, w = len(rows), len(rows[0])
    g = [list(r) for r in rows]
    out = [r[:] for r in g]
    for y in range(h):
        for x in range(w):
            if g[y][x] != '#':
                continue
            nb = [(g[y + dy][x + dx]) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + dx < w and 0 <= y + dy < h]
            if len(nb) < 4 or '.' in nb:
                continue  # 外周
            cols = [c for c in nb if c not in '#.' and c in CHAR_RAMP]
            if not cols:
                continue
            c = max(set(cols), key=cols.count)
            out[y][x] = CHAR_RAMP[c][3]
    return [''.join(r) for r in out]
