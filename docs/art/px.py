"""小さなドット絵ツール：形を素材ごとに塗り、陰影と縁取りを自動でつける"""
import math

# 素材 -> (ハイライト, 基本色, 影, 濃い影)  ※文字はSP_PALのキー
MATS = {
    'slime': ('A', 'a', 'i', 'I'),
    'gskin': ('D', 'd', 'z', 'Z'),
    'fur': ('M', 'm', 'n', 'N'),
    'furw': ('W', 'w', 'x', 'X'),
    'bone': ('E', 'e', 'f', 'F'),
    'ghost': ('C', 'c', 'j', 'J'),
    'red': ('R', 'r', 'q', 'Q'),
    'belly': ('Y', 'y', 'o', 'O'),
    'wood': ('T', 't', 'l', 'L'),
    'leather': ('T', 't', 'l', 'L'),
    'metal': ('M', 'm', 'n', 'N'),
    'gold': ('Y', 'y', 'o', 'O'),
    'purple': ('P', 'p', 'u', 'U'),
    'cloth': ('R', 'r', 'q', 'Q'),
    'stone': ('m', 'n', 'N', '#'),
    'fire': ('1', '2', '3', '4'),
    'pink': ('S', 's', 'k', 'k'),
    'garm': ('D', 'd', 'z', 'Z'),
    'f_out': ('3', '3', '3', '3'),
    'f_mid': ('2', '2', '2', '2'),
    'f_core': ('1', '1', '1', '1'),
    'gbody': ('D', 'd', 'z', 'Z'),
}


class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.mat = [[None] * w for _ in range(h)]
        self.over = [[None] * w for _ in range(h)]
        self.flat = set()  # 自動陰影をかけない素材

    def inside(self, x, y):
        return 0 <= x < self.w and 0 <= y < self.h

    def px(self, x, y, m):
        x, y = int(round(x)), int(round(y))
        if self.inside(x, y):
            self.mat[y][x] = m

    def ellipse(self, cx, cy, rx, ry, m, clip=None):
        for y in range(self.h):
            for x in range(self.w):
                if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1:
                    if clip is None or clip(x, y):
                        self.mat[y][x] = m

    def rect(self, x0, y0, x1, y1, m):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.px(x, y, m)

    def poly(self, pts, m):
        for y in range(self.h):
            for x in range(self.w):
                px_, py_ = x + .5, y + .5
                inside = False
                j = len(pts) - 1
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

    def o(self, x, y, ch):
        """仕上げの1ドット（目・口など）"""
        if self.inside(x, y):
            self.over[y][x] = ch

    def ostr(self, x, y, s):
        for i, ch in enumerate(s):
            if ch != ' ':
                self.o(x + i, y, ch)

    def erase(self, x, y):
        if self.inside(x, y):
            self.mat[y][x] = None
            self.over[y][x] = None

    def render(self, outline_pairs=()):
        w, h = self.w, self.h
        # 素材ごとの縦の範囲（下ほど影にする）
        rng = {}
        for y in range(h):
            for x in range(w):
                m = self.mat[y][x]
                if m:
                    a, b = rng.get(m, (y, y))
                    rng[m] = (min(a, y), max(b, y))
        out = [['.'] * w for _ in range(h)]
        get = lambda x, y: self.mat[y][x] if self.inside(x, y) else None
        for y in range(h):
            for x in range(w):
                m = self.mat[y][x]
                if not m:
                    continue
                hi, base, sh, deep = MATS[m]
                if m in self.flat:
                    out[y][x] = base
                    continue
                tl = get(x - 1, y) != m or get(x, y - 1) != m
                br = get(x + 1, y) != m or get(x, y + 1) != m
                br2 = get(x + 1, y + 1) != m or get(x, y + 2) != m or get(x + 2, y) != m
                a, b = rng[m]
                rel = (y - a) / max(1, b - a)
                c = base
                if br:
                    c = deep if rel > 0.6 else sh
                elif br2:
                    c = sh
                elif tl:
                    c = hi
                out[y][x] = c
        # 素材の境目に線を引く
        for y in range(h):
            for x in range(w):
                m = self.mat[y][x]
                for dx, dy in ((1, 0), (0, 1)):
                    n = get(x + dx, y + dy)
                    if m and n and m != n and ((m, n) in outline_pairs or (n, m) in outline_pairs):
                        out[y + dy][x + dx] = '#'
        # 仕上げ
        for y in range(h):
            for x in range(w):
                if self.over[y][x]:
                    out[y][x] = self.over[y][x]
        # 外側の縁取り
        filled = lambda x, y: self.inside(x, y) and out[y][x] not in ('.', '#')
        res = [row[:] for row in out]
        for y in range(h):
            for x in range(w):
                if out[y][x] == '.' and any(filled(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    res[y][x] = '#'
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
