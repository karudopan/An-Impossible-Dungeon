# ch90 make_lib90.py が lib77.py から自動で作ったもの（180×90 の地上用）。
# 元の説明：ch77 探索先の背景（48×48）を「1枚の絵」として描くためのライブラリ。
# 物ごとに縁取りをして貼るのではなく、
#  ・全部の層を同じ光源で照らす（形の丸みから向きを出し、光源への向きで明るさを決める）
#  ・奥の層ほど空の色の空気に溶かす（空気遠近）
#  ・最後に場面ごとの少ない色数にまとめ、色調をそろえる
# という順で描く。
import math
import numpy as np
from PIL import Image

W, H = 180, 90
N = H
YY, XX = np.mgrid[0:H, 0:W].astype(float)
XC, YC = XX + 0.5, YY + 0.5


def C(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float) / 255


def mix(a, b, t):
    t = np.asarray(t, float)
    if t.ndim == 2: t = t[..., None]
    return a * (1 - t) + b * t


def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# ---- ノイズ ----
def _h(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vnoise(x, y, seed=0):
    ix, iy = np.floor(x), np.floor(y); fx, fy = x - ix, y - iy
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a, b = _h(ix, iy, seed), _h(ix + 1, iy, seed)
    c, d = _h(ix, iy + 1, seed), _h(ix + 1, iy + 1, seed)
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def fbm(x, y, seed=0, oct=3):
    t, a, s = 0, 0.5, 1
    for i in range(oct):
        t = t + a * vnoise(x * s, y * s, seed + i * 13); s *= 2; a *= 0.5
    return t / (1 - 0.5 ** oct)


# ---- 形 ----
def m_poly(pts):
    m = np.zeros((H, W), bool); n = len(pts)
    for i in range(n):
        x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % n]
        if y1 == y2: continue
        cond = (y1 > YC) != (y2 > YC)
        xi = (x2 - x1) * (YC - y1) / (y2 - y1 + 1e-9) + x1
        m ^= cond & (XC < xi)
    return m


def m_ell(cx, cy, rx, ry):
    return ((XC - cx) / rx) ** 2 + ((YC - cy) / ry) ** 2 <= 1


def m_rect(x, y, w, h):
    return (XC >= x) & (XC < x + w) & (YC >= y) & (YC < y + h)


def m_line(x0, y0, x1, y1, w):
    dx, dy = x1 - x0, y1 - y0; L2 = dx * dx + dy * dy + 1e-9
    t = np.clip(((XC - x0) * dx + (YC - y0) * dy) / L2, 0, 1)
    return np.hypot(XC - (x0 + t * dx), YC - (y0 + t * dy)) <= w / 2


def dist_in(m):
    """形の内側で、ふちからの距離。"""
    if not m.any(): return np.zeros((H, W))
    pad = np.pad(m, 1)
    edge = m & ~(pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:])
    ey, ex = np.nonzero(edge)
    d = np.min(np.hypot(XX[..., None] - ex, YY[..., None] - ey), axis=2) + 0.5
    return np.where(m, d, 0)


def dome(m, r=3.0):
    d = dist_in(m)
    return np.where(m, 1 - (1 - np.clip(d / r, 0, 1)) ** 2, 0)


def clumps(cs, r_round=None, seed=0, rough=0.0):
    """丸いかたまりの集まり（葉・雲・岩）。かたまりごとに丸みを持たせる。"""
    h = np.zeros((H, W)); m = np.zeros((H, W), bool)
    for (cx, cy, rx, *ry) in cs:
        ry = ry[0] if ry else rx * 0.85
        dd = ((XC - cx) / rx) ** 2 + ((YC - cy) / ry) ** 2
        if rough: dd = dd + (fbm(XC / 2.2, YC / 2.2, seed) - 0.5) * rough
        mk = dd <= 1
        hh = np.where(mk, np.sqrt(np.clip(1 - dd, 0, 1)), 0) * (0.6 + 0.4 * min(rx, 8) / 8)
        h = np.maximum(h, hh); m |= mk
    return m, h


class Light:
    def __init__(s, x, y, col, z=12, rad=None, k=1.0):
        s.x, s.y, s.col, s.z, s.rad, s.k = x, y, C(col) if isinstance(col, str) else col, z, rad, k


