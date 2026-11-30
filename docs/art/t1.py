"""罠の絵 第1弾：床から突き出す型・落ちてくる型・床の魔法陣・穴・ガス"""
import json, sys
from mlib import compose, grid, ungrid

def S(rows, pad=1):
    """塗りだけの絵に1px余白を付けて、外周の黒縁を付ける"""
    w = max(len(r) for r in rows)
    rows = [r.ljust(w, '.') for r in rows]
    big = ['.' * (w + 2 * pad)] * pad + ['.' * pad + r + '.' * pad for r in rows] + ['.' * (w + 2 * pad)] * pad
    return compose([(big, 0, 0)], w + 2 * pad, len(big))

def spikes(base, items, h=12):
    """base（下の行）の上に棘を生やす。items: (x, 高さ, 柄の色, 先の色, 太さ)"""
    w = len(base[0])
    top = [['.'] * w for _ in range(h)]
    for (x, hh, shaft, tip, wd) in items:
        for i in range(hh):
            y = h - 1 - i
            for d in range(wd):
                top[y][x + d] = tip if i == hh - 1 else shaft
        if wd == 2: top[h - hh][x + 1] = '.'
    return [''.join(r) for r in top] + base

T = {}
# ---------- 床から突き出す型（spike） ----------
base = ['.h.Gh..hG..hG.', 'hgGgghgGghgGgh', 'HhghHhghHhghHh', 'HHhHHHhHHHhHHH']
T['t_thorn'] = S(base)
T['t_thorn_on'] = S(spikes(base, [(1, 7, 'h', 'E', 1), (4, 10, 'h', 'E', 1), (7, 8, 'h', 'E', 1), (10, 10, 'h', 'E', 1), (12, 6, 'h', 'E', 1)], 10))
base = ['..mn....nm..m.', '.mnNn.mnnNnmnn', 'mnNNNnnNNNnnNN', 'NNVNNNNVNNNNVN']
T['t_stalag'] = S(base)
T['t_stalag_on'] = S(spikes(base, [(2, 9, 'n', 'M', 2), (6, 12, 'n', 'M', 2), (10, 8, 'n', 'M', 2)], 12))
base = ['NnNNnNNnNNnNNn', 'n3nn2nn3nn2nn3', 'NN2NNN2NNN2NNN', 'VVVVVVVVVVVVVV']
T['t_hotfloor'] = S(base)
T['t_hotfloor_on'] = S(spikes(base, [(1, 6, '2', '1', 2), (5, 9, '2', '1', 2), (9, 7, '2', '1', 2), (12, 5, '3', '1', 1)], 9))
base = ['hgHhgHhgHhgHhg', 'gHhgHhgHhgHhgH', 'HhVHhVHhVHhVHh', 'VVVVVVVVVVVVVV']
T['t_scalefloor'] = S(base)
T['t_scalefloor_on'] = S(spikes(base, [(1, 6, 'e', 'E', 1), (4, 8, 'e', 'E', 1), (7, 6, 'e', 'E', 1), (10, 8, 'e', 'E', 1), (12, 6, 'e', 'E', 1)], 8))
base = ['.E....E...E...', 'tEttlltElltEtt', 'lFllLllFLllFll', 'LLLLLLLLLLLLLL']
T['t_bonestake'] = S(base)
T['t_bonestake_on'] = S(spikes(base, [(1, 8, 'e', 'E', 2), (6, 12, 'e', 'E', 2), (10, 9, 'e', 'E', 2)], 12))

# ---------- 落ちてくる型（rock） ----------
T['t_log'] = S(['.TTTTTTTTTt.', 'EeTtTtttTttE', 'eFeltlltltlF', 'EeltLtlltllE', '.lllllllLll.'])
T['t_fallentree'] = S(['GgG..gGg..Gg', 'gghGgghgGggh', '.hgTTtttthg.', '..hTtlltlh..', '...tllLl....', '...lL.......'])
T['t_cavein'] = S(['NNNNNNNNNNNNNN', 'NnmNNnmmNNnmNN', '.nmn.NnmnNnmn.', '.Nnn..NnnN.Nn.', '..N....NN...N.'])
T['t_icicle'] = S(['CCCCCCCCCCCC', 'WCcWCcWCcWCc', 'WcjWcjWcjWcj', '.cj.cj.Cj.cj', '.cj..j.cj..j', '..j....cj...', '.......j....'])
T['t_chandelier'] = S(['....yYy....', '....o.o....', '1..1..1..1.', 'W..W..W..W.', 'W..W..W..W.', 'yYYyyYYyyYo', '.oyYYYYYyo.', '...oooOo...'])
T['t_volcbomb'] = S(['NNNNNNNNNN', 'NnNqqRqNnN', '.Nq2rr1qN.', '.qr21r2rq.', '..qrr2rq..', '...qqqq...'])
T['t_crushceiling'] = S(['NNNNNNNNNNNNNN', 'nmmmmmmmmmmmmn', 'nNNNNNNNNNNNNn', 'M.M.M.M.M.M.M.', 'm.m.m.m.m.m.m.', 'n.n.n.n.n.n.n.'])
T['t_goldslide'] = S(['LLLLLLLLLLLLLL', 'tYyoYyYoyYyoYt', '.yYoyYyoYyYoy.', '..oY.yo.Yo.o..', '...y..Y...y...'])

