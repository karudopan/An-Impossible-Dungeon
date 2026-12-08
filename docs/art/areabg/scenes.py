from bglib import *
SC = {}
def scene(f): SC[f.__name__] = f; return f

# ---- 共通の部品 ----
def pine(cv, x, base, h, cols, w=0.45, ol=OL, trunk='#3a2024'):
    l = L(); tiers = max(2, h // 5)
    for i in range(tiers):
        ty = base - h + i * (h - 3) / tiers
        hw = 2 + (i + 1) * w * h / tiers
        l.poly([(x + 0.5, ty), (x + 0.5 + hw, ty + (h - 3) / tiers + 2.5), (x + 0.5 - hw, ty + (h - 3) / tiers + 2.5)], cols[1])
    l.recolor(lambda px, py, c: cols[2] if px > x else None)
    l.light(hi=cols[0], lo=cols[3] if len(cols) > 3 else None)
    l.rect(x, base - 2, 1, 3, trunk)
    cv.put(l, ol)

def blob_tree(cv, pts, cols, ol=OL):
    l = L()
    for (cx, cy, r) in pts: l.ell(cx, cy, r, r * 0.85, cols[1])
    l.recolor(lambda x, y, c: cols[2] if (x * 3 + y * 5) % 7 == 0 and hsh(x, y) < 0.5 else None)
    l.light(hi=cols[0], lo=cols[3], hi2=None)
    cv.put(l, ol)

def rock(cv, pts, cols, ol=OL):
    l = L().poly(pts, cols[1]); l.light(hi=cols[0], lo=cols[2]); cv.put(l, ol)

def tuft(cv, x, y, c, hi):
    for dx, h in ((0, 2), (1, 3), (2, 2)): 
        for k in range(h): cv.set(x + dx, y - k, hi if k == h - 1 else c)

def stars(cv, n, ymax, seed, cols=('#f4f4f4', '#94b0c2', '#566c86'), only=None):
    for i in range(n):
        x, y = int(hsh(i, seed) * N), int(hsh(seed, i + 3) * ymax)
        if only and cv.get(x, y) not in only: continue
        cv.set(x, y, cols[i % len(cols)])

def twinkle(cv, x, y, c='#ffffff', arm='#94b0c2'):
    cv.set(x, y, c)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): cv.set(x + dx, y + dy, arm)

def mushroom(cv, x, y, cap, capd, dot='#f4f4f4'):
    l = L().rect(x - 2, y - 3, 5, 2, cap).rect(x - 1, y - 4, 3, 1, cap).rect(x, y - 1, 1, 2, '#e8dcb8')
    l.set(x + 1, y - 3, capd); l.set(x + 2, y - 3, capd); l.set(x - 1, y - 4, dot); l.set(x + 1, y - 2, capd)
    cv.put(l)

# ================= 森 =================
@scene
def forest():
    cv = Cv()
    cv.bands(['#41a6f6', '#73eff7', '#c4ffd8'], [7, 14])
    cv.glow(14, 2, [(12, '#c4ffd8'), (7, '#f0ffff')])
    # 遠くの木々（縁取りなし・空に溶ける色）
    far = L()
    for i in range(9): far.ell(i * 6 + 1, 19 + 2 * math.sin(i * 1.7), 4.2, 4, '#5ee09a')
    far.rect(0, 19, 48, 8, '#5ee09a'); far.light(hi='#a7f070', lo=None); cv.put(far, None)
    mid = L()
    for i in range(8): mid.ell(i * 7 - 2, 24 + 1.5 * math.sin(i * 2.3), 5, 4.2, '#2ca07c')
    mid.rect(0, 24, 48, 6, '#2ca07c'); mid.light(hi='#5ee09a'); cv.put(mid, None)
    # 地面と小道
    g = L().rect(0, 29, 48, 19, '#38b764')
    g.recolor(lambda x, y, c: '#72d66a' if y == 29 else ('#26603f' if y > 40 and (x + y) % 2 == 0 and y < 42 else ('#26603f' if y >= 42 else None)))
    cv.put(g, None)
    path = L()
    for y in range(29, 48):
        t = (y - 29) / 19; c0 = 24 + 5 * math.sin(t * 3.2) * t; hw = 0.6 + t * t * 7 + t * 2
        for x in range(int(c0 - hw), int(c0 + hw) + 1): path.set(x, y, '#c99256')
    path.recolor(lambda x, y, c: '#a66c3c' if (hsh(x, y) < 0.18 or y > 44 and hsh(y, x) < 0.4) else None)
    path.light(hi='#d8a070', lo='#7f4d2e', dx=-1, dy=0)
    cv.put(path, None)
    # 木
    pine(cv, 9, 34, 22, ['#72d66a', '#38b764', '#26603f', '#1a3d33'])
    pine(cv, 40, 35, 26, ['#72d66a', '#38b764', '#26603f', '#1a3d33'])
    pine(cv, 31, 30, 13, ['#5ee09a', '#2ca07c', '#1d5e5a', '#1e4c5a'], trunk='#5a3228')
    # 木漏れ日
    for y in range(0, 34):
        for x in range(N):
            if (x - y * 0.55) % 11 < 2 and (x + y) % 2 == 0 and y < 30 and cv.get(x, y) in ('#38b764', '#26603f', '#2ca07c', '#5ee09a'):
                cv.set(x, y, {'#38b764': '#72d66a', '#26603f': '#38b764', '#2ca07c': '#5ee09a', '#5ee09a': '#a7f070'}[cv.get(x, y)])
    # 手前：太い幹と葉（画面の縁どり）
    tr = L().rect(0, 0, 4, 48, '#5a3228').rect(4, 30, 1, 18, '#5a3228')
    tr.recolor(lambda x, y, c: '#7f4d2e' if x == 2 and y % 6 < 3 else ('#3a2024' if x == 0 else None)); tr.light(hi='#a66c3c', lo='#3a2024')
    cv.put(tr)
    blob_tree(cv, [(2, 1, 7), (9, -1, 6), (46, 0, 7), (40, -2, 5)], ['#72d66a', '#38b764', '#26603f', '#1a3d33'])
    for (x, y) in ((6, 41), (29, 44), (41, 40), (18, 37)): tuft(cv, x, y, '#26603f', '#a7f070')
    mushroom(cv, 9, 45, '#e04850', '#a02c50'); mushroom(cv, 42, 46, '#e04850', '#a02c50')
    for (x, y, c) in ((34, 38, '#ffcd75'), (15, 41, '#f4f4f4'), (23, 46, '#ffcd75')): cv.set(x, y, c); cv.set(x, y + 1, '#26603f')
    return cv

