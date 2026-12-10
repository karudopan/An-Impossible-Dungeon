# ch77 探索先の背景 13か所（48×48）。lib77 で「同じ光・同じ空気」の1枚の絵として描く。
from lib77 import *

SC = {}
def scene(f): SC[f.__name__] = f; return f


# ---- 共通の部品（形と高さだけを作り、色と光は Scene が付ける） ----
def pine_m(x, base, h, w=0.42, seed=0):
    m = np.zeros((N, N), bool); tiers = max(2, int(h // 4.5))
    for i in range(tiers):
        ty = base - h + i * (h - 2) / tiers
        hw = 1.5 + (i + 1) * w * h / tiers
        by = ty + (h - 2) / tiers + 2.6
        m |= m_poly([(x, ty - 0.5), (x + hw, by), (x + hw * 0.55, by - 0.6), (x, by + 0.4), (x - hw * 0.55, by - 0.6), (x - hw, by)])
    return m


def pine_h(m, x):
    # 円すい：真ん中の軸が高い
    d = dist_in(m)
    return np.where(m, np.clip(d / 2.5, 0, 1) * 0.7 + 0.3 * np.clip(1 - np.abs(XC - x) / 6, 0, 1), 0)


def ground_line(fn):
    return np.array([fn(x + 0.5) for x in range(N)])


def below(line):
    return YC >= line[None, :]


@scene
def forest():
    sun = Light(30, -8, '#fff0b8', z=22, k=1.0)
    s = Scene(sky=[(0, '#fbf6d0'), (8, '#d6f0c0'), (20, '#9ed6b0')], lights=[sun], amb='#3d6a72', shadow='#1e3a4a', bands=3)
    s.glow(30, 1, '#ffffff', 7, 0.45)
    # 遠い森：空に溶けた平らな色
    far = ground_line(lambda x: 18.5 + 1.5 * math.sin(x * 0.55) + 1.1 * math.sin(x * 1.37 + 1))
    m = below(far); s.robj(m, '#4a9a78', depth=0.66, h=np.where(m, .4, 0), n=2, ao=False)
    # 中ほどの針葉樹
    for i, (x, hh) in enumerate(((6, 16), (12, 13), (37, 14), (42, 18), (47, 13))):
        m = pine_m(x, 28, hh); s.robj(m, '#0f4a36', depth=0.05, h=pine_h(m, x), n=3, hi=0.3, off=-0.05)
    # 森のふちの茂み（木と草地をつなぐ）
    mb, hb = clumps([(x, 26.5 + 0.8 * math.sin(x), 3.2 + (x % 3), 2.2) for x in range(-2, 52, 5)], seed=5, rough=0.4)
    s.robj(mb, '#2f7d4c', depth=0.22, h=hb, n=3, hi=0.3)
    # 草地
    gl = ground_line(lambda x: 27.5 + 0.7 * math.sin(x * 0.3))
    g = below(gl)
    s.robj(g, '#5aa84c', h=np.where(g, .3, 0), n=3, off=0.05 - np.clip((YC - 26) / 22, 0, 1) * 0.35,
           tex=fbm(XC / 2.5, YC / 1.2, 4), texk=0.16, rim=False, ao=False)
    # 小道（奥へ細くなる）
    pw = lambda y: 0.8 + (y - 26.5) * 0.36
    px = lambda y: 24 + 4 * math.sin((y - 26) * 0.17 + 0.3) - (y - 26) * 0.2
    path = np.zeros((N, N), bool)
    for y in range(27, N): path[y] = np.abs(XC[y] - px(y + 0.5)) <= pw(y + 0.5)
    s.robj(path, '#c89a64', h=np.where(path, .3, 0), n=3, off=0.02,
           tex=fbm(XC / 1.6, YC / 1.0, 9), texk=0.1, rim=False, ao=False)
    # 木漏れ日：葉の影が地面に落ちる（手前の葉と地面がつながる）
    leaf = vnoise(XC / 5.0 + YC * 0.25, YC / 2.4, 21)
    s.darken(g & (leaf < 0.36) & (YC > 31), 0.2, tint='#1e3a4a')
    # 手前のキノコ
    for (x, y, sc) in ((9, 42, 1.4), (39, 44, 1.6)):
        s.shadow_ell(x + 1.5, y + 0.5, 3 * sc, 1.0, k=0.45)
        st = m_rect(x - 0.7 * sc, y - 2 * sc, 1.6 * sc, 2.5 * sc)
        s.robj(st, '#efe2c0', h=dome(st, 1), n=2)
        cap = m_ell(x + 0.1, y - 2.3 * sc, 2.5 * sc, 1.7 * sc) & (YC < y - 1.7 * sc)
        s.robj(cap, '#e8443c', h=dome(cap, 1.8), n=3, hi=0.25)
        s.pin(x - 1, round(y - 3.2 * sc), '#fff4e0'); s.pin(x + 1, round(y - 2.6 * sc), '#fff4e0')
    # 手前の幹（額縁）
    for (x0, x1, lean) in ((-3, 3.5, 0.5), (45, 52, -0.4)):
        m = m_poly([(x0, 48), (x1, 48), (x1 + lean * 6, -1), (x0 + lean * 6, -1)])
        s.robj(m, '#4a3028', h=dome(m, 3), n=3, tex=fbm(XC * 1.2, YC / 3.5, 3), texk=0.2, off=-0.1)
    s.shadow_ell(4, 47.5, 6, 1.3, k=0.4); s.shadow_ell(45, 47.5, 6, 1.3, k=0.4)
    # 手前の葉
    mc, hc = clumps([(-2, 2, 9, 7), (6, -2, 8, 6), (11, 3.5, 5, 3.8), (50, 3, 9, 7), (42, -2, 7, 5), (37.5, 3, 4.5, 3.4), (1, 10, 4, 3.4), (47, 11, 4, 3.4)], seed=3, rough=0.5)
    s.robj(mc, '#2d7a44', h=hc, n=4, tex=fbm(XC / 1.4, YC / 1.4, 8), texk=0.14, off=-0.05)
    s.shafts(30, 0.5, [(0, 1.5), (-7, 0.9), (7, 0.9)], '#fff6c8', k=0.07)
    s.vignette(0.3)
    s.finish(30, dither=0.02, keep=('#e8443c', '#fff4e0'))
    return s


def _r(i, j):
    v = math.sin(i * 12.9898 + j * 78.233) * 43758.5453
    return v - math.floor(v)


@scene
def mine():
    lamp = Light(37.5, 16, '#ffb35a', z=8, rad=26, k=1.3)
    s = Scene(sky=[(0, '#100c12'), (48, '#100c12')], lights=[lamp, Light(24, -20, '#4a5878', z=30, k=0.25)], amb='#2a2430', shadow='#140e1c', fog='#07060a', bands=3)
    # 岩壁（全体が1つの壁。ランタンからの距離で暗くなる）
    v, gap, _ = vor(7, 4)
    wall = np.ones((N, N), bool)
    s.robj(wall, '#6a5a58', h=np.where(gap, 0.0, 0.6) + v * 0.2, n=4, tex=v, texk=0.25, rim=False, ao=False, off=-0.05)
    s.darken(gap, 0.45)
    # 坑道の奥（奥ほど闇に溶ける）
    hole = m_rect(15, 9, 18, 34)
    for i in range(5):
        k = i / 4
        x0, x1 = 15 + k * 7, 33 - k * 7; y0, y1 = 9 + k * 9, 43 - k * 11
        fr = m_rect(x0, y0, x1 - x0, y1 - y0) & ~m_rect(x0 + 1.6 - k, y0 + 1.6 - k, x1 - x0 - 3.2 + 2 * k, y1 - y0)
        if i == 0: s.put(hole, np.broadcast_to(C('#07060a'), (N, N, 3)), 1)
        s.robj(fr & hole, '#8a5a34', depth=0.35 + k * 0.6, h=dome(fr, 1), n=3)
    # 線路（手前から奥へ）
    rail = np.zeros((N, N), bool); sleep_ = np.zeros((N, N), bool)
    for y in range(28, N):
        t = (y - 28) / 20
        l, r = 22.6 - t * 7.5, 25.4 + t * 7.5
        rail[y] |= (np.abs(XC[y] - l) < 0.5 + t * 0.5) | (np.abs(XC[y] - r) < 0.5 + t * 0.5)
        if int(t * t * 9 + t * 3) != int(((y - 27) / 20) ** 2 * 9 + (y - 27) / 20 * 3):
            sleep_[y] |= (XC[y] > l - 1.5 - t * 2) & (XC[y] < r + 1.5 + t * 2)
    floor = YC > 42.5 - (np.abs(XC - 24) < 9) * 0
    s.robj(floor & ~m_rect(15, 0, 18, 42.6), '#5a4436', h=np.where(floor, .3, 0), n=3, tex=fbm(XC / 2, YC, 6), rim=False, ao=False)
    s.robj(sleep_, '#6a4428', depth=0.0, h=np.where(sleep_, .3, 0), n=2, rim=False)
    s.robj(rail, '#9aa0b0', h=np.where(rail, .5, 0), n=3)
    # トロッコ（線路の上に影を落とす）
    s.shadow_ell(23, 41.5, 8, 1.6, k=0.5)
    body = m_poly([(15.5, 32), (31.5, 32), (30, 40), (17, 40)])
    s.robj(body, '#6a6e82', h=dome(body, 2), n=4, tex=(XC.astype(int) % 4 == 0) * 0.3 + 0.35, texk=0.3)
    ore, oh = clumps([(18.5, 31.5, 2.6, 1.8), (22, 30.6, 3, 2.2), (26, 31, 2.8, 2), (29, 31.6, 2.2, 1.6)], seed=2)
    s.robj(ore & (YC < 33), '#8a7a6a', h=oh, n=3)
    for (x, y) in ((21, 30), (26, 30), (24, 31)): s.pin(x, y, '#ffe27a')
    for x in (19, 28):
        w = m_ell(x, 40.5, 1.9, 1.9); s.robj(w, '#3a3a48', h=dome(w, 1.2), n=3)
    # 木枠（手前）
    for x0 in (11, 33):
        p = m_rect(x0, 6, 4, 38); s.robj(p, '#8a5630', h=dome(p, 1.8), n=4, tex=fbm(XC * 2, YC / 4, 2), texk=0.15)
    b = m_rect(9, 4, 30, 4.5); s.robj(b, '#9a6236', h=dome(b, 1.8), n=4, tex=fbm(XC / 4, YC * 2, 3), texk=0.15)
    for (x, y) in ((12, 6), (35, 6), (12, 41), (35, 41)): s.pin(x + 1, y, '#c8c8d0')
    # ランタン
    lm = m_rect(36, 13, 3, 4.5); s.robj(lm, '#ffd27a', h=np.where(lm, .5, 0), n=2, rim=False, ao=False, off=0.6)
    s.pin(37, 12, '#3a2a2a'); s.pin(37, 17, '#3a2a2a'); s.pin(37, 14, '#fff6d0'); s.pin(37, 15, '#fff6d0')
    s.llight(37.5, 15, '#ff9a40', [14, 9, 5], k=0.12)
    s.glow(37.5, 15, '#ffb060', 4, 0.5)
    for i in range(7): s.pin(int(36 + math.sin(i * 2.3) * 8), int(14 + math.cos(i * 1.7) * 7), '#c89a6a')
    s.vignette(0.35)
    s.finish(28, keep=('#ffe27a', '#fff6d0'))
    return s


@scene
def cave():
    cl = Light(12, 34, '#5ae0ff', z=8, rad=22, k=1.2)
    pl = Light(39, 36, '#e070ff', z=8, rad=14, k=0.9)
    top = Light(30, -10, '#9ab8e0', z=30, k=0.35)
    s = Scene(sky=[(0, '#0e1a30'), (24, '#16304e'), (48, '#0e1a30')], lights=[cl, pl, top], amb='#1c2c48', shadow='#0a1020', fog='#18304c', bands=3)
    # 奥の壁（空気に溶ける）
    v, gap, _ = vor(8, 7)
    back = YC > -1
    s.robj(back, '#203654', depth=0.35, h=np.where(gap, 0, .5), n=3, tex=v, texk=0.2, rim=False, ao=False)
    # 天井とつらら（1つのかたまり）
    ceil = YC < 6 + 2 * np.sin(XC * 0.7)
    for (x, l, w) in ((6, 14, 3), (13, 9, 2.2), (20, 17, 3.4), (27, 8, 2), (33, 13, 2.8), (41, 18, 3.6), (46, 9, 2.2)):
        ceil |= m_poly([(x - w, 4), (x + w, 4), (x + 0.3, 4 + l), (x - 0.3, 4 + l)])
    s.robj(ceil, '#4a6a8e', depth=0.0, h=dome(ceil, 2.5), n=4, tex=fbm(XC, YC / 3, 2), texk=0.15)
    # 天井の穴からの光
    s.shafts(27, -0.15, [(0, 2.2)], '#9ad0ff', k=0.1)
    # 床の岩とたけのこ岩
    fl = YC > 34 + 2.5 * np.sin(XC * 0.4 + 1) + 1.5 * np.sin(XC * 1.1)
    for (x, l, w) in ((4, 12, 3.4), (44, 14, 3.6), (31, 7, 2)):
        fl |= m_poly([(x - w, 40), (x + w, 40), (x + 0.4, 40 - l), (x - 0.4, 40 - l)])
    s.robj(fl, '#3a5470', depth=0.0, h=dome(fl, 3), n=4, tex=fbm(XC / 1.5, YC / 1.5, 5), texk=0.14)
    # 地底の池（上の絵が映る）
    pool = m_ell(24, 43.5, 15, 4.2)
    s.img = np.where(pool[..., None], s.img, s.img)
    tmp = s.img.copy(); reflect(s, 39.3, 48, k=0.6, tint='#1a4060')
    s.img = np.where(pool[..., None], s.img, tmp)
    rip = pool & ((YY.astype(int) % 2 == 0) & (fbm(XC / 3, YC, 9) > 0.62))
    s.add(C('#2a6a90') * 0.35, rip)
    # 結晶（光源。まわりの岩を色づける）
    cy = ('#a8f4ff', '#4ac8f0', '#1e6a9a', '#ffffff'); pk = ('#f8c0ff', '#c060e8', '#5a2a8a', '#ffffff')
    for (x, y, h, w, cols, tl) in ((6, 41, 7, 1.8, cy, -0.15), (10, 40, 12, 2.3, cy, 0.05), (14, 40.5, 8, 1.8, cy, 0.2), (37.5, 40.5, 8, 1.9, pk, -0.1), (41, 41, 5.5, 1.5, pk, 0.2)):
        crystal(s, x, y, h, w, cols, tilt=tl)
    s.llight(10, 34, '#40c8ff', [16, 10, 5], k=0.1)
    s.llight(39, 36, '#c050ff', [11, 6], k=0.1)
    s.glow(10, 33, '#7ae8ff', 5, 0.18); s.glow(39, 35, '#e090ff', 3.5, 0.15)
    for i in range(8): s.pin(int(6 + _r(i, 4) * 38), int(14 + _r(i, 5) * 18), '#9ae8ff' if i % 2 else '#e8b0ff')
    s.vignette(0.3)
    s.finish(28, keep=('#ffffff',))
    return s


@scene
def swamp():
    moon = Light(30, 9, '#d8f0c0', z=10, k=0.6)
    wisp = Light(15, 33, '#7aff9a', z=6, rad=10, k=0.9)
    s = Scene(sky=[(0, '#16302c'), (10, '#3a6450'), (24, '#6a9478'), (30, '#5a8468')], lights=[moon, wisp], amb='#2a4a40', shadow='#0e1e1c', bands=3)
    s.glow(30, 9, '#e8ffd0', 6, 0.55); s.glow(30, 9, '#a8d8a0', 14, 0.18)
    m = m_ell(30, 9, 3.2, 3.2); s.put(m, np.broadcast_to(C('#f0ffe0'), (N, N, 3)), 0.3)

    def dead(x, base, h, w, seed):
        m = m_poly([(x - w, base), (x + w, base), (x + w * 0.4, base - h), (x - w * 0.4, base - h)])
        for i, (a, l) in enumerate(((-0.9, 0.5), (0.8, 0.45), (-0.5, 0.35), (0.6, 0.3))):
            y0 = base - h * (0.45 + i * 0.13)
            m |= m_line(x, y0, x + math.sin(a) * h * l, y0 - math.cos(abs(a)) * h * l * 0.6, max(1, w * 0.5))
        return m
    # 霧の中の枯れ木（奥ほど霧に溶ける）
    for (x, b, h, w, d) in ((6, 30, 13, 1.2, 0.72), (19, 30, 10, 1, 0.75), (40, 30, 14, 1.3, 0.7), (11, 31, 18, 1.6, 0.45), (44, 31, 19, 1.8, 0.45)):
        m = dead(x, b, h, w, x); s.robj(m, '#24302a', depth=d, h=dome(m, 1), n=2, ao=False)
    # 水面（空と木が映る）
    water = YC >= 30.5
    reflect(s, 30.5, 48, k=0.62, tint='#1a3a34')
    # 霧の帯
    for (y, k) in ((29.5, 0.3), (33, 0.18)):
        s.add(C('#a8c8a8') * k * sstep(2.6, 0, np.abs(YC - y))[..., None] * (0.6 + 0.4 * fbm(XC / 5, YC, 3))[..., None])
    # 手前の大きな枯れ木（右）
    m = dead(33, 40, 30, 2.6, 3); s.robj(m, '#3a3a30', h=dome(m, 1.6), n=3, tex=fbm(XC * 2, YC / 3, 2), texk=0.15)
    s.shadow_ell(33, 40.5, 6, 1.2, k=0.3)
    # 浮き草
    for (x, y, r) in ((20, 37, 2.6), (12, 42, 3.2), (27, 44, 3), (40, 46, 2.6), (6, 36, 2)):
        lp = m_ell(x, y, r, r * 0.4); s.robj(lp, '#4e8a3c', h=dome(lp, 1), n=3)
    # 手前の葦
    for (x, hh) in ((1, 20), (3, 15), (5, 22), (44, 18), (46, 24), (47, 14)):
        m = m_line(x, 48, x + 0.6, 48 - hh, 1.2); s.robj(m, '#2a4a2a', h=dome(m, 1), n=3)
        hd = m_rect(x - 0.2, 48 - hh - 3, 1.8, 3.4); s.robj(hd, '#6a4a2a', h=dome(hd, 1), n=2)
    # 鬼火
    for (x, y) in ((15, 33), (24, 25), (9, 23)):
        s.llight(x, y, '#5aff8a', [7, 4], k=0.1, only=water | (YC > 0))
        s.glow(x, y, '#9affb0', 1.8, 0.5); s.pin(x, y, '#e0ffe8')
    s.vignette(0.32)
    s.finish(28, keep=('#e0ffe8',))
    return s


@scene
def grave():
    moon = Light(36, 8, '#c8d0ff', z=30, k=1.2)
    s = Scene(sky=[(0, '#0e0a22'), (14, '#2a1e4a'), (26, '#4a3a6a')], lights=[moon], amb='#2a2448', shadow='#100c22', bands=3)
    s.glow(36, 8, '#b8b8ff', 13, 0.25)
    mm = m_ell(36, 8, 4.4, 4.4); s.put(mm, np.broadcast_to(C('#f4f0ff'), (N, N, 3)), 0)
    s.put(m_ell(37.4, 7, 1.2, 1) | m_ell(34.6, 9.6, 0.9, 0.8), np.broadcast_to(C('#d0cce8'), (N, N, 3)), 0)
    for i in range(14):
        x, y = int(_r(i, 9) * 47), int(_r(i, 8) * 18)
        if abs(x - 36) + abs(y - 8) > 8: s.pin(x, y, '#e8e8ff' if i % 3 else '#a8a0d8')
    # 遠い丘と柵・枯れ木
    hill = YC > 27 - 4 * np.exp(-((XC - 12) / 12) ** 2) + 1.5 * np.sin(XC * 0.25)
    s.robj(hill, '#2a2650', depth=0.3, h=np.where(hill, .4, 0), n=2, ao=False, rim=False)
    fence = hill & (YC < 27 - 4 * np.exp(-((XC - 12) / 12) ** 2) + 1.5 * np.sin(XC * 0.25) + 0) 
    for x in range(0, 48, 3):
        yb = 27 - 4 * math.exp(-((x - 12) / 12) ** 2) + 1.5 * math.sin(x * 0.25)
        m = m_rect(x, yb - 4, 1, 4); s.robj(m, '#1a1634', depth=0.15, h=np.where(m, .4, 0), n=2, ao=False, rim=False)
    tree = m_line(9, 24, 9, 12, 1.6) | m_line(9, 16, 4, 11, 1) | m_line(9, 14, 14, 9, 1) | m_line(12, 10.8, 15, 11, 1) | m_line(5.5, 12.5, 3, 13, 1)
    s.robj(tree, '#1e1838', depth=0.1, h=dome(tree, 1), n=2)
    # 草地
    g = YC > 30 + 1.2 * np.sin(XC * 0.3)
    s.robj(g, '#1e2e3a', h=np.where(g, .35, 0), n=3, tex=fbm(XC / 2, YC / 1.2, 3), texk=0.14, rim=False, ao=False, off=-0.1 - np.clip((YC - 30) / 18, 0, 1) * 0.2)
    # 墓石（奥は小さく霧に、手前は大きく。月と反対に影）
    stones = [(17, 26.5, 4, 5, 0.45), (30, 27, 3.6, 4.6, 0.45), (6, 29, 6, 8, 0.2), (35, 30, 6.4, 8.4, 0.2), (0, 37, 7.5, 10, 0.0), (41, 38, 7.5, 10, 0.0)]
    for (x, y, w, h, d) in stones:
        s.shadow_ell(x + w / 2 - 2.5 - h * 0.25, y + h - 0.3, w * 0.8 + 1, 1 + d * 0, k=0.45)
    for (x, y, w, h, d) in stones:
        m = m_stone(x, y, w, h); s.robj(m, '#a4a2c4', depth=d, fogk=0.25, h=dome(m, 1.8), n=4, off=0.12, tex=fbm(XC * 1.3, YC * 1.3, int(x)), texk=0.12)
        if w > 5: s.robj(m_rect(x + w / 2 - 0.5, y + 2, 1, 3) | m_rect(x + w / 2 - 1.5, y + 3, 3, 1), '#4a4a68', depth=d, h=None, n=2, rim=False, ao=False)
    cr = m_rect(27, 21, 1.6, 7) | m_rect(25.4, 23, 4.8, 1.4)
    s.robj(cr, '#8a86a8', depth=0.4, h=dome(cr, 0.8), n=3)
    # 地をはう霧
    for (y, k) in ((31.5, 0.14), (38.5, 0.1)):
        s.add(C('#9a90d0') * k * sstep(2.4, 0, np.abs(YC - y))[..., None] * (0.5 + 0.5 * fbm(XC / 4, YC, int(y)))[..., None])
    s.vignette(0.32)
    s.finish(28, keep=('#f4f0ff',))
    return s


@scene
def castle():
    moon = Light(8, 6, '#c0d0ff', z=12, k=0.85)
    s = Scene(sky=[(0, '#0a0e24'), (16, '#1e2a54'), (30, '#3a4a78')], lights=[moon], amb='#22284a', shadow='#0c0e22', bands=3)
    s.glow(8, 7, '#a0b8ff', 11, 0.22)
    cm = m_ell(8, 7, 3.6, 3.6) & ~m_ell(9.6, 6, 3, 3.2); s.put(cm, np.broadcast_to(C('#f4f0d8'), (N, N, 3)), 0)
    for i in range(12):
        x, y = int(_r(i, 21) * 47), int(_r(i, 22) * 16)
        if abs(x - 8) + abs(y - 7) > 6: s.pin(x, y, '#e0e8ff' if i % 3 else '#8a9ad0')
    # 遠い山
    mt = YC > 27 - 6 * np.exp(-((XC - 40) / 9) ** 2) - 3 * np.exp(-((XC - 4) / 7) ** 2) + 0.8 * np.sin(XC * 0.9)
    s.robj(mt, '#2e3a66', depth=0.55, h=dome(mt, 3) * 0.5, n=2, ao=False)
    # 丘
    hill = YC > 33 - 3.5 * np.exp(-((XC - 24) / 14) ** 2)
    s.robj(hill, '#24304a', depth=0.15, h=dome(hill, 4) * 0.5, n=3, rim=True, ao=False, tex=fbm(XC / 2, YC / 2, 1), texk=0.1)
    # 城（月の側が明るい1つの建物）
    body = m_rect(14, 17, 20, 14)
    for x in range(14, 34, 3): body |= m_rect(x, 15.5, 2, 1.6)
    keep = m_rect(20, 10, 8, 8)
    for x in (20, 23.2, 26.4): keep |= m_rect(x, 8.6, 1.6, 1.5)
    tw = m_rect(10.5, 13, 5, 18) | m_rect(32.5, 13, 5, 18)
    roofs = m_poly([(10, 13.3), (13, 5), (16, 13.3)]) | m_poly([(32, 13.3), (35, 5), (38, 13.3)]) | m_poly([(23.5, 9), (24, 2), (24.5, 9)])
    build = body | keep | tw
    v, gap, _ = vor(3, 11, 1.8)
    s.robj(build, '#5a6488', depth=0.2, h=np.where(tw, np.clip(1 - np.abs(XC - np.where(XC < 24, 13, 35)) / 2.5, 0, 1) * 0.6, 0.25) + np.where(keep & ~tw, 0.35, 0),
           n=4, tex=v, texk=0.06)
    s.robj(roofs, '#5a3a6a', depth=0.2, h=np.where(roofs, np.clip(1 - np.abs(XC - np.where(XC < 20, 13, np.where(XC > 30, 35, 24))) / 3, 0, 1), 0), n=3)
    gate = m_rect(22, 26, 4, 5) | m_ell(24, 26, 2, 2); s.put(gate, np.broadcast_to(C('#0a0a18'), (N, N, 3)), 0.2)
    for (x, y) in ((17, 20), (20, 23), (29, 20), (31, 24), (12, 18), (13, 24), (35, 18), (36, 23), (22, 13), (25, 13)):
        s.pin(x, y, '#ffcc5a'); s.pin(x, y + 1, '#e08a3a')
    s.llight(24, 30, '#ffa040', [5, 3], k=0.08)
    # 城のふもとの霧
    s.add(C('#7a8ac0') * 0.22 * sstep(3, 0, np.abs(YC - 31.5))[..., None] * (0.5 + 0.5 * fbm(XC / 4, YC, 2))[..., None])
    # 道
    rd = np.zeros((N, N), bool)
    for y in range(31, N): rd[y] = np.abs(XC[y] - (24 + (y - 31) * 0.35 + 2 * math.sin((y - 31) * 0.3))) < 1 + (y - 31) * 0.3
    s.robj(rd & hill, '#4a4a5a', h=np.where(rd, .3, 0), n=2, rim=False, ao=False)
    # 手前の針葉樹（額縁）
    for (x, b, hh) in ((3, 50, 26), (8, 50, 17), (44, 50, 28), (39, 50, 16)):
        m = pine_m(x, b, hh, w=0.45); s.robj(m, '#14262e', h=pine_h(m, x), n=3, hi=0.25, off=-0.1)
    s.vignette(0.3)
    s.finish(28, keep=('#ffcc5a', '#f4f0d8'))
    return s


@scene
def volcano():
    crater = Light(26, 12, '#ff8a2a', z=8, rad=30, k=1.2)
    s = Scene(sky=[(0, '#1e0a14'), (14, '#5a1a1e'), (28, '#c04a24'), (34, '#e0782e')], lights=[crater, Light(24, 52, '#ff6a20', z=6, rad=20, k=0.8)], amb='#3a1a20', shadow='#160810', bands=3)
    # 煙（下から火口の光で照らされる）
    sm, sh = clumps([(24, 7, 6, 4), (18, 3, 6, 3.6), (30, 2, 7, 4), (11, 1, 6, 3), (38, -1, 7, 4)], seed=6, rough=0.6)
    s.robj(sm, '#6a4040', depth=0.15, h=sh, n=4, off=0.1)
    # 遠い尾根
    rg = YC > 30 + 2 * np.sin(XC * 0.35) + 1.2 * np.sin(XC * 1.1 + 2)
    s.robj(rg, '#5a2224', depth=0.6, h=np.where(rg, .4, 0), n=2, ao=False)
    # 火山
    vol = m_poly([(-6, 48), (19, 13), (22, 12.2), (30, 12.2), (33, 13), (54, 48)])
    tex = fbm(XC / 2.2, YC / 1.4, 3)
    hv = np.clip(1 - np.abs(XC - 26) / 26, 0, 1) * 0.8 + dome(vol, 4) * 0.2
    s.robj(vol, '#4a2a26', depth=0.08, h=hv, n=4, tex=tex, texk=0.18)
    # 溶岩の川（光る）
    lava = np.zeros((N, N), bool)
    for (x0, a, f, wd) in ((25, 14, 0.25, 0.7), (27, -4, 0.2, 0.6), (23, -16, 0.32, 0.55)):
        for y in range(13, N):
            t = (y - 13) / 35
            x = x0 + a * t + 1.6 * math.sin(y * f) * t
            lava[y] |= np.abs(XC[y] - x) < wd * (0.8 + t * 1.2)
    lava &= vol
    lt = fbm(XC / 1.2, YC / 1.2, 12)
    lc = mix(C('#ff7a1a'), C('#ffe070'), (lt > 0.55) * 1.0)
    s.put(lava, lc, 0)
    s.llight(25, 30, '#ff5a10', [12, 7], k=0.08, only=vol & ~lava)
    cr = m_ell(26, 12.6, 4.6, 1.6); s.put(cr, np.broadcast_to(C('#ffd060'), (N, N, 3)), 0)
    s.glow(26, 11, '#ffa040', 7, 0.45)
    # 手前の岩（溶岩の光でふちが光る）
    rk, rh = clumps([(3, 45, 7, 5), (10, 48, 6, 4), (44, 44, 7, 6), (38, 48, 6, 3.5)], seed=9, rough=0.5)
    s.robj(rk, '#2a1618', h=rh, n=3, tex=fbm(XC, YC, 4), texk=0.15, off=-0.05)
    for i in range(14): s.pin(int(_r(i, 31) * 46) + 1, int(_r(i, 32) * 28), '#ffb050' if i % 2 else '#ff7030')
    s.vignette(0.28)
    s.finish(28, keep=('#ffe070', '#ffd060'))
    return s


@scene
def witchwood():
    pot = Light(24, 36, '#6aff7a', z=7, rad=22, k=1.25)
    moon = Light(30, 4, '#d0b0ff', z=16, k=0.4)
    s = Scene(sky=[(0, '#12081e'), (16, '#2e1846'), (30, '#40245a')], lights=[pot, moon], amb='#2a1840', shadow='#0e0618', bands=3)
    s.glow(30, 5, '#c8a0ff', 8, 0.3)
    mm = m_ell(30, 5, 3.4, 3.4); s.put(mm, np.broadcast_to(C('#ead8ff'), (N, N, 3)), 0)
    # 遠いねじれ木
    for (x, d) in ((8, 0.6), (17, 0.65), (38, 0.6), (45, 0.62)):
        m = m_line(x, 34, x + 1.5 * math.sin(x), 14, 2) | m_line(x + 1, 20, x + 5 * (1 if x < 24 else -1), 13, 1.2) | m_line(x, 24, x - 4 * (1 if x < 24 else -1), 18, 1.2)
        s.robj(m, '#24163a', depth=d * 0.6, h=dome(m, 1), n=2, ao=False)
    # 地面（大釜の光で真ん中が明るい）
    g = YC > 33 + 1 * np.sin(XC * 0.4)
    s.robj(g, '#3a2a40', h=np.where(g, .3, 0), n=4, tex=fbm(XC / 2, YC / 1.2, 7), texk=0.14, rim=False, ao=False)
    # 手前のねじれた大木（大釜の側のふちが緑に光る）
    for side in (-1, 1):
        x0 = 24 + side * 20          # -1 が左、1 が右
        sw = lambda y: x0 + side * (2.5 * math.sin(y * 0.18) + (48 - y) * 0.06)
        tr = np.zeros((N, N), bool)
        for y in range(N):
            w = 3.2 + (48 - y) * -0.02 + (2.5 if y > 42 else 0) * (y - 42) / 6
            tr[y] = np.abs(XC[y] - sw(y + 0.5)) < w
        bx, by = sw(14), 14
        tr |= m_line(bx, by, bx - side * 12, 5, 2.2) | m_line(bx - side * 8, 7.5, bx - side * 13, 11, 1.3) | m_line(bx - side * 4, 10, bx - side * 9, 15, 1.1)
        tr |= m_line(sw(24), 24, sw(24) - side * 7, 21, 1.4)
        s.robj(tr, '#5a4260', h=dome(tr, 2.2), n=4, tex=fbm(XC * 1.4, YC / 3, 5 + side), texk=0.16, off=0.0)
    # 大釜（地面に影、まわりを緑に照らす）
    s.shadow_ell(24, 43.5, 9, 1.6, k=0.5)
    s.llight(24, 36, '#40ff60', [17, 11, 6], k=0.07)
    pt = m_ell(24, 39, 7, 5) & (YC > 35)
    s.robj(pt, '#3a3a4a', h=dome(pt, 3), n=4)
    rim_ = m_ell(24, 35.5, 7.6, 1.6); s.robj(rim_, '#5a5a6a', h=dome(rim_, 1), n=3)
    brew = m_ell(24, 35.4, 6.2, 1.0); s.put(brew, np.broadcast_to(C('#8aff6a'), (N, N, 3)), 0)
    for (x, y) in ((19, 44), (29, 44)): s.robj(m_rect(x - 1, y - 1.5, 2, 2.5), '#2a2a36', n=2)
    s.glow(24, 33, '#7aff70', 6, 0.35)
    for (x, y) in ((22, 32), (26, 30), (24, 27), (21, 29), (27, 33)): s.pin(x, y, '#c8ffb0')
    for (x, y, r) in ((25, 31, 1.2), (22, 28.5, 0.9)):
        b = m_ell(x, y, r, r) & ~m_ell(x - 0.3, y - 0.3, r * 0.5, r * 0.5); s.put(b, np.broadcast_to(C('#8aff6a'), (N, N, 3)), 0)
    # 光るキノコ
    for (x, y, sc) in ((10, 44, 1.2), (37, 45, 1.3), (14, 46, 0.8)):
        st = m_rect(x - 0.5, y - 2 * sc, 1.2, 2 * sc); s.robj(st, '#c8c0d8', n=2)
        cp = m_ell(x + 0.1, y - 2 * sc, 2 * sc, 1.2 * sc) & (YC < y - 1.6 * sc); s.robj(cp, '#5ae0e8', h=dome(cp, 1), n=3, off=0.35)
        s.glow(x, y - 2.5 * sc, '#5ae8f0', 2.6, 0.25)
    s.vignette(0.3)
    s.finish(28, keep=('#8aff6a', '#c8ffb0', '#ead8ff', '#5ae0e8'))
    return s


@scene
def ruins():
    sun = Light(42, 9, '#ffd890', z=10, k=1.15)
    s = Scene(sky=[(0, '#3e78c0'), (10, '#9ab8d0'), (19, '#f8d090'), (26, '#ffe4a8')], lights=[sun], amb='#c08a6a', shadow='#7a4048', bands=3)
    s.glow(42, 9, '#fff4c8', 3.5, 0.9); s.glow(42, 9, '#ffd080', 9, 0.2)
    # 遠いピラミッド（日の側が明るい面、反対は影の面）
    pyr = m_poly([(2, 27), (15, 11), (28, 27)])
    face_l = pyr & (XC < 15 + (YC - 11) * 0.12)
    s.put(pyr, np.broadcast_to(mix(C('#f0c080'), C('#ffe0a0'), 0.45), (N, N, 3)), 0.45)
    s.put(face_l, np.broadcast_to(mix(C('#9a6a6a'), C('#ffe0a0'), 0.35), (N, N, 3)), 0.45)
    for y in range(13, 27, 2): s.darken(pyr & (np.abs(YC - y - 0.5) < 0.5), 0.07)
    s.put(m_rect(14, 22.5, 2, 4.5) & pyr, np.broadcast_to(C('#7a5a5a'), (N, N, 3)), 0.4)
    # 砂丘
    d1 = YC > 26.5 + 2 * np.sin(XC * 0.18 + 1)
    s.robj(d1, '#f0b870', depth=0.2, h=dome(d1, 6) * 0.6 + np.clip(np.sin(XC * 0.18 + 1), 0, 1) * 0.3, n=3, ao=False)
    d2 = YC > 33 + 3 * np.sin(XC * 0.12 + 3)
    s.robj(d2, '#f4b462', off=0.3, h=dome(d2, 7) * 0.6, n=4, tex=(np.sin(XC * 0.6 + YC * 1.8) > 0.6) * 0.6 + 0.2, texk=0.12, ao=False)
    # 長い影（日と反対へ）
    for (x, y, w, l) in ((29, 38, 5.6, 16), (38.5, 39, 4.6, 10)):
        sh = m_poly([(x, y - 0.5), (x + w, y - 0.5), (x + w - l, y + 2.6), (x - l, y + 2.6)])
        s.darken(sh & d2, 0.32, tint='#3a2a48')
    # こわれた柱
    for (x, y, w, h, tilt) in ((29, 38, 5.6, 19, 0), (38.5, 39, 4.6, 10, 0)):
        col = m_rect(x, y - h, w, h)
        s.robj(col, '#fff0d0', h=np.where(col, np.clip(1 - np.abs(XC - x - w / 2) / (w / 2 + 0.5), 0, 1), 0), n=4,
               tex=((XC - x).astype(int) % 2 == 0) * 0.4 + 0.3, texk=0.12)
        cap = m_rect(x - 1, y - h - 1.8, w + 2, 2); s.robj(cap, '#f0e4c8', h=dome(cap, 1), n=3)
        brk = m_poly([(x - 1, y - h - 1.8), (x + w + 1, y - h - 1.8), (x + w + 1, y - h - 3.4 + (x % 3)), (x + w * 0.5, y - h - 1.8 - 2.6), (x - 1, y - h - 2.6)])
        if h < 15: s.put(brk, np.broadcast_to(C('#c8b8a0'), (N, N, 3)), 0)
    # 手前の石のかけら（砂に半分うまる）
    for (x, y, w, h) in ((6, 42, 8, 4), (19, 45, 4, 2.4)):
        blk = m_poly([(x, y), (x + 1, y - h), (x + w, y - h + 0.6), (x + w + 0.8, y)])
        s.shadow_ell(x + w / 2 - 3, y + 0.6, w * 0.7, 1, k=0.3)
        s.robj(blk, '#c8b090', h=dome(blk, 1.6), n=4)
        s.robj(m_ell(x + w / 2, y + 0.3, w * 0.6, 1) & ~blk & (YC > y - 0.5), '#e0a868', n=2, rim=False)
    s.add(C('#ffe8b0') * 0.12 * sstep(5, 0, np.abs(YC - 27))[..., None])
    s.vignette(0.16)
    s.finish(28, keep=('#fff4c8',))
    return s


def cloud_sea(s, y0, base, depth=0.0, seed=1, amp=2.0, n=4, off=0.1):
    cs = [(x, y0 + amp * math.sin(x * 0.7 + seed) + (_r(x, seed) - 0.5) * 2, 4 + _r(x, seed + 1) * 2.5, 3 + _r(x, seed + 2) * 1.5) for x in range(-4, 54, 5)]
    m, h = clumps(cs, seed=seed, rough=0.3)
    m |= YC > y0 + 2
    h = np.where(YC > y0 + 2, np.maximum(h, 0.35), h)
    s.robj(m, base, depth=depth, h=h, n=n, off=off, rim=True, ao=False)


@scene
def dragonnest():
    sun = Light(6, 4, '#fff4d0', z=18, k=1.0)
    s = Scene(sky=[(0, '#2a6ac8'), (16, '#6aaee8'), (30, '#bce4f8')], lights=[sun], amb='#5a7aa8', shadow='#2a3a6a', bands=3)
    s.glow(6, 4, '#ffffff', 8, 0.35)
    # 遠い雪山
    for (cx, w, top) in ((10, 14, 14), (40, 16, 11), (27, 10, 18)):
        m = m_poly([(cx - w, 34), (cx, top), (cx + w, 34)])
        s.robj(m, '#6a7ab0', depth=0.55, h=np.where(m, np.clip(1 - np.abs(XC - cx) / w, 0, 1), 0), n=2, ao=False)
        snow = m & (YC < top + 4 + np.sin(XC * 1.3) * 0.8)
        s.robj(snow, '#f0f4ff', depth=0.45, h=np.where(snow, np.clip(1 - np.abs(XC - cx) / w, 0, 1), 0), n=2, ao=False)
    # 遠い雲の海
    cloud_sea(s, 31, '#d8e8f8', depth=0.35, seed=2, amp=1.2, n=3)
    # 遠くを飛ぶ竜の影
    dr = m_line(8, 22, 14, 21, 1) | m_poly([(10, 21.6), (12.5, 17.5), (12.5, 21.4)]) | m_poly([(11, 21.6), (9, 19), (10.5, 21.3)])
    s.robj(dr, '#3a4a7a', depth=0.4, n=2, rim=False, ao=False)
    # 岩山（雲の中から立ち上がる）
    crag = m_poly([(20, 48), (22, 30), (24.5, 22), (28, 19.5), (37, 19), (41, 22), (43, 32), (46, 48)])
    v, gap, _ = vor(5, 14, 0.7)
    s.robj(crag, '#7a7488', h=np.clip(1 - np.abs(XC - 33) / 12, 0, 1) * 0.8 + dome(crag, 3) * 0.3, n=4, tex=v, texk=0.16)
    s.darken(crag & gap & (YC > 21), 0.25)
    # 巣と卵（卵の下半分を巣が包む）
    egg = m_ell(32.5, 14.5, 3.8, 4.8)
    s.robj(egg, '#f4e4c0', h=dome(egg, 3), n=4, hi=0.3)
    for (x, y) in ((31, 12), (34, 14), (31.5, 16)): s.pin(x, y, '#c08a5a')
    nest = (m_ell(32.5, 19, 8.6, 2.8) & (YC > 17.2)) | m_ell(32.5, 20.6, 7, 1.5)
    nt = (np.sin(XC * 1.7 + YC * 2.9) > 0.1) * 0.5 + (np.sin(XC * 1.9 - YC * 3.1) > 0.4) * 0.3
    s.robj(nest, '#a06a3a', h=dome(nest, 1.8), n=4, tex=nt, texk=0.22)
    for (x0, y0, x1, y1) in ((23, 17.5, 26.5, 19), (39, 17.2, 42.5, 16), (25, 20, 22.5, 21.5), (40.5, 20, 43, 21)):
        s.robj(m_line(x0, y0, x1, y1, 0.9), '#a06a3a', n=2, rim=False)
    # 手前の雲（岩山のすそを隠す）
    cloud_sea(s, 41, '#f4f8ff', depth=0.0, seed=7, amp=1.6, n=4, off=0.15)
    s.vignette(0.18)
    s.finish(28, keep=('#ffffff',))
    return s


@scene
def abyssgate():
    portal = Light(24, 26, '#c060ff', z=6, rad=20, k=1.3)
    s = Scene(sky=[(0, '#12060e'), (18, '#3a0e1a'), (34, '#5a1a1e')], lights=[portal, Light(24, -10, '#c05a60', z=30, k=0.55), Light(5, 34, '#ff8a3a', z=5, rad=10, k=0.9), Light(43, 34, '#ff8a3a', z=5, rad=10, k=0.9)],
              amb='#2a1018', shadow='#0e040a', bands=3)
    sm, sh = clumps([(6, 6, 9, 4), (20, 3, 9, 3.6), (36, 5, 10, 4.2), (48, 2, 7, 3)], seed=4, rough=0.6)
    s.robj(sm, '#3a1620', depth=0.3, h=sh, n=3, off=0.05)
    rg = YC > 30 + 2.5 * np.sin(XC * 0.3) + np.sin(XC * 1.3)
    s.robj(rg, '#2a0e16', depth=0.4, h=np.where(rg, .4, 0), n=2, ao=False)
    # 地面（溶岩のひび）
    g = YC > 37
    s.robj(g, '#3a2026', h=np.where(g, .3, 0), n=3, tex=fbm(XC / 2, YC / 1.4, 8), texk=0.14, rim=False, ao=False)
    crk = np.zeros((N, N), bool)
    for pts in (((2, 44), (7, 42.5), (11, 45), (16, 43.5)), ((31, 46), (35, 43), (40, 44.5), (46, 42)), ((18, 40), (22, 41.5), (26, 40.5), (30, 41.5)), ((8, 47.5), (13, 47))):
        for a, b in zip(pts, pts[1:]): crk |= m_line(a[0], a[1], b[0], b[1], 0.8)
    s.add(C('#ff5a1a') * 0.25, m_line(2, 44, 16, 43.5, 3) | m_line(31, 46, 46, 42, 3))
    crk &= g
    s.put(crk, np.broadcast_to(C('#ff7a2a'), (N, N, 3)), 0)
    # 門の中の渦（光源）
    inner = m_rect(13, 12, 22, 26)
    ang = np.arctan2(YC - 25, XC - 24); rr = np.hypot(XC - 24, (YC - 25) * 0.85)
    sw = np.sin(ang * 2 + rr * 0.55) * 0.5 + 0.5
    pc = mix(C('#3a0e5a'), C('#a040e0'), sw[..., None] * 0.8)
    pc = mix(pc, C('#f0c8ff'), np.clip(1 - rr / 7, 0, 1)[..., None] ** 1.5)
    s.put(inner, pc, 0)
    # 門の柱とまぐさ（内側のふちが紫に光る）
    v, gap, _ = vor(4, 8, 1.6)
    pl = m_rect(8, 12, 5.5, 26) | m_rect(34.5, 12, 5.5, 26)
    lin = m_poly([(5, 6), (43, 6), (41, 12), (7, 12)])
    s.robj(pl | lin, '#6a5a62', h=dome(pl | lin, 2.2), n=4, tex=v, texk=0.1)
    s.darken((pl | lin) & gap, 0.12)
    for (x, y, w, h) in ((7, 37, 7.5, 2.4), (33.5, 37, 7.5, 2.4)):
        b = m_rect(x, y, w, h); s.robj(b, '#4a3a42', h=dome(b, 1), n=3)
    sk = m_ell(24, 6.5, 3, 2.8) | m_rect(22.4, 8, 3.2, 2.2)
    s.robj(sk, '#e8dcc8', h=dome(sk, 1.5), n=3)
    s.pin(23, 7, '#ff3a3a'); s.pin(25, 7, '#ff3a3a'); s.pin(24, 9, '#5a3a3a')
    s.llight(24, 25, '#b050ff', [14, 9], k=0.08, only=~inner)
    s.glow(24, 25, '#e0a0ff', 8, 0.3)
    # かがり火
    for x in (5, 43):
        st = m_rect(x - 1, 31, 2, 8); s.robj(st, '#3a2a30', n=3)
        bw = m_rect(x - 2.4, 29.5, 4.8, 2); s.robj(bw, '#5a4a4a', n=3)
        fl = m_poly([(x - 2, 29.5), (x - 1, 26), (x, 24), (x + 1, 26.5), (x + 2, 29.5)])
        s.put(fl, mix(C('#ff7a2a'), C('#ffe070'), (YC > 27.5) * 1.0), 0)
        s.glow(x, 27, '#ff9a40', 4, 0.4)
    for i in range(12): s.pin(int(_r(i, 41) * 46) + 1, int(_r(i, 42) * 34), '#ff9a50' if i % 2 else '#c060ff')
    s.vignette(0.3)
    s.finish(28, keep=('#ffe070', '#f0c8ff'))
    return s


@scene
def demoncastle():
    moon = Light(30, 12, '#ff5a4a', z=-2, k=1.1)       # 城の後ろの赤い月：ふちだけを照らす逆光
    bolt = Light(6, 4, '#e8d8ff', z=14, k=0.45)
    s = Scene(sky=[(0, '#1a0610'), (12, '#5a1020'), (26, '#8a2228'), (34, '#4a0e18')], lights=[moon, bolt], amb='#2a0e1a', shadow='#0e0408', bands=3)
    s.glow(30, 12, '#ff6a50', 15, 0.3)
    mm = m_ell(30, 12, 8, 8); s.put(mm, mix(np.broadcast_to(C('#ff8a6a'), (N, N, 3)), C('#d03a3a'), (fbm(XC / 2, YC / 2, 5) > 0.55) * 0.5), 0.1)
    cl, ch = clumps([(4, 4, 9, 3), (16, 9, 6, 2), (44, 6, 8, 3), (38, 20, 6, 1.6)], seed=8, rough=0.5)
    s.robj(cl, '#3a0e1c', depth=0.1, h=ch, n=3)
    # 稲妻
    pts = [(9, 0), (7, 5), (10, 8), (6, 14), (8, 17), (5, 22)]
    lb = np.zeros((N, N), bool)
    for (a, b) in zip(pts, pts[1:]): lb |= m_line(a[0], a[1], b[0], b[1], 1.1)
    s.put(lb, np.broadcast_to(C('#f4ecff'), (N, N, 3)), 0); s.glow(7, 10, '#c0a0ff', 5, 0.25)
    # 魔王城（逆光のかげ。ふちが赤く光る）
    cs = m_rect(12, 22, 24, 18)
    for (x, w, top) in ((12, 5, 12), (31, 5, 12), (20, 8, 6), (17, 3, 16), (28, 3, 16)):
        cs |= m_rect(x, top, w, 40 - top)
        cs |= m_poly([(x - 0.8, top + 0.4), (x + w / 2, top - 6 - w * 0.4), (x + w + 0.8, top + 0.4)])
    for x in range(12, 36, 3): cs |= m_rect(x, 20.6, 1.8, 1.6)
    s.robj(cs, '#2a0e18', h=np.where(cs, .5, 0), n=3, rim=True, rimk=2, off=-0.1)
    for (x, y) in ((14, 18), (33, 18), (23, 12), (24, 12), (18, 26), (29, 26), (15, 30), (32, 30), (22, 22), (26, 22)):
        s.pin(x, y, '#ff5a3a'); s.pin(x, y + 1, '#c02a2a')
    gt = m_rect(21.5, 33, 5, 7) | m_ell(24, 33, 2.5, 2.5); s.put(gt, np.broadcast_to(C('#ff6a3a'), (N, N, 3)), 0)
    s.glow(24, 37, '#ff5a2a', 5, 0.25)
    # 岩場ととげ（手前）
    g = YC > 40 + np.sin(XC * 0.5)
    for (x, h, w) in ((2, 16, 3), (7, 10, 2.4), (41, 14, 3), (46, 18, 3.2), (37, 8, 2)):
        g |= m_poly([(x - w, 46), (x + w, 46), (x + 0.3, 46 - h), (x - 0.3, 46 - h)])
    s.robj(g, '#3a1a22', h=dome(g, 2), n=3, tex=fbm(XC, YC, 6), texk=0.14, rimk=1)
    rd = g & (np.abs(XC - 24) < 2.5 + (YC - 40) * 0.6) & (YC > 40)
    s.robj(rd, '#5a2a2e', h=np.where(rd, .3, 0), n=2, rim=False, ao=False)
    for i in range(10): s.pin(int(_r(i, 51) * 46) + 1, int(10 + _r(i, 52) * 30), '#ff7a4a')
    s.vignette(0.3)
    s.finish(28, keep=('#f4ecff', '#ff5a3a', '#ff8a6a'))
    return s


@scene
def skytemple():
    sun = Light(7, 5, '#fff6d8', z=18, k=1.05)
    s = Scene(sky=[(0, '#3a8ae8'), (18, '#8ad0f8'), (32, '#d8f4ff')], lights=[sun], amb='#6a9ad8', shadow='#3a5aa0', bands=3)
    s.glow(7, 5, '#ffffff', 5, 0.8); s.glow(7, 5, '#fff8d0', 13, 0.25)
    # 遠い浮島
    for (x, y, w) in ((40, 14, 5), (6, 24, 3.5)):
        top = m_ell(x, y, w, 1.2); bot = m_poly([(x - w, y), (x + w, y), (x + 0.5, y + w * 1.1)])
        s.robj(top, '#8ad08a', depth=0.55, n=2, ao=False); s.robj(bot & ~top, '#9a8aa8', depth=0.55, n=2, ao=False)
    # 雲の海
    cloud_sea(s, 33, '#f0f6ff', depth=0.2, seed=3, amp=1.6, n=4, off=0.12)
    # 浮島
    isl_top = m_ell(25, 33, 14, 2.6)
    isl = m_poly([(11, 33), (39, 33), (34, 39), (29, 44), (25, 47), (21, 43), (15, 38)])
    v, gap, _ = vor(4, 21, 1.0)
    s.robj(isl & ~isl_top, '#8a6a5a', h=np.clip(1 - np.abs(XC - 24) / 14, 0, 1) * 0.6 + dome(isl, 2) * 0.3, n=4, tex=v, texk=0.15)
    s.robj(isl_top, '#6ac86a', h=dome(isl_top, 1.5), n=3, hi=0.3)
    # 神殿（日の側が明るく、反対は空の青い影）
    base = m_rect(14, 30, 22, 2.4); s.robj(base, '#f4f0ff', h=dome(base, 1), n=4)
    for x in (15.5, 20.5, 25.5, 30.5):
        c = m_rect(x, 16, 3, 14)
        s.robj(c, '#f4f0ff', h=np.where(c, np.clip(1 - np.abs(XC - x - 1.5) / 2, 0, 1), 0), n=4)
    s.darken(m_rect(18.5, 16, 2, 14) | m_rect(23.5, 16, 2, 14) | m_rect(28.5, 16, 2, 14), 0.0)
    inner = m_rect(18.5, 16, 2, 14) | m_rect(23.5, 16, 2, 14) | m_rect(28.5, 16, 2, 14)
    s.put(inner, np.broadcast_to(C('#5a7ac8'), (N, N, 3)), 0)
    arch = m_rect(14, 13.5, 22, 2.6); s.robj(arch, '#e8e4f8', h=dome(arch, 1), n=4)
    ped = m_poly([(13, 13.6), (25, 7), (37, 13.6)]); s.robj(ped, '#f8f4ff', h=np.where(ped, np.clip(1 - np.abs(XC - 25) / 12, 0, 1), 0), n=4)
    s.robj(m_poly([(17, 12.6), (25, 8.6), (33, 12.6)]), '#d8d4f0', n=2, rim=False, ao=False)
    gd = m_ell(25, 5.5, 1.5, 1.5) | m_rect(24.4, 3, 1.2, 5); s.robj(gd, '#ffcc4a', h=dome(gd, 1), n=3, off=0.2)
    s.glow(25, 5, '#fff0a0', 3, 0.3)
    # 手前の雲（島の下を隠す）
    cloud_sea(s, 43, '#ffffff', depth=0.0, seed=9, amp=1.8, n=4, off=0.18)
    for (x, y) in ((40, 22), (43, 20)): s.pin(x, y, '#3a4a7a'); s.pin(x - 1, y - 1, '#3a4a7a'); s.pin(x + 1, y - 1, '#3a4a7a')
    s.vignette(0.14)
    s.finish(28, keep=('#ffffff', '#ffcc4a'))
    return s
