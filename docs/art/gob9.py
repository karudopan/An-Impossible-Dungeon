import json
B = '.' * 16
g0 = [
    B,
    '.............#..',
    '.....#####..#d#.',
    '#...#dDDDd#dk#..',
    '#d#.#d#dd#dd#...',
    '#dd#dY#dY#d#....',
    '.#ddddddddddd#..',
    '..##zdddddddd#..',
    '....#z#E##E#z#..',
    '.....#zzzzz#....',
    '....#ttTTt#..###',
    '...#dtTTtl#dd#MM',
    '....#OOOOOO#..##',
    '....#tlttlt#....',
    '.....#d##d#.....',
    '....###..###....',
]
g1 = [B] + g0[:9] + [
    '.....#zzzzz#..##',
    '....#ttTTt#.#dMM',
    '...#dtTTtl#dd###',
    '....#OOOOOO#....',
    '....#tlttlt#....',
    '....#d#..#d#....',
]
g1 = g1[:15] + ['....##....##....']
for k, g in (('g0', g0), ('g1', g1)):
    assert len(g) == 16, (k, len(g))
    for i, r in enumerate(g):
        assert len(r) == 16, (k, i, len(r), r)
old = json.load(open('monsters16_final.json'))
json.dump({'goblin': g0, 'goblin1': g1, 'current': old['goblin'], 'warrior_ref': json.load(open('w16b.json')).get('wolf')}, open('gob9.json', 'w'))
