from lib73 import *
M = {}
def archwitch():
    c = C()
    # 杖（先に三日月と緑の光）
    c.part(lambda t: t.rect(19, 4, 19, 23, 't'), 't', 'l', 'T')
    c.part(lambda t: (t.ell(20, 3, 2, 2, 'Y'), ), 'Y', 'y')
    c.pts('.', (21, 2), (21, 3), (22, 3), (22, 2)); c.pts('A', (17, 1), (23, 6)); c.pts('a', (16, 3))
    # ローブ（すそが広がる）
    c.part(lambda t: t.poly('p', [(7, 10), (14, 10), (19, 23), (2, 23)]), 'p', 'u', 'P', 'p')
    c.part(lambda t: t.poly('U', [(9, 12), (12, 12), (14, 23), (7, 23)]), 'U', 'K')
    c.pts('y', (10, 14), (11, 17), (10, 20)); c.pts('Y', (11, 14))
    # 髪
    c.part(lambda t: t.poly('h', [(6, 7), (14, 7), (15, 15), (5, 15)]), 'h', 'H', 'i')
    # 顔
    c.part(lambda t: t.ell(10, 9, 2, 2, '5'), '5', '6', 'A')
    c.pts('r', (9, 9), (11, 9)); c.pts('q', (10, 11))
    # とんがり帽子
    c.part(lambda t: (t.rect(3, 6, 17, 6, 'U'), t.poly('U', [(6, 6), (14, 6), (13, 2), (8, 0), (4, 1), (9, 2)])), 'U', 'K', 'p')
    c.pts('y', (6, 5), (7, 5), (8, 5), (9, 5), (10, 5), (11, 5), (12, 5), (13, 5)); c.pts('o', (10, 5))
    # 手（杖を握る）と浮かぶ呪いの玉
    c.part(lambda t: t.ell(17, 14, 1, 1, '5'), '5', '6')
    c.part(lambda t: t.ell(2, 15, 2, 2, 'a'), 'a', 'i', 'A'); c.px(1, 14, 'W')
    return c
M['archwitch'] = archwitch
def jackal():
    c = C()
    # 台座
    c.part(lambda t: t.rect(2, 20, 21, 23, 'f'), 'f', 'F', 'e')
    c.pts('b', (5, 21), (9, 21), (13, 21), (17, 21)); c.pts('y', (7, 21), (11, 21), (15, 21), (19, 21))
    # 尾
    c.part(lambda t: t.line(5, 19, 1, 16, 'y', 2), 'y', 'o', 'Y')
    # 胴（座る）
    c.part(lambda t: t.ell(9, 15, 5, 5, 'y'), 'y', 'o', 'Y', 'y')
    c.part(lambda t: (t.rect(12, 14, 14, 19, 'y'), t.rect(15, 18, 17, 19, 'y')), 'y', 'o', 'Y')   # 前足
    # 首と頭
    c.part(lambda t: t.poly('y', [(10, 12), (13, 5), (17, 5), (15, 13)]), 'y', 'o', 'Y')
    c.part(lambda t: (t.ell(15, 6, 3, 2, 'y'), t.rect(17, 6, 22, 8, 'y')), 'y', 'o', 'Y')
    c.pts('K', (22, 7)); c.pts('o', (19, 8), (20, 8), (21, 8))
    # 耳（高い）
    c.part(lambda t: (t.poly('y', [(13, 4), (14, 0), (15, 4)]), t.poly('y', [(15, 4), (17, 0), (17, 4)])), 'y', 'o', 'Y')
    # 青い頭飾り（しま）と目
    c.part(lambda t: t.poly('b', [(12, 6), (14, 6), (14, 13), (11, 13)]), 'b', 'v', 'B')
    for y in (8, 10, 12): c.line(11, y, 14, y, 'y')
    c.pts('r', (17, 6)); c.pts('R', (18, 6))
    # 首輪
    c.line(11, 12, 15, 13, 'B'); c.pts('r', (13, 13))
    return c