# ================= 廃坑 =================
@scene
def mine():
    cv = Cv()
    # 岩壁：ゲームの岩盤と同じ石積み
    R = ['#170f18', '#241820', '#33222a', '#463036', '#5a3e3e', '#74504a']
    stones(cv, R, cell=8, lightf=lambda x, y: max(0, 1 - math.hypot(x - 40, y - 19) / 16) * 2.2 - (0.8 if y > 40 else 0), seed=3)
    # 坑道の口
    cv.put(L().poly([(12, 12), (34, 12), (34, 42), (12, 42)], '#0d0e17'), None)
    inner = L().poly([(16, 16), (30, 16), (30, 42), (16, 42)], '#07070d'); cv.put(inner, None)
    for y in range(12, 42):
        for x in range(12, 34):
            if y < 16 or x < 16 or x >= 30:
                if (x + y) % 2 == 0: cv.set(x, y, '#170f18')
    # 線路（奥へすぼまる）
    for y in range(30, 48):
        t = (y - 30) / 18; l1 = 21 - t * 9; l2 = 25 + t * 9
        cv.set(l1, y, '#94b0c2'); cv.set(l2, y, '#94b0c2')
        if y % 3 == 0:
            for x in range(int(l1) - 1, int(l2) + 2): cv.set(x, y, '#5a3228' if cv.get(x, y) != '#94b0c2' else '#566c86')
    # 木枠
    W = ['#c99256', '#a66c3c', '#7f4d2e', '#5a3228']
    fr = L().rect(10, 10, 4, 34, W[1]).rect(32, 10, 4, 34, W[1]).rect(8, 7, 30, 4, W[1]).rect(12, 11, 3, 2, W[1]).rect(31, 11, 3, 2, W[1])
    fr.recolor(lambda x, y, c: W[2] if (y > 10 and x in (12, 34)) or (y in (9,) and x % 7 == 0) else None)
    fr.light(hi=W[0], lo=W[3]); cv.put(fr)
    for (x, y) in ((11, 8), (35, 8), (11, 20), (34, 30)): cv.set(x, y, '#94b0c2')
    # トロッコと鉱石
    cart = L().poly([(15, 33), (31, 33), (29, 41), (17, 41)], '#566c86')
    cart.recolor(lambda x, y, c: '#333c57' if y in (36, 37) else None); cart.light(hi='#94b0c2', lo='#333c57'); cv.put(cart)
    ore = L()
    for (x, y, r) in ((19, 32, 2.6), (23, 31, 3), (27, 32, 2.4)): ore.ell(x, y, r, 2.2, '#7c6c70')
    ore.light(hi='#b8a890', lo='#463036'); cv.put(ore)
    for (x, y, c) in ((19, 31, '#ffcd75'), (20, 31, '#fff09a'), (24, 30, '#73eff7'), (25, 30, '#d8fbff'), (27, 31, '#ffcd75')): cv.set(x, y, c)
    for x in (19, 27):
        w = L().ell(x, 42, 1.6, 1.6, '#333c57'); w.set(x, 42, '#94b0c2'); cv.put(w)
    # ランタン
    lan = L().rect(39, 17, 3, 4, '#ffcd75').rect(39, 16, 3, 1, '#333c57').rect(39, 21, 3, 1, '#333c57')
    lan.set(40, 18, '#fff09a'); lan.set(40, 19, '#fffbe8'); cv.put(lan)
    cv.set(40, 15, '#94b0c2'); cv.set(40, 14, '#94b0c2')
    # 地面の砂利
    for i in range(30):
        x, y = int(hsh(i, 41) * 48), 43 + int(hsh(41, i) * 5)
        if cv.get(x, y) in R: cv.set(x, y, '#5a3e3e')
    return cv

# ================= 洞窟 =================
@scene
def cave():
    cv = Cv()
    C = ['#0a1426', '#0f1f38', '#16304f', '#1f4468', '#2a5b85', '#3a76a3']
    # 奥の空洞：結晶の光で段階的に明るい
    field(cv, lambda x, y: 0.6 + max(0, 1 - math.hypot(x - 14, (y - 36) * 1.2) / 32) * 4.2 + max(0, 1 - math.hypot(x - 38, y - 34) / 16) * 1.6, C)
    # 奥の岩柱（縁取りなし）
    back = L()
    for (x, w) in ((30, 5), (6, 4)):
        back.poly([(x - w, 0), (x + w, 0), (x + w - 1, 14), (x + 1, 20), (x, 14)], '#16304f')
        back.poly([(x - w + 1, 40), (x + 1, 24), (x + w, 40)], '#16304f')
    back.light(hi='#2a5b85', lo='#0f1f38'); cv.put(back, None)
    # 地底湖（結晶の光が映る）
    lake = L().ell(26, 41, 20, 4.2, '#16304f')
    lake.recolor(lambda x, y, c: '#2a5b85' if y == 38 and (x % 6) < 3 else ('#1f4468' if (y in (40, 42) and (x * 3 + y) % 7 < 3) else None))
    cv.put(lake, '#0a1426')
    for (x, y, c) in ((14, 40, '#73eff7'), (15, 41, '#41a6f6'), (13, 42, '#73eff7'), (16, 43, '#41a6f6'), (38, 40, '#c47ae0'), (39, 42, '#8a48b8')): cv.set(x, y, c)
    # 結晶
    def crystal(x, y, h, cols, lean=0):
        l = L().poly([(x, y), (x + 1 + lean, y - h + 1), (x + 2 + lean, y - h), (x + 4, y)], cols[1])
        l.recolor(lambda px, py, c: cols[0] if px <= x + 1 + lean * (y - py) / h else (cols[2] if px >= x + 3 else None))
        cv.put(l)
    cv.glow(11, 37, [(8, '#1f4468'), (5, '#2a5b85')], only=set(C))
    B = ['#d8fbff', '#73eff7', '#41a6f6']
    crystal(4, 41, 9, B, -1); crystal(8, 42, 14, B); crystal(13, 42, 10, B, 1); crystal(17, 43, 6, B, 1)
    P = ['#f0c8ff', '#c47ae0', '#8a48b8']
    crystal(37, 37, 8, P); crystal(41, 38, 5, P, 1)
    for (x, y) in ((11, 24), (20, 30), (6, 28), (36, 27)): twinkle(cv, x, y, '#d8fbff', '#41a6f6')
    # つらら
    st = L()
    for x in (1, 8, 15, 21, 26, 34, 40, 46):
        h = 4 + int(hsh(x, 2) * 9); w = 2 + int(hsh(x, 4) * 2)
        st.poly([(x - w, -1), (x + w, -1), (x + 0.5, h)], '#2a3047')
    st.rect(0, 0, 48, 2, '#2a3047'); st.light(hi='#47526f', lo='#161826'); cv.put(st)
    # 手前の岩
    rock(cv, [(-1, 48), (-1, 43), (5, 45), (10, 46), (14, 48)], ['#47526f', '#2a3047', '#161826'])
    rock(cv, [(32, 48), (38, 44), (45, 43), (49, 45), (49, 48)], ['#47526f', '#2a3047', '#161826'])
    return cv

