# ch89：遊び方・チュートリアル・ヒントの文章を短くする（重複・古い数字・長い列挙を削る）
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
R = [
 # ---- 遊び方（日本語）----
 ('：無名の冒険者を呼ぶ。撃退するとお金が入る。ダンジョンに置いているモンスター全員が経験値を得る（倒した冒険者が多いほど多い。いちばん活躍したモンスターは1.5倍）。冒険者は周が進むほど、また本番の日が近づくほど強く・多くなる（ボタンに今日の強さ）。突破されてもお金がないだけ。',
  '：冒険者を呼んで戦う。撃退するとお金が入り、置いているモンスター全員が経験値を得る（いちばん活躍した子は1.5倍）。本番の日が近づくほど冒険者は強くなる（ボタンに今日の強さ）。突破されてもお金が入らないだけ。'),
 ('を1つ使って行き先へ向かう。3つの候補が見つかり、その中から1つ持ち帰る。転移石は最初5つまで持てる（D・POINTで増やせる）。襲来で冒険者が落とすことがあり（4割）、本番を撃退すると2つ、探索者の商人も売っている。',
  'を1つ使って出かけ、見つけた3つの中から1つ持ち帰る。転移石は、襲来で冒険者が落とす（4割）ほか、本番の撃退で2つもらえ、探索者の商人も売っている。'),
 ('：毎朝20%の確率でやって来て、その日だけ3つの品が並ぶ。来るのはモンスター商人（卵）・罠商人（罠）・探索者（地図・偵察の手紙・お守り）・魔具商人（大工道具・成長の秘薬・弱体の呪符）のどれか。地上の商人をタップしても店に入れる。罠・卵のほか、新しい探索先の地図などの特別な品も買える。',
  '：毎朝20%の確率でやって来て、その日だけ3つの品を売る。モンスター商人（卵）・罠商人（罠）・探索者（地図・偵察の手紙・お守り）・魔具商人（大工道具・成長の秘薬・弱体の呪符）の4種類。'),
 ('：2〜9日目の朝、ときどき（約20%）イベントが起きる。上のピンクの帯から選択肢を選ぶ。日は使わない。迷子・宝箱・流れ星・密偵・地図をくれる探検家・呪文をくれる魔法使いなど11種類（同じ周に同じイベントは1回まで）。',
  '：2〜9日目の朝、ときどき（約20%）起きる。上のピンクの帯をタップして、選択肢を選ぶ。日は使わない。'),
 ('：本番の戦闘中に、下のボタンで唱える（1回使うとなくなる）。落雷・崩落・金縛り・呪いの霧・魔王の激励・沈黙の6種類。魔法使い（商人）・イベント・本番のごほうびで手に入る。全部で${E.SPELL_CAP}つまで持てる。',
  '：本番の戦闘中に、下のボタンで唱える（使うとなくなる）。魔法使いの商人・イベント・本番のごほうびで手に入り、${E.SPELL_CAP}つまで持てる。'),
 ('（印の数字が重ねた数）。罠は1回で2重ね（何度も当たる罠は1回1重ね）、モンスターは攻撃のたびに1重ね。ふつうは<span class="lv">${E.STACK.cap}重ねまで</span>。<span class="lv">オーラ</span>（「毒の重ねがけ」などの特性、ヒドラ・フェニックス・グリズリー・ウィッチ）を持つモンスターをダンジョンのどこかに置くと、その状態異常は<span class="lv">${E.STACK.aura}重ねまで</span>たまる。',
  '（印の数字が重なった数）。ふつうは<span class="lv">${E.STACK.cap}つまで</span>。「ダンジョン全体で、毒を6つまで重ねられる」などの力を持つモンスター（ヒドラ・フェニックス・グリズリー・ウィッチ、特性「毒の重ねがけ」など）をどこかに置くと、<span class="lv">${E.STACK.aura}つまで</span>重なる。'),
 ('部屋に入るたび、1重ねにつき最大HPの', '毒：部屋に入るたび、1つにつき最大HPの'),
 ('やけど：ターンごとに、1重ねにつき最大HPの${Math.round(E.STACK.burn * 100)}%のダメージ。1回ごとに1重ね減る', 'やけど：毎ターン、1つにつき最大HPの${Math.round(E.STACK.burn * 100)}%のダメージ。1ターンごとに1つ減る'),
 ('凍え：2つたまると<i class="st-凍">凍</i>凍りつき、2ターン反撃・回復できない', '凍え：2つで<i class="st-凍">凍</i>凍りつき、2ターン反撃も回復もできない'),
 ('眠り：反撃・回復・罠の見破りができない。モンスターに殴られると目を覚ます（その一撃は1.3倍）', '眠り：反撃も回復も罠の見破りもできない。モンスターに殴られると目を覚ます（その一撃は1.3倍）'),
 ('弱体：1重ねにつき反撃-', '弱体：1つにつき反撃-'),
 ('もろい：1重ねにつき罠とモンスターから受けるダメージ+', 'もろさ：1つにつき罠とモンスターから受けるダメージ+'),
 ('出血：攻撃を受けるたび、1重ねにつき最大HPの${Math.round(E.STACK.bleed * 100)}%の追加ダメージ（連続攻撃と相性がよい）', '出血：攻撃を受けるたび、1つにつき最大HPの${Math.round(E.STACK.bleed * 100)}%の追加ダメージ（何回も攻撃する役と相性がよい）'),
 ('<span class="lv">深く重ねる</span>', '<span class="lv">数を重ねる</span>'),
 ('ごほうびは（大工道具・軍資金・成長の秘薬・掘り出し物・旅じたく・弱体の呪符・魔王の呪文書）から1つを選ぶ。', ''),
 ('<p>部屋カードは34種の山から3枚が出る。1枚選んで、建てる場所（何番目の部屋にするか）を決めて部屋を作る。部屋の場所は、編成の部屋一覧の▲▼でいつでも入れ替えられる（置いた罠・モンスターもいっしょに動く）。罠向き・モンスター向き・冒険者の邪魔をする部屋など、作戦に合わせて選ぼう。</p>',
  '<p>部屋カードは3枚出る。1枚選び、建てる場所（何番目の部屋にするか）を決める。部屋の順番は、編成の部屋一覧の▲▼でいつでも入れ替えられる（置いた罠・モンスターもいっしょに動く）。</p>'),
 ('<li>戦士はHPが高い。盗賊は罠を見破る。魔法使いは攻撃力が高い。僧侶は仲間を回復する（21日目から）。弓使い・聖騎士・忍者・吟遊詩人は11〜51日目から、商人・騎士・狂戦士・薬師・踊り子・武闘家・賢者・工兵・侍・占い師は21〜141日目から、錬金術師・結界師・剣闘士・猛獣使い・守護者・呪術師・魔法剣士・暗殺者・巫女・道化師は151〜241日目から（下の一覧）。110〜190日目の本番は、暗黒騎士と闇の魔導士が人間の傭兵を連れた魔王軍の部隊。</li>',
  '<li>職業ごとの特徴と、出てくる周は下の一覧のとおり。110〜190日目の本番は、暗黒騎士と闇の魔導士が率いる魔王軍の部隊。</li>'),
 # ---- 遊び方（英語）----
 (': Call in nameless adventurers. Repel them to earn gold. Every monster in your dungeon earns EXP (more for each adventurer defeated; the top performer gets ×1.5). Raiders get stronger and more numerous as the cycles go on and as the Boss Raid approaches (today\'s strength is shown on the button). If they break through, you just don\'t get paid.',
  ': Call in adventurers and fight. Repel them to earn gold, and every placed monster earns EXP (the top performer gets ×1.5). Raiders get stronger as the Boss Raid approaches (today\'s strength is on the button). If they break through, you just don\'t get paid.'),
 (' to travel somewhere. You\'ll find 3 options and bring one home. You can carry 5 Warp Stones at first (more with D-POINTS). Raiders sometimes drop them (40%), repelling a Boss Raid gives 2, and the Explorer merchant sells them.',
  ' to go out, find 3 options and bring one home. Raiders sometimes drop Warp Stones (40%), repelling a Boss Raid gives 2, and the Explorer merchant sells them.'),
 (': Shows up on 20% of mornings with 3 items for that day only. It\'s one of the Monster Merchant (eggs), Trap Merchant (traps), Explorer (maps, Scout\'s Letters, charms) or Curio Dealer (Carpenter\'s Tools, Growth Elixirs, Weakening Talismans). You can also tap the merchant on the surface to shop. Besides traps and eggs, you can buy special goods like maps to new areas.',
  ': Shows up on 20% of mornings with 3 items for that day only. There are 4 kinds: Monster Merchant (eggs), Trap Merchant (traps), Explorer (maps, Scout\'s Letters, charms) and Curio Dealer (Carpenter\'s Tools, Growth Elixirs, Weakening Talismans).'),
 (': On mornings of days 2–9, an event sometimes happens (about 20%). Pick an option from the pink banner at the top. It doesn\'t use a day. There are 11 kinds, like a lost kid, a treasure chest, a shooting star, a spy, an explorer with maps and a wizard with spells (each at most once per cycle).',
  ': Sometimes happens on mornings of days 2–9 (about 20%). Tap the pink banner at the top and pick an option. It doesn\'t use a day.'),
 (': Cast them with the buttons at the bottom during a Boss Raid (each is used up). There are 6: Lightning, Collapse, Bind, Curse Mist, Demon Lord\'s Rally and Silence. Get them from the wizard merchant, events and Boss Raid rewards. You can hold up to ${E.SPELL_CAP}.',
  ': Cast them with the buttons at the bottom during a Boss Raid (each is used up). Get them from the wizard merchant, events and Boss Raid rewards. You can hold up to ${E.SPELL_CAP}.'),
 ('(the marker\'s number is the stack count). Traps apply 2 stacks per hit (traps that hit many times apply 1 per hit), and monsters apply 1 per attack. Normally they stack up to <span class="lv">${E.STACK.cap}</span>. Place a monster with an <span class="lv">aura</span> (traits like "Toxic Stacker", or the Hydra, Phoenix, Grizzly and Witch) anywhere in the dungeon, and that ailment stacks up to <span class="lv">${E.STACK.aura}</span>.',
  '(the marker\'s number is the stack count), normally up to <span class="lv">${E.STACK.cap}</span>. Place a monster that lets an ailment "stack up to 6 across the dungeon" (the Hydra, Phoenix, Grizzly, Witch, or traits like "Toxic Stacker") anywhere, and it stacks up to <span class="lv">${E.STACK.aura}</span>.'),
 ('"4 rounds of Poison at once (more stacks, more damage)"', '"4 rounds of Poison damage at once"'),
 (' Rewards include Carpenter\'s Tools, War Chest, Growth Elixir, Bargain Find, Travel Kit, Weakening Talisman and Demon Lord\'s Spellbook.', ''),
 ('<li>Warriors have high HP. Thieves spot traps. Mages hit hard. Priests heal allies (from day 21). Archers, Paladins, Ninjas and Bards appear from days 11–51, and Merchants, Knights, Berserkers, Herbalists, Dancers, Monks, Sages, Sappers, Samurai and Seers from days 21–141, and Alchemists, Warders, Gladiators, Beast Tamers, Guardians, Hexers, Spellblades, Assassins, Shrine Maidens and Jesters from days 151–241 (see the list below). Boss Raids on days 110–190 are Demon Lord\'s Army units: Dark Knights and Dark Sorcerers leading human mercenaries.</li>',
  '<li>See the list below for each class and when it first appears. Boss Raids on days 110–190 are Demon Lord\'s Army units led by Dark Knights and Dark Sorcerers.</li>'),
 # ---- チュートリアル・ヒント ----
 ('場所によって見つかるものが違います。右上に「地図」とある場所は、商人から地図を買って行けるようになった場所です。', '場所によって見つかるものが違います。'),
 ('右上の×2で早送りできます（100日目を越えると×4も使えます）。', '右上の×2で早送りできます。'),
 ('商人は4種類。モンスター商人（卵）・罠商人（罠）・探索者（地図・転移石など）・魔具商人（大工道具・秘薬・呪符）。来る商人で品ぞろえが変わります。', '商人は4種類いて、来る商人によって品ぞろえが変わります。'),
 ('説明の得意：に書かれた相手と組むと「コンボ！」。', '説明の「得意」に書かれた相手と組むと「コンボ！」。'),
 ('まずは部屋カードから1枚選んで、建てる場所を決めると新しい部屋ができます。罠向き・モンスター向き・冒険者の邪魔をする部屋など、作戦に合わせて選んでくださいね。', 'まずは部屋カードを1枚選び、建てる場所を決めてください。新しい部屋ができます。'),
 ('ごほうびを1つ選んでください。罠の枠を増やしたり、育てたり、呪文を覚えたり。次の本番までの10日の作戦に合わせて選びましょう。', 'ごほうびを1つ選んでください。次の本番までの作戦に合わせて選びましょう。'),
 # ---- 商人の地図 ----
 ('が加わる（新しい探索先は地図でしか行けない）。', 'が加わる。'),
 ('（呪いの効き目はもうある）かわりに身代金を', 'もう弱らせてあるので、かわりに身代金をもらう'),
]
for a, b in R:
  c = s.count(a)
  if c == 0: print('MISS', a[:50])
  s = s.replace(a, b)
