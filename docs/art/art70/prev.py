import sys, importlib
from lib70 import *
mods = sys.argv[2:]; pairs = []
for mname in mods:
    m = importlib.import_module(mname)
    noout = getattr(m, 'NOOUT', set())
    for k, rows in m.NEW.items():
        if isinstance(rows[0], list):  # 2コマ
            new = [r if k in noout else outline(r, len(r[0]), len(r)) for r in rows]
            o = [old(k + '0'), old(k + '1')]
        else:
            new = [rows if k in noout else outline(rows, len(rows[0]), len(rows))]; o = [old(k)]
        pairs.append((k, o + new))
sheet(pairs, sys.argv[1])
