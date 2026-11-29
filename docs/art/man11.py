import json
B = '.' * 16
top = [
    '......####......',
    '.....#pPPp#.....',
    '.##..#pYPp#..##.',
    '#GGg#.#hh#.#gGG#',
    '.#ggg##hh##ggg#.',
]
A = top + [
    '....#tTTTTt#....',
    '...#tTTTTTTl#...',
    '...#tT#TT#Tl#...',
    '#..#tT#TT#Tl#..#',
    '#t.#tTT##TTl#.t#',
    '.#t#tT#rr#Tl#t#.',
    '..##tTT##Tll##..',
    '...#ltlTtlll#...',
    '...#tl#..#tl#...',
    '..#t#......#l#..',
    B,
]
Bv = top + [
    '....#eEEEEe#....',
    '...#eEEEEEEf#...',
    '...#eE#EE#Ef#...',
    '#..#eE#EE#Ef#..#',
    '#e.#eEE##EEf#.e#',
    '.#e#eE#rr#Ef#e#.',
    '..##eEE##Eff##..',
    '...#fefEefff#...',
    '...#ef#..#ef#...',
    '..#e#......#f#..',
    B,
]
C = [
    '.......####.....',
    '......#pPPp#....',
    '..##..#pYPp#.##.',
    '.#GGg#.#hh##gGG#',
    '..#ggg##hh#ggg#.',
    '.....#tTTTt#....',
    '....#tTTTTTl#...',
    '....#tT#TT#Tl#..',
    '....#tT#TT#Tl#..',
    '....#tTT##TTl#..',
    '.....#tT##Tl#...',
    '..#...#ttl#..#..',
    '..#t##tTTtl##t#.',
    '...#t#tlTtl#t#..',
    '....##tl#tl##...',
    '.....#t#.#l#....',
]
for k, g in (('A', A), ('B', Bv), ('C', C)):
    assert len(g) == 16, (k, len(g))
    for i, r in enumerate(g):
        assert len(r) == 16, (k, i, len(r), r)
cur = json.load(open('mandrake_final.json'))['mandrake']
json.dump({'A': A, 'B': Bv, 'C': C, 'current': cur}, open('man11.json', 'w'))
