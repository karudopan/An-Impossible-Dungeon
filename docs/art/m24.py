import json, sys
from px import Canvas, shift

S = {}

# ---------------- スライム ----------------
def slime(squash=False):
    c = Canvas(24, 24)
    if not squash:
        c.ellipse(12, 17.5, 10, 9, 'slime', clip=lambda x, y: y <= 22)
        c.poly([(9, 10), (12, 5.5), (15, 10)], 'slime')
        eye_y = 14
    else:
        c.ellipse(12, 18.5, 11, 7.5, 'slime', clip=lambda x, y: y <= 22)
        c.poly([(10, 13), (12.5, 9), (15, 13)], 'slime')
        eye_y = 15
    g = c.render()
    c2 = Canvas(24, 24); c2.mat = c.mat
    # ハイライト
    for (x, y, ch) in [(6, 12, 'W'), (7, 12, 'W'), (6, 13, 'W'), (5, 14, 'A'), (8, 11, 'A'), (11, 8, 'W')]:
        c.o(x, y + (1 if squash else 0), ch)
    # 目（2x3、光の点つき）
    for ex in (13, 18):
        for dy in range(3):
            c.o(ex, eye_y + dy, '#'); c.o(ex + 1, eye_y + dy, '#')
        c.o(ex, eye_y, 'W')
    # 口
    my = eye_y + 4
    c.ostr(15, my, '#'); c.ostr(16, my + 1, '##'); c.ostr(18, my, '#')
    # ほっぺ
    c.ostr(11, eye_y + 3, 'RR'); c.ostr(20, eye_y + 3, 'R')
    return c.render()

S['slime'] = slime()
S['slime1'] = slime(True)

# ---------------- ゴブリン ----------------
def goblin(f=0):
    c = Canvas(24, 24)
    # 棍棒（奥）
    c.line(19, 20, 21, 9, 'wood', 2)
    c.ellipse(21.5, 7, 2.6, 4, 'wood')
    # 耳
    c.poly([(7, 6), (0.5, 2.5), (2, 6), (7, 10)], 'gskin')
    c.poly([(17, 6), (23.5, 2.5), (22, 6), (17, 10)], 'gskin')
    # 頭
    c.ellipse(12, 8, 6.5, 5.8, 'gskin')
    # 体
    c.ellipse(12, 16.5, 4.2, 3.6, 'gbody')
    c.rect(8, 17, 16, 19, 'leather')
    # 腕
    c.ellipse(6.6, 16, 1.6, 2.3, 'garm')
    c.ellipse(18, 15.6, 1.7, 2.2, 'garm')
    # 脚
    if f == 0:
        c.rect(9, 20, 10, 22, 'garm'); c.rect(14, 20, 15, 22, 'garm')
    else:
        c.rect(8, 20, 9, 22, 'garm'); c.rect(15, 20, 16, 22, 'garm')
    c.flat.add('leather')
    # 目
    for ex in (9, 14):
        c.ostr(ex, 7, 'YY'); c.ostr(ex, 8, 'Y#')
        c.ostr(ex - 1, 6, '##') if ex == 9 else c.ostr(ex + 1, 6, '##')
    # 鼻
    c.o(12, 9, 'z'); c.o(12, 10, 'z')
    # 口と牙
    c.ostr(9, 11, '########')
    c.o(10, 12, 'E'); c.o(15, 12, 'E')
    # 耳の内側
    c.ostr(3, 5, 'kk'); c.ostr(20, 5, 'kk')
    # 腰ひも
    c.ostr(8, 17, 'OOOOOOOOO'); c.o(12, 17, 'Y')
    # 棍棒のトゲ
    for (x, y) in [(19, 5), (23, 6), (20, 9), (23, 9)]:
        c.o(x, y, 'M')
    return c.render(outline_pairs={('gskin', 'leather'), ('gskin', 'wood'), ('gskin', 'gbody'), ('gbody', 'garm'), ('garm', 'leather'), ('garm', 'wood'), ('gbody', 'leather')})

