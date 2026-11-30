"""案内役「ピコ」（見習い小悪魔）。会話用の顔（32×32・表情4種）と、小さな全身（16×16・2コマ）"""
import json, sys
from hqlib import Spr
from px2 import RAMPS

RAMPS['hair'] = ('9', '0', 'q', 'Q'); RAMPS['hair2'] = RAMPS['hair']
RAMPS['face'] = ('S', 'S', 's', 'k')

def portrait(expr='normal'):
    s = Spr(32); c = s.c
    # 羽（肩の後ろ）
    L = [(8.4, 22.0), (1.6, 17.0), (2.6, 21.6), (0.4, 24.6), (3.4, 24.2), (3.6, 28.0), (8.6, 25.6)]
    c.poly(L, 'dark'); c.poly([(32 - x, y) for (x, y) in L], 'dark2')
    # ツインテール（後ろ）
    c.ellipse(5.0, 19.6, 3.6, 8.6, 'hair2'); c.ellipse(27.0, 19.6, 3.6, 8.6, 'hair2')
    # 体（ドレス）・えり・首
    c.poly([(9.4, 25.0), (22.6, 25.0), (25.6, 31.9), (6.4, 31.9)], 'purple')
    c.rect(14, 22, 17, 25, 'face')
    c.poly([(11.6, 25.0), (20.4, 25.0), (16.0, 29.6)], 'white')
    # 頭
    c.ellipse(16, 14.6, 9.6, 9.2, 'face')
    # 髪：上・前髪のぎざぎざ・横の髪
    c.ellipse(16, 10.6, 10.8, 7.6, 'hair', clip=lambda x, y: y <= 12)
    c.poly([(5.4, 10.6), (26.6, 10.6), (26.4, 15.8), (24.6, 13.0), (22.6, 15.6), (20.2, 12.6), (17.8, 15.8), (15.2, 12.4),
            (12.8, 15.6), (10.2, 12.8), (8.0, 15.8), (5.6, 13.6)], 'hair')
    c.poly([(5.4, 11.0), (8.0, 13.0), (7.6, 21.6), (5.2, 23.0)], 'hair')
    c.poly([(26.6, 11.0), (24.0, 13.0), (24.4, 21.6), (26.8, 23.0)], 'hair')
    # 角
    c.poly([(9.4, 5.6), (7.2, 1.6), (8.6, 0.8), (11.4, 4.4)], 'dark')
    c.poly([(22.6, 5.6), (24.8, 1.6), (23.4, 0.8), (20.6, 4.4)], 'dark')
    c.flat.add('face')
    s.render(sep={('hair', 'face'), ('hair2', 'face'), ('dark', 'hair'), ('purple', 'face'), ('white', 'purple'),
                  ('hair2', 'purple'), ('dark2', 'hair2'), ('dark', 'hair2'), ('hair2', 'dark')})
    # 前髪の下の影・首の影
    for x in range(8, 25):
        for y in range(12, 18):
            if s.g[y][x] == 'S' and s.g[y - 1][x] in '90qQ':
                s.g[y][x] = 's'; break
    s.H(14, 17, 23, 's', only='S')
    P = s.P
    # 髪のつやと、髪どめのリボン
    # 天使の輪のようなつや
    for (x, y) in [(9, 7), (10, 6), (11, 6), (13, 5), (14, 5), (15, 5), (17, 5), (18, 5), (20, 6), (21, 6), (22, 7)]:
        P([(x, y)], '9', only='0q')
    for (x, y) in [(3, 11), (4, 11), (5, 11), (27, 11), (28, 11), (29, 11)]:
        P([(x, y)], 'r', only='90qQ')
    P([(4, 10), (28, 10)], 'r', only='90qQ.#') if False else None
    # 胸のリボン
    P([(14, 25), (15, 26), (17, 25), (16, 26), (15, 25), (16, 25)], 'r')
    P([(15, 25), (16, 26)], 'R')
    # 目
    def eye(x0, kind):
        if kind == 'closed':
            P([(x0, 19), (x0 + 1, 18), (x0 + 2, 18), (x0 + 3, 19)], 'K')
            return
        if kind == 'round':
            rows = ['.KK.', 'KWWK', 'KWuK', 'KupK', 'KppK', '.KK.']
        else:
            rows = ['KKKK', 'uWWu', 'uWuu', 'uppu', 'pPPp', 'KPPK']
        for yy, row in enumerate(rows):
            for xx, ch in enumerate(row):
                if ch != '.': P([(x0 + xx, 15 + yy)], ch)
        P([(x0 - 1 if x0 < 16 else x0 + 4, 15)], 'K')            # まつげの先
    kind = {'normal': 'open', 'happy': 'closed', 'worried': 'open', 'surprised': 'round'}[expr]
    eye(10, kind); eye(18, kind)
    if expr == 'worried':
        P([(11, 16), (19, 16)], 'u')                         # 光を小さく
        P([(26, 12), (26, 13), (25, 14)], 'C'); P([(26, 14)], 'c')
        P([(10, 13), (11, 13)], 'k', only='Ss'); P([(20, 13), (21, 13)], 'k', only='Ss')
    # ほお
    for (x, y) in [(8, 21), (9, 21), (22, 21), (23, 21)]:
        P([(x, y)], '9', only='Ssk')
    # 口
    if expr == 'normal':
        P([(15, 22), (17, 22)], 'k'); P([(16, 23)], 'q'); P([(17, 23)], 'W')
    elif expr == 'happy':
        P([(14, 22), (15, 22), (16, 22), (17, 22)], 'q'); P([(15, 23), (16, 23)], 'r'); P([(14, 23), (17, 23)], 'q'); P([(17, 22)], 'W')
    elif expr == 'worried':
        P([(14, 23), (16, 23)], 'q'); P([(15, 22), (17, 22)], 'q')
    else:
        P([(15, 22), (16, 22), (15, 23), (16, 23)], 'Q')
    return s.done()

