import sys
src, dst, hk, ak = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
s=open(src).read()
a="const hp = Math.round(c.hp[0] + c.hp[1] * lv);"; assert a in s
s=s.replace(a, f"const hp = Math.round((c.hp[0] + c.hp[1] * lv) * {hk});")
b="atk: Math.round(c.atk[0] + c.atk[1] * lv), detect"; assert b in s
s=s.replace(b, f"atk: Math.round((c.atk[0] + c.atk[1] * lv) * {ak}), detect")
open(dst,'w').write(s)
