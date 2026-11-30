import json, sys

F = {}
F['gem'] = [
    '.......00.......',
    '......0cb0......',
    '.....0cbaa0.....',
    '....0cbbaaa0....',
    '...0cbbbaaaa0...',
    '..0cbbbbaaaa90..',
    '..0bbbbbaaa990..',
    '...0aaaa99990...',
    '....0aaa9990....',
    '.....0aa990.....',
    '......0a90......',
    '.......00.......',
]
F['gembase'] = [
    '..000000000000..',
    '..0cddddddddd0..',
    '..04eeeeeeee40..',
    '...0efffffe0....',
    '..0deeeeeeeee0..',
    '..000000000000..',
]
F['tomb'] = [
    '...0000...',
    '..0cddd0..',
    '.0cddddd0.',
    '0cdddfddd0',
    '0cddfffde0',
    '0cdddfdde0',
    '0cdddfdde0',
    '0cddddede0',
    '0cdddedde0',
    '0ddddddde0',
    '6766767667',
]
F['soul'] = [
    '..bbb...',
    '.bcccb..',
    'bcc0c0b.',
    'bcccccb.',
    '.bcccb..',
    '..bccb..',
    '...bcb..',
    '....bb..',
    '.....b..',
]
F['poof'] = [
    '..ddd.dd..',
    '.dcccdccd.',
    'dcccccccd.',
    'dccccccccd',
    'dccccccccd',
    '.dccccccd.',
    '..dddddd..',
]
F['torch0'] = [
    '.2...',
    '.32..',
    '.333.',
    '23432',
    '.343.',
    '0ddd0',
    '.0e0.',
    '..f..',
]
F['torch1'] = [
    '...2.',
    '..23.',
    '.333.',
    '23432',
    '.343.',
    '0ddd0',
    '.0e0.',
    '..f..',
]
for k, v in F.items():
    w = len(v[0])
    for i, r in enumerate(v):
        assert len(r) == w, (k, i, len(r), r)
json.dump(F, open(sys.argv[1], 'w'))
