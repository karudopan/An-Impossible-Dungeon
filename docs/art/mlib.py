"""モンスター・罠を描くための共通道具"""
import json
from px2 import Canvas, RAMPS

EX = json.load(open(__file__.replace('mlib.py', 'existing.json')))
R4 = {'skin': 'Sskk', 'metal': 'MmnN', 'red': 'RrqQ', 'green': 'GghH', 'blue': 'BbvV', 'purple': 'PpuU',
      'white': 'WwxX', 'gold': 'YyoO', 'brown': 'TtlL', 'bone': 'EefF', 'slime': 'AaiI', 'ghost': 'CcjJ',
      'gob': 'DdzZ', 'fire': '1234', 'zom': '5678', 'teal': 'ghHV', 'dark': 'puUV', 'gray': 'mnNV', 'orange': 'yoOL'}

def recolor(rows, mp):
    """mp: {'slime': 'metal', ...} ランプの位置ごとに置き換え"""
    tr = {}
    for a, b in mp.items():
        for i, ch in enumerate(R4[a]):
            tr.setdefault(ch, R4[b][i])
    return [''.join(tr.get(c, c) for c in r) for r in rows]

def compose(layers, w=16, h=16, outline=True):
    g = [['.'] * w for _ in range(h)]
    for rows, ox, oy in layers:
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch not in '. ' and 0 <= x + ox < w and 0 <= y + oy < h:
                    g[y + oy][x + ox] = ch
    if not outline:
        return [''.join(r) for r in g]
    out = [r[:] for r in g]
    for y in range(h):
        for x in range(w):
            if g[y][x] == '.' and any(0 <= x + dx < w and 0 <= y + dy < h and g[y + dy][x + dx] not in '.#'
                                      for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                out[y][x] = '#'
    return [''.join(r) for r in out]

def grid(rows):
    return [list(r) for r in rows]

def ungrid(g):
    return [''.join(r) for r in g]

def put(g, pts, ch, only=None):
    """点を置く。only を指定するとその文字の上だけ"""
    for (x, y) in pts:
        if 0 <= y < len(g) and 0 <= x < len(g[0]) and (only is None or g[y][x] in only):
            g[y][x] = ch

def reoutline(rows):
    """外周の黒縁を付け直す（はみ出し・欠けの修正用）"""
    g = [[('.' if c == '#' else c) for c in r] for r in rows]
    return compose([(ungrid(g), 0, 0)], len(rows[0]), len(rows))

def shift(rows, dx=0, dy=0):
    h, w = len(rows), len(rows[0])
    out = [['.'] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            sx, sy = x - dx, y - dy
            if 0 <= sx < w and 0 <= sy < h:
                out[y][x] = rows[sy][sx]
    return ungrid(out)

def check(S):
    for k, v in S.items():
        assert len(v) == 16 and all(len(r) == 16 for r in v), (k, len(v), [len(r) for r in v])


class SCanvas(Canvas):
    """16マス基準の座標で描くと、n×n の解像度で塗る（陰影・縁は大きいサイズで計算し直す）"""
    def __init__(self, n):
        super().__init__(n, n)
        self.s = n / 16

    def ellipse(self, cx, cy, rx, ry, m, clip=None):
        s = self.s
        super().ellipse(cx * s, cy * s, rx * s, ry * s, m, (lambda x, y: clip((x + .5) / s - .5, (y + .5) / s - .5)) if clip else None)

    def rect(self, x0, y0, x1, y1, m):
        s = self.s
        for y in range(self.h):
            for x in range(self.w):
                if x0 * s <= x + .5 < (x1 + 1) * s and y0 * s <= y + .5 < (y1 + 1) * s:
                    self.mat[y][x] = m

    def poly(self, pts, m):
        super().poly([(x * self.s, y * self.s) for (x, y) in pts], m)

    def line(self, x0, y0, x1, y1, m, width=1):
        s = self.s
        super().line((x0 + .5) * s - .5, (y0 + .5) * s - .5, (x1 + .5) * s - .5, (y1 + .5) * s - .5, m, max(1, round(width * s - 0.1)))


def ground(rows):
    """いちばん下の行まで下げる（足元を最下行にそろえる）"""
    n = len(rows)
    ys = [y for y, r in enumerate(rows) if r.strip('.')]
    return shift(rows, 0, n - 1 - ys[-1]) if ys else rows
