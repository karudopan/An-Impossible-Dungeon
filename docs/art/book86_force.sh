#!/bin/sh
# ch86: 書を1冊ずつ使える子全員に付けた自動プレイ（中くらいの D・POINT、後継ぎなし、100回）。usage: book86_force.sh <書のキー|NONE>
b=$1; M="$(cat /home/user/An-Impossible-Dungeon/docs/art/midmeta.json)"
if [ "$b" = NONE ]; then X="TAL=0"; else X="BOOKFORCE=$b"; fi
r=$(env $X SEEDOFF=0 N=100 EV=1 RKSLOT=1 HEIR=0 nice node /home/user/An-Impossible-Dungeon/docs/art/book80/simZ80.js /home/user/An-Impossible-Dungeon/prototype/index.html "$M" | head -1)
echo "$b $r"
