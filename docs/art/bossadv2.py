"""200日・300日の本番に出る冒険者の専用の絵（16×16・2コマ。既存の冒険者と同じく内側にも黒線）"""
import json, sys
A = {}
# 魔王：大きな角と王冠、青白い顔に赤い目、黒い鎧、紫のマント、赤い宝石の杖
A['maou'] = [
    '.#...........#..',
    '#E#.........#E#.',
    '#eE#.#y#y#.#Ee#.',
    '.#eE#yYrYy#Ee#.#',
    '..#e#NNNNN#e#.#R#',
    '...#NNVVVNN#..#R#',
    '..#UNVwwwVNU#.#q#',
    '.#U#wRwwRw#U#.#t#',
    '.#U#xwwwwx#U##t#.',
    '#Uu##xqqx##uU#t#.',
    '#Uu#NVrrVN#uUwx#.',
    '#Uu#VNNNNV#uU##..',
    '#UUu#VrrV#uUU#...',
    '.#Uu#VVVV#uU#....',
    '..###N#N###.....',
    '....#######.....',
]
# 暗黒騎士：角のある黒い兜（顔は見えない、赤い目）、黒い鎧に赤い縁、大きな盾と剣
A['blackknight'] = [
    '................',
    '..#.......#.....',
    '.#E#.###.#E#.#..',
    '..#E#NNN#E#.#M#.',
    '...#NNNNNN#..#M#',
    '..#NVVVVVN#..#M#',
    '..#VRVVRVV#..#m#',
    '..#VVVVVVV##yyy#',
    '###NVqVVqN###t#.',
    '#rq#VNNNNV#VU#..',
    '#qRq#VrrV##UU#..',
    '#rqq#VNNV#......',
    '#qrr#VVVV#......',
    '.###VVUUVV#.....',
    '...####N#N#.....',
    '.....#######....',
]
# 闇の魔導士：深い紫のフード、影の顔に光る目、骨の杖と赤い炎
A['darkmage'] = [
    '..........#3#...',
    '.....###.#323#..',
    '....#uuu#.#2#...',
    '...#uUuuu#.#E#..',
    '..#uUUuuuu##E#..',
    '..#uVVVVVu#.#E#.',
    '.#uUVRVRVUu#.E#.',
    '.#uUVVVVVUu##E#.',
    '..#uUVVVUu#xx#..',
    '..#uUpUpUUu#E#..',
    '.#uUUpUpUUuu#E#.',
    '.#uUUUpUUUuu#E#.',
    '#uUUUUpUUUUuu#..',
    '#UUUUUUUUUUUU#..',
    '.#############..',
    '................',
]
# 覚醒勇者：金の髪と光の冠、白と金の鎧、白いマント、光る聖剣
A['ahero'] = [
    '............#...',
    '...#.#.#...#C#..',
    '....#Y#Y#..#C#..',
    '...#YYYYY#.#C#..',
    '..#YyWWWyo##c#..',
    '..#yoyWyoy#yyy#.',
    '...#kSKSKs#.t#..',
    '..##ksKSKs##t#..',
    '.#W#lsssss#sS#..',
    '.#W#yYYYy##ss#..',
    '.#WW#WwWy##.....',
    '.#Wx#yYYy#......',
    '..#x#WwwW#......',
    '..#x#wwxx#......',
    '...####l#l#.....',
    '.....#######....',
]
# 魔王は1ドット左に寄せる（17ドットの行を16に）
A['maou'] = [(r[1:] + '.') if (i < 4) else ((r[1:] if r[1] in '.#' else '#' + r[2:]) if len(r) == 17 else r) for i, r in enumerate(A['maou'])]
out = {}
for k, rows in A.items():
    for i, r in enumerate(rows): assert len(r) == 16, (k, i, len(r), r)
    assert len(rows) == 16, k
    out[k + '0'] = rows
    out[k + '1'] = ['................'] + rows[:14] + ['...###########..']
json.dump(out, open(sys.argv[1], 'w'))