M['jackal'] = jackal
def frostwyrm():
    c = C()
    # 大きな翼（背中から上へ）
    c.part(lambda t: t.poly('j', [(7, 12), (0, 6), (1, 0), (5, 3), (8, 0), (11, 3), (14, 1), (14, 11)]), 'j', 'J', 'c')
    for x, y in [(1, 1), (8, 1), (14, 2)]: c.line(x, y, 10, 11, 'J')
    c.pts('C', (2, 2), (8, 2), (13, 3))
    # 尾（太く、先に氷の刃）
    c.part(lambda t: (t.line(5, 19, 1, 21, 'c', 2), t.line(1, 21, 0, 23, 'c', 1)), 'c', 'j', 'C')
    c.pts('W', (0, 19), (1, 19))
    # 胴（低く重い）
    c.part(lambda t: t.ell(10, 17, 7, 4, 'c'), 'c', 'j', 'C', 'c')
    c.part(lambda t: t.ell(12, 19, 5, 2, 'C'), 'C', 'c', 'W')
    for x in range(7, 17, 2): c.px(x, 19, 'c')
    # 首と頭（口を開ける）
    c.part(lambda t: t.poly('c', [(13, 15), (15, 9), (18, 7), (20, 10), (17, 16)]), 'c', 'j', 'C')
    c.part(lambda t: (t.ell(19, 8, 2, 2, 'c'), t.rect(20, 7, 23, 8, 'c')), 'c', 'j', 'C')
    c.part(lambda t: t.rect(20, 10, 23, 10, 'c'), 'c', 'j', 'C')
    c.pts('q', (21, 9), (22, 9)); c.pts('W', (21, 8), (23, 9))   # 口と牙
    c.pts('B', (19, 7)); c.pts('W', (20, 7))
    # 角（後ろへ）
    c.part(lambda t: (t.line(18, 6, 15, 4, 'C'), t.line(19, 6, 17, 3, 'C')), 'C', 'c', 'W')
    # 背中の氷のトゲ
    for x, y in [(15, 12), (13, 13), (10, 13), (7, 14), (4, 16)]: c.px(x, y - 1, 'W'); c.px(x, y, 'C')
    # 脚（太く短い）と爪
    c.part(lambda t: (t.rect(5, 19, 8, 22, 'j'), t.rect(13, 19, 16, 22, 'j')), 'j', 'J', 'c')
    c.pts('W', (5, 23), (7, 23), (13, 23), (15, 23), (17, 23))
    c.pts('J', (6, 23), (8, 23), (14, 23), (16, 23))
    # 冷たい息
    c.pts('C', (23, 12)); c.pts('c', (22, 12), (23, 13))
    return c
M['frostwyrm'] = frostwyrm
def succubus():
    c = C()
    # こうもりの翼
    c.part(lambda t: (t.poly('u', [(8, 8), (0, 2), (1, 9), (3, 8), (4, 13), (8, 12)]), t.poly('u', [(15, 8), (23, 2), (22, 9), (20, 8), (19, 13), (15, 12)])), 'u', 'U', 'p')
    # 長い髪
    c.part(lambda t: t.poly('Q', [(8, 3), (15, 3), (16, 14), (7, 14)]), 'Q', 'U', 'p')
    # ドレス
    c.part(lambda t: t.poly('q', [(9, 10), (14, 10), (17, 22), (6, 22)]), 'q', 'Q', 'r')
    c.pts('0', (11, 12), (12, 12)); c.pts('9', (11, 11))
    c.pts('Q', (8, 20), (10, 21), (12, 20), (14, 21), (16, 20))
    # 顔と腕
    c.part(lambda t: t.ell(11, 6, 2, 3, '9'), '9', '0', 'W')
    c.pts('P', (10, 6), (12, 6)); c.pts('q', (11, 8))
    c.part(lambda t: (t.line(9, 11, 6, 15, '9'), t.line(14, 11, 17, 15, '9')), '9', '0')
    # 角
    c.part(lambda t: (t.line(9, 3, 8, 0, 'K'), t.line(13, 3, 14, 0, 'K')), 'K', 'K')
    # 尾（先がハート）
    c.line(12, 22, 16, 23, 'Q'); c.pts('0', (17, 22), (18, 22), (17, 23))
    # 夢の泡（星）
    c.pts('P', (2, 16), (20, 17)); c.pts('W', (3, 15))
    return c
