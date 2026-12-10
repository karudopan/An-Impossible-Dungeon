from lib73 import *
M = {}
def forestlord():
    c = C()
    # 大きな枝角（頭の上で左右に広がる）。先に光る葉と花
    def antl(t):
        t.line(17, 6, 14, 3, 't', 2); t.line(14, 3, 11, 2, 't'); t.line(14, 3, 13, 0, 't'); t.line(15, 4, 16, 1, 't')
        t.line(18, 6, 20, 3, 't', 2); t.line(21, 3, 23, 1, 't'); t.line(21, 3, 20, 0, 't')
    c.part(antl, 't', 'l', 'T')
    for x, y in [(10, 2), (13, 0), (16, 1), (20, 0), (23, 1)]:
        c.pts('G', (x, y), (x - 1, y), (x, y - 1)); c.pts('g', (x + 1, y), (x, y + 1)); c.pts('D', (x - 1, y - 1))
    c.pts('9', (10, 2), (20, 0)); c.pts('Y', (13, 0)); c.pts('0', (16, 1)); c.pts('W', (23, 1))
    # 尾
    c.part(lambda t: t.ell(3, 12, 1, 1, 'w'), 'w', 'x', 'W')
    # 脚（奥の2本は暗い）
    c.part(lambda t: (t.line(6, 16, 7, 22, 'x'), t.line(15, 16, 15, 22, 'x')), 'x', 'X')
    c.part(lambda t: (t.line(4, 16, 4, 22, 'w'), t.line(5, 17, 5, 19, 'w'), t.line(13, 16, 13, 22, 'w'), t.line(12, 17, 12, 18, 'w')), 'w', 'x', 'W')
    c.pts('L', (4, 23), (7, 23), (13, 23), (15, 23))
    # 胴
    c.part(lambda t: t.ell(9, 14, 6, 3, 'w'), 'w', 'x', 'W', 'w')
    # 首・頭
    c.part(lambda t: t.poly('w', [(11, 16), (13, 10), (16, 7), (19, 9), (16, 13), (15, 17)]), 'w', 'x', 'W')
    c.part(lambda t: (t.ell(18, 8, 2, 2, 'w'), t.rect(19, 8, 22, 10, 'w'), t.px(23, 9, 'w')), 'w', 'x', 'W')
    c.pts('K', (23, 9)); c.pts('x', (21, 10), (22, 10))
    c.pts('E', (16, 6), (15, 6)); c.pts('w', (15, 7))   # 耳
    c.pts('I', (19, 8)); c.pts('A', (20, 8))   # 目
    # 精霊の紋（光る青緑）と胸の毛
    c.pts('a', (6, 13), (7, 14), (8, 13), (9, 14), (10, 13), (14, 11), (14, 13))
    c.pts('A', (7, 13), (9, 13))
    c.pts('W', (16, 12), (15, 14))
    return c
M['forestlord'] = forestlord
if __name__ == '__main__':
    items = []
    for k, f in M.items():
        r0 = fin(f().rows()); r1 = fin(bob(f().rows(), 16))
        items.append((k, [r0, r1]))
    items.append(('treant', [old('m_treant0'), old('m_treant1')]))
    sheet(items, 'pa.png')