class Scene:
    def __init__(s, sky, lights, amb, shadow=None, fog=None, bands=4):
        """sky: [(y, 色), ...] の縦グラデーション。lights: 光源。amb: 環境光の色。shadow: 暗部の色み。"""
        s.sky_stops = [(y, C(c)) for y, c in sky]
        s.img = np.zeros((H, W, 3))
        for y in range(H): s.img[y, :] = s.sky_at(y + 0.5)
        s.lights = lights; s.amb = C(amb); s.shadow = C(shadow) if shadow else None
        s.fog = C(fog) if fog else None; s.bands = bands
        s.depth = np.ones((H, W)); s.objmask = np.zeros((H, W), bool)
        s.pins = []; s.fx = []

    def sky_at(s, y):
        st = s.sky_stops
        if y <= st[0][0]: return st[0][1]
        for (y0, c0), (y1, c1) in zip(st, st[1:]):
            if y <= y1: return mix(c0, c1, (y - y0) / (y1 - y0))
        return st[-1][1]

    def fogcol(s):
        if s.fog is not None: return np.broadcast_to(s.fog, (H, W, 3))
        return np.stack([np.broadcast_to(s.sky_at(y + 0.5), (W, 3)) for y in range(H)])

    def shade(s, m, h, alb, rough=1.0, spec=0.0, emis=None, bands=None, rim=0.5, ao=0.25, flat=0.0):
        """形 m（高さ h）を、全部の光源で照らした色を返す。alb は (N,N,3) か (3,)。"""
        alb = np.broadcast_to(alb, (H, W, 3)).astype(float)
        gy, gx = np.gradient(h)
        nx, ny, nz = -gx * 2.2 * rough, -gy * 2.2 * rough, np.ones((H, W))
        nl = np.sqrt(nx * nx + ny * ny + nz * nz); nx, ny, nz = nx / nl, ny / nl, nz / nl
        if flat: nx, ny, nz = nx * (1 - flat), ny * (1 - flat), nz * (1 - flat) + flat
        bands = bands or s.bands
        tot = np.zeros((H, W, 3))
        # 環境光：上向きの面ほど明るい
        tot += s.amb * (0.75 - 0.25 * ny)[..., None]
        for L in s.lights:
            vx, vy, vz = L.x - XC, L.y - YC, np.full((H, W), float(L.z))
            vl = np.sqrt(vx * vx + vy * vy + vz * vz)
            d = np.clip((nx * vx + ny * vy + nz * vz) / vl, 0, 1)
            if bands: d = np.floor(d * bands + 0.5) / bands
            fall = 1.0 if L.rad is None else np.exp(-(np.hypot(vx, vy) / L.rad) ** 2)
            tot += L.col * (d * fall * L.k)[..., None]
        c = alb * tot
        # 光の側のふちを光の色で明るく（形の輪郭は縁取りではなく光で出す）
        if rim:
            pad = np.pad(m, 1)
            for L in s.lights[:2]:
                dx = np.sign(np.round((L.x - XC) / (np.abs(L.x - XC) + np.abs(L.y - YC) + 1e-6) * 1.4))
                dy = np.sign(np.round((L.y - YC) / (np.abs(L.x - XC) + np.abs(L.y - YC) + 1e-6) * 1.4))
                nb = pad[(YY + 1 + dy).astype(int), (XX + 1 + dx).astype(int)]
                fall = 1.0 if L.rad is None else np.exp(-(np.hypot(L.x - XC, L.y - YC) / L.rad) ** 2)
                edge = m & ~nb
                c = np.where(edge[..., None], mix(c, alb * 0.4 + L.col * 0.75, rim * fall * L.k), c)
        if ao:   # 影になる側（下のふち）を少し暗く
            pad = np.pad(m, 1)
            below = ~pad[2:, 1:-1]
            c = np.where((m & below)[..., None], c * (1 - ao), c)
        if emis is not None: c = c + emis
        return c

    def put(s, m, col, depth=0.0, fogk=1.0):
        """形 m を色 col で置き、奥行き depth（0手前〜1遠く）だけ空気に溶かす。"""
        col = np.broadcast_to(col, (H, W, 3))
        f = np.clip(depth * fogk, 0, 1)
        col = mix(col, s.fogcol(), f)
        s.img = np.where(m[..., None], col, s.img)
        s.depth = np.where(m, depth, s.depth)
        if depth < 0.5: s.objmask |= m

    def obj(s, m, alb, depth=0.0, h=None, r=3.0, fogk=1.0, **kw):
        if h is None: h = dome(m, r)
        s.put(m, s.shade(m, h, alb, **kw), depth, fogk)

    def shadow_ell(s, cx, cy, rx, ry, k=0.45, only=None):
        m = m_ell(cx, cy, rx, ry)
        soft = m_ell(cx, cy, rx + 1, ry + 0.7) & ~m & ((XX + YY) % 2 == 0)
        mm = m | soft
        if only is not None: mm &= only
        col = s.img * (1 - k)
        if s.shadow is not None: col = mix(col, s.shadow * 0.5, 0.25)
        s.img = np.where(mm[..., None], col, s.img)

    def darken(s, m, k, tint=None):
        col = s.img * (1 - np.asarray(k)[..., None] if np.ndim(k) else s.img * (1 - k))
        if tint is not None: col = mix(col, C(tint), 0.25)
        s.img = np.where(m[..., None], col, s.img)

    def add(s, val, m=None):
        val = np.broadcast_to(val, (H, W, 3))
        s.img = s.img + (val if m is None else np.where(m[..., None], val, 0))

    def glow(s, x, y, col, rad, k=0.6, sy=1.0):
        d = np.hypot(XC - x, (YC - y) * sy)
        s.img = s.img + C(col) * (k * np.exp(-(d / rad) ** 2))[..., None]

    def shafts(s, x0, angle, widths, col, k=0.12, m=None):
        """斜めの光の筋。"""
        ux, uy = math.sin(angle), math.cos(angle)
        t = (XC - x0) * uy - YC * ux
        a = np.zeros((H, W))
        for (o, w) in widths: a += sstep(w, 0, np.abs(t - o)) * 1.0
        a = np.clip(a, 0, 1) * sstep(0, 30, YC + 6)
        if m is not None: a = a * m
        s.img = s.img + C(col) * (a * k)[..., None]

    def vignette(s, k=0.25, cx=W / 2, cy=H / 2):
        d = np.hypot((XC - cx) / (W * 0.7), (YC - cy) / (H * 0.7))
        s.img = s.img * (1 - k * sstep(0.45, 1.0, d))[..., None]

    def grade(s, k=0.3):
        """暗いところほど影の色みに寄せ、明るいところほど光の色みに寄せる（色調を1つにまとめる）。"""
        lum = (s.img * [0.3, 0.55, 0.15]).sum(2)
        if s.shadow is not None:
            s.img = mix(s.img, s.shadow * np.clip(lum, 0, 1)[..., None] * 1.6 + s.shadow * 0.35, k * (1 - np.clip(lum * 1.6, 0, 1)))
        L = s.lights[0]
        s.img = mix(s.img, s.img * (0.6 + 0.6 * L.col), k * np.clip(lum, 0, 1))

    def pin(s, x, y, col):
        """仕上げに置く点（星・窓の灯りなど）。色数をまとめたあとに置く。"""
        s.pins.append((int(x), int(y), col))

    def finish(s, colors=20, dither=0.035, clean=True, keep=(), pop=0.12):
        img = np.clip(s.img, 0, 1)
        if pop:   # 仕上げ：明暗と色をわずかに強めて、もやっとした感じを減らす
            lum = (img * [0.3, 0.55, 0.15]).sum(2, keepdims=True)
            img = np.clip(lum + (img - lum) * (1 + pop * 1.2), 0, 1)
            m = lum.mean()
            img = np.clip((img - m) * (1 + pop) + m, 0, 1)
        # 手前の物の色が少ない面積でも残るように、手前の点を重く数えて色を選ぶ
        flat = img.reshape(-1, 3); near = img[s.objmask].reshape(-1, 3)
        samp = np.vstack([flat] + [near] * 3)
        w = 64; hgt = (len(samp) + w - 1) // w
        samp = np.vstack([samp, np.repeat(samp[-1:], w * hgt - len(samp), 0)])
        im = Image.fromarray((samp.reshape(hgt, w, 3) * 255).round().astype(np.uint8), 'RGB')
        q = im.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, kmeans=4, dither=Image.Dither.NONE)
        pal = np.array(q.getpalette()[:colors * 3], float).reshape(-1, 3) / 255
        if keep: pal = np.vstack([pal] + [C(k)[None] for k in keep])
        B = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - 0.47
        bd = B[(YY % 4).astype(int), (XX % 4).astype(int)]
        src = img + (bd * dither)[..., None]
        dd = ((src[:, :, None, :] - pal[None, None]) ** 2).sum(3)
        idx = dd.argmin(2)
        if clean:   # 周りと少しだけ違う1点だけの色は、周りの色にそろえる（ざらつきを減らす）
            for _ in range(2):
                p = np.pad(idx, 1, mode='edge')
                nb = np.stack([p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]])
                same = (nb == nb[0]).all(0) & (nb[0] != idx)
                close = ((pal[idx] - pal[nb[0]]) ** 2).sum(2) < 0.02
                idx = np.where(same & close, nb[0], idx)
        out = pal[idx]
        for (x, y, col) in s.pins:
            if 0 <= x < W and 0 <= y < H: out[y, x] = C(col)
        s.out = out
        return out

    def image(s, scale=1):
        o = s.out if hasattr(s, 'out') else np.clip(s.img, 0, 1)
        im = Image.fromarray((o * 255).round().astype(np.uint8), 'RGB')
        return im.resize((W * scale, H * scale), Image.NEAREST) if scale > 1 else im