S['goblin'] = goblin(0)
S['goblin1'] = shift(goblin(1), 0, 0)

# ---------------- オオカミ ----------------
def wolf(f=0):
    c = Canvas(24, 24)
    # 尻尾
    c.poly([(5, 14), (0.5, 8), (1.5, 5.5), (4, 8), (7.5, 12.5)], 'fur')
    # 体
    c.ellipse(10.5, 14.5, 7.5, 4.6, 'fur')
    # 脚
    legs = [(4, 17, 5, 22), (8, 18, 9, 22), (14, 18, 15, 22), (17, 18, 18, 22)] if f == 0 else \
           [(3, 17, 4, 22), (9, 18, 10, 22), (13, 18, 14, 22), (18, 18, 19, 22)]
    for (x0, y0, x1, y1) in legs:
        c.rect(x0, y0, x1, y1, 'fur')
    # 胸
    c.ellipse(17, 13.5, 2.8, 3.6, 'furw')
    # 頭
    c.ellipse(18.5, 8.5, 4.6, 4.1, 'fur')
    # 耳
    c.poly([(15, 6.5), (15.5, 1), (18.5, 5)], 'fur')
    c.poly([(18.5, 5), (20.5, 0.8), (22, 6)], 'fur')
    # 鼻先
    c.poly([(20, 8.5), (24, 9.5), (24, 12.3), (19.5, 12.3)], 'furw')
    c.flat.add('furw')
    # 目・鼻・口
    c.ostr(19, 8, 'YY'); c.o(20, 8, '#'); c.ostr(18, 7, '###')
    c.o(23, 9, '#'); c.o(23, 10, '#')
    c.ostr(20, 12, '###'); c.o(21, 13, 'E')
    # 耳の内側
    c.o(16, 4, 'k'); c.o(20, 4, 'k')
    # 足先
    for (x0, y0, x1, y1) in legs:
        c.o(x0, y1, 'w'); c.o(x1, y1, 'w')
    # 背中の毛並み
    c.ostr(8, 10, 'M M'); c.o(12, 10, 'M')
    return c.render(outline_pairs={('fur', 'furw')})

S['wolf'] = wolf(0)
S['wolf1'] = wolf(1)

# ---------------- スケルトン ----------------
def skeleton(f=0):
    c = Canvas(24, 24)
    # 剣（手前右）
    c.line(19, 3, 19, 15, 'metal', 2)
    c.flat.add('metal')
    c.rect(17, 16, 22, 16, 'gold')
    c.rect(19, 17, 20, 19, 'wood')
    # 頭蓋骨
    c.ellipse(11.5, 7, 6.6, 5.8, 'bone')
    for y in range(4, 16):
        c.o(19, y, 'M'); c.o(20, y, 'n')
    c.o(19, 3, 'W')
    c.rect(7, 11, 15, 13, 'bone')
    # 肋骨・背骨
    c.rect(8, 15, 14, 18, 'bone')
    c.rect(9, 19, 13, 19, 'bone')
    c.rect(10, 14, 12, 14, 'bone')
    # 脚
    if f == 0:
        c.rect(9, 20, 10, 22, 'bone'); c.rect(12, 20, 13, 22, 'bone')
    else:
        c.rect(8, 20, 9, 22, 'bone'); c.rect(13, 20, 14, 22, 'bone')
    # 腕
    c.line(15, 15, 18, 17, 'bone', 1)
    # 盾（左手）
    c.ellipse(4.5, 16.5, 4.2, 4.6, 'wood')
    # 目のくぼみ
    for ex in (8, 13):
        c.ostr(ex, 6, '##'); c.ostr(ex - 1, 7, '###'); c.ostr(ex - 1, 8, '###')
    c.o(8, 8, 'R'); c.o(13, 8, 'R')
    # 鼻
    c.o(11, 10, '#'); c.o(10, 10, '#')
    # 歯
    c.ostr(8, 12, '#E#E#E#E')
    # ひび
    c.o(6, 3, '#'); c.o(7, 4, '#'); c.o(7, 5, '#')
    # 肋骨（骨の段と影の段を交互に）
    c.ostr(8, 15, 'EEeeeef')
    c.ostr(8, 16, '#F#e#F#')
    c.ostr(8, 17, 'EEeeeef')
    c.ostr(8, 18, '#F#e#F#')
    c.ostr(9, 19, 'efEfe')
    # 盾の縁と鋲
    c.o(4, 16, 'M'); c.o(4, 17, 'n'); c.o(2, 14, 'n'); c.o(6, 19, 'n')
    return c.render(outline_pairs={('bone', 'wood'), ('bone', 'metal')})

