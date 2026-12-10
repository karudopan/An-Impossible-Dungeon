# ch70 罠アイコンの描き直し（前半）。塗りだけを描き、ふちどりは lib70.outline で自動
from lib70 import *
NEW = {}
NEW['i_batswarm'] = [
'................',
'................',
'..P...P...P...P.',
'..PPuPP...PPuPP.',
'...P.P.....P.P..',
'................',
'......u..u......',
'.P....uuuu....P.',
'.PP..uRuuRu..PP.',
'.PpP.uuuuuu.PpP.',
'.PppPuuWWuuPppP.',
'.PpppPuuuuPpppP.',
'.Pp.pp.uu.pp.pP.',
'.P...p....p...P.',
'................',
'................']
def web():
    g = [['.'] * 16 for _ in range(16)]
    def put(x, y, c):
        if 0 <= x < 16 and 0 <= y < 16: g[y][x] = c
    def line(x0, y0, x1, y1, c):
        n = max(abs(x1-x0), abs(y1-y0))
        for i in range(n + 1): put(round(x0 + (x1-x0)*i/n), round(y0 + (y1-y0)*i/n), c)
    cx = cy = 7
    import math
    pts = lambda r: [(cx + r*math.cos(a*math.pi/4), cy + r*math.sin(a*math.pi/4)) for a in range(8)]
    for (x, y) in pts(7.4): line(cx, cy, round(x), round(y), 'x')
    for r, c in ((2.6, 'w'), (4.6, 'w'), (6.6, 'x')):
        p = pts(r)
        for i in range(8):
            (x0, y0), (x1, y1) = p[i], p[(i+1) % 8]
            line(round(x0), round(y0), round(x1), round(y1), c)
    # 真ん中のクモ
    for (x, y, c) in [(6,6,'K'),(7,6,'K'),(8,6,'K'),(6,7,'K'),(7,7,'r'),(8,7,'K'),(6,8,'K'),(7,8,'K'),(8,8,'K'),(7,5,'K'),
                      (5,5,'#'),(9,5,'#'),(4,7,'#'),(5,7,'#'),(9,7,'#'),(10,7,'#'),(5,9,'#'),(9,9,'#'),(4,4,'#'),(10,4,'#'),(4,10,'#'),(10,10,'#'),(7,4,'#')]:
        put(x, y, c)
    put(7, 6, 'R')
    return [''.join(r) for r in g]