M['succubus'] = succubus
def deathknight():
    c = C()
    # ぼろぼろのマント
    c.part(lambda t: t.poly('8', [(4, 7), (14, 7), (15, 22), (12, 21), (10, 23), (7, 21), (3, 23)]), '8', 'K', '7')
    # 大剣（両手で前に）
    c.part(lambda t: t.rect(17, 0, 18, 15, 'x'), 'x', 'X', 'W')
    c.line(17, 2, 17, 13, 'A')
    c.part(lambda t: t.rect(15, 16, 20, 17, 'X'), 'X', 'F', 'x')
    c.part(lambda t: t.rect(17, 18, 18, 20, 'l'), 'l', 'L')
    # 脚
    c.part(lambda t: (t.rect(7, 17, 8, 22, 'm'), t.rect(11, 17, 12, 22, 'm')), 'm', 'n', 'w')
    c.part(lambda t: (t.rect(6, 23, 9, 23, 'n'), t.rect(11, 23, 14, 23, 'n')), 'n', 'N')
    # 胴の鎧（骨の模様）
    c.part(lambda t: (t.rect(6, 8, 14, 17, 'm'), t.ell(5, 9, 2, 2, 'm'), t.ell(15, 9, 2, 2, 'm')), 'm', 'n', 'w')
    for y in (11, 13, 15): c.line(8, y, 12, y, 'n')
    c.line(10, 10, 10, 16, 'n'); c.pts('a', (10, 12))
    # 兜（角）と緑の目
    c.part(lambda t: t.ell(10, 5, 3, 3, 'm'), 'm', 'n', 'w')
    c.part(lambda t: (t.line(7, 3, 5, 0, 'e'), t.line(13, 3, 15, 0, 'e')), 'e', 'f', 'E')
    c.line(8, 5, 12, 5, 'K'); c.pts('A', (9, 5), (11, 5)); c.pts('a', (9, 6), (11, 6))
    # 腕
    c.part(lambda t: t.rect(14, 11, 17, 14, 'm'), 'm', 'n', 'w')
    # 魂の火
    c.pts('A', (2, 4), (1, 3)); c.pts('a', (2, 5), (21, 12)); c.pts('A', (22, 11))
    return c
M['deathknight'] = deathknight
def thunderbird():
    c = C()
    # 翼（上へ広げる）
    c.part(lambda t: t.poly('b', [(9, 11), (1, 1), (3, 0), (6, 2), (8, 0), (10, 3), (12, 10)]), 'b', 'v', 'B')
    c.part(lambda t: t.poly('b', [(13, 10), (16, 2), (19, 0), (20, 3), (23, 1), (22, 6), (15, 12)]), 'b', 'v', 'B')
    for p in [(3, 2), (5, 4), (7, 6), (18, 3), (20, 4), (17, 6)]: c.px(*p, 'Y')
    # 尾羽
    c.part(lambda t: (t.poly('y', [(9, 17), (3, 22), (6, 23), (11, 19)]), t.poly('y', [(11, 18), (10, 23), (14, 22), (13, 18)])), 'y', 'o', 'Y')
    # 胴
    c.part(lambda t: t.ell(12, 13, 4, 5, 'B'), 'B', 'b', 'C', 'B')
    c.part(lambda t: t.ell(13, 15, 2, 3, 'Y'), 'Y', 'y', 'W')
    # 頭とくちばし
    c.part(lambda t: t.ell(14, 7, 3, 2, 'B'), 'B', 'b', 'C')
    c.part(lambda t: t.poly('y', [(16, 6), (21, 8), (16, 9)]), 'y', 'o', 'Y')
    c.pts('W', (15, 6)); c.pts('K', (15, 7))
    # 稲妻のとさか
    c.part(lambda t: t.pts('Y', (12, 5), (11, 4), (12, 3), (11, 2), (13, 1)), 'Y', 'y')
    # 爪
    c.pts('o', (11, 19), (14, 19), (11, 20), (15, 20))
    # 火花
    c.pts('Y', (0, 12), (23, 13)); c.pts('W', (1, 11), (22, 14))
    return c
M['thunderbird'] = thunderbird
if __name__ == '__main__':
    items = [(k, [fin(f().rows()), fin(bob(f().rows(), 18))]) for k, f in M.items()]
    sheet(items, 'pc.png')