def ground_y(f, x):
    return f(x)


# ---- 段階の色（ランプ）で塗る：ドット絵らしく色数を絞り、影と光の色みを場面で共通にする ----
def _ramp(s, base, n=4, lo=0.62, hi=0.42, sat=1.0):
    base = C(base) if isinstance(base, str) else np.asarray(base, float)
    L = s.lights[0].col; sh = s.shadow if s.shadow is not None else base * 0.3
    out = []
    for i in range(n):
        t = -1 + 2 * i / (n - 1) if n > 1 else 0          # -1（影）〜 +1（光）
        if t < 0:
            c = mix(base, sh, -t * lo)
            c = c * (1 + t * 0.18)
        else:
            c = mix(base, L, t * hi)
            c = c * (1 + t * 0.12)
        out.append(np.clip(c, 0, 1))
    return out


def _light_I(s, m, h, rough=1.0, local=True):
    gy, gx = np.gradient(h)
    nx, ny, nz = -gx * 2.2 * rough, -gy * 2.2 * rough, np.ones((H, W))
    nl = np.sqrt(nx * nx + ny * ny + nz * nz); nx, ny, nz = nx / nl, ny / nl, nz / nl
    I = 0.35 - 0.15 * ny
    for L in s.lights:
        if L.rad is not None and not local: continue
        vx, vy, vz = L.x - XC, L.y - YC, np.full((H, W), float(L.z))
        vl = np.sqrt(vx * vx + vy * vy + vz * vz)
        d = np.clip((nx * vx + ny * vy + nz * vz) / vl, 0, 1)
        fall = 1.0 if L.rad is None else np.exp(-(np.hypot(vx, vy) / L.rad) ** 2)
        I = I + d * fall * L.k * (0.75 if L.rad is None else 0.6)
    return I