NEW['i_cobweb'] = web()
NOOUT = {'i_cobweb'}
NEW['i_moss'] = [
'................',
'................',
'................',
'.wwww...........',
'.......B........',
'..www.BB........',
'......BB..GGG...',
'.wwww...GGGgGG..',
'.....GGGGgWgggG.',
'...GGGgWWggggggG',
'..GGggWWgggghggg',
'.GgggggggghgggHg',
'GgghgggghhgghhHg',
'ghhhHhhhhHhhhHhH',
'nnnnnnnnnnnnnnnN',
'NNNNNNNNNNNNNNNN']
NEW['i_quicksand'] = [
'................',
'................',
'.......S.S......',
'.....S.S.S.S....',
'.....S.SsS.S....',
'.....SSSSSSS....',
'...SSSSSSSSs....',
'....SSSSSSss....',
'.....SSSSss.....',
'.d....SSss...d..',
'...ttTSSsstT....',
'.ttTTtlSslltTt..',
'tTtlllLllllLltTt',
'tlllOlLLLLlllOlt',
'.tlllLLLLLLlllt.',
'...ttllllllltt..']
NEW['i_swampgas'] = [
'................',
'....GGG..GGG....',
'..GGGGGGGGGGGG..',
'.GGGgGGGGGGgGGG.',
'.GGK.KGGGGK.KGG.',
'.GgKKKgGGgKKKgG.',
'..GggggKKgggggG.',
'...ggggggggggg..',
'....g.g..g..g...',
'.......d........',
'...d......d.....',
'.....D.....d..d.',
'zzzzzDzzzzzzDzzz',
'ZzzZzzzZZzzzzZzz',
'ZZZzZZZZzZZZZzZZ',
'................']
NEW['i_blowdart'] = [
'................',
'...........w.MM.',
'.........w..MMm.',
'..........mMmn..',
'.......w.rmn....',
'........rrr.....',
'.......rr.......',
'......w.........',
'.....DD.........',
'....DdDz........',
'...DdzD.........',
'..DDdz..........',
'.DdDz...........',
'.Dzd............',
'.zz.............',
'................']
NEW['i_leechpond'] = [
'................',
'.......pppp.....',
'.....ppPPPPpp...',
'....pPPuuuuPPp..',
'...pPuu....uPPp.',
'...pPu......uWr.',
'...pPu.......rr.',
'...ppu..........',
'...upu..........',
'..BbupbbbBb.....',
'.bBVuuVVVbBbb...',
'bVVVVVVVVVVVVVb.',
'bvVVvVVVVVvVVVVb',
'.bvVVVVvVVVVVvb.',
'...bbvvvvvvbb...',
'................']
NEW['i_steam'] = [
'.....ww.........',
'....wWWw..ww....',
'...wWWWWwwWWw...',
'..wWWwwWWWWWWw..',
'..xwWWWWwWWWxx..',
'...xxwWWWWwxx...',
'....xxwWWwxx....',
'.....xwWWwx.....',
'......wWWw......',
'......xWWx......',
'.......ww.......',
'..nnnnnnnnnnnn..',
'.nmKmKmKmKmKmNn.',
'.nnKnKnKnKnKnNN.',
'..NNNNNNNNNNNN..',
'................']
NEW['i_lostfog'] = [
'................',
'....xxxxx.......',
'..xxwwwwwxx..x..',
'.xwwwYYYYwwxxwx.',
'.xwwYYwwYYwwwwx.',
'xwwwwwwwYYwwwwwx',
'xwwwwwwYYwwwwwwx',
'.xwwwwYYwwwwwxx.',
'..xxwwYYwwwxx...',
'...xxwwwwwx.....',
'.xxwwYYwwwwxxx..',
'xwwwwYYwwwwwwwx.',
'.xxwwwwwwwwxxx..',
'...xxxxxxxxx....',
'................',
'................']
NEW['i_stonearrow'] = [
'................',
'.........mMMMMM.',
'..........mMMMn.',
'..........nmMMn.',
'.........nmmmnN.',
'........tnnmnnN.',
'.......tl.nnNNN.',
'......tl.....NN.',
'.....tl.........',
'....tl..........',
'...tl...........',
'.wtl............',
'wWl.............',
'.wW.............',
'..w.............',
'................']
NEW['i_sandpit'] = [
'.....y.....o....',
'.......y........',
'..y......o..y...',
'................',
'......yyyyy.....',
'...yyyooooyyy...',
'.yyoooOOOOoooyy.',
'yyoOOtttttOOooyy',
'yoOttlllllttOOoy',
'yoOtllLLLlltOooy',
'yyoOtlLKLltOooyy',
'.yyoOttlttOOoyy.',
'..yyooOOOooyyy..',
'....yyyyyyyy....',
'................',
'................']
NEW['i_scarabnest'] = [
'................',
'...........ii...',
'..........iaii..',
'...h.h...hiiih..',
'....iii...hih.h.',
'...iaiih..h.h...',
'...hiih.........',
'...h..h.........',
'......eeeee.....',
'....eeEEEEee....',
'...eEEeLLLeEe...',
'..eEeeLKKKLeee..',
'.eEeeeeLLLeeeef.',
'eeefeeeeeeefeeff',
'fefffffeffffffff',
'................']
def grid(): return [['.'] * 16 for _ in range(16)]
def tri_fill(g, pts, c):
    (ax, ay), (bx, by), (cx, cy) = pts
    def s(px, py, x1, y1, x2, y2): return (px - x2) * (y1 - y2) - (x1 - x2) * (py - y2)
    for y in range(16):
        for x in range(16):
            d1, d2, d3 = s(x, y, ax, ay, bx, by), s(x, y, bx, by, cx, cy), s(x, y, cx, cy, ax, ay)
            if not ((d1 < 0 or d2 < 0 or d3 < 0) and (d1 > 0 or d2 > 0 or d3 > 0)): g[y][x] = c
def ln(g, x0, y0, x1, y1, c):
    n = max(abs(x1-x0), abs(y1-y0)) or 1
    for i in range(n + 1): g[round(y0 + (y1-y0)*i/n)][round(x0 + (x1-x0)*i/n)] = c
g = grid()
ln(g, 2, 13, 10, 5, 't'); ln(g, 3, 13, 10, 6, 'l'); ln(g, 2, 12, 9, 5, 'T')
tri_fill(g, [(14, 1), (6, 4), (11, 9)], "n")
tri_fill(g, [(14, 1), (8, 4), (10, 5)], 'm')
for (x, y) in [(13, 2), (12, 3), (12, 2)]: g[y][x] = 'M'
for (x, y, c) in [(1, 12, 'w'), (1, 13, 'W'), (2, 14, 'W'), (3, 14, 'w'), (0, 12, 'x'), (3, 15, 'x')]: g[y][x] = c
NEW['i_stonearrow'] = [''.join(r) for r in g]
NEW['i_scarabnest'] = [
'................',
'.h..h...........',
'..hh.....h..h...',
'hhaihh....hh....',
'.aaii...hhaihh..',
'hiiIIh...aaii...',
'.iiII...hiiIIh..',
'h.ii.h...iiII...',
'......eehii.h...',
'....eeEEEEee....',
'...eEEeLLLeEe...',
'..eEeeLKKKLeee..',
'.eEeeeeLLLeeeef.',
'eeefeeeeeeefeeff',
'fefffffeffffffff',
'................']
