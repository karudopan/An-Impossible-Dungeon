# usage: python3 integrate.py a.json b.json ...  — SPR16 にキーを追加・置き換え
import json, re, sys
p='/home/user/An-Impossible-Dungeon/prototype/index.html'; s=open(p,encoding='utf8').read()
arr=lambda v: "[" + ", ".join(f"'{r}'" for r in v) + "]"
new={}
for f in sys.argv[1:]: new.update(json.load(open(f)))
a=s.index("const SPR16 = {"); b=s.index("\n};", a)
body=s[a:b]
add=[]
for k,v in new.items():
    pat=re.compile(r"^  %s: \[[^\]]*\],$"%re.escape(k), re.M)
    if pat.search(body): body=pat.sub(lambda m: f"  {k}: {arr(v)},", body, count=1)
    else: add.append(f"  {k}: {arr(v)},")
s=s[:a]+body+("\n"+"\n".join(add) if add else "")+s[b:]
open(p,'w',encoding='utf8').write(s); print('integrated', len(new), 'added', len(add))
