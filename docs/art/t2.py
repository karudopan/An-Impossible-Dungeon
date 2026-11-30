"""罠の絵 第2弾：壁の発射口・天井・振り子・転がる物・置き物・床・つる・炎"""
import json, sys
from t1 import S

T = {}
# ---------- 壁の発射口（arrow）：9×7 前後。弾 p_<id> ----------
T['t_acorn'] = S(['.tTTtl.', 'tlLLLLl', 'tL.oo.l', 'tL.yO.l', 'tlLLLLl', '.Glllg.'])
T['p_acorn'] = S(['.l.', 'yyo', 'yoO'])
T['t_batswarm'] = S(['NNNNNNN', 'NVVVVVN', 'NVRVRVN', 'NVVRVRN', 'NVVVVVN', 'NNNNNNN'])
T['p_batswarm'] = S(['u.u.u', '.uuu.', '..R..'])
T['t_blowdart'] = S(['GgggggH', 'gHHHHHh', 'GgggggH', '.hh.hh.'])
T['p_blowdart'] = S(['nnnnG'])
T['t_onibi'] = S(['.lll.', 'lCCCl', 'lCWCl', 'lcBcl', 'ljjjl', '.lll.'])
T['p_onibi'] = S(['.C.', 'CWC', 'cBc'])
T['t_crossbow'] = S(['..t....', 'nnnnnnM', '..l..t.', '..L.t..', '..lt...', '.Ltl...'])
T['t_stardust'] = S(['...Y...', '..YWY..', 'YYWWWYY', '.yYWYy.', '.yo.oy.', 'o.....o'])
T['p_stardust'] = S(['.Y.', 'YWY', '.Y.'])
T['t_stonearrow'] = S(['mMMMMMn', 'mNmmmNn', 'mmmmmmn', 'mmKKKmn', 'mmmmmmn', 'nnnnnnN'])
T['t_scalearrow'] = S(['hgHhgHh', 'gHhgHhg', 'HhKKKhH', 'gHhgHhg', 'hgHhgHh'])

# ---------- 天井から（bolt）：8×10 前後 ----------
T['t_thundercloud'] = S(['..mMMm....', '.mMMMMmMm.', 'mMMMmmmMMm', 'nmmnnnmmmn', '.nNnnNnnN.', '....Y.....', '....yY....', '.....y....'])
T['t_laser'] = S(['NnnN', '.nn.', '.Nn.', 'nRRn', 'nRWn', 'nRRn', '.qq.', '..q.'])
T['t_ancienteye'] = S(['NNNNNNNN', 'nmmmmmmn', 'nmEEEEmn', 'mEeBBeEm', 'mEeBWeEm', 'nmEEEEmn', '.nnnnnn.'])

# ---------- 振り子（blade）：天井から下がって振れる ----------
T['t_gpendulum'] = S(['...n...', '...n...', '...m...', '...n...', '...m...', '...n...', '..MMM..', '.MMWMM.', 'MMMMMMM', 'MMMMMMM', 'nMMMMMn', '.nnmnn.', '..nnn..'])
T['t_scythe'] = S(['..t.....', '..l.....', '..t.....', '..l.....', '..tMMMM.', '..lMWWMM', '..t...Mm', '..l....n', '..t.....'])
T['t_portcullis'] = S(['tlllllllt', 'n.n.n.n.n', 'nnnnnnnnn', 'n.n.n.n.n', 'nnnnnnnnn', 'n.n.n.n.n', 'M.M.M.M.M'])
T['t_guillotine'] = S(['tllllllt', 'l......l', 'lMMMMMMl', 'lMWWMMml', 'l.MMMMml', 'l...Mmnl', 'l.....nl', 'l......l'])
T['t_dragontail'] = S(['..h..', '..g..', '..gh.', '.gh..', '.gh..', '..gh.', '..gh.', '.gh..', 'rRRr.', 'qRrq.', '.qq..'])

# ---------- 転がる物（saw）：11×9 前後 ----------
T['t_minecart'] = S(['TTTTTTTTTTT', 'ttnttnttntl', 'tltltltltll', '.tlltlltll.', '..n.....n..', '.nMn...nMn.', '..n.....n..'])
T['t_boulder'] = S(['..mmmmm..', '.mMMmmmn.', 'mMMmmmmnn', 'mMmmNmmnn', 'mmmmmmnnN', 'mmmNmmnnN', '.mmmmnnN.', '..nnnNN..'])
T['t_bladecorridor'] = S(['....Y....', '..YyMyY..', '.yMMMMMy.', 'YMMNNNMMY', 'yMMNONMMo', 'YMMNNNMMY', '.yMMMMMo.', '..YoMoY..', '....o....'])

# ---------- 壁（spikewall）：10×10 ----------
T['t_spearwall'] = S(['tttttttt', 'lMlMlMlM', 'tllltllt', 'lMlMlMlM', 'tlltlllt', 'lMlMlMlM', 'tllltllt', 'LLLLLLLL'])