# ================= 沼地 =================
@scene
def swamp():
    cv = Cv()
    cv.bands(['#1d4431', '#25573e', '#2f6e4d', '#62806a'], [6, 13, 20])
    cv.glow(34, 16, [(10, '#62806a'), (6, '#94b68a'), (3, '#c8dcb0')])
    # 霧の奥の枯れ木（縁取りなし）
    def dead(x, base, h, c, lean=0, ol=None):
        l = L()
        for k in range(h): l.set(x + round(lean * k / h), base - k, c); l.set(x + 1 + round(lean * k / h), base - k, c) if k < h * 0.6 else None
        tx = x + lean
        for bx, by, dx, dy in ((tx, base - h + 4, -5, -4), (tx + 1, base - h + 2, 4, -3), (tx, base - h * 0.6, 4, -2), (tx, base - h * 0.5, -4, -3)):
            l.line(bx, by, bx + dx, by + dy, c)
        cv.put(l, ol)
    dead(8, 30, 16, '#3c5050'); dead(42, 29, 13, '#3c5050', -2)
    far = L()
    for x in range(N): far.set(x, 28 + int(math.sin(x / 4) * 1.2), '#3c5050')
    far.rect(0, 29, 48, 3, '#3c5050'); cv.put(far, None)
    # 水面
    w = L().rect(0, 31, 48, 17, '#1e4c5a')
    w.recolor(lambda x, y, c: '#257179' if (y in (33, 37, 42) and (x + y * 3) % 9 < 4) else ('#1d5e5a' if y < 34 else ('#163426' if y > 44 else None)))
    cv.put(w, None)
    for (x, y) in ((33, 34), (35, 36), (32, 38)): cv.set(x, y, '#94b68a'); cv.set(x + 1, y, '#62806a')
    # 中景の枯れ木（縁取りあり）
    dead(28, 33, 20, '#33222a', 1, OL)
    rt = L().poly([(25, 34), (32, 34), (30, 31), (27, 31)], '#33222a'); cv.put(rt)
    # 霧の帯
    for y in (25, 26, 30):
        for x in range(N):
            if (x + y) % 2 == 0 and math.sin(x / 5 + y) > -0.2 and cv.get(x, y) not in (OL,): cv.set(x, y, '#94b68a' if y < 28 else '#62806a')
    # 浮き草と葦
    for (x, y) in ((6, 38), (18, 42), (38, 40), (12, 45)):
        p = L().ell(x, y, 2.6, 1.1, '#38b764'); p.set(x + 1, y, '#257179'); p.light(hi='#a7f070'); cv.put(p, '#16424a')
    reed = L()
    for (x, h) in ((1, 14), (3, 10), (44, 16), (46, 11), (42, 9)):
        reed.rect(x, 48 - h, 1, h, '#4c8a40'); reed.rect(x, 48 - h - 3, 1, 3, '#74402c'); reed.set(x, 48 - h - 4, '#4c8a40')
    reed.light(hi='#8cc84a'); cv.put(reed)
    # 鬼火
    for (x, y) in ((20, 22), (38, 26), (14, 34)):
        cv.glow(x, y, [(2.2, '#5ee09a')]); cv.set(x, y, '#c4ffd8')
    return cv

