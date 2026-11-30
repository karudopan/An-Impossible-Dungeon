"""バジリスク 3案。胴は「太さの変わる筒」を1ドットずつ陰影付きで塗る"""
import json, sys, math
from mlib import grid, ungrid, reoutline

W = H = 24

def spline(ctrl, step=0.2):
    """Catmull-Rom で制御点をなめらかにつなぐ"""
    pts = [ctrl[0]] + ctrl + [ctrl[-1]]
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        n = max(2, int(math.hypot(p2[0] - p1[0], p2[1] - p1[1]) / step))
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(ctrl[-1])
    return out

def tube(g, ctrl, widths, pal, layer_len=6.0, zbuf=None, z0=0, belly=True):
    """pal: dict(rim, hi, base, sh, b1, b2)。腹は進む向きの右手側（下向きに進むとき左）"""
    S = spline(ctrl)
    L = [0.0]
    for i in range(1, len(S)):
        L.append(L[-1] + math.hypot(S[i][0] - S[i - 1][0], S[i][1] - S[i - 1][1]))
    total = L[-1]
    def width(l):
        t = l / total
        k = t * (len(widths) - 1); i = min(int(k), len(widths) - 2); f = k - i
        return widths[i] * (1 - f) + widths[i + 1] * f
    zb = zbuf if zbuf is not None else [[-1] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            px, py = x + .5, y + .5
            best = None
            for i in range(len(S)):
                w = width(L[i])
                d = math.hypot(px - S[i][0], py - S[i][1])
                if d <= w:
                    layer = z0 + int(L[i] / layer_len)
                    if best is None or layer > best[0] or (layer == best[0] and d < best[1]):
                        best = (layer, d, i, w)
            if best and best[0] >= zb[y][x]:
                layer, d, i, w = best
                j = min(i + 1, len(S) - 1); i0 = max(i - 1, 0)
                tx, ty = S[j][0] - S[i0][0], S[j][1] - S[i0][1]
                tl = math.hypot(tx, ty) or 1
                nx, ny = -ty / tl, tx / tl
                s = ((px - S[i][0]) * nx + (py - S[i][1]) * ny) / max(w, 0.01)
                if belly and s > 0.45: ch = pal['b1'] if int(L[i] / 1.2) % 2 else pal['b2']
                elif s > 0.2: ch = pal['sh']
                elif s < -0.7: ch = pal['rim']
                elif s < -0.3: ch = pal['hi']
                else: ch = pal['base']
                if ch == pal['base'] and (x + 2 * y) % 4 == 0: ch = pal['sh']
                if zb[y][x] >= 0 and layer - zb[y][x] >= 2:
                    pass
                g[y][x] = ch
                zb[y][x] = layer
    # 重なった段の境目に影
    for y in range(H):
        for x in range(W):
            if zb[y][x] < 0: continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                X, Y = x + dx, y + dy
                if 0 <= X < W and 0 <= Y < H and zb[Y][X] >= 0 and zb[Y][X] - zb[y][x] >= 2:
                    g[y][x] = 'V'
    return zb

def stamp(g, rows, x0, y0, flip=False):
    for yy, row in enumerate(rows):
        if flip: row = row[::-1]
        for xx, ch in enumerate(row):
            if ch != '.' and 0 <= x0 + xx < W and 0 <= y0 + yy < H:
                g[y0 + yy][x0 + xx] = ch

def fin(g):
    rows = reoutline(ungrid(g))
    ys = [y for y, r in enumerate(rows) if r.strip('.')]
    d = H - 1 - ys[-1]
    return (['.' * W] * d + rows[:H - d]) if d > 0 else rows

PURPLE = dict(rim='u', hi='p', base='u', sh='U', b1='e', b2='f')
GREEN = dict(rim='h', hi='G', base='g', sh='h', b1='y', b2='o')

# 右向きの頭（塗りだけ）。閉じ口／開き口
def head_rows(pal, open_):
    h, b, sh = pal['hi'], pal['base'], pal['sh']
    rows = [
        '..hhhh.....',
        '.hbbbbhh...',
        'hbVVbbbbhh.',
        'hbYRbbbbbbh',
        'bbbbbbbbbKb',
    ]
    if open_:
        rows += ['sbbbbbWQQQW', '.eeebQQrQQ.', '..eebWQW...', '...ebb.....']
    else:
        rows += ['sbbbbbKKKKK', '.eeebbbWbW.', '..eebbb....', '...........']
    tr = {'h': h, 'b': b, 's': sh}
    return [''.join(tr.get(ch, ch) for ch in row).ljust(11, '.')[:11] for row in rows]

CROWN = ['Y.Y.Y..', 'YYYRYY.', 'oooooo.']

# ---------- 案A：S字に立ち上がる大蛇（横向き） ----------
def candA(f=0):
    g = [['.'] * W for _ in range(H)]
    up = -1 if f else 0
    ctrl = [(0.6, 22.2), (5, 21.4), (11, 21.6), (16.4, 20.6), (18.8, 17.6), (16.2, 15.0), (11.6, 14.6), (9.0, 11.8), (10.4, 8.4 + up), (13.0, 7.0 + up)]
    tube(g, ctrl, [0.5, 1.8, 2.7, 2.8, 2.6, 2.3, 2.1], PURPLE)
    stamp(g, head_rows(PURPLE, f), 12, 3 + up)
    stamp(g, CROWN, 12, 0 + up)
    return fin(g)

# ---------- 案B：王冠のとさかの大トカゲ（四つ足） ----------
def candB(f=0):
    g = [['.'] * W for _ in range(H)]
    up = -1 if f else 0
    # 奥の脚
    for (x0, y0, x1, y1) in ([(8, 17, 9, 21), (15, 17, 16, 21)] if f == 0 else [(8, 17, 7, 21), (15, 17, 17, 21)]):
        tube(g, [(x0, y0), (x1, y1)], [1.3, 1.1], dict(rim='h', hi='h', base='h', sh='H', b1='h', b2='h'), belly=False)
    zb = tube(g, [(0.4, 13.0), (3.6, 15.6), (8.6, 16.8), (14.6, 16.2), (18.2, 13.8), (19.6, 11.6 + up)], [0.4, 1.6, 3.0, 3.0, 2.4, 2.0], GREEN)
    # 手前の脚と爪
    for (x0, y0, x1, y1) in ([(6, 18, 5, 22), (13, 18, 12, 22)] if f == 0 else [(6, 18, 7, 22), (13, 18, 11, 22)]):
        tube(g, [(x0, y0), (x1, y1)], [1.5, 1.2], dict(rim='g', hi='G', base='g', sh='h', b1='g', b2='g'), belly=False)
        for dx in (-1, 0, 1):
            if 0 <= x1 + dx < W: g[22][x1 + dx] = 'W' if dx else g[22][x1 + dx]
    # 背中のとげ
    for (x, y) in [(4, 13), (7, 13), (10, 13), (13, 13), (16, 12)]:
        g[y][x] = 'o'; g[y - 1][x] = 'Y'
    stamp(g, head_rows(GREEN, f), 13, 6 + up)
    stamp(g, CROWN, 13, 3 + up)
    return fin(g)

# ---------- 案C：とぐろを巻いて鎌首をもたげる ----------
def candC(f=0):
    g = [['.'] * W for _ in range(H)]
    up = -1 if f else 0
    zb = [[-1] * W for _ in range(H)]
    # 下の段（手前に回り込む）→ 上の段 → 首
    tube(g, [(2.4, 19.4), (6.0, 22.0), (12.0, 22.4), (18.0, 21.6), (20.6, 19.4), (18.2, 17.4), (12.0, 17.2), (6.6, 18.2), (5.2, 16.4),
             (8.4, 14.0), (14.0, 13.6), (16.0, 11.6), (14.6, 8.8 + up), (13.6, 7.2 + up)],
         [0.6, 2.6, 2.8, 2.8, 2.6, 2.4, 2.4, 2.2, 2.0], PURPLE, layer_len=5.0, zbuf=zb)
    stamp(g, head_rows(PURPLE, f), 11, 3 + up)
    stamp(g, CROWN, 11, 0 + up)
    return fin(g)

REG = {'basA': candA, 'basB': candB, 'basC': candC}
if __name__ == '__main__':
    S = {}
    for n, fn in REG.items():
        S['m_' + n + '0'] = fn(0); S['m_' + n + '1'] = fn(1)
    for k, v in S.items():
        assert len(v) == H and all(len(r) == W for r in v), k
    json.dump(S, open(sys.argv[1], 'w'))