open(P, 'w', encoding='utf-8').write(s)

# ---- 2回目：タグつきの文 ----
s = open(P, encoding='utf-8').read()
R2 = [
 ('で早送りできます（100日目を越えると×4も使えます）。', 'で早送りできます。'),
 ('商人は<span class="lv">4種類</span>。モンスター商人（卵）・罠商人（罠）・探索者（地図・転移石など）・魔具商人（大工道具・秘薬・呪符）。来る商人で品ぞろえが変わります。', '商人は<span class="lv">4種類</span>いて、来る商人によって品ぞろえが変わります。'),
 ('説明の<span class="lv">得意：</span>に書かれた相手と組むと', '説明の<span class="lv">「得意」</span>に書かれた相手と組むと'),
 ('から1枚選んで、<span class="lv">建てる場所</span>を決めると新しい部屋ができます。罠向き・モンスター向き・冒険者の邪魔をする部屋など、作戦に合わせて選んでくださいね。', 'を1枚選び、<span class="lv">建てる場所</span>を決めてください。新しい部屋ができます。'),
 ('選んでください。罠の枠を増やしたり、育てたり、呪文を覚えたり。次の本番までの10日の作戦に合わせて選びましょう。', '選んでください。次の本番までの作戦に合わせて選びましょう。'),
]
for a, b in R2:
  c = s.count(a)
  if c == 0: print('MISS', a[:50])
  s = s.replace(a, b)
