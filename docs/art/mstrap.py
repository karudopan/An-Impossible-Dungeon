"""節目の探索先の新しい罠：アイコン（16×16）と、ダンジョンに置く絵（元の罠と同じ大きさ）。色だけ描いて外周の黒縁は自動"""
import json, sys
from mlib import reoutline

T = {}
# 魂の鎖（床から鎖が伸び、先に紫の魂の炎）
T['i_soulchain'] = [
'................',
'.......P........',
'......PpP.......',
'......pUpP......',
'.......pp.......',
'.......mn.......',
'......m..n......',
'......n..m......',
'.......mn.......',
'......n..m......',
'......m..n......',
'.......nm.......',
'....NNNnmNNN....',
'...NnnnnnnnnN...',
'...NNNNNNNNNN...',
'................']
T['t_soulchain'] = [
'..P........P..',
'.PpP......PpP.',
'..mn......nm..',
'.n..m....m..n.',
'.m..n....n..m.',
'..nm......mn..',
'..mn......nm..',
'.NNNNNNNNNNNN.',
'..............']
# 魔獣の顎（床の口。白い牙と赤い舌）
T['i_demonmaw'] = [
'................',
'................',
'................',
'................',
'..NNNNNNNNNNNN..',
'.NnWVWVWVWVWnN..',
'NnVWVWVWVWVWVnN.',
'NVKKKKKKKKKKKVN.',
'NVKKKrRRrKKKKVN.',
'NVKKrRRRRrKKKVN.',
'NVKWKWKKWKWKKVN.',
'.NWVWVWVWVWVWN..',
'..NNNNNNNNNNNN..',
'................',
'................',
'................']
T['t_demonmaw'] = [
'................',
'.NWNWNWNWNWNWNN.',
'NVKKKrRRRrKKKKVN',
'NWKWKWKWKWKWKWVN',
'.NNNNNNNNNNNNNN.']
# 深淵の裂け目（紫に渦巻く裂け目と目）
T['i_abyssrift'] = [
'................',
'.......PP.......',
'......PpuP......',
'.....PpuUuP.....',
'....PpuUKUupP...',
'....puUKKKUup...',
'...PuUKRYRKUuP..',
'...puUKRRRKUup..',
'...PuUKKRKKUuP..',
'....puUKKKUup...',
'....PpuUKUupP...',
'.....PpuUuP.....',
'......PpuP......',
'.......PP.......',
'................',
'................']
T['t_abyssrift'] = [
'.....PP.....',
'....PpuP....',
'...PpuUuP...',
'..PpuUKUuP..',
'.PpuUKKKUuP.',
'.puUKRYRKUu.',
'.PuUKRRRKUP.',
'..puUKKKUp..',
'...PuUKUP...',
'....PuuP....',
'.....PP.....']
# 黒炎の床（天井から黒い炎がしたたる）
T['i_blackflame'] = [
'................',
'..NNNNNNNNNNNN..',
'.NnnnnnnnnnnnnN.',
'..NNNNNNNNNNNN..',
'...u...u...u....',
'...uU..uU..uU...',
'..PuU.PuU.PuU...',
'..pUV.pUV.pUV...',
'..PU..PU..PU....',
'...p...p...p....',
'................',
'...u.......u....',
'..pUp.....pUp...',
'..UVU..u..UVU...',
'.uVVVu.pUVVVVu..',
'.UUUUUUUUUUUUU..']
T['t_blackflame'] = [
'.NNNNNNNNNNNN.',
'NnnnnnnnnnnnnN',
'.NNNNNNNNNNNN.',
'..u...u...u...',
'.pU..pU..pU...',
'..V...V...V...']
# 処刑台の刃（天井から下がる、斜めの重い刃。赤い刃先）
T['i_execblade'] = [
'....tttttttt....',
'....tTttttTt....',
'....tl....tl....',
'....tl....tl....',
'....tlMMMMtl....',
'....tlMmmMtl....',
'....tlmnnmtl....',
'....tlnnMMtl....',
'....tlnMMRtl....',
'....tlMMRrtl....',
'....tlMRr.tl....',
'....tlRr..tl....',
'....tl....tl....',
'..TTttTTTTttTT..',
'..tlllllllllll..',
'................']
T['t_execblade'] = [
'..mn...',
'..nm...',
'.MMMn..',
'.MmmMn.',
'.nnMMn.',
'.nMMMR.',
'.MMMRr.',
'.MMRr..',
'.MRr...',
'.Rr....',
'.......']
# 終焉の時計（振り子の先が時計）
T['i_doomclock'] = [
'.......nn.......',
'.......mn.......',
'.......nm.......',
'.......mn.......',
'.....oyyyyo.....',
'....oYWWWWYo....',
'...oYWWKWWWYo...',
'...yWWWKWWWWy...',
'...yWWWKKKWWy...',
'...yWWWWWWWWy...',
'...oYWWWWWWYo...',
'....oYWrrWYo....',
'.....oyyyyo.....',
'......oOOo......',
'................',
'................']
T['t_doomclock'] = [
'....n....',
'....m....',
'....n....',
'....m....',
'....n....',
'...yyy...',
'..yWWWy..',
'.yWWKWWy.',
'.yWWKWWy.',
'.yWWKKWy.',
'.yWWWWWy.',
'.oYWrWYo.',
'..oyyyo..',
'...oOo...',
'.........']
# 聖なる光（天井の水晶から光が降りる）
T['i_holylight'] = [
'................',
'....NNNNNNNN....',
'.....nmmmmn.....',
'......CWWC......',
'......cWWc......',
'......CWWC......',
'.......cc.......',
'......YWWY......',
'.....yYWWYy.....',
'.....yYWWYy.....',
'....yyYWWYyy....',
'....yYYWWYYy....',
'...yyYYWWYYyy...',
'...yYYYWWYYYy...',
'..yyyyyyyyyyyy..',
'................']
T['t_holylight'] = [
'NNNNNN',
'.nmmn.',
'.CWWC.',
'.cWWc.',
'.CWWC.',
'.YWWY.',
'.yWWy.',
'.yYYy.',
'..yy..',
'......']
# 天使の羽根（白い大きな羽根、金の軸）
T['i_angelfeather'] = [
'.............y..',
'............yW..',
'..........WWyW..',
'.........WWwyW..',
'........WWwyWw..',
'.......WWwyWwx..',
'......WWwyWwx...',
'.....WWwyWwx....',
'....WWwyWwx.....',
'...WWwyWwx......',
'...WwyWwx.......',
'...wyWwx........',
'...yWwx.........',
'..oxx...........',
'.o..............',
'................']
T['t_angelfeather'] = [
'...y...',
'..WyW..',
'..WyW..',
'.WWyWw.',
'.WWyWw.',
'.WwyWx.',
'.WwyWx.',
'..wyWx.',
'..wyx..',
'..xyx..',
'...y...',
'...o...',
'.......']
# 天罰（床の聖なる紋章から光が立つ）
T['i_judgment'] = [
'................',
'.....y.YY.y.....',
'......yYYy......',
'...y..yWWy..y...',
'....y.yWWy.y....',
'......YWWY......',
'......YWWY......',
'......YWWY......',
'......YWWY......',
'.....yYWWYy.....',
'..oOOOOOOOOOOo..',
'.oyYyYyCCyYyYyo.',
'.OYCyYCWWCYyCYO.',
'.oyYyYyCCyYyYyo.',
'..oOOOOOOOOOOo..',
'................']
T['t_judgment'] = [
'.Y..YWWWWY..Y...',
'.yo.yYWWYy.oy...',
'oOOOOOOOOOOOOOOo',
'OYCyYyCWWCyYyCYO',
'.OOOOOOOOOOOOOO.']
OUT = {}
for k, rows in T.items():
    w = len(rows[0]); assert all(len(r) == w for r in rows), (k, [len(r) for r in rows])
    OUT[k] = reoutline(rows)
json.dump(OUT, open(sys.argv[1], 'w'))
print(len(OUT))