def _robj(s, m, base, depth=0.0, h=None, r=3.0, n=4, tex=None, texk=0.18, rim=True, rimk=1, fogk=1.0,
          off=0.0, lo=0.62, hi=0.42, ao=True, tint=None, rough=1.0):
    """形 m を、base から作った n 段の色で塗る。明るさは全部の光源で決め、段に分ける。"""
    if not m.any(): return
    if h is None: h = dome(m, r)
    I = _light_I(s, m, h, rough) + off - 0.2
    if tex is not None: I = I + (tex - 0.5) * texk * 2
    rp = _ramp(s, base, n + 1, lo, hi)          # いちばん明るい段はふちの光用
    idx = np.clip(np.floor(I * n - 0.5 + 0.5), 0, n - 1).astype(int)
    pad = np.pad(m, 1)
    if ao:
        bel = m & ~pad[2:, 1:-1]
        idx = np.where(bel, np.maximum(idx - 1, 0), idx)
    if rim:
        L = s.lights[0]
        dx = np.sign(np.round((L.x - XC) / (np.abs(L.x - XC) + np.abs(L.y - YC) + 1e-6) * 1.3)).astype(int)
        dy = np.sign(np.round((L.y - YC) / (np.abs(L.x - XC) + np.abs(L.y - YC) + 1e-6) * 1.3)).astype(int)
        nb = pad[(YY + 1 + dy).astype(int), (XX + 1 + dx).astype(int)]
        edge = m & ~nb
        idx = np.where(edge, np.minimum(idx + rimk, n), idx)
    cols = np.stack(rp)[idx]
    if tint is not None: cols = mix(cols, C(tint), 0.0)
    # 空気遠近：層ごとに一定の割合で、その高さの空の色に寄せる（層の中は平らなまま）
    if depth > 0:
        ys = np.nonzero(m)[0]; fy = s.sky_at(float(ys.mean()) + 0.5) if s.fog is None else s.fog
        cols = mix(cols, fy, min(1, depth * fogk))
    s.img = np.where(m[..., None], cols, s.img)
    s.depth = np.where(m, depth, s.depth)
    if depth < 0.5: s.objmask |= m


