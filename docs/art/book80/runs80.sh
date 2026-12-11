#!/bin/sh
# usage: VARS... runs.sh label  -> 4 seeds x N=300, averages clear100/reach150/clear200
H=${HTML:-/home/user/An-Impossible-Dungeon/prototype/index.html}; M="$(cat ${METAF:-/home/user/An-Impossible-Dungeon/docs/art/midmeta.json})"
for o in ${SEEDS:-0 5000 10000 15000}; do SEEDOFF=$o N=${N:-300} EV=1 RKSLOT=1 HEIR=5 node ${SIM:-/home/user/An-Impossible-Dungeon/docs/art/book80/simZ80.js} $H "$M" | head -1 & done | awk -v L="$1" '{gsub("%","");a+=$2;b+=$4;c+=$6;d+=$10;n++} END{printf "%-12s clear100 %.1f  reach150 %.1f  clear200 %.1f  clear300 %.1f\n",L,a/n,b/n,c/n,d/n}'
