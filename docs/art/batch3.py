import json, sys
B = '.' * 16
def pad(rows, top=0):
    rows = [B] * top + rows
    return rows + [B] * (16 - len(rows))
def shift(rows, dy):
    if dy > 0: return [B] * dy + rows[:16 - dy]
    return rows[-dy:] + [B] * (-dy)

M = {}
# 1 大グモ（紫の模様と赤い目、8本脚）
M['spider'] = pad([
    '.....######.....',
    '....#nNnnNn#....',
    '....#NpNNpN#....',
    '.##.#nNppNn#.##.',
    '#n.##nnnnnn##.n#',
    '#.#n#NrnnrN#n#.#',
    '.#.##nrnnrn##.#.',
    '#n#n#nnWWnn#n#n#',
    '#.#.##n##n##.#.#',
    '..#n#.#..#.#n#..',
    '.#..#......#..#.',
], 2)
M['spider1'] = pad([
    '.....######.....',
    '....#nNnnNn#....',
    '....#NpNNpN#....',
    '..#.#nNppNn#.#..',
    '.#n##nnnnnn##n#.',
    '#n#.#NrnnrN#.#n#',
    '#.#n#nrnnrn#n#.#',
    '..#.#nnWWnn#.#..',
    '.#n###n##n###n#.',
    '#..#.#.#..#.#..#',
    '.....#......#...',
], 2)
# 2 オーク（濃い緑の肌、牙、革鎧）
M['orc'] = pad([
    '......##........',
    '.....#UU#.......',
    '....#zzzzz#.....',
    '...#zdddddz#....',
    '...#zrddrdz#....',
    '...#zddddddz#...',
    '...#zE####Ez#...',
    '....#zzzzzz#....',
    '..##lllllllL##..',
    '.#dz#lLllLl#zd#.',
    '.#dz#llOOll#zd#.',
    '.#zz#lllllL#zz#.',
    '..##.#ll#ll#.##.',
    '.....#zz#zz#....',
    '....###..###....',
])
# 3 シャドウ（影の体と黄色い目）
M['shadow'] = pad([
    '......####......',
    '.....#pupu#.....',
    '....#puuuuu#....',
    '....#uYuuYu#....',
    '....#uuuuuU#....',
    '...#puuuuuuU#...',
    '..#puuuuuuuuU#..',
    '.#pu#uuuuuuU#uU#',
    '.#u#.#uuuuU#.#U#',
    '..#..#uuuuU#..#.',
    '.....#uuuUU#....',
    '....#uU#uuU#....',
    '...#U#..#uU#U#..',
    '....#....#.#.#..',
], 1)
# 4 ゾンビ（両腕を前に突き出す）
M['zombie'] = pad([
    '.....######.....',
    '....#gGghhh#....',
    '....#ghhhhh#....',
    '....#hrhhrh#....',
    '....#hhh##h#....',
    '....#hhhhhh#....',
    '...#bbbbbb######',
    '...#bvbbvb#hhhh#',
    '...#bbbvbb#hhhh#',
    '...#vbbbbv######',
    '....#vb#vb#.....',
    '....#vb#vb#.....',
    '....#hh#hh#.....',
    '...###..###.....',
], 1)
# 5 マグマスライム（赤い体と溶岩のひび）
M['magma'] = pad([
    '......####......',
    '....##rRRr##....',
    '...#rRRRrrrq#...',
    '..#rR1Rrrr3qq#..',
    '..#rRRrr3rrqq#..',
    '.#rrrr#rr#3rqq#.',
    '.#rr3r#rr#rrqq#.',
    '.#qrrr3rrrr3qQ#.',
    '.#qq3rrrrrrqQQ#.',
    '..#QqqqqqqqQQ#..',
    '...##########...',
], 5)
M['magma1'] = pad([
    '......####......',
    '...###rRRr###...',
    '..#rRRRrrrrrq#..',
    '.#rR1Rrr3rrrqq#.',
    '.#rrrr#rr#3rrq#.',
    '#rrr3r#rr#rrrqq#',
    '#qrrr3rrrrr3qqQ#',
    '#qq3rrrrrrrrqQQ#',
    '.#QQqqqqqqqqQQ#.',
    '..############..',
], 6)
# 6 トレント（葉の冠と幹の顔、枝の腕）
M['treant'] = pad([
    '....#######.....',
    '..##gGGgGgg##...',
    '.#gGGgggGgggh#..',
    '#gGgggghgggghh#.',
    '.#hgghhgghhhh#..',
    '..###lttttl###..',
    '.#l#ltTttttl#l#.',
    '#l#.l#TTt#tl.#l#',
    '#l#.lt##t##l.#l#',
    '.#.#ltTttttl#.#.',
    '...#lt####tl#...',
    '...#lttttttl#...',
    '..#lt#ltt#tlL#..',
    '.#lL#.#ll#.#lL#.',
    '.##...####...##.',
])
# 7 イビルアイ（大きな目玉と小さな翼）
M['eye'] = pad([
    '.....######.....',
    '...##WWWWWW##...',
    '..#WWWWWWWWWx#..',
    '.#WWWWrrrWWWWx#.',
    '#p#WWrr##rWWx#p#',
    '#pp#Wrr##rWx#pp#',
    '#ppp#WrrrWWx#pp#',
    '.#p#WWWWWWWx#p#.',
    '..##xWWWWWxx##..',
    '....##xxxx##....',
    '......####......',
], 2)
# 8 ガーゴイル（石の悪魔。角と翼）
M['gargoyle'] = pad([
    '..#..........#..',
    '.#m#..####..#m#.',
    '.#nm##mmmn##mn#.',
    '#N#.#mBmBmn#.#N#',
    '#nN#.#mmmn#.#Nn#',
    '#nnN##mEEm##Nnn#',
    '#nnn#mmmmmmn#nn#',
    '.#nN#mnmmnmn#N#.',
    '..##mmnmmnmmn##.',
    '...#mn#mm#nn#...',
    '...#nn#..#nn#...',
    '..####....####..',
], 2)
# 9 ウィッチ（黒い帽子、緑の肌、かぎ鼻）
M['witch'] = pad([
    '.......#........',
    '......#U#.......',
    '.....#UuU#......',
    '....#UuuuU#.....',
    '...#ppppppp#....',
    '.#UUUUUUUUUUU#..',
    '...#3gGggg#.....',
    '...#3g#gg#gg#...',
    '...#33ggggg#....',
    '...#3#gEEg#.....',
    '..#UUU#gg#UU#...',
    '.#UuUUUUUUUuU#..',
    '.#UUUUpUUUUUU#..',
    '.#UUUUUUUUUUU#..',
    '..###########...',
])
# 10 ドラゴンパピー（緑の子竜。翼と角）
M['dragon'] = pad([
    '..#.........#...',
    '.#P#.......#y#..',
    '#pP#......#gy##.',
    '#ppP#....#gGgg#.',
    '.#ppP#..#gGg#gW#',
    '..#pP###gggggggK',
    '...#ggggggggg##.',
    '..#gGggggggg#...',
    '.#gggyyyyygg#...',
    '#hg#gyyyyyg#....',
    '#h#.#gg#gg#.....',
    '.#..#hh#hh#.....',
    '....###.###.....',
], 2)
for k in list(M):
    if k + '1' not in M:
        M[k + '1'] = shift(M[k], -1 if k in ('shadow', 'eye', 'dragon') else 1)

