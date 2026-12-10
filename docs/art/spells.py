"""魔王の呪文のアイコン（16×16・7種）と、新しい商人「魔法使い」（16×16・歩き2コマ）と店先の品（10×7）
形を重ねて塗る（pico2.py の Pic を使う）→ 記号を手で描き足す
usage: python3 spells.py out.json [preview.png]
"""
import json, sys
import pico2
from pico2 import Pic, RAMP, Z, PAL

RAMP.update({
    'bolt': ('Y', 'Y', 'y', 'o', 'o'), 'cloud': ('W', 'w', 'w', 'x', 'X'), 'rock': ('M', 'm', 'm', 'n', 'N'),
    'steel': ('m', 'm', 'n', 'N', 'N'), 'goldb': ('Y', 'y', 'y', 'o', 'O'), 'bone': ('W', 'w', 'w', 'x', 'X'),
    'aura': ('P', 'p', 'p', 'u', 'U'), 'fire1': ('2', '2', '2', '3', '3'), 'fire2': ('1', '1', '1', '2', '3'),
    'bubble': ('W', 'w', 'w', 'x', 'X'), 'cover': ('P', 'p', 'p', 'u', 'U'), 'page': ('W', 'w', 'w', 'x', 'X'),
    'robe': ('B', 'b', 'b', 'v', 'V'), 'beard': ('W', 'w', 'w', 'x', 'X'), 'staff': ('T', 't', 't', 'l', 'L'), 'orb': ('C', 'c', 'c', 'j', 'J'),
    'face': ('S', 'S', 'S', 's', 'k'),
})
Z.update({'aura': 0, 'cloud': 1, 'bolt': 2, 'rock': 2, 'steel': 1, 'goldb': 2, 'bone': 3, 'fire1': 1, 'fire2': 2, 'bubble': 1, 'page': 1, 'cover': 2,
          'staff': 0, 'orb': 1, 'robe': 2, 'face': 3, 'beard': 4})
PAL.update({'1': '#fff6b0', '2': '#ffc040', '3': '#f06830', '4': '#b02838', 'T': '#d8a070', 't': '#a8683c', 'l': '#74402c', 'L': '#4a2a28',
            'O': '#b0603a', 'J': '#4c6a9c', 'B': '#5fb4f8', 'b': '#3b5dc9', 'v': '#29366f', 'V': '#1f2350'})


def icon_book():
    p = Pic(16)
    p.poly([(3.0, 12.0), (13.6, 12.0), (14.6, 14.4), (4.0, 14.4)], 'page')
    p.poly([(2.6, 2.4), (12.8, 2.4), (13.4, 12.6), (3.2, 12.6)], 'cover')
    p.render()
    P = p.P
    # 金の紋章（魔王の角の形）と、背の線
    P([(8, 4), (8, 5), (7, 6), (8, 6), (9, 6), (6, 7), (8, 7), (10, 7), (8, 8), (8, 9)], 'Y')
    P([(6, 5), (10, 5)], 'y'); P([(8, 7)], 'W')
    P([(4, y) for y in range(3, 12)], 'P', only='pu')
    P([(x, 13) for x in range(5, 13)], 'x', only='Ww')
    return p.rows()


def icon_thunder():
    p = Pic(16)
    p.ellipse(8.0, 4.0, 6.2, 2.8, 'cloud'); p.ellipse(5.0, 4.6, 3.4, 2.2, 'cloud'); p.ellipse(11.4, 4.4, 3.4, 2.4, 'cloud')
    p.poly([(7.6, 5.4), (12.2, 5.4), (9.6, 8.8), (12.8, 8.8), (4.8, 15.8), (7.0, 10.8), (3.8, 10.8)], 'bolt')
    p.render()
    p.P([(9, 6), (8, 7), (7, 8), (9, 10), (8, 11)], 'W', only='Yyo')
    return p.rows()


def icon_collapse():
    p = Pic(16)
    p.ellipse(4.6, 3.2, 2.4, 2.2, 'rock'); p.ellipse(11.6, 2.8, 2.6, 2.2, 'rock')
    p.ellipse(8.2, 10.0, 4.6, 3.8, 'rock')
    p.render()
    P = p.P
    for (x, y) in [(3, 7), (3, 8), (12, 6), (12, 7), (6, 4), (14, 9)]: P([(x, y)], 'x', only='.')
    P([(7, 9), (8, 8)], 'W', only='Mm'); P([(10, 11), (9, 12)], 'N', only='mn')
    return p.rows()


def icon_bind():
    p = Pic(16)
    # 鎖の輪3つ（ななめ）
    for (cx, cy) in [(4.4, 4.4), (8.0, 8.0), (11.6, 11.6)]:
        p.ellipse(cx, cy, 3.0, 3.0, 'steel')
    p.render()
    P, g = p.P, p.g
    for (cx, cy) in [(4, 4), (8, 8), (12, 12)]:
        P([(cx, cy), (cx - 1, cy), (cx, cy - 1), (cx - 1, cy - 1)], '#')
    P([(3, 2), (2, 3), (7, 6), (6, 7), (11, 10), (10, 11)], 'W', only='mn')
    return p.rows()