S['skeleton'] = skeleton(0)
S['skeleton1'] = skeleton(1)

# ---------------- ゴースト ----------------
def ghost(f=0):
    c = Canvas(24, 24)
    c.ellipse(13.5, 9.5, 8.2, 7.6, 'ghost')
    wob = 1 if f else 0
    c.poly([(5.5, 11), (21.5, 11), (20, 16.5), (15, 19.5 + wob), (9, 21.5), (3, 22 - wob), (1, 20), (4.5, 17)], 'ghost')
    c.poly([(20.5, 11), (23.5, 12.5), (21, 14.5)], 'ghost')
    # 目（右寄り）
    for ex in (14, 19):
        for dy in range(3):
            c.ostr(ex, 8 + dy, '##')
    c.o(14, 8, 'j'); c.o(19, 8, 'j')
    # 口
    c.ostr(16, 12, '##'); c.ostr(16, 13, '#J'); c.ostr(16, 14, '##')
    # 頬
    c.ostr(12, 12, 'kk')
    # ハイライト
    c.ostr(9, 4, 'CC'); c.o(8, 5, 'C')
    g = c.render()
    return shift(g, 0, -1) if f else g

S['ghost'] = ghost(0)
S['ghost1'] = ghost(1)

# ---------------- サラマンダー（火トカゲ） ----------------
def salamander(f=0):
    c = Canvas(24, 24)
    # 背中の炎
    flames = [(7, 12, 5), (11, 11, 6), (15, 12, 5)]
    for (fx, fy, hgt) in flames:
        dx = (1 if f else 0)
        c.poly([(fx - 2, fy + 1), (fx - 1.5, fy - hgt * 0.5), (fx + dx * 0.8, fy - hgt), (fx + 1.5, fy - hgt * 0.4), (fx + 2, fy + 1)], 'fire')
    # 尻尾
    c.poly([(5.5, 15), (0.5, 19.5), (1, 21), (7, 18.5)], 'red')
    # 体
    c.ellipse(11.5, 16.5, 7, 3.8, 'red')
    c.ellipse(11.5, 19, 5.5, 1.6, 'belly')
    # 頭
    c.ellipse(19, 14.5, 4.6, 3.6, 'red')
    # 脚
    legs = [(6, 19, 7, 21), (9, 20, 10, 21), (15, 19, 16, 21), (18, 18, 19, 21)] if f == 0 else \
           [(5, 19, 6, 21), (10, 20, 11, 21), (14, 19, 15, 21), (19, 18, 20, 21)]
    for (x0, y0, x1, y1) in legs:
        c.rect(x0, y0, x1, y1, 'red')
    c.flat.add('belly')
    # 目
    c.ostr(20, 13, 'W#'); c.ostr(20, 14, '##')
    # 口
    c.ostr(19, 16, '#####'); c.o(22, 15, 'r')
    # 斑点
    for (x, y) in [(8, 15), (12, 14), (15, 15), (10, 17)]:
        c.o(x, y, 'Y')
    # ほっぺ
    c.o(18, 15, 'R')
    # 炎の芯
    for (fx, fy, hgt) in flames:
        c.o(fx, fy - 1, '1'); c.o(fx, fy - 2, '1')
    return c.render(outline_pairs={('red', 'fire')})

S['salamander'] = salamander(0)
S['salamander1'] = salamander(1)

json.dump(S, open(sys.argv[1] if len(sys.argv) > 1 else 'm24.json', 'w'))