# ---------- 置き物（barrel/tchest）----------
T['t_cannon'] = S(['.....3...', '....2....', '..NNNNNNN', '.NnmmmmmK', 'NnmmmmmmK', '.NnnnnnnK', '..tlltl..', '.tL..tL..'])
T['t_pumpkinbomb'] = S(['....3...', '...2....', '...h....', '.yoyoyo.', 'yo1oo1oy', 'yoooooyo', 'yo2223oy', '.oOoOoO.'])
T['t_coffin'] = S(['..LLLLLL..', '.LllEllL..', 'LllEEEllL.', 'LlllEllllL', 'LlllEllllL', '.LllllllL.', '..LLLLLL..'][::-1][::-1])
T['t_gempile'] = S(['....B.....', '...BWb.R..', '..Bbb.RrY.', '.YyRryyYyo', 'YyoyYyoyyo', 'yoOoyoOooO'])

# ---------- 床（glue）：16×6 ----------
T['t_cobweb'] = S(['.W.....W.....W', 'x.W..W.x.W..x.', '.x.Wx.x.x.Wx.x', 'xxxxxxxxxxxxxx'])
T['t_moss'] = S(['..G...g...G...', '.gGg.gGgg.gGg.', 'gghggghgghgghg', 'hhHhhHhhHhhHhh'])

# ---------- 植物・置き物（flower）：12×9 ----------
T['t_sleepshroom'] = S(['.....c.....', '..c.....c..', '.BBb...Bb..', 'BWBbb.BWBb.', '.eE...Bbbb.', '.eE....eE..', 'GgegG.geEg.', 'hhhhhhhhhhh'])
T['t_poisonapple'] = S(['....h.....', '...hG.....', '..PpPu....', '.PWpppu...', '.pppppu...', '..puuu....', 'MmmmmmmmN.', '.nnnnnnN..'])
T['t_incense'] = S(['..w.....', '.w.w....', '..w.....', '.Y.Y....', 'yYyyo...', 'oyyyoO..', '.oOOO...'])

# ---------- つる（vine）：14×9。相手の足元に生える ----------
T['t_snare'] = S(['..t........', '..l........', '..t..tttt..', '..l.t....t.', '..tt......t', '..l.t....t.', 'tttt.tttt..', 'LLLLLLLLLLL'])
T['t_whipvine'] = S(['......G.....', '.....gEg....', '..G..h.g....', '.gEg.h..h.G.', '.h.h.h..hgE.', '.h..hh.h.h..', '..h.hhh..h..', 'HHhhHHhhHhHH'])
T['t_oldroot'] = S(['.....tl.......', '....tl.tl.....', '..tl...ltl..t.', '.tl..tl..lltl.', 'tl..tll...ltl.', 'tlltlltlltlllt', 'LLLLLLLLLLLLLL'])
T['t_gravehand'] = S(['.6.6.....6.6.', '.6666...6666.', '.6666...6666.', '..66.....66..', '..67.....76..', 'lLLlLLlLLlLLl'])
T['t_shadowhand'] = S(['.u.u......u.u', 'uuuu.....uuuu', 'uuuu.u...uuuu', '.uu.uuu...uu.', '.uU.uuu...Uu.', '.UU..U....UU.', 'VVVVVVVVVVVVV'])

# ---------- 天井から垂れる（acid）：14×6 ----------
T['t_magmarain'] = S(['NNNNNNNNNNNN', 'N3NN2NNN3N2N', '.2..1...2.1.', '.3......3...', '.......'.ljust(12, '.')])

# ---------- 宙に浮く（mirror）：12×11 ----------
T['t_hellgate'] = S(['...NNNN...', '..NqqqqN..', '.NqQKKQqN.', '.NqKKKKqN.', 'NqQKRRKQqN', 'NqKKRRKKqN', 'NqKKKKKKqN', 'NqKKKKKKqN', 'NNNNNNNNNN'])
T['t_grandcurse'] = S(['...pPPp...', '.pPuuuuPp.', 'pPuWWWWuPp', 'PuWRRRRWuP', 'PuWRKKRWuP', 'pPuWWWWuPp', '.pPuuuuPp.', '...pPPp...'])

# ---------- 炎の噴出口（fire）：16×5 ----------
T['t_torchtrap'] = S(['.3...3...3...3.', 'tlltlltlltlltll', 'LLLLLLLLLLLLLLL'])
T['t_eruption'] = S(['.....NNNN.....', '..NNN3223NNN..', 'NNnn322223nnNN', 'VVVVVVVVVVVVVV'])
T['t_firepillar'] = S(['...nNNNNNNn...', 'nnnN233332Nnnn', 'NNNNNNNNNNNNNN'])
T['t_furnace'] = S(['NNNNNNNNNNNNNN', 'N2N3N2N3N2N3NN', 'NNNNNNNNNNNNNN', 'VVVVVVVVVVVVVV'])
T['t_breathvent'] = S(['..hgH....hgH..', 'hgHKKHgghgKKHg', 'HHhh33hHhh33hH', 'VVVVVVVVVVVVVV'])
T['t_kingflame'] = S(['Y.yo.YyoY.oy.Y', 'yoQ2QoyoyQ2Qoy', 'OOOOOOOOOOOOOO'])

for k, v in T.items():
    w = len(v[0])
    assert all(len(r) == w for r in v), (k, [len(r) for r in v])
json.dump(T, open(sys.argv[1], 'w'))
print(len(T))
