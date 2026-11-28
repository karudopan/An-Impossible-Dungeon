import json
B = '.' * 16
m0 = [
    '...#..#..#......',
    '..#G##G##G#.....',
    '..#gG#gG#Gg#....',
    '...#gGgGgg#.....',
    '....##ggg##.....',
    '....#eEEEe#.....',
    '.#.#eEEEEEe#..#.',
    '#e##eE#EE#ee##e#',
    '.#e#eE#EE#ef#e#.',
    '..#eeE####eef#..',
    '...#eE#rr#ef#...',
    '...#eE####ff#...',
    '...#feeeefff#...',
    '....#effff#.....',
    '....#ef#ff#.....',
    '...#f#...#f#....',
]
m1 = [
    '....#..#..#.....',
    '...#G##G##G#....',
    '..#Gg#gG#gG#....',
    '...#gGgGgg#.....',
    '....##ggg##.....',
    '....#eEEEe#.....',
    '...#eEEEEEe#....',
    '...#eE#EE#ee#...',
    '.#.#eE#EE#ef#.#.',
    '#e##eE####ef##e#',
    '.#e#E#rrrr#f#e#.',
    '..##E#rrrr#f##..',
    '...#eE####ff#...',
    '...#feeeefff#...',
    '...#ef#..#ff#...',
    '..#f#......#f#..',
]
for k, g in (('m0', m0), ('m1', m1)):
    assert len(g) == 16, k
    for i, r in enumerate(g):
        assert len(r) == 16, (k, i, len(r), r)
old = json.load(open('new5v3.json'))
json.dump({'mandrake': m0, 'mandrake1': m1, 'current': old['mandrake'], 'goblin_ref': json.load(open('goblin_final.json'))['goblin']}, open('man10.json', 'w'))
