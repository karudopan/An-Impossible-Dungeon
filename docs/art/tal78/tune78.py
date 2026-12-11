# ch78 才能の数値調整（1つずつ全員に付けた自動プレイで、才能なしの基準に近づける）
import sys, re
P = sys.argv[1] if len(sys.argv) > 1 else '/home/user/An-Impossible-Dungeon/prototype/index.html'
s = open(P, encoding='utf8').read()
a = s.index('  const TRAP_TAL = {'); b = s.index('  // 罠の性能（才能を足したもの）')
blk = s[a:b]
def setk(key, add, en_pat=None, en_new=None, ja_pat=None, ja_new=None):
    global blk
    i = blk.index(f'    {key}: {{'); j = blk.index('\n', i)
    line = blk[i:j]
    line = re.sub(r"add: \{[^}]*\}( \})?", lambda m: f"add: {add}" + (m.group(1) or ''), line, count=1) if 'set:' not in add else line.replace(line[line.index('add: '):line.index(', ok:') if ', ok:' in line else len(line) - 2], f"add: {add} ")
    for p_, n_ in ((en_pat, en_new), (ja_pat, ja_new)):
        if p_: assert p_ in line, (key, p_); line = line.replace(p_, n_)
    blk = blk[:i] + line + blk[j:]
T = TUNE = []
exec(open(sys.argv[2]).read()) if len(sys.argv) > 2 else None
s = s[:a] + blk + s[b:]
open(P, 'w', encoding='utf8').write(s)
print('ok')