def chibi(f=0):
    s = Spr(16); c = s.c
    y = -1 if f else 0
    w = 1 if f else 0
    L = [(4.6, 10.4 + y), (0.4, 7.4 + y - w * 2), (1.2, 10.6 + y), (0.4, 12.6 + y), (4.6, 12.2 + y)]
    c.poly(L, 'dark'); c.poly([(16 - x, yy) for (x, yy) in L], 'dark2')
    c.ellipse(2.4, 8.6 + y, 1.6, 3.6, 'hair2'); c.ellipse(13.6, 8.6 + y, 1.6, 3.6, 'hair2')
    c.poly([(5.4, 11.4 + y), (10.6, 11.4 + y), (11.6, 15.0 + y), (4.4, 15.0 + y)], 'purple')
    c.ellipse(8, 7.0 + y, 4.8, 4.4, 'face')
    c.ellipse(8, 4.8 + y, 5.2, 3.6, 'hair', clip=lambda x, yy: yy <= 5 + y)
    c.poly([(2.8, 4.6 + y), (13.2, 4.6 + y), (13.0, 7.6 + y), (11.6, 6.0 + y), (9.8, 7.2 + y), (8.0, 5.8 + y), (6.2, 7.2 + y), (4.4, 6.0 + y), (3.0, 7.6 + y)], 'hair')
    c.poly([(5.0, 2.6 + y), (3.6, 0.2 + y), (5.8, 1.8 + y)], 'dark'); c.poly([(11.0, 2.6 + y), (12.4, 0.2 + y), (10.2, 1.8 + y)], 'dark')
    c.flat.add('face')
    s.render(sep={('hair', 'face'), ('hair2', 'face'), ('purple', 'face'), ('dark2', 'hair2'), ('dark', 'hair2')})
    s.P([(5, 7 + y), (5, 8 + y), (10, 7 + y), (10, 8 + y)], 'p'); s.P([(5, 7 + y), (10, 7 + y)], 'K')
    s.P([(4, 9 + y), (11, 9 + y)], '9', only='Ssk')
    s.P([(7, 9 + y)], 'k'); s.P([(8, 10 + y)], 'q'); s.P([(9, 9 + y)], 'k')
    s.P([(7, 12 + y), (8, 12 + y)], 'W'); s.P([(8, 12 + y)], 'r')
    s.P([(6, 3 + y), (7, 3 + y), (9, 3 + y)], '9', only='0q')
    return s.done()

if __name__ == '__main__':
    S = {}
    for e in ('normal', 'happy', 'worried', 'surprised'):
        S['pico_' + e] = portrait(e)
    S['pico0'] = chibi(0); S['pico1'] = chibi(1)
    json.dump(S, open(sys.argv[1], 'w'))