def icon_curse():
    p = Pic(16)
    p.ellipse(8.0, 8.4, 7.4, 7.0, 'aura')
    p.ellipse(8.0, 7.2, 4.6, 4.2, 'bone'); p.poly([(5.4, 9.0), (10.6, 9.0), (10.0, 12.6), (6.0, 12.6)], 'bone')
    p.render()
    P = p.P
    P([(6, 7), (5, 7), (6, 8), (5, 8)], 'U'); P([(10, 7), (11, 7), (10, 8), (11, 8)], 'U')
    P([(8, 9)], 'x'); P([(6, 11), (8, 11), (10, 11)], 'X')
    P([(6, 5), (7, 4)], 'W', only='w')
    P([(2, 4), (13, 3), (14, 11), (1, 12)], '^', only='Ppu')
    return p.rows()


def icon_rally():
    p = Pic(16)
    p.poly([(8.0, 0.6), (11.4, 5.0), (13.4, 3.6), (14.0, 9.6), (12.0, 14.6), (4.0, 14.6), (2.0, 9.6), (2.6, 4.4), (4.8, 6.4)], 'fire1')
    p.poly([(8.0, 5.0), (10.6, 9.0), (10.4, 13.4), (5.6, 13.4), (5.4, 9.0)], 'fire2')
    p.render()
    p.P([(7, 11), (8, 11), (8, 10), (7, 12), (8, 12)], 'W', only='12')
    return p.rows()


def icon_silence():
    p = Pic(16)
    p.ellipse(8.0, 6.6, 6.8, 5.0, 'bubble'); p.poly([(4.4, 10.0), (7.0, 11.0), (3.0, 14.4)], 'bubble')
    p.render()
    P = p.P
    for k in range(5):
        P([(5 + k, 4 + k), (6 + k, 4 + k), (10 - k, 4 + k), (11 - k, 4 + k)], 'r')
    P([(5, 4), (11, 4)], 'R')
    return p.rows()


def wizard(f=0):
    """魔法使い：青いローブ・とんがり帽子（星）・白いひげ・水晶の杖"""
    p = Pic(16)
    y = 1 if f else 0
    p.tube([(2.2, 15.0), (2.4, 6.0 + y)], 0.6, 0.6, 'staff')
    p.ellipse(2.4, 4.6 + y, 1.8, 1.8, 'orb')
    p.poly([(5.0, 9.0 + y), (12.0, 9.0 + y), (13.4, 15.0), (3.8, 15.0)], 'robe')
    p.ellipse(8.4, 7.4 + y, 2.8, 2.4, 'face')
    p.poly([(6.0, 8.0 + y), (11.0, 8.0 + y), (10.2, 12.6 + y), (8.4, 13.6 + y), (6.6, 12.6 + y)], 'beard')
    p.poly([(9.4, 0.2 + y), (12.2, 5.4 + y), (4.6, 5.4 + y), (8.0, 1.6 + y)], 'robe')
    p.poly([(3.4, 5.0 + y), (13.4, 5.0 + y), (13.0, 6.4 + y), (3.8, 6.4 + y)], 'robe')
    p.render()
    P = p.P
    P([(8, 3 + y), (9, 3 + y)], 'Y'); P([(10, 4 + y)], 'y')
    P([(7, 7 + y), (10, 7 + y)], 'K')
    P([(x, 15) for x in range(4, 13) if x % 2 == 0], 'v', only='bBv')
    P([(2, 4 + y)], 'W')
    return p.rows()


def goods():
    """店先の品：水晶玉と、積んだ呪文書"""
    p = Pic(10)
    p.ellipse(2.8, 3.0, 2.2, 2.2, 'orb')
    p.poly([(5.0, 2.6), (9.6, 2.6), (9.6, 4.2), (5.0, 4.2)], 'cover')
    p.poly([(5.4, 4.2), (9.8, 4.2), (9.8, 5.6), (5.4, 5.6)], 'robe')
    p.poly([(0.4, 5.4), (9.8, 5.4), (9.8, 7.0), (0.4, 7.0)], 'staff')
    p.render()
    p.P([(2, 2)], 'W'); p.P([(7, 3)], 'Y')
    return [r for r in p.rows()][:7]


if __name__ == '__main__':
    S = {'sp_book': icon_book(), 'sp_thunder': icon_thunder(), 'sp_collapse': icon_collapse(), 'sp_bind': icon_bind(),
         'sp_curse': icon_curse(), 'sp_rally': icon_rally(), 'sp_silence': icon_silence(),
         'mm_wizard0': wizard(0), 'mm_wizard1': wizard(1), 'mg_wizard': goods()}
    json.dump(S, open(sys.argv[1], 'w'))
    if len(sys.argv) > 2: pico2.preview(S, sys.argv[2])
    bad = {ch for rows in S.values() for r in rows for ch in r if ch != '.' and ch not in PAL}
    print('ok', 'unknown colors:', bad or 'none')