def _llight(s, x, y, col, rads, k=0.35, only=None):
    """局所の光（ランタン・結晶など）を段階の輪で足す。"""
    d = np.hypot(XC - x, YC - y)
    a = np.zeros((H, W))
    for i, r in enumerate(rads):
        edge = (d <= r + 0.5) & (d > r - 0.5) & ((XX + YY) % 2 == 0)
        a = np.maximum(a, np.where((d <= r - 0.5) | edge, (i + 1) / len(rads), 0))
    if only is not None: a = a * only
    s.img = s.img + C(col) * (a * k)[..., None]


Scene.ramp = _ramp
Scene.robj = _robj
Scene.llight = _llight


def vor(cell=7, seed=1, sy=1.25):
    """不規則な石：石ごとの明るさ（0〜1）と、すき間の印。"""
    pts = []
    for gy in range(-1, int(H * sy) // cell + 3):
        for gx in range(-1, W // cell + 3):
            pts.append((gx * cell + _h(gx, gy, seed) * cell, gy * cell / sy * 1.0 + _h(gy, gx, seed + 3) * cell / sy, _h(gx * 3, gy * 7, seed + 9)))
    P = np.array(pts)
    d = (XC[..., None] - P[:, 0]) ** 2 + ((YC[..., None] - P[:, 1]) * sy) ** 2
    o = np.argsort(d, axis=2)
    i0 = o[..., 0]; d0 = np.sqrt(np.take_along_axis(d, o[..., :1], 2)[..., 0]); d1 = np.sqrt(np.take_along_axis(d, o[..., 1:2], 2)[..., 0])
    return P[i0, 2], (d1 - d0) < 1.0, i0


def m_stone(x, y, w, h, r=None):
    """上が丸い墓石。"""
    r = r or w / 2
    return (m_rect(x, y + r, w, h - r)) | m_ell(x + w / 2, y + r, w / 2, r)


def reflect(s, y0, y1, k=0.55, tint=None, wav=True):
    """y0 を水面として、上の絵を下に映す（水に映りこむことで、上下がつながる）。"""
    src = s.img.copy()
    for y in range(int(y0), int(y1)):
        sy = int(2 * y0 - y - 1)
        if sy < 0: continue
        row = src[sy]
        if wav:
            sh = int(round(math.sin(y * 1.7) * (0.6 + (y - y0) * 0.06)))
            row = np.roll(row, sh, axis=0)
        c = row * k
        if tint is not None: c = mix(c, C(tint), 0.3)
        s.img[y] = c


def crystal(s, x, y, h, w, cols, depth=0.0, tilt=0.0):
    """角ばった結晶：光の側の面・正面・影の面を塗り分け、ふちに白い光。cols=(明, 中, 暗, ふち)。"""
    tx = x + tilt * h
    left = m_poly([(x - w, y), (tx - w * 0.75, y - h * 0.72), (tx, y - h), (tx, y)])
    right = m_poly([(tx, y), (tx, y - h), (tx + w * 0.75, y - h * 0.72), (x + w, y)])
    mid = m_poly([(x - w * 0.35, y), (tx - w * 0.3, y - h * 0.78), (tx, y - h), (tx + w * 0.3, y - h * 0.78), (x + w * 0.35, y)])
    s.put(left, np.broadcast_to(C(cols[0]), (H, W, 3)), depth)
    s.put(right, np.broadcast_to(C(cols[2]), (H, W, 3)), depth)
    s.put(mid & (XC > tx - 0.2), np.broadcast_to(C(cols[1]), (H, W, 3)), depth)
    edge = m_line(x - w, y - 0.5, tx - w * 0.75, y - h * 0.72, 0.9) | m_line(tx - w * 0.75, y - h * 0.72, tx, y - h, 0.9)
    s.put(edge & (left | right), np.broadcast_to(C(cols[3]), (H, W, 3)), depth)
