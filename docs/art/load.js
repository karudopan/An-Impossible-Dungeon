const fs=require('fs');
const html=fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html','utf8');
const code=html.split('// ENGINE START')[1].split('// ENGINE END')[0];
module.exports=new Function(code+';return Engine;')();
