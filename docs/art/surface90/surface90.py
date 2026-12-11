# ch90 ホーム画面の地上（180×90）を、探索先の背景（ch77）と同じ描き方で描く。
#  ・空の色と太陽の位置はゲームの skyOf()（sky90.json）から。日ごとに朝→昼→夕方→夜→本番（赤い月）
#  ・全部の層を同じ光（太陽か月）で照らし、奥の層ほど空の色に溶かす
#  ・最後に場面ごとに少ない色へまとめる
# 入口のアーチ・はしご・立て札はゲームの側で上から描く。雲・星のまたたき・ホタル・商人・ピコは動くので画像には入れない。
import json, os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib90 import *
from lib90 import _h

D = os.path.dirname(os.path.abspath(__file__))
SKY = json.load(open(os.path.join(D, 'sky90.json')))
G = 82            # 地面（キャラの足もと）
TX = 128          # 町（城）の左はし


def line(fn):
    return np.array([fn(x + 0.5) for x in range(W)])


def below(l):
    return YC >= l[None, :]


def pine_m(x, base, h, w=0.42):
    m = np.zeros((H, W), bool); tiers = max(2, int(h // 4.5))
    for i in range(tiers):
        ty = base - h + i * (h - 2) / tiers
        hw = 1.5 + (i + 1) * w * h / tiers
        by = ty + (h - 2) / tiers + 2.6
        m |= m_poly([(x, ty - 0.5), (x + hw, by), (x + hw * 0.55, by - 0.6), (x, by + 0.4), (x - hw * 0.55, by - 0.6), (x - hw, by)])
    return m & (YC < base + 0.5)


def pine_h(m, x):
    d = dist_in(m)
    return np.where(m, np.clip(d / 2.5, 0, 1) * 0.7 + 0.3 * np.clip(1 - np.abs(XC - x) / 6, 0, 1), 0)


def render(tone):
    P = SKY[str(tone)]
    day, phase, sk = P['day'], P['phase'], P['sky']
    boss = tone == 10
    night = phase == 'night'
    # ---- 光：昼は太陽、夜は月（本番は赤い月） ----
    if P.get('sun'):
        sx, sy = P['sun']['x'], P['sun']['y']
        warm = '#ffd89a' if phase == 'morning' else '#fff2d0' if phase == 'noon' else '#ffa070'
        light = Light(sx, sy, warm, z=34, k=1.05)
        amb, shadow = ('#4a5a8a', '#2a2850') if phase != 'evening' else ('#5a3a6a', '#2a1838')
        if day == 7: amb, shadow = '#4a2a58', '#24142e'
    elif phase == 'dusk':
        light = Light(190, 70, '#d06a7a', z=16, k=0.75); amb, shadow = '#2a2a52', '#12122a'
    else:
        light = Light(150, 20, '#c03848' if boss else '#6a7cb8', z=30, k=0.7 if boss else 0.62)
        amb, shadow = ('#3a1424', '#14060c') if boss else ('#1c2244', '#0a0c1e')
    # 時間帯で物の色そのものを暗く・色みを寄せる（夜の城が昼の明るさのままにならないように）
    kk, tint, tt = {'morning': (1.0, '#ffe0c0', 0.08), 'noon': (1.0, '#ffffff', 0.0), 'evening': (0.9, '#ffb080', 0.12) if day < 7 else (0.72, '#ff8070', 0.22),
                    'dusk': (0.6, '#4a3a7a', 0.26), 'night': (0.52, '#1a2450', 0.26) if not boss else (0.5, '#3a0a1a', 0.32)}[phase]
    A = lambda c: mix(C(c) * kk, C(tint), tt)
    s = Scene(sky=[(0, sk[0]), (16, sk[1]), (34, sk[2]), (52, sk[3]), (68, sk[5]), (G, sk[5])], lights=[light], amb=amb, shadow=shadow, bands=3)
    # 地平線の光（太陽の下・夜は町の明かり）
    s.glow(P['glowX'], G - 4, sk[4], 46, 0.55, sy=2.4)
    if day >= 8: s.glow(150, G - 8, sk[4], 40, 0.35, sy=2.0)
    keep = []
    # ---- 星と月・太陽 ----
    if P['stars'] > 0:
        for i in range(90):
            x, y = int(_h(i, 1, 3) * W), int(_h(i, 2, 5) * (G - 26))
            if _h(i, 3, 7) < P['stars'] and y < G * (0.4 + 0.6 * P['stars']):
                s.pin(x, y, '#f4f4f4' if _h(i, 4, 1) < 0.25 else '#94b0c2' if _h(i, 5, 1) < 0.55 else '#566c86')
    if P.get('sun'):
        r, cs = P['sun']['r'], P['sun']['c']
        s.glow(sx, sy, cs[1], r * 2.4, 0.4)
        d = np.hypot(XC - sx, YC - sy)
        s.put(d <= r, mix(C(cs[2]), C(cs[1]), np.clip((d - r * 0.45) / (r * 0.55), 0, 1)))
        s.put((d <= r) & (d > r - 1.1), C(cs[0]) * 0 + C(cs[1]))
        keep += cs[1:]
    if day >= 8:
        MX, MY = 150, 20
        d, d2 = np.hypot(XC - MX, YC - MY), np.hypot(XC - MX - 4, YC - MY - 3)
        if boss:
            s.glow(MX, MY, '#ff4a4a', 16, 0.45)
            s.put(d <= 8.5, mix(C('#ef7d57'), C('#8e2a44'), sstep(2, 8.5, np.hypot(XC - MX + 2, YC - MY + 2))))
            keep += ['#ef7d57', '#d8635f']
        else:
            s.glow(MX, MY, '#c8d4ff', 14, 0.28 if day >= 9 else 0.15)
            s.put((d <= 8.5) & (d2 > 7.2), mix(C('#fff4d6'), C('#c8c2a8'), sstep(5, 8.5, d)))
            keep += ['#fff4d6']
    # ---- 遠い山（2列。奥ほど空に溶ける） ----
    for k, (base, amp, seed, col, dep) in enumerate(((33, 10, 1, '#7a86b8', 0.7), (24, 8, 4, '#5e6e9a', 0.5))):
        top = line(lambda x: G - base - amp * (0.55 * math.sin(x / 23 + seed) + 0.3 * math.sin(x / 9.5 + seed * 2) + 0.15 * math.sin(x / 4.1 + seed)))
        m = below(top) & (YC < G)
        h = np.where(m, (G - top[None, :]) / 18 - (YC - top[None, :]) / 40 + 0.08 * fbm(XC / 3, YC / 3, seed), 0)
        s.robj(m, A(col), depth=dep, h=h, n=3, rough=1.6, ao=False)
        if k == 0:   # 高い峰の雪
            snow = m & (YC < top[None, :] + 3 + 2 * fbm(XC / 2, YC, 9)) & (top[None, :] < G - base - amp * 0.45)
            s.robj(snow, A('#eef2ff'), depth=dep * 0.8, h=np.where(snow, h, 0), n=2, rough=1.6, ao=False)
    # ---- 中ほどの丘（森のもり上がり）と町の丘 ----
    hill = line(lambda x: G - 12 - 4 * math.sin(x / 19 + 0.8) - 2 * math.sin(x / 7.3) - (9 if x > TX - 10 else 0) * sstep(TX - 22, TX - 4, x))
    m = below(hill) & (YC < G)
    s.robj(m, A('#3c8a56'), depth=0.42, h=np.where(m, 0.6 - (YC - hill[None, :]) / 30 + 0.2 * fbm(XC / 4, YC / 3, 2), 0), n=3, rough=1.4,
           tex=fbm(XC / 2.2, YC / 1.6, 6), texk=0.1, ao=False)
    # 丘の上の木のかたまり
    mc, hc = clumps([(x, hill[int(min(W - 1, x))] + 1, 3.2 + (x * 7 % 3), 2.4) for x in range(4, TX - 14, 7)], seed=7, rough=0.5)
    s.robj(mc & (YC < G), A('#2e7048'), depth=0.38, h=hc, n=3)
    # ---- 町（城）：城壁・塔・とんがり屋根・旗。夜は窓に灯り ----
    TB = G - 12
    wall = m_rect(TX, TB - 8, 50, 9)
    blocks = [(2, 9, 13), (12, 6, 18), (19, 9, 24), (29, 6, 16), (36, 8, 11), (45, 5, 9)]
    bm = wall.copy(); roofs = np.zeros((H, W), bool)
    for ox, w, hh in blocks:
        bm |= m_rect(TX + ox, TB - hh, w, hh)
        roofs |= m_poly([(TX + ox - 1, TB - hh + 0.5), (TX + ox + w / 2, TB - hh - w * 0.75), (TX + ox + w + 1, TB - hh + 0.5)])
    s.robj(bm, A('#b8b0c8'), depth=0.3, h=dome(bm, 2) * 0.6 + 0.2 * (XC.astype(int) % 3 == 0), n=3)
    s.robj(roofs, A('#3b5dc9' if not boss else '#6a2a48'), depth=0.28, h=dome(roofs, 2), n=3)
    # 城壁の上のでこぼこ
    for x in range(TX, TX + 50, 2): s.robj(m_rect(x, TB - 10, 1, 2), A('#b8b0c8'), depth=0.3, h=np.where(m_rect(x, TB - 10, 1, 2), .5, 0), n=2, ao=False)
    for k in range(3): s.pin(TX + 23, TB - 24 - 7 - k, '#3a3c5a')
    for (dx, dy) in ((0, 0), (1, 0), (1, 1), (2, 0)): s.pin(TX + 24 + dx, TB - 24 - 7 - 3 + dy, '#b13e53')
    keep += ['#b13e53']
    for i in range(16):
        ox, w, hh = blocks[i % len(blocks)]
        x, y = TX + ox + 1 + int(_h(i, 5, 2) * max(1, w - 2)), TB - 3 - int(_h(i, 9, 2) * max(1, hh - 6))
        s.pin(x, y, ('#ffcd75' if _h(i, 2, 2) < 0.6 else '#ef7d57') if day >= 7 else '#3a3c5a')
    if day >= 7: s.llight(TX + 25, TB - 10, '#ffb060', [22, 14], k=0.06)
    keep += ['#ffcd75']
    # 城の下の丘（城が浮かないように地面まで）
    ch = line(lambda x: TB + 0.5 + max(0, (TX - 3 - x)) ** 2 / 14 + max(0, (x - TX - 53)) ** 2 / 14)
    m = below(ch) & (YC < G) & ~below(hill) | (below(ch) & below(hill) & (XC > TX - 12) & (YC < G))
    s.robj(m, A('#46905a'), depth=0.26, h=np.where(m, 0.6 - (YC - ch[None, :]) / 26 + 0.15 * fbm(XC / 3, YC / 2, 3), 0), n=3, rough=1.3,
           tex=fbm(XC / 2, YC / 1.5, 8), texk=0.08, ao=False)
    # 町へ上る小道
    st = np.zeros((H, W), bool)
    for k in range(18): st |= m_ell(TX + 2 - k * 1.6, TB + 2 + k * 0.9, 1.4, 0.7)
    s.robj(st & (YC < G - 2), A('#c89a64'), depth=0.24, h=np.where(st, .3, 0), n=2, rim=False, ao=False)
    # ---- 森（針葉樹）：手前の野原とのあいだ ----
    pines = [(42, 15), (49, 11), (63, 17), (71, 12), (80, 15), (110, 13), (117, 10), (174, 14)]
    for x, hh in pines:
        base = G - 3 + (x % 3) * 0.5
        mp = pine_m(x, base, hh)
        s.robj(mp, A('#1f6a48'), depth=0.1, h=pine_h(mp, x), n=3, hi=0.32, off=-0.04)
    mb, hb = clumps([(x, G - 3.5 + 0.6 * math.sin(x), 2.6 + (x % 3) * 0.6, 1.8) for x in range(36, W + 4, 6)], seed=5, rough=0.5)
    s.robj(mb & (YC < G - 1), A('#2f7d4c'), depth=0.08, h=hb, n=3, hi=0.3)
    # ---- 野原（足もと）と土の断面 ----
    gl = line(lambda x: G - 2.5 + 0.5 * math.sin(x * 0.4))
    g = below(gl) & (YC < G + 2)
    s.robj(g, A('#5aa84c'), h=np.where(g, .3, 0), n=3, off=0.08 - np.clip((YC - G + 3) / 6, 0, 1) * 0.2,
           tex=fbm(XC / 2.2, YC / 1.0, 4), texk=0.18, rim=False, ao=False)
    # 町から入口へ続く道（土）
    path = (YC >= G - 1) & (YC < G + 1.6 + 0.4 * np.sin(XC * 0.7)) & (XC >= 30)
    s.robj(path, A('#b07a48'), h=np.where(path, .3, 0), n=3, tex=fbm(XC / 1.5, YC / 0.8, 11), texk=0.22, rim=False, ao=False)
    soil = (YC >= G + 2) | ((YC >= G + 1.6 + 0.4 * np.sin(XC * 0.7)) & (XC >= 30))
    soil &= YC >= G + 1
    v, gap, _ = vor(5, 3, sy=1.6)
    s.robj(soil, A('#8a5a3c'), h=np.where(soil, 0.3 + 0.1 * v, 0), n=3, tex=v, texk=0.1, lo=0.4, rim=False, ao=False, off=0.18 - np.clip((YC - G - 2) / 6, 0, 1) * 0.25)
    s.darken(soil & gap & (YC > G + 3), 0.12)
    # 草の葉先（野原と道のさかい）と花
    blades = (YC.astype(int) == G - 3) & (_h(XX, 7, 1) < 0.45) | (YC.astype(int) == G - 4) & (_h(XX, 8, 1) < 0.12)
    s.robj(blades & (XC > 30), A('#6cc05a'), depth=0.05, h=np.where(blades, .5, 0), n=2, rim=False, ao=False)
    for i in range(14):
        x = 32 + int(_h(i, 11, 4) * 146)
        if abs(x - 56) < 6 or 88 < x < 116: continue
        s.pin(x, G - 3, '#ffcd75' if i % 3 else '#f27aaa'); s.pin(x, G - 2, '#26603f')
    keep += ['#f27aaa']
    # 木と立て札の影（光と反対へ）
    sdx = -1 if light.x > 90 else 1
    for x, hh in pines: s.shadow_ell(x + sdx * 3, G - 1.5, 4, 0.8, k=0.25, only=g)
    s.shadow_ell(39 + sdx * 3, G - 1, 4, 0.8, k=0.3)
    # ---- 色調をそろえて仕上げ ----
    s.grade(0.22 if not night else 0.3)
    if night: s.vignette(0.2)
    s.finish(34, dither=0.03, keep=tuple(keep))
    return s


ORDER = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'calm']
if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, 'preview90.png')
    ims = [render(int(t) if t != 'calm' else t).image(1) for t in ORDER]
    from PIL import Image
    sheet = Image.new('RGB', (W * 4 + 12, H * 3 + 8), (20, 20, 30))
    for i, im in enumerate(ims): sheet.paste(im, ((i % 4) * (W + 4), (i // 4) * (H + 4)))
    sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST).save(out)
    print('ok', out)
