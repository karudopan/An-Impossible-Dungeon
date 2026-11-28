import json
B = '.' * 16
S = json.load(open('new5v3.json'))

S['bat'] = [B, B, B,
    '....#......#....',
    '...#k#....#k#...',
    '...#Pk####kP#...',
    '.#.#PPpppppp#.#.',
    '#P##PWWppWWp##P#',
    '#uP#pW#ppW#p#Pu#',
    '#uuP#pppppp#Puu#',
    '#uuuP#pWWp#Puuu#',
    '#uu#uP#pp#Pu#uu#',
    '#u#.#u#pp#u#.#u#',
    '.#...#.##.#...#.',
    B, B]
S['bat1'] = [B,
    '#..............#',
    '#P#..#....#..#P#',
    '#uP##k#..#k##Pu#',
    '.#uP#Pk##kP#Pu#.',
    '..#uPPppppppPu#.'[:16],
    '...##PWWppWW##..',
    '....#pW#pW#p#...'[:16],
    '....#pppppp#....',
    '.....#pWWp#.....',
    '......#pp#......',
    '.......##.......',
    B, B, B, B]
S['bat1'][5] = '..#uPPppppppPu#.'
S['bat1'][6] = '...##PWWppWWp##.'[:16]
S['bat1'][6] = '...##PWWppWW##..'
S['bat1'][7] = '....#pW#pW#p#...'
S['bat1'][7] = '....#pW#ppW#p#..'[:16]

# 体の位置を1コマ目とそろえて描き直す
S['bat1'] = [B, B,
    '#..............#',
    '#P#.#......#.#P#',
    '#uP#k#....#k#Pu#',
    '.#uPPk####kPPu#.',
    '..#uPPppppppPu#.',
    '...##WWppWWp##..',
    '....#W#ppW#p#...',
    '....#pppppp#....',
    '.....#pWWp#.....',
    '......#pp#......',
    '......#pp#......',
    '.......##.......',
    B, B]
for k in ('bat', 'bat1'):
    for i, r in enumerate(S[k]):
        assert len(r) == 16, (k, i, len(r), r)
    assert len(S[k]) == 16
json.dump(S, open('new5v4.json', 'w'))
json.dump({'bat': S['bat'], 'bat1': S['bat1'], 'old_bat': json.load(open('new5v3.json'))['bat'], 'vampire': S['vampire']}, open('bat4.json', 'w'))
