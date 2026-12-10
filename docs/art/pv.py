# 割合の罠の数値を差し替えた試作を作る：python3 pv.py out.html mirror=5,0.35 ...
import sys, re
s = open('pre68.html').read()
s = s.replace("const trapDmg = (type, lv) => Math.max(1, Math.round(TRAPS[type].base + TRAPS[type].grow * (lv - 1)));",
 "const trapDmg = (type, lv) => TRAPS[type].percent ? Math.round((TRAPS[type].base + TRAPS[type].grow * (lv - 1)) * 10) / 10 : Math.max(1, Math.round(TRAPS[type].base + TRAPS[type].grow * (lv - 1)));")
for a in sys.argv[2:]:
    k, v = a.split('='); b, g = v.split(',')
    s, n = re.subn(r'(\n    %s: \{.*?"base": )[\d.]+(, "grow": )[\d.]+' % k, r'\g<1>%s\g<2>%s' % (b, g), s, count=1)
    assert n == 1, k
open(sys.argv[1], 'w').write(s)