open(P, 'w', encoding='utf-8').write(s)

# ---- 3回目：表記ゆれと古い数 ----
s = open(P, encoding='utf-8').read()
R3 = [
 ('だれもクリア出来ませんでした！', 'だれもクリアできませんでした！'),
 ('だれもクリア出来なかった。', 'だれもクリアできなかった。'),
 ('部屋カードで部屋が1つ増えます。部屋カードは全部で34種類ですよ！', '部屋カードで部屋が1つ増えます！'),
 (' and your dungeon grows by one room. There are 34 kinds!', ' and your dungeon grows by one room!'),
 ('<p>3 Room Cards are drawn from a deck of 34. Pick one, choose where to build it (which position in the dungeon), and the room is made. You can reorder rooms anytime with ▲▼ in Arrange → Rooms (their traps and monsters move with them). Choose trap rooms, monster rooms or rooms that hinder adventurers to suit your strategy.</p>',
  '<p>3 Room Cards are drawn. Pick one and choose where to build it (which position in the dungeon). You can reorder rooms anytime with ▲▼ in Arrange → Rooms (their traps and monsters move with them).</p>'),
]
for a, b in R3:
  c = s.count(a)
  if c == 0: print('MISS', a[:50])
  s = s.replace(a, b)
open(P, 'w', encoding='utf-8').write(s)