# ================= 墓地 =================
@scene
def grave():
    cv = Cv()
    cv.bands(['#0d0e17', '#1d1530', '#2a153d', '#381c4f'], [8, 17, 26])
    cv.glow(34, 11, [(12, '#381c4f'), (9, '#4a2662')], only={'#0d0e17', '#1d1530', '#2a153d', '#381c4f'})
    stars(cv, 22, 26, 4, only={'#0d0e17', '#1d1530', '#2a153d'})
    twinkle(cv, 8, 6); twinkle(cv, 20, 3)
    moon = L().ell(34, 11, 5.5, 5.5, '#fff4d6')
    moon.recolor(lambda x, y, c: '#e8dcb8' if (x, y) in ((32, 9), (33, 9), (35, 13), (36, 12)) else None); moon.light(hi=None, lo='#c8c2a8', dx=-1, dy=-1)
    cv.put(moon, None)
    # 遠くの丘と教会
    far = L()
    for x in range(N): 
        for y in range(int(30 - 3 * math.sin(x / 9 + 1)), 34): far.set(x, y, '#1f0f2e')
    far.rect(5, 20, 7, 10, '#1f0f2e').poly([(4, 21), (8.5, 14), (13, 21)], '#1f0f2e').rect(8, 10, 1, 4, '#1f0f2e').rect(7, 11, 3, 1, '#1f0f2e')
    cv.put(far, None); cv.set(8, 24, '#ffcd75'); cv.set(8, 25, '#ef9d47')
    # 枯れ木とカラス
    tree = L()
    for k in range(22): tree.set(42 + (1 if k > 14 else 0), 36 - k, '#12081a'); tree.set(43, 36 - k, '#12081a') if k < 10 else None
    for bx, by, dx, dy in ((43, 22, -7, -6), (43, 18, 5, -6), (42, 26, -5, -2), (44, 16, -2, -6), (36, 16, -2, -2)): tree.line(bx, by, bx + dx, by + dy, '#12081a')
    cv.put(tree, None)
    crow = L().rect(37, 15, 3, 2, '#0d0e17').set(36, 15, '#0d0e17'); cv.put(crow, None); cv.set(36, 15, '#e04850')
    # 地面
    g = L().rect(0, 33, 48, 15, '#1d4431')
    g.recolor(lambda x, y, c: '#25573e' if y == 33 or (y == 34 and x % 3 == 0) else ('#10261c' if y > 41 else None)); cv.put(g, None)
    # 柵
    fence = L()
    for x in range(0, 48, 3): fence.rect(x, 27, 1, 7, '#12081a'); fence.set(x, 26, '#12081a')
    fence.rect(0, 29, 48, 1, '#12081a'); cv.put(fence, None)
    # 墓石（月明かりを右上から受ける）
    S = ['#b4c4d8', '#7484a8', '#4a5278', '#26203a']
    def stone(x, y, w, h, cross=False):
        l = L()
        if cross: l.rect(x + w // 2 - 1, y - h, 2, h).rect(x, y - h + 3, w, 2, S[1]) if False else None
        if cross:
            l.rect(x + w // 2, y - h, 2, h, S[1]).rect(x, y - h + 2, w + 2, 2, S[1])
        else:
            l.rect(x, y - h + 2, w, h - 2, S[1]).rect(x + 1, y - h + 1, w - 2, 1, S[1]).rect(x + 2, y - h, w - 4, 1, S[1])
        l.light(hi=S[0], lo=S[2], dx=1, dy=-1)
        if not cross: l.set(x + w // 2, y - h + 4, S[2]); l.set(x + w // 2 - 1, y - h + 5, S[2]); l.set(x + w // 2 + 1, y - h + 5, S[2])
        cv.put(l)
        for i in range(w + 2): cv.set(x - 1 + i, y + 1, '#10261c')
    stone(4, 41, 8, 11); stone(17, 38, 6, 8); stone(27, 40, 7, 10); stone(36, 43, 8, 12, cross=False)
    stone(30, 32, 4, 9, cross=True)
    # 地をはう霧
    for y in range(36, 46):
        for x in range(N):
            if math.sin(x / 6 + y * 0.7) > 0.55 and (x + y) % 2 == 0 and cv.get(x, y) != OL: cv.set(x, y, '#7484a8' if y < 40 else '#4a5278')
    for (x, y) in ((14, 45), (25, 46), (45, 47)): tuft(cv, x, y, '#1d4431', '#38b764')
    return cv

# ================= 古城 =================
@scene
def castle():
    cv = Cv()
    cv.bands(['#0f1127', '#161a35', '#1e2446', '#29366f'], [10, 20, 30])
    stars(cv, 24, 28, 6, only={'#0f1127', '#161a35', '#1e2446'})
    twinkle(cv, 40, 5)
    m = L().ell(9, 8, 4.5, 4.5, '#fff4d6'); m.clip(lambda x, y: (x - 11) ** 2 + (y - 6.5) ** 2 > 13); cv.put(m, None)
    # 遠くの山
    far = L()
    for x in range(N):
        for y in range(int(34 - 6 * math.sin(x / 7 + 2) - 2 * math.sin(x / 3)), 48): far.set(x, y, '#161a35')
    far.light(hi='#272f58'); cv.put(far, None)
    # 城：石の色（左上から月明かり）
    W = ['#566c86', '#333c57', '#272f58', '#1e2446']
    c = L()
    c.rect(14, 22, 20, 18, W[1]).rect(10, 14, 7, 26, W[1]).rect(31, 11, 7, 29, W[1]).rect(20, 8, 8, 16, W[1])
    for x0, y0, w in ((10, 14, 7), (31, 11, 7), (20, 8, 8), (14, 22, 20)):
        for i in range(0, w, 2): c.set(x0 + i, y0 - 1, W[1])
    c.poly([(9.5, 13), (13.5, 5), (17.5, 13)], '#5d275d').poly([(30.5, 10), (34.5, 1), (38.5, 10)], '#5d275d')
    c.recolor(lambda x, y, col: W[2] if col == W[1] and y % 3 == 0 and (x + (y // 3) * 2) % 5 == 0 else None)
    c.light(hi=W[0], lo=W[3])
    c.recolor(lambda x, y, col: '#8a48b8' if col == '#5d275d' and (x <= 13 and x > 11 or x <= 34 and x > 32) and False else None)
    cv.put(c)
    for (x, y) in ((13, 6), (34, 2)): cv.set(x, y - 1, OL); cv.set(x, y - 2, '#b13e53'); cv.set(x + 1, y - 2, '#b13e53')
    # 窓の灯り
    for (x, y) in ((13, 19), (13, 26), (34, 16), (34, 24), (23, 13), (18, 28), (29, 28)):
        cv.set(x, y, '#ffcd75'); cv.set(x, y + 1, '#ef9d47'); cv.set(x, y - 1, OL)
    door = L().rect(22, 33, 4, 7, '#0d0e17').rect(23, 32, 2, 1, '#0d0e17'); cv.put(door, None)
    # 崖と橋
    cliff = L().poly([(-1, 40), (40, 40), (44, 48), (-1, 48)], '#333c57')
    cliff.recolor(lambda x, y, col: '#272f58' if (x * 2 + y) % 7 == 0 else None); cliff.light(hi='#566c86', lo='#1e2446'); cv.put(cliff)
    # 手前の木の影
    pine(cv, 44, 47, 20, ['#1e4c5a', '#163426', '#10261c', '#0b1a14'])
    pine(cv, 3, 48, 14, ['#1e4c5a', '#163426', '#10261c', '#0b1a14'])
    # コウモリ
    for (x, y) in ((25, 3), (41, 19), (6, 21)):
        for dx, dy in ((0, 0), (-1, -1), (1, -1), (-2, 0), (2, 0)): cv.set(x + dx, y + dy, '#0d0e17')
    return cv

# ================= 火山 =================
@scene
def volcano():
    cv = Cv()
    cv.bands(['#3a1424', '#5d1e34', '#8e2a44', '#b13e53', '#d8635f'], [6, 13, 20, 27])
    # 噴煙
    smoke = L()
    for (x, y, r) in ((24, 6, 5), (19, 3, 4), (29, 2, 4.5), (14, 0, 4), (35, 0, 3.5)): smoke.ell(x, y, r, r * 0.8, '#463036')
    smoke.light(hi='#74504a', lo='#33222a', dx=0, dy=1); cv.put(smoke, None)
    # 遠くの山
    far = L().poly([(-2, 30), (6, 24), (12, 30)], '#5d1e34').poly([(34, 30), (44, 22), (50, 28)], '#5d1e34'); cv.put(far, None)
    # 火山
    v = L().poly([(-4, 48), (19, 11), (29, 11), (52, 48)], '#3d1513')
    v.recolor(lambda x, y, c: '#2c0f10' if x > 25 + (y - 11) * 0.3 else ('#521c16' if x < 19 - (y - 11) * 0.15 else None))
    v.recolor(lambda x, y, c: '#521c16' if c == '#3d1513' and abs(x - 24 - math.sin(y / 3) * 2) > 3 and (x * 5 + y * 3) % 23 == 0 else None)
    v.light(hi='#87331c', lo='#1c0a0c'); cv.put(v)
    # 火口の光と溶岩の川
    cv.glow(24, 11, [(5, '#ef7d57'), (3, '#ffcd75'), (1.5, '#fff09a')], sy=1.6)
    lava = L()
    pts = [(24, 12), (23, 17), (25, 22), (22, 28), (24, 34), (20, 40), (22, 48)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): lava.line(x0, y0, x1, y1, '#ef7d57', 2)
    pts2 = [(26, 13), (29, 20), (28, 27), (33, 34), (31, 41), (35, 48)]
    for (x0, y0), (x1, y1) in zip(pts2, pts2[1:]): lava.line(x0, y0, x1, y1, '#ef7d57', 1)
    lava.recolor(lambda x, y, c: '#ffcd75' if (x + y) % 3 == 0 and y < 30 else ('#b13e53' if y > 38 and (x + y) % 2 else None))
    cv.put(lava, None)
    # 火の粉
    for i in range(16):
        x, y = int(10 + hsh(i, 9) * 28), int(hsh(9, i) * 16)
        cv.set(x, y, '#ffcd75' if i % 3 else '#fff09a')
    # 手前：黒い岩（溶岩の照り返し）
    rock(cv, [(-1, 48), (-1, 38), (4, 36), (9, 40), (12, 48)], ['#8e2a44', '#2c0f10', '#1c0a0c'])
    rock(cv, [(38, 48), (42, 39), (47, 37), (49, 48)], ['#8e2a44', '#2c0f10', '#1c0a0c'])
    for (x, y) in ((3, 37), (43, 39), (44, 38)): cv.set(x, y, '#ef7d57')
    return cv

# ================= 魔女の森 =================
@scene
def witchwood():
    cv = Cv()
    cv.bands(['#13091e', '#1d0e2e', '#291340', '#381a55'], [8, 16, 26])
    cv.glow(24, 4, [(14, '#381a55'), (9, '#4a236c')], only={'#13091e', '#1d0e2e', '#291340', '#381a55'})
    m = L().ell(24, 4, 4, 4, '#d79cf2'); m.light(hi='#f0c8ff', lo='#9b4fc0'); cv.put(m, None)
    stars(cv, 12, 20, 11, ('#d79cf2', '#9b4fc0'), only={'#13091e', '#1d0e2e', '#291340'})
    # 奥のねじれた木（縁取りなし）
    def twist(x, base, h, c, sway=1.5, ol=None, wide=2):
        l = L()
        for k in range(h):
            xx = x + round(math.sin(k / 3.5 + x) * sway)
            for i in range(wide + (1 if k < 4 else 0)): l.set(xx + i - (1 if k < 4 else 0), base - k, c)
        tx = x + round(math.sin((h - 1) / 3.5 + x) * sway)
        for dx in (-1, 1):
            px, py = tx, base - h
            for k in range(7):
                px += dx; py -= (1 if k < 3 else 0); py += (1 if k == 6 else 0); l.set(px, py, c)
            l.set(px + dx, py + 1, c); l.set(px, py + 2, c)
        return l
    for (x, h) in ((9, 24), (36, 26), (22, 16)):
        t = twist(x, 36, h, '#381a55'); t.light(hi='#5e2d84', dx=1, dy=-1); cv.put(t, None)
    g = L().rect(0, 35, 48, 13, '#1d0e2e')
    g.recolor(lambda x, y, c: '#291340' if y == 35 or (y == 36 and x % 3 == 0) else ('#13091e' if y > 42 else None)); cv.put(g, None)
    # 手前の木（縁取りあり）
    t1 = twist(1, 47, 34, '#291340', 1.5, wide=4); t1.light(hi='#5f3278', lo='#12081a', dx=1, dy=-1); cv.put(t1, '#0b0610')
    t2 = twist(43, 47, 38, '#291340', 1.2, wide=4); t2.light(hi='#5f3278', lo='#12081a', dx=-1, dy=-1); cv.put(t2, '#0b0610')
    # 光る目
    for (x, y) in ((10, 28), (34, 31)): cv.set(x, y, '#fff09a'); cv.set(x + 2, y, '#fff09a')
    # 大釜
    cv.glow(24, 34, [(9, '#291340'), (6, '#381a55')], only={'#1d0e2e', '#291340', '#13091e', '#381a55'})
    pot = L().ell(24, 40, 6.5, 4.5, '#333c57').rect(17, 35, 15, 2, '#333c57')
    pot.light(hi='#566c86', lo='#1a1c2c'); cv.put(pot)
    brew = L().rect(18, 34, 13, 2, '#5ee09a'); brew.light(hi='#c4ffd8', lo='#2ca07c'); cv.put(brew, None)
    for (x, y) in ((21, 32), (27, 29), (23, 25)):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): cv.set(x + dx, y + dy, '#5ee09a')
        cv.set(x - 1, y - 1, '#c4ffd8')
    for (x, y) in ((25, 32), (19, 29), (29, 26)): cv.set(x, y, '#a7f070')
    for x in (20, 24, 28): cv.set(x, 45, '#ef7d57'); cv.set(x, 44, '#ffcd75'); cv.set(x + 1, 45, '#b13e53')
    # 光るキノコ
    def gm(x, y, c, d):
        l = L().rect(x - 1, y - 3, 3, 1, c).rect(x - 2, y - 2, 5, 1, c).rect(x, y - 1, 1, 2, '#e8dcb8')
        l.set(x - 1, y - 3, '#f4f4f4'); l.set(x + 2, y - 2, d); cv.put(l)
        cv.glow(x, y - 2, [(3.4, '#4a236c')], only={'#1d0e2e', '#291340', '#13091e'})
    gm(10, 44, '#73eff7', '#41a6f6'); gm(13, 46, '#73eff7', '#41a6f6'); gm(38, 45, '#f0c8ff', '#c47ae0'); gm(35, 42, '#f0c8ff', '#c47ae0')
    for (x, y) in ((15, 20), (32, 18), (8, 34), (40, 36)): cv.set(x, y, '#d79cf2')
    return cv

# ================= 古代遺跡 =================
@scene
def ruins():
    cv = Cv()
    cv.bands(['#ef9d47', '#ffcd75', '#fff09a', '#fff6b0'], [7, 15, 22])
    cv.glow(36, 10, [(9, '#fff6b0'), (6, '#fffbe8')])
    sun = L().ell(36, 10, 4, 4, '#ffffff'); cv.put(sun, None)
    # 遠くの砂丘
    far = L()
    for x in range(N):
        for y in range(int(26 - 2.5 * math.sin(x / 8 + 1)), 48): far.set(x, y, '#ffc040')
    far.light(hi='#fff09a'); cv.put(far, None)
    # ピラミッド（左の面に陽が当たる）
    py = L().poly([(-2, 30), (13, 10), (28, 30)], '#b0603a')
    py.recolor(lambda x, y, c: '#ef9d47' if x + 0.5 < 13 + (y - 10) * 0.15 else None)
    py.recolor(lambda x, y, c: ('#d8a070' if c == '#ef9d47' else '#a8683c') if y % 4 == 0 else None)
    py.light(hi='#ffcd75', lo='#74402c'); cv.put(py)
    cv.put(L().rect(11, 25, 4, 5, '#4a2a28'), None)
    # 砂
    g = L()
    for x in range(N):
        for y in range(int(30 + 1.5 * math.sin(x / 6)), 48): g.set(x, y, '#ffcd75')
    g.recolor(lambda x, y, c: '#ef9d47' if (y > 38 and (x + y * 2) % 11 < 4) or y > 44 else ('#fff09a' if (x - y * 2) % 13 == 0 else None))
    cv.put(g, None)
    # 柱（縦の溝で丸みを出す）
    M = ['#fffbe8', '#e8dcb8', '#b8a890', '#7c6c70']
    def col(x, top, h, broken=False):
        l = L().rect(x, top, 5, h, M[1]).rect(x - 1, top + h - 2, 7, 2, M[1])
        if not broken: l.rect(x - 1, top - 2, 7, 2, M[1])
        else: l.clip(lambda px, py: not (py < top + 2 and px > x + 1 + (py - top)))
        l.recolor(lambda px, py, c: M[0] if px == x + 1 else (M[2] if px >= x + 3 and py < top + h - 2 else None))
        l.light(hi=M[0], lo=M[3]); cv.put(l, '#4a2a28')
    col(31, 18, 18); col(41, 22, 15, True); col(36, 29, 8, True)
    lintel = L().rect(29, 15, 10, 3, M[1]); lintel.light(hi=M[0], lo=M[2]); cv.put(lintel, '#4a2a28')
    # 倒れた柱のかけらと影
    rock(cv, [(18, 41), (26, 39), (27, 42), (19, 44)], M[1:4])
    for x in range(18, 28): cv.set(x, 45, '#ef9d47')
    # 手前の砂と骨
    rock(cv, [(-1, 48), (2, 44), (8, 45), (12, 48)], ['#fff09a', '#ef9d47', '#b0603a'])
    for (x, y, c) in ((40, 44, '#fffbe8'), (41, 44, '#e8dcb8'), (42, 43, '#fffbe8')): cv.set(x, y, c)
    return cv

# ================= 竜の巣 =================
@scene
def dragonnest():
    cv = Cv()
    cv.bands(['#29366f', '#3b5dc9', '#5fb4f8', '#b4ecf4'], [9, 18, 27])
    # 雲（下側に影）
    def cloud(pts, cols=('#ffffff', '#e4e6f0', '#a8b0cc'), ol=None):
        l = L()
        for (x, y, r) in pts: l.ell(x, y, r, r * 0.75, cols[1])
        l.light(hi=cols[0], lo=cols[2], dx=0, dy=-1); cv.put(l, ol)
    cloud([(6, 8, 4), (11, 7, 5), (15, 9, 3)]); cloud([(36, 5, 3), (40, 4, 4), (44, 6, 3)])
    # 遠くの山
    far = L().poly([(-2, 40), (8, 20), (14, 28), (18, 24), (26, 40)], '#7ab0d4').poly([(28, 40), (40, 18), (52, 40)], '#7ab0d4')
    far.light(hi='#c4ffd8' if False else '#b4ecf4', lo=None); cv.put(far, None)
    # 飛ぶ竜の影
    drag = ['......#.......', '.....##.......', '....###...#...', '..#####..##...', '###.#########.', '......####..##', '.....##.......', '....#.........']
    for j, row in enumerate(drag):
        for i, ch in enumerate(row):
            if ch == '#': cv.set(32 + i, 10 + j, '#1f2350')
    # 岩の峰（巣のある頂上）
    R = ['#94b0c2', '#566c86', '#333c57', '#1a1c2c']
    peak = L().poly([(8, 48), (16, 26), (20, 22), (30, 22), (34, 27), (42, 48)], R[1])
    peak.recolor(lambda x, y, c: R[2] if x > 27 + (y - 22) * 0.3 + math.sin(y / 2) else None)
    for (x0, y0, x1, y1) in ((19, 28, 23, 33), (23, 33, 21, 38), (14, 38, 18, 42), (30, 30, 33, 36), (26, 40, 29, 44)):
        peak.line(x0, y0, x1, y1, R[2])
        peak.line(x0 - 1, y0, x1 - 1, y1, R[0])
    peak.light(hi=R[0], lo='#1f2350'); cv.put(peak)
    # 巣（枝）
    W = ['#d8a070', '#a8683c', '#74402c', '#4a2a28']
    nest = L().ell(25, 22, 10, 3.6, W[1])
    nest.recolor(lambda x, y, c: W[2] if (x + y * 2) % 4 == 0 else (W[0] if (x - y) % 5 == 0 and y < 22 else None))
    nest.light(hi=W[0], lo=W[3]); cv.put(nest)
    for (x0, y0, x1, y1) in ((14, 20, 18, 22), (33, 19, 36, 22), (16, 24, 13, 25)):
        cv.put(L().line(x0, y0, x1, y1, W[2]), None)
    # 卵
    egg = L().ell(25, 16, 4.2, 5.2, '#e8dcb8')
    egg.recolor(lambda x, y, c: '#ef9d47' if (x, y) in ((23, 14), (27, 17), (24, 18), (26, 13)) else None)
    egg.light(hi='#fffbe8', lo='#b8a890'); cv.put(egg)
    cv.set(24, 13, '#ffffff')
    # 手前の雲海
    cloud([(2, 44, 6), (10, 46, 5), (40, 45, 6), (47, 43, 5), (22, 49, 6), (30, 48, 5)])
    # 骨
    for (x, y, c) in ((34, 30, '#fffbe8'), (35, 30, '#e8dcb8'), (36, 31, '#fffbe8')): cv.set(x, y, c)
    return cv

# ================= 魔界の門 =================
@scene
def abyssgate():
    cv = Cv()
    cv.bands(['#13091e', '#2a0e18', '#3a1424', '#5d1e34'], [8, 18, 30])
    for i in range(14):
        x, y = int(hsh(i, 17) * 48), int(hsh(17, i) * 36)
        cv.set(x, y, '#ef7d57' if i % 3 else '#ffcd75')
    # 遠くの岩山
    far = L()
    for x in range(N):
        for y in range(int(34 - 4 * abs(math.sin(x / 5)) - 2 * math.sin(x / 2)), 48): far.set(x, y, '#2a0e18')
    cv.put(far, None)
    # 門（石・左上から照らす）
    S = ['#7c6c70', '#4a3a48', '#33222a', '#170f18']
    gate = L().rect(9, 12, 7, 32, S[1]).rect(32, 12, 7, 32, S[1]).rect(7, 8, 34, 6, S[1])
    gate.poly([(7, 8), (3, 2), (11, 8)], S[1]).poly([(37, 8), (45, 2), (41, 8)], S[1])
    gate.recolor(lambda x, y, c: S[2] if (y - 8) % 5 == 0 or (x - 9) % 7 == 3 and y > 14 and (y // 5) % 2 else None)
    gate.light(hi=S[0], lo=S[3]); cv.put(gate)
    # ドクロの要石
    sk = L().ell(24, 10, 3.2, 3, '#e8dcb8').rect(23, 12, 3, 2, '#e8dcb8'); sk.light(hi='#fffbe8', lo='#b8a890'); cv.put(sk)
    cv.set(23, 10, '#e04850'); cv.set(25, 10, '#e04850'); cv.set(24, 12, '#4a3a48')
    # 渦（紫の輪）
    for y in range(14, 44):
        for x in range(16, 32):
            d = math.hypot(x - 23.5, (y - 29) * 0.62); a = math.atan2(y - 29, x - 23.5)
            r = d + math.sin(a * 2 + d * 0.9) * 1.2
            cols = ['#ffffff', '#f0c8ff', '#d79cf2', '#c47ae0', '#8a48b8', '#5d275d', '#3a1a48']
            cv.set(x, y, cols[lvl(r / 1.6, x, y, len(cols))])
    cv.glow(24, 29, [(13, None)])
    # 鎖
    for (x0, y0) in ((16, 14), (31, 14)):
        for k in range(0, 8, 2): cv.set(x0 + (1 if x0 < 20 else -1) * (k // 2), y0 + k, '#94b0c2'); cv.set(x0 + (1 if x0 < 20 else -1) * (k // 2), y0 + k + 1, '#566c86')
    # 地面：溶岩のひび
    g = L().rect(0, 43, 48, 5, '#2a0e18'); cv.put(g, None)
    cv.put(L().rect(7, 42, 34, 2, S[2]), OL)
    for (x0, y0, x1, y1) in ((2, 46, 8, 45), (8, 45, 12, 47), (34, 46, 40, 45), (40, 45, 46, 47), (20, 47, 28, 46)):
        cv.put(L().line(x0, y0, x1, y1, '#ef7d57'), None)
    for (x, y) in ((4, 46), (38, 45), (24, 47)): cv.set(x, y, '#ffcd75')
    # 燭台の火
    for x in (5, 42):
        cv.put(L().rect(x, 36, 2, 7, '#333c57').rect(x - 1, 35, 4, 1, '#333c57'))
        cv.glow(x + 0.5, 33, [(3, '#8e2a44')], only={'#3a1424', '#5d1e34', '#2a0e18'})
        cv.set(x, 34, '#ffcd75'); cv.set(x + 1, 34, '#ef7d57'); cv.set(x, 33, '#ef7d57'); cv.set(x + 1, 32, '#ffcd75')
    return cv

# ================= 魔王城 =================
@scene
def demoncastle():
    cv = Cv()
    cv.bands(['#0b0610', '#1a0610', '#3a1424', '#5d1e34', '#8e2a44'], [8, 16, 24, 32])
    # 赤い月
    m = L().ell(42, 8, 4.5, 4.5, '#d8635f'); m.recolor(lambda x, y, c: '#b13e53' if (x, y) in ((40, 7), (41, 7), (44, 10), (43, 11)) else None); m.light(hi='#ff8a6a', lo='#8e2a44'); cv.put(m, None)
    # 雷
    bolt = L()
    pts = [(6, 0), (4, 4), (7, 6), (3, 10), (5, 11), (2, 15)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): bolt.line(x0, y0, x1, y1, '#fff09a')
    cv.glow(5, 7, [(7, '#5d1e34')], only={'#0b0610', '#1a0610', '#3a1424'})
    cv.put(bolt, None)
    for (x, y) in ((5, 2), (5, 8), (4, 12)): cv.set(x, y, '#ffffff')
    # 暗い雲
    cl = L()
    for (x, y, r) in ((20, 4, 5), (27, 3, 4), (15, 2, 4), (44, 3, 4)): cl.ell(x, y, r, r * 0.6, '#1a0610')
    cl.light(hi='#3a1424', dx=0, dy=1); cv.put(cl, None)
    # 城（黒い石・赤い縁の光）
    K = ['#5d1e34', '#24162f', '#1a1028', '#07070d']
    c = L()
    c.rect(13, 22, 22, 20, K[1]).rect(8, 14, 7, 28, K[1]).rect(33, 12, 7, 30, K[1]).rect(20, 10, 8, 14, K[1])
    for (x0, y0, w, h) in ((8, 14, 7, 9), (33, 12, 7, 10), (20, 10, 8, 10)):
        c.poly([(x0 - 1, y0), (x0 + w / 2, y0 - h), (x0 + w + 1, y0)], K[1])
    c.poly([(14, 22), (17, 16), (20, 22)], K[1]).poly([(28, 22), (31, 17), (34, 22)], K[1])
    c.recolor(lambda x, y, col: K[2] if (x > 24 and y > 10) and (x + y) % 2 == 0 and x % 7 > 3 else None)
    c.light(hi='#8e2a44', lo=K[3], dx=1, dy=-1, hi2=K[0]); cv.put(c, '#07070d')
    for (x, y) in ((11, 20), (11, 28), (36, 18), (36, 26), (24, 15), (17, 30), (30, 30), (24, 24)):
        cv.set(x, y, '#ff8a6a'); cv.set(x, y + 1, '#e04850')
    gate = L().rect(21, 34, 6, 8, '#3a1424').rect(22, 33, 4, 1, '#3a1424'); gate.recolor(lambda x, y, col: '#5d1e34' if (x - 21) % 2 == 0 else None); cv.put(gate, '#07070d')
    # 崖と橋
    cliff = L().poly([(-1, 41), (49, 41), (49, 48), (-1, 48)], '#1a1028')
    cliff.recolor(lambda x, y, col: '#120a1c' if (x * 3 + y) % 5 == 0 else None); cliff.light(hi='#3a1424', lo='#07070d'); cv.put(cliff, '#07070d')
    br = L().rect(21, 42, 6, 6, '#3a1424'); br.light(hi='#5d1e34', lo='#1a0610'); cv.put(br, '#07070d')
    # 手前のトゲ岩
    for (x, h) in ((2, 12), (6, 7), (44, 14), (40, 8)):
        sp = L().poly([(x - 2.5, 48), (x + 0.5, 48 - h), (x + 3.5, 48)], '#1a1028'); sp.light(hi='#5d1e34', lo='#07070d', dx=1, dy=-1); cv.put(sp, '#07070d')
    return cv

# ================= 天空の神殿 =================
@scene
def skytemple():
    cv = Cv()
    cv.bands(['#3b5dc9', '#5fb4f8', '#73eff7', '#c4f4ff'], [7, 15, 24])
    cv.glow(10, 8, [(9, '#b4ecf4'), (6, '#f0ffff')])
    sun = L().ell(10, 8, 3.2, 3.2, '#ffffff'); cv.put(sun, None)
    # 光の筋
    for y in range(0, 40):
        for x in range(N):
            if (x - y * 0.7 - 6) % 13 < 2 and (x + y) % 2 == 0 and cv.get(x, y) in ('#5fb4f8', '#73eff7', '#c4f4ff', '#3b5dc9'):
                cv.set(x, y, {'#3b5dc9': '#5fb4f8', '#5fb4f8': '#73eff7', '#73eff7': '#c4f4ff', '#c4f4ff': '#f0ffff'}[cv.get(x, y)])
    def cloud(pts, cols=('#ffffff', '#f0ffff', '#b4ecf4', '#7ab0d4'), ol=None):
        l = L()
        for (x, y, r) in pts: l.ell(x, y, r, r * 0.7, cols[1])
        l.light(hi=cols[0], lo=cols[2], dx=0, dy=-1)
        l.recolor(lambda x, y, c: cols[3] if c == cols[2] and (x + y) % 2 == 0 and not l.has(x, y + 2) else None)
        cv.put(l, ol)
    cloud([(36, 14, 3), (40, 13, 4), (44, 15, 3)])
    # 浮き島
    isl = L().poly([(9, 34), (39, 34), (32, 40), (26, 46), (20, 41), (14, 39)], '#a8683c')
    isl.recolor(lambda x, y, c: '#74402c' if (x + y * 2) % 5 == 0 or y > 40 else None); isl.light(hi='#d8a070', lo='#4a2a28'); cv.put(isl)
    grass = L().rect(9, 32, 30, 2, '#5ee09a'); grass.light(hi='#c4ffd8', lo='#2ca07c', dy=-1, dx=0); cv.put(grass)
    # 神殿（白い大理石・金の屋根飾り）
    M = ['#ffffff', '#e4e6f0', '#a8b0cc', '#6c7090']
    t = L().rect(12, 29, 24, 3, M[1]).rect(13, 15, 22, 3, M[1]).poly([(11, 15.5), (24, 7.5), (37, 15.5)], M[1])
    for x in (14, 19, 26, 31):
        t.rect(x, 18, 3, 11, M[1])
    t.recolor(lambda x, y, c: M[0] if 18 <= y < 29 and (x - 14) % 5 == 0 or (x - 14) % 7 == 0 else (M[2] if 18 <= y < 29 and (x - 16) % 5 == 0 or (x - 16) % 7 == 0 else None))
    t.light(hi=M[0], lo=M[3]); cv.put(t, '#4c6a9c')
    for x in range(14, 34): 
        if cv.get(x, 22) not in (M[0], M[1], M[2], M[3], '#4c6a9c'): pass
    gold = L().rect(23, 4, 2, 4, '#ffcd75').rect(21, 5, 6, 1, '#ffcd75'); gold.light(hi='#fff09a', lo='#ef9d47'); cv.put(gold, '#b0603a')
    cv.set(24, 12, '#ffcd75'); cv.set(23, 12, '#ef9d47')
    # 手前の雲海
    cloud([(0, 45, 7), (9, 48, 6), (20, 50, 6), (32, 49, 6), (43, 46, 7)])
    cloud([(3, 22, 3), (7, 21, 4), (11, 23, 3)])
    # 鳥
    for (x, y) in ((38, 22), (43, 25)):
        cv.set(x, y, '#29366f'); cv.set(x - 1, y - 1, '#29366f'); cv.set(x + 1, y - 1, '#29366f')
    return cv