T = {}
# 罠（ダンジョン内）
T['blade'] = ['...#...', '..#n#..', '..#n#..', '..#n#..', '..#n#..', '.#MMM#.', '#MMWMM#', '#nMMMn#', '.#nnn#.', '..###..']
T['saw'] = ['....###.....', '..##MWM##...', '.#MnMMMnM#..', '#MMn#n#nMM#.', '#MM##y##MM#.', '#MMn#n#nMM#.', '.#MnMMMnM#..', '..##MMM##...', '....###.....']
T['saw'] = [r[:11] for r in T['saw']]
T['sawslot'] = ['................', '................', '.##############.', '#nNNNNNNNNNNNNn#', '.##############.']
T['spikewall'] = ['..####..', '.#mnnm#.', '#MmMmMm#', '#mnmnmn#', '#MmMmMm#', '#mnmnmn#', '.#nnnn#.', '..####..']
T['barrel'] = ['...####...', '..#tTTt#..', '.#ttttll#.', '.#nnnnnn#.', '.#tTttll#.', '.#ttrrll#.', '.#nnnnnn#.', '.#tTttll#.', '..#tttl#..', '...####...']
T['tchest'] = ['..########..', '.#TTTyyTTl#.', '.#tttyytll#.', '.#yyyyyyyo#.', '.#TTttttll#.', '.#ttt##tll#.', '.#lllllllL#.', '..########..']
T['glue'] = ['................', '....#.....#.....', '...#a#...#a#....', '.###aa###aa###..', '#iaaaAaaaaAaaai#', '.##############.']
T['flower'] = ['...#.#.#....', '..#P#P#P#...', '.#PpPWPpP#..', '..#PpYpP#...', '.#.#PpP#.#..', '#g#.#g#.#g#.', '#gg#g#g#gg#.', '.#ggggggg#..', '..#######...']
T['vine'] = ['..#........#..', '.#g#......#g#.', '.#gG#....#Gg#.', '..#gg#..#gg#..', '..#hg#..#gh#..', '...#gg##gg#...', '...#hgggggh#..', '..#hhhhhhhh#..', '..##########..']
T['acid'] = ['..##########....', '.#jjjjjjjjjj#...', '#jJjjJjjjJjjj#..', '.###a###a###a#..', '...#a#.#a#.#a#..', '....#...#...#...']
T['acid'] = [r[:14] for r in T['acid']]
T['mirror'] = ['...######...', '..#yoooooy#.', '.#yo#####oy#', '.#o#ccCcc#o#', '.#o#cCjjc#o#', '.#o#CjjJj#o#', '.#o#cjJJj#o#', '.#o#cjjJj#o#', '.#yo#####oy#', '..#yoooooy#.', '...######...']
# 演出用
T['zzz'] = ['.0000000.', '0ccccccc0', '0c999ccc0', '0ccc9ccc0', '0cc9cc9c0', '0c999c99c', '0ccccc990', '0ccccccc0', '.00c0000.', '...0.....']
T['zzz'] = [r[:9] for r in T['zzz']]
T['zzz'][5] = '0c999c990'
T['boom'] = ['...3.3...', '.3.232.3.', '..21112..', '3211W1123', '..21112..', '.3.232.3.', '...3.3...']
# アイコン 16x16
I = {}
I['i_blade'] = pad(['.......#........', '......#n#.......', '......#n#.......', '......#n#.......', '......#n#.......', '.....#MMM#......', '....#MMWMM#.....', '...#MMMMMMM#....', '...#nMMMMMn#....', '....#nnnnn#.....', '.....#####......'], 1)
I['i_saw'] = pad(['.....#####......', '...##MMWMM##....', '..#MnMMMMMnM#...', '.#MMn#nnn#nMM#..', '.#MM#nyyyn#MM#..', '.#MMn#nyn#nMM#..', '..#MnMMMMMnM#...', '...##MMMMM##....', '.....#####......', '................', '.##############.', '#nNNNNNNNNNNNNn#', '.##############.'], 1)
I['i_spikewall'] = pad(['....########....', '...#mnnnnnnm#...', '..#MmMmMmMmMm#..', '..#mnmnmnmnmn#..', '..#MmMmMmMmMm#..', '..#mnmnmnmnmn#..', '..#MmMmMmMmMm#..', '..#mnmnmnmnmn#..', '...#nnnnnnnn#...', '....########....'], 3)
I['i_barrel'] = pad(['.......#3.......', '......#.2.......', '.....######.....', '....#tTTTtl#....', '...#ttttttll#...', '...#nnnnnnnn#...', '...#tTtrrtll#...', '...#ttrrrrll#...', '...#tTtrrtll#...', '...#nnnnnnnn#...', '....#tttttl#....', '.....######.....'], 1)
I['i_tchest'] = pad(['..############..', '.#TTTTTyyTTTTl#.', '.#tttttyytttll#.', '.#yyyyyyyyyyyo#.', '.#TTttttttttll#.', '.#tttt####tlll#.', '.#tttt#rr#tlll#.', '.#llllllllllLL#.', '..############..'], 4)
I['i_glue'] = pad(['......#...#.....', '.....#a#.#a#....', '.....#a#.#a#....', '..###aa###aa###.', '.#iaaAaaaaaAaai#', '#iaaaaaaaaaaaaii#'[:16], '#iiaaaaaaaaaaiI#', '.#IIiiiiiiiiII#.', '..############..'], 4)
I['i_flower'] = pad(['.....#.#.#......', '....#P#P#P#.....', '...#PpPWPpP#....', '....#PpYpP#.....', '...#.#PpP#.#....', '..#g#.#g#.#g#...', '..#gg#g#g#gg#...', '...#ggggggg#....', '....#######.....'], 3)
I['i_vine'] = pad(['..#........#....', '.#g#......#g#...', '.#gG#....#Gg#...', '..#gg#..#gg#....', '..#hg#..#gh#....', '...#gg##gg#.....', '...#hgggggh#....', '..#hhhhhhhh#....', '..##########....'], 3)
I['i_acid'] = pad(['...########.....', '..#jjjjjjjj#....', '.#jJjjJjjJjj#...', '#jjjjjjjjjjjj#..', '.############...', '...#a#..#a#.....', '...#a#..#a#.....', '....#..#a#......', '.......#a#......', '........#.......'], 2)
I['i_mirror'] = pad(['....########....', '...#yoooooooy#..'[:16], '..#yo######oy#..', '..#o#ccCccc#o#..', '..#o#cCjjjc#o#..', '..#o#CjjJjj#o#..', '..#o#cjJJjj#o#..', '..#o#cjjJjj#o#..', '..#o#cjjjjj#o#..', '..#yo######oy#..', '...#yoooooooy#..'[:16], '....########....'], 2)
I['i_mirror'][3] = '...#yoooooooy#..'[:16]
I['i_mirror'][3] = '...#yooooooy#...'
I['i_mirror'][12] = '...#yooooooy#...'

ALL = {}
ALL.update(M); ALL.update(T); ALL.update(I)
bad = False
for k, v in ALL.items():
    w = len(v[0])
    for i, r in enumerate(v):
        if len(r) != w:
            print('LEN', k, i, len(r), repr(r)); bad = True
    if k in M and (len(v) != 16 or w != 16):
        print('SIZE', k, len(v), w); bad = True
    if k.startswith('i_') and (len(v) != 16 or w != 16):
        print('ISIZE', k, len(v), w); bad = True
json.dump(ALL, open(sys.argv[1], 'w'))
json.dump({k: M[k] for k in M if not k.endswith('1')}, open('b3_m.json', 'w'))
json.dump({k: ALL[k] for k in list(T) + list(I)}, open('b3_t.json', 'w'))
print('bad' if bad else 'ok')
