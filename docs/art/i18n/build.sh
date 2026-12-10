#!/bin/sh
# pre64.html（日本語だけの版）から英語つきの index.html を作る
set -e
cd "$(dirname "$0")"
node -e 'const fs=require("fs");const tr={};for(const f of fs.readdirSync("en").sort()){for(const l of fs.readFileSync("en/"+f,"utf8").split("\n")){if(!l)continue;const i=l.indexOf("\t");tr[+l.slice(0,i)]=l.slice(i+1);}}fs.writeFileSync("tr.json",JSON.stringify(tr));'
node apply.js ../pre64.html ../i18n_out.html
node patch.js ../i18n_out.html
cp ../i18n_out.html /home/user/An-Impossible-Dungeon/prototype/index.html
