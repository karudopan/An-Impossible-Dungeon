const fs=require('fs');const h=fs.readFileSync('/home/user/An-Impossible-Dungeon/prototype/index.html','utf8');
const eng=h.slice(h.indexOf('// ENGINE START'),h.indexOf('// ENGINE END'));
const E=new Function('localStorage',eng+'\nreturn Engine;')({getItem:()=>'ja'});
const NEW=['alchemist','warder','gladiator','tamer','guardian','hexer','spellblade','assassin','miko','jester'];
const out=NEW.map(k=>({k,name:E.CLASSES[k].name,from:E.CLASSES[k].from,desc:E.CLASSES[k].desc,books:E.BOOK_CLS[k].map(b=>({n:E.bookDef(b).name,kind:E.BOOKS[b].kind}))}));
console.log(JSON.stringify(out));
