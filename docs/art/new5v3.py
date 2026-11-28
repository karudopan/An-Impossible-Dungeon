import json
B = '.' * 16
S = json.load(open('new5v2.json'))

# コウモリ：小さな体、骨の通った大きな翼
S['bat'] = [B, B, B, B,
    '......#..#......',
    '#....#u##u#....#',
    '#P#.#uuuuuu#.#P#',
    '#pP##uRuuRu##Pp#',
    '#ppP#uuWWuu#Ppp#',
    '#pppP#uuuu#Pppp#',
    '#ppppP#uu#Ppppp#',
    '#pp#pp#uu#pp#pp#',
    '#p#.#p#..#p#.#p#',
    '.#...#.....#...#'[:15] + '.',
    B, B]
S['bat'][13] = '.#...#....#...#.'
S['bat1'] = [B, B,
    '#..............#',
    '#P#..........#P#',
    '#pP#..#..#..#Pp#',
    '.#pP#u####u#Pp#.',
    '..#pP#uuuu#Pp#..',
    '...#p#RuuR#p#...',
    '....##uWWu##....',
    '.....#uuuu#.....',
    '......#uu#......',
    '......#uu#......',
    '.......##.......',
    B, B, B]

# ヴァンパイア：なでつけた黒髪、青白い顔、赤い目と唇、高い襟とマント
S['vampire'] = [B, B,
    '.#...######...#.',
    '#r#.#UUUUUU#.#r#',
    '#rQ##UUwwUU##Qr#',
    '#rQQ#UwwwwU#QQr#',
    '#rQQ#wrwwrw#QQr#',
    '#rQQ#xwrrwx#QQr#',
    '#rrQQ#xxxx#QQrr#',
    '#rQQQQ#yy#QQQQr#',
    '#rQQQQ#UU#QQQQr#',
    '#QQQQQ#UU#QQQQQ#',
    '.#QQQ##UU##QQQ#.',
    '..###.#UU#.###..',
    '.....#U##U#.....',
    '....###..###....']
S['vampire1'] = [B, B,
    '.#...######...#.',
    '#r#.#UUUUUU#.#r#',
    '#rQ##UUwwUU##Qr#',
    '#rQQ#UwwwwU#QQr#',
    '#rQQ#wrwwrw#QQr#',
    '#rQQ#xwrrwx#QQr#',
    '.#rQQ#xxxx#QQr#.',
    '.#rQQQ#yy#QQQr#.',
    '#rQQQQ#UU#QQQQr#',
    '#rQQQQ#UU#QQQQr#',
    '#QQQQ##UU##QQQQ#',
    '.####.#UU#.####.',
    '.....#U##U#.....',
    '....###..###....']

# マンドラゴラ：人の形をした根。腕を上げて叫ぶ
S['mandrake'] = [
    '....#.#..#.#....',
    '...#G#G##G#G#...',
    '....#gGggGg#....',
    '.....#gGGg#.....',
    '......#gg#......',
    '.....#TTTt#.....',
    '....#T#TT#t#....',
    '....#TTTTTt#....',
    '#...#TT##Tt#...#',
    '#t#.#TT##Tt#.#t#',
    '.#t##TTTTtl##t#.',
    '..##tTTTTttl##..',
    '....#tTTttl#....',
    '...#tl#..#tl#...',
    '..#tl#....#tl#..',
    '..###......###..']
S['mandrake1'] = [
    '...#..#..#..#...',
    '..#G#G#GG#G#G#..',
    '....#gGggGg#....',
    '.....#gGGg#.....',
    '......#gg#......',
    '.....#TTTt#.....',
    '....#T#TT#t#....',
    '.#..#TTTTTt#..#.',
    '#t#.#T####t#.#t#',
    '.#t##T####t##t#.',
    '..#t#TTTTtl#t#..',
    '...##tTTTttl#...',
    '....#tTTttl#....',
    '....#tl##tl#....',
    '...#tl#..#tl#...',
    '...###....###...']

for k, v in S.items():
    w = len(v[0])
    assert len(v) == (16 if w == 16 and k.startswith(('bat', 'vampire', 'mandrake', 'golem', 'mimic')) else len(v)), (k, len(v))
    for i, r in enumerate(v):
        assert len(r) == w, (k, i, len(r), r)
json.dump(S, open('new5v3.json', 'w'))
json.dump({k: S[k] for k in ['mimic', 'golem', 'bat', 'bat1', 'vampire', 'vampire1', 'mandrake', 'mandrake1']}, open('new5v3_prev.json', 'w'))
