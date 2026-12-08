# 探索先の背景用ドット絵ライブラリ（48×48）。ゲーム本体のパレット・縁取り・光源の付け方に合わせる。
import math
from PIL import Image
N = 48
OL = '#1a1c2c'   # スプライトと同じ縁取り色

def hsh(a, b):
    v = math.sin(a * 127.1 + b * 311.7) * 43758.5453
    return v - math.floor(v)

class Cv:
    def __init__(s, n=N, bg='#000000'):
        s.n = n; s.p = [[bg] * n for _ in range(n)]
    def set(s, x, y, c):
        x, y = int(x), int(y)
        if c and 0 <= x < s.n and 0 <= y < s.n: s.p[y][x] = c
    def get(s, x, y):
        return s.p[y][x] if 0 <= x < s.n and 0 <= y < s.n else None
    def bands(s, cols, edges, y0=0, x0=0, x1=None):
        """縦方向の帯。境目の2行だけ規則的なディザ（ゲームの空と同じ考え方）。edges[i] は cols[i+1] が始まる行。"""
        x1 = s.n if x1 is None else x1
        for y in range(y0, s.n):
            k = sum(1 for e in edges if y >= e)
            if k >= len(cols): k = len(cols) - 1
            for x in range(x0, x1):
                c = cols[k]
                if k + 1 < len(cols) and k < len(edges):
                    e = edges[k]
                    if y == e - 1 and (x + y) % 2 == 0: c = cols[k + 1]
                    elif y == e - 2 and (x + 2 * y) % 4 == 0: c = cols[k + 1]
                s.p[y][x] = c
    def glow(s, cx, cy, rings, sy=1.0, only=None):
        """光の輪：rings=[(半径, 色), ...] を外側から。輪の境目は市松模様でぼかす。"""
        for y in range(s.n):
            for x in range(s.n):
                if only and s.p[y][x] not in only: continue
                d = math.hypot(x - cx, (y - cy) * sy)
                c = None
                for r, col in rings:
                    if d <= r - 0.5: c = col
                    elif d <= r + 0.5 and (x + y) % 2 == 0: c = col
                if c: s.p[y][x] = c
    def put(s, layer, outline=OL, out_only=None):
        if outline:
            for (x, y) in layer.edge():
                if out_only and s.get(x, y) not in out_only: continue
                s.set(x, y, outline)
        for (x, y), c in layer.d.items(): s.set(x, y, c)
    def img(s, scale=1):
        im = Image.new('RGB', (s.n, s.n))
        im.putdata([tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for row in s.p for c in row])
        return im.resize((s.n * scale, s.n * scale), Image.NEAREST) if scale > 1 else im

class L:
    def __init__(s): s.d = {}
    def set(s, x, y, c):
        x, y = int(x), int(y)
        if -2 <= x < N + 2 and -2 <= y < N + 2: s.d[(x, y)] = c
        return s
    def has(s, x, y): return (x, y) in s.d
    def rect(s, x, y, w, h, c):
        for j in range(h):
            for i in range(w): s.set(x + i, y + j, c)
        return s
    def poly(s, pts, c):
        ys = [p[1] for p in pts]; xs = [p[0] for p in pts]
        for y in range(int(min(ys)) - 1, int(max(ys)) + 2):
            for x in range(int(min(xs)) - 1, int(max(xs)) + 2):
                if inpoly(x + 0.5, y + 0.5, pts): s.set(x, y, c)
        return s
    def ell(s, cx, cy, rx, ry, c, f=None):
        for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
            for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
                if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1 and (not f or f(x, y)): s.set(x, y, c)
        return s
    def line(s, x0, y0, x1, y1, c, w=1):
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n + 1):
            t = i / max(1, n); x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t
            for k in range(w): s.set(round(x) + (k if abs(y1 - y0) > abs(x1 - x0) else 0), round(y) + (0 if abs(y1 - y0) > abs(x1 - x0) else k), c)
        return s
    def edge(s):
        out = set()
        for (x, y) in s.d:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if (x + dx, y + dy) not in s.d: out.add((x + dx, y + dy))
        return out
    def light(s, hi=None, lo=None, dx=-1, dy=-1, hi2=None, lo2=None, only=None):
        """光源方向に面した縁を明るく、反対側を暗く（スプライトと同じ左上光源）。"""
        d = dict(s.d); new = {}
        for (x, y), c in d.items():
            if only and c not in only: continue
            lit = (x + dx, y) not in d or (x, y + dy) not in d
            dark = (x - dx, y) not in d or (x, y - dy) not in d
            if hi and lit and not dark: new[(x, y)] = hi
            elif lo and dark and not lit: new[(x, y)] = lo
            elif hi2 and lit: new[(x, y)] = hi2
            elif lo2 and dark: new[(x, y)] = lo2
        s.d.update(new); return s
    def recolor(s, f):
        for k in list(s.d): 
            c = f(k[0], k[1], s.d[k])
            if c: s.d[k] = c
        return s
    def clip(s, f):
        s.d = {k: v for k, v in s.d.items() if f(*k)}; return s

def inpoly(x, y, pts):
    ins = False; n = len(pts)
    for i in range(n):
        x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: ins = not ins
    return ins

def lvl(level, x, y, n):
    """明るさ（実数）を段階に。境目の帯だけ市松でぼかす。"""
    b = math.floor(level); f = level - b
    if f > 0.78 or (f > 0.55 and (x + y) % 2 == 0): b += 1
    return max(0, min(n - 1, b))

def field(cv, f, ramp, region=None):
    for y in range(cv.n):
        for x in range(cv.n):
            if region and not region(x, y): continue
            cv.set(x, y, ramp[lvl(f(x, y), x, y, len(ramp))])

def stones(cv, ramp, cell=7, region=None, lightf=None, seed=1, crack=0):
    """不規則な石（ボロノイ）。石ごとに明るさを変え、左上を明るく右下を暗く縁取る。"""
    pts = []
    for gy in range(-1, cv.n // cell + 2):
        for gx in range(-1, cv.n // cell + 2):
            pts.append((gx * cell + hsh(gx + seed, gy) * cell, gy * cell * 0.8 + hsh(gy + seed, gx) * cell * 0.8, hsh(gx * 3, gy * 7 + seed)))
    idmap = {}
    for y in range(cv.n):
        for x in range(cv.n):
            ds = sorted(((x - px) ** 2 + ((y - py) * 1.25) ** 2, i) for i, (px, py, _) in enumerate(pts))[:2]
            idmap[(x, y)] = (ds[0][1], math.sqrt(ds[1][0]) - math.sqrt(ds[0][0]))
    for y in range(cv.n):
        for x in range(cv.n):
            if region and not region(x, y): continue
            i, gap = idmap[(x, y)]
            base = 2 + (1 if pts[i][2] > 0.66 else -1 if pts[i][2] < 0.2 else 0)
            if lightf: base += lightf(x, y)
            if gap < 1.0: c = 0 + crack
            else:
                up = idmap.get((x - 1, y - 1), (i, 9))[0] != i or idmap.get((x, y - 1), (i, 9))[0] != i
                dn = idmap.get((x + 1, y + 1), (i, 9))[0] != i or idmap.get((x, y + 1), (i, 9))[0] != i
                c = base + (1 if up else -1 if dn else 0)
            cv.set(x, y, ramp[lvl(c, x, y, len(ramp))])
