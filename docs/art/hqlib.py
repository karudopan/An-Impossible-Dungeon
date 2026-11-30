"""高品質スプライトの共通道具（サイズ可変）"""
import math
from mlib import Canvas, grid, ungrid, put, reoutline, compose
from px2 import RAMPS

for k in ['dark', 'teal', 'red', 'green', 'brown', 'gray', 'steel', 'bone', 'gold', 'purple', 'blue', 'orange', 'wood', 'ghost', 'white', 'zom', 'gob', 'skin', 'pink', 'metal', 'slime']:
    RAMPS[k + '2'] = RAMPS[k]
RAMPS['black'] = ('u', 'U', 'V', 'K'); RAMPS['black2'] = RAMPS['black']

class Spr:
    def __init__(self, n):
        self.n = n
        self.c = Canvas(n, n)
        self.g = None

    def render(self, sep=(), flat=()):
        for f in flat: self.c.flat.add(f)
        self.g = grid(self.c.render(sep=set(sep)))
        return self.g

    def P(self, pts, ch, only=None):
        put(self.g, pts, ch, only)

    def H(self, x0, x1, y, ch, only=None):
        put(self.g, [(x, y) for x in range(x0, x1 + 1)], ch, only)

    def V(self, x, y0, y1, ch, only=None):
        put(self.g, [(x, y) for y in range(y0, y1 + 1)], ch, only)

    def stamp(self, rows, x0, y0, flip=False, mask=None):
        n = self.n
        for yy, row in enumerate(rows):
            if flip: row = row[::-1]
            for xx, ch in enumerate(row):
                if ch != '.' and 0 <= x0 + xx < n and 0 <= y0 + yy < n:
                    self.g[y0 + yy][x0 + xx] = ch
                    if mask is not None: mask.add((x0 + xx, y0 + yy))

    def rim(self, chars, to):
        """上が黒縁の暗い色を、ふちの光の色にする"""
        n = self.n
        for y in range(1, n):
            for x in range(n):
                if self.g[y][x] in chars and self.g[y - 1][x] == '#': self.g[y][x] = to

    def ring(self, mask, inside_chars, ch):
        """mask のまわりの inside_chars を ch で縁取る（重なりの境目）"""
        n = self.n
        for (x, y) in list(mask):
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                X, Y = x + dx, y + dy
                if (X, Y) not in mask and 0 <= X < n and 0 <= Y < n and self.g[Y][X] in inside_chars: self.g[Y][X] = ch

    def mat(self, x, y):
        return self.c.mat[y][x] if 0 <= x < self.n and 0 <= y < self.n else None

    def grad(self, matname, cx, cy, steps):
        """steps: [(半径, 色)...] 中心からの距離で塗り分け（炎など）"""
        n = self.n
        for y in range(n):
            for x in range(n):
                if self.c.mat[y][x] == matname and self.g[y][x] != '#':
                    d = math.hypot(x + .5 - cx, y + .5 - cy)
                    for (r, ch) in steps:
                        if d < r: self.g[y][x] = ch; break

    def done(self, re=True):
        rows = ungrid(self.g)
        if re: rows = reoutline(rows)
        n = self.n
        ys = [y for y, r in enumerate(rows) if r.strip('.')]
        d = n - 1 - ys[-1]
        return (['.' * n] * d + rows[:n - d]) if d > 0 else rows


def spline(ctrl, step=0.2):
    pts = [ctrl[0]] + ctrl + [ctrl[-1]]
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        m = max(2, int(math.hypot(p2[0] - p1[0], p2[1] - p1[1]) / step))
        for k in range(m):
            t = k / m; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(ctrl[-1])
    return out

def tube(g, ctrl, widths, pal, layer_len=6.0, zbuf=None, belly=True, rings=0, mask=None):
    """太さの変わる筒を陰影付きで塗る。pal: rim, hi, base, sh, b1, b2。rings>0 で節の線"""
    n = len(g)
    S = spline(ctrl)
    L = [0.0]
    for i in range(1, len(S)):
        L.append(L[-1] + math.hypot(S[i][0] - S[i - 1][0], S[i][1] - S[i - 1][1]))
    total = L[-1] or 1
    def width(l):
        t = l / total; k = t * (len(widths) - 1); i = min(int(k), len(widths) - 2); f = k - i
        return widths[i] * (1 - f) + widths[i + 1] * f
    zb = zbuf if zbuf is not None else [[-1] * n for _ in range(n)]
    for y in range(n):
        for x in range(n):
            px, py = x + .5, y + .5
            best = None
            for i in range(len(S)):
                w = width(L[i]); d = math.hypot(px - S[i][0], py - S[i][1])
                if d <= w:
                    layer = int(L[i] / layer_len)
                    if best is None or layer > best[0] or (layer == best[0] and d < best[1]):
                        best = (layer, d, i, w)
            if best and best[0] >= zb[y][x]:
                layer, d, i, w = best
                j = min(i + 1, len(S) - 1); i0 = max(i - 1, 0)
                tx, ty = S[j][0] - S[i0][0], S[j][1] - S[i0][1]; tl = math.hypot(tx, ty) or 1
                nx, ny = -ty / tl, tx / tl
                s = ((px - S[i][0]) * nx + (py - S[i][1]) * ny) / max(w, 0.01)
                if belly and s > 0.45: ch = pal['b1'] if int(L[i] / 1.2) % 2 else pal['b2']
                elif s > 0.2: ch = pal['sh']
                elif s < -0.7: ch = pal['rim']
                elif s < -0.3: ch = pal['hi']
                else: ch = pal['base']
                if rings and int(L[i] / rings) != int((L[i] + 0.25) / rings): ch = pal['sh']
                g[y][x] = ch; zb[y][x] = layer
                if mask is not None: mask.add((x, y))
    for y in range(n):
        for x in range(n):
            if zb[y][x] < 0: continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                X, Y = x + dx, y + dy
                if 0 <= X < n and 0 <= Y < n and zb[Y][X] >= 0 and zb[Y][X] - zb[y][x] >= 2:
                    g[y][x] = pal.get('deep', 'V')
    return zb