# ---------- 床の魔法陣（curse）：20×6 前後。中心が床の高さ ----------
T['t_darkness'] = S(['....UUUUUUUUUU....', '..UUVVVVVVVVVVUU..', 'UUVVVKKKKKKKKVVVUU', '..UUVVVVVVVVVVUU..'])
T['t_darkness_on'] = S(['....uuuuuuuuuu....', '..uupPPPPPPPPpuu..', 'uupPPKKpPPKKPPPpuu', '..uupPPPPPPPPpuu..'])
T['t_magiccircle'] = S(['....pppppppppp....', '..pp..P..P..P.pp..', 'ppP.PPPPPPPPPP.Ppp', '..pp..P..P..P.pp..'])
T['t_magiccircle_on'] = S(['....SSSSSSSSSS....', '..SS..W..W..W.SS..', 'SSW.WWWWWWWWWW.WSS', '..SS..W..W..W.SS..'])
def stand(rows, h=16):
    """中心が床なので、下半分を空けて上に立たせる"""
    pad = h - len(rows) * 2
    rows = rows + ['.' * len(rows[0])] * max(0, len(rows) + pad)
    return rows
T['t_tablet'] = stand(S(['.mmmmmm.', 'mMMMMMmn', 'mMNmNMmn', 'mMMNMMmn', 'mMNmNMmn', 'mMMMMMmn', 'nnnnnnnN']))
T['t_tablet_on'] = stand(S(['.mmmmmm.', 'mMMMMMmn', 'mMPmPMmn', 'mMMPMMmn', 'mMPmPMmn', 'mMMMMMmn', 'nnnnnnnN']))
T['t_bell'] = stand(S(['..tlllt..', '..l.y.l..', '..lyYyl..', '..lyyyl..', '..YyyyO..', '.tyoooOt.', 'tllllllll']))
T['t_bell_on'] = stand(S(['..tlllt..', '..l..yl..', '..l.yYy..', '..l.yyy..', '..l.Yyyy.', '.tl.yoooO', 'tllllllll']))
T['t_roar'] = stand(S(['..EEEe....', '.EeKeeE...', 'EeeeeeeEE.', 'EKeeEEeeeE', '.eFeFeFeF.', 'FFFFFFFFFF']))
T['t_roar_on'] = stand(S(['..EEEe....', '.EeReeE...', 'EeeeeeeEE.', 'EKeeEEeeeE', '.eFeFeFeF.', 'FFFFFFFFFF']))

# ---------- 穴（pit）：16×5 ----------
T['t_quicksand'] = S(['.yyyyyyyyyyyy.', 'yoyoOOOOOOoyoy', '.ooOLLLLLLOoo.'])
T['t_leechpond'] = S(['.VVVVVVVVVVVV.', 'VbVuVVbVVuVbVV', '.VVUVVVVUVVVV.'])
T['t_lavapool'] = S(['.33333333333.', '3212311232123', '.4334433443344.'[:13]])
T['t_sandpit'] = S(['.EEEEEEEEEEEE.', 'EeeffFFFFffeeE', '.effFLLLLFffe.'])

# ---------- ガス・泡（poison）：16×7 ----------
T['t_beehive'] = S(['...YyyY...', '..yYOoyy..', '.YyyyyyyO.', '.yOoOOoOy.', '..yyyyyy..', '.tllllllt.'])
T['t_swampgas'] = S(['..g......g....', '.gHg..g..Hg..g', 'llLlltlLlltlLl', 'LLLLLLLLLLLLLL'])
T['t_toxicfog'] = S(['...P....Pp....', '..PpP..Ep.P...', 'puupuEEupupuup', 'UUUUUUUUUUUUUU'])
T['t_steam'] = S(['..w...w...w...', '.wW..wW..wW...', 'NnNnNnNnNnNnNn', 'VVVVVVVVVVVVVV'])
T['t_lostfog'] = S(['...xwwx..xwx..', '.xwWWwwxxwWwx.', 'xwwwwwwwwwwwwx', '.xxxxxxxxxxxx.'])
T['t_scarabnest'] = S(['.....eEe......', '...eEKeeKe....', '.eEeeeeeeKeE..', 'EeeKeeFeeeeeeE', 'FFFFFFFFFFFFFF'])

for k, v in T.items():
    w = len(v[0])
    assert all(len(r) == w for r in v), (k, [len(r) for r in v])
json.dump(T, open(sys.argv[1], 'w'))
print(len(T))
