import json, sys
B = '.' * 16
S = json.load(open('new5.json'))

S['bat'] = [B, B, B,
    '....#......#....',
    '...#u#....#u#...',
    '...#up####pu#...',
    '#..#upuuuuuu#..#',
    '##.#uYYuuYYu#.##',
    '#P##uY#uuY#u##P#',
    '#pP#uuuuuuuu#Pp#',
    '#ppP#uWuuWu#Ppp#',
    '#pPp##uuuu##pPp#',
    '#p#p#.#uu#.#p#p#',
    '.#.#...##...#.#.',
    B, B]
S['bat1'] = [B,
    '#..............#',
    '#P#..#....#..#P#',
    '#pP##u#..#u##Pp#',
    '.#pP#up##pu#Pp#.',
    '.#pp#upuuuuu#pp#'[:16],
    '..#p#uuuuuuu#p#.'[:16],
    '..##.uYYuuYYu##.'[:16],
    '....#uY#uuY#u#..'[:16],
    '....#uuuuuuuu#..'[:16],
    '.....#uWuuWu#...',
    '......#uuuu#....',
    '.......#uu#.....',
    '........##......',
    B, B]
# 1コマ目と体の位置をそろえる
S['bat1'] = [B,
    '#..............#',
    '#P#..........#P#',
    '#pP#.#....#.#Pp#',
    '.#pP#u#..#u#Pp#.',
    '..#p#up####pu#p#'[:16],
    '...##upuuuuuu##.'[:16],
    '....#uYYuuYYu#..'[:16],
    '....#uY#uuY#u#..'[:16],
    '....#uuuuuuuu#..'[:16],
    '.....#uWuuWu#...',
    '......#uuuu#....',
    '.......#uu#.....',
    '........##......',
    B, B]

S['golem'] = [B,
    '.....######.....',
    '....#gGgggg#....',
    '....#Mmmmmn#....',
    '....#NBNNBN#....',
    '....#mmmmnn#....',
    '.####nnnnnn####.',
    '#gGm#Mmmmmn#mGg#',
    '#Mmn#mmBmmn#mmn#',
    '#mmn#mBbBmn#mmn#',
    '#nnN#mmBmnN#nnN#',
    '#MmmM#nnnN#MmmM#',
    '#nnnN#mm#n#nnnN#',
    '.#####mm#mn####.',
    '....#mn##mn#....',
    '...####..####...']
S['golem1'] = [B, B,
    '.....######.....',
    '....#gGgggg#....',
    '....#Mmmmmn#....',
    '....#NBNNBN#....',
    '....#mmmmnn#....',
    '.####nnnnnn####.',
    '#gGm#Mmmmmn#mGg#',
    '#Mmn#mmBmmn#mmn#',
    '#mmn#mBbBmn#mmn#',
    '#MmmM#mBmnN#MmmM#'[:16],
    '#nnnN#nnnN#nnnN#',
    '.#####mm#mn####.',
    '....#mn##mn#....',
    '...####..####...']
S['golem1'][9] = '#MmmM#mBmn#MmmM#'

S['mandrake'] = [B,
    '....#..##..#....',
    '...#G##GG##G#...',
    '...#gG#Gg#Gg#...',
    '....#gGggGg#....',
    '.....##gg##.....',
    '....#EEEeef#....',
    '...#EEEEEeef#...',
    '..##E##EE##ef##.',
    '.#e#EE#EE#Eef#e#',
    '.#e#E######ef#e#',
    '..##E#rrrr#ef##.',
    '...#E######ef#..',
    '...#eeeeeefff#..',
    '....#ef##fe#....',
    '....##...##.....']
S['mandrake1'] = [B,
    '...#...##...#...',
    '..#G#.#GG#.#G#..',
    '...#gG#Gg#Gg#...',
    '....#gGggGg#....',
    '.....##gg##.....',
    '....#EEEeef#....',
    '.#.#EEEEEeef#.#.',
    '#e###E#EE#ef###e#'[:16],
    '#e#EEE#EE#Eef#e#',
    '.#e#E######ef#e#'[:16],
    '..##E#rrrr#ef##.',
    '...#E######ef#..',
    '...#eeeeeefff#..',
    '...#ef#..#fe#...',
    '...##.....##....']
S['mandrake1'][7] = '#e##E##EE##ef#e#'
S['mandrake1'][9] = '.#e#E######ef#e#'

S['vampire'] = [B, B,
    '.....######.....',
    '..#.#UUUUUU#.#..',
    '.#r##UUUUUU##r#.',
    '.#rQ#UwUUwU#Qr#.',
    '.#rQ#wrwwrw#Qr#.',
    '.#rQQ#wWWw#QQr#.',
    '#rrQQQ#ww#QQQrr#',
    '#rQQQQ#yy#QQQQr#',
    '#rQQQQ#UU#QQQQr#',
    '#QQQQQ#UU#QQQQQ#',
    '.#QQQ##UU##QQQ#.',
    '..###.#UU#.###..',
    '.....#U##U#.....',
    '....###..###....']
S['vampire1'] = [B, B,
    '.....######.....',
    '..#.#UUUUUU#.#..',
    '.#r##UUUUUU##r#.',
    '.#rQ#UwUUwU#Qr#.',
    '.#rQ#wrwwrw#Qr#.',
    '.#rQQ#wWWw#QQr#.',
    '.#rQQ#ww#QQr#...'[:16],
    '#rQQQQ#yy#QQQQr#',
    '#rQQQQ#UU#QQQQr#',
    '#rQQQQ#UU#QQQQr#',
    '#QQQQ##UU##QQQQ#',
    '.####.#UU#.####.',
    '.....#U##U#.....',
    '....###..###....']
S['vampire1'][8] = '.#rQQQ#ww#QQQr#.'

# ダンジョン内の罠を分かりやすく
S['arrowtrap'] = ['########', '#mmmmmm#', '#MnMnMn#', '#M#M#M##'[:8], '#nnnnnn#', '########']
S['arrowtrap'][3] = '#n#n#n##'[:8]
S['arrowtrap'] = ['########', '#mmmmmm#', '##M#M#M#', '#nnnnnn#', '########']
S['pit'] = ['................', '..############..', '.#VVVVVVVVVVVV#.', '#nVMVVVMVVVMVVn#', '.##############.']

for k, v in S.items():
    w = len(v[0])
    for i, r in enumerate(v):
        assert len(r) == w, (k, i, len(r), r)
json.dump(S, open('new5v2.json', 'w'))
json.dump({k: S[k] for k in ['mimic', 'bat', 'bat1', 'golem', 'golem1', 'mandrake', 'mandrake1', 'vampire', 'vampire1', 'arrowtrap', 'pit']}, open('new5v2_prev.json', 'w'))
