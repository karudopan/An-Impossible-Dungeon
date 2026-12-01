"""罠・モンスター・探索先の名簿（ここが唯一の元データ）。
探索先1つにつき ★5種・★★3種・★★★1種 を罠とモンスターそれぞれ。重複なし。
数値は「★1・1周目の場所」での基準値。ランクと場所の格で倍率がかかる。"""
import json, sys

R = {1: 1.0, 2: 1.25, 3: 1.55}      # ランク倍率
T = {1: 1.0, 2: 1.0, 3: 1.0}       # 場所の格による倍率はなし（同じ★なら同じ強さ）
W = {1: 10, 2: 3, 3: 0.4}         # 探索での出やすさ

# 探索先：id, 名前, 格, 解放周, 地図専用, 説明, お金(額,重み)
PLACES = [
    ('forest', '森', 1, 1, False, '木漏れ日の森。動物や植物の魔物が多い', None),
    ('mine', '廃坑', 1, 1, False, '掘り尽くされた鉱山。仕掛けの罠が眠っている', (40, 6)),
    ('cave', '洞窟', 1, 1, False, '暗く湿った洞窟。虫や地底の魔物がひそむ', (30, 5)),
    ('swamp', '沼地', 1, 1, False, '霧の立ちこめる沼。毒と足止めの宝庫', None),
    ('grave', '墓地', 2, 2, False, '月夜の墓地。アンデッドと呪いの罠', None),
    ('castle', '古城', 2, 2, False, '主を失った古城。仕掛けと魔法生物', (80, 6)),
    ('volcano', '火山', 3, 3, False, '煮えたぎる火山。炎の魔物と罠', (120, 6)),
    ('witchwood', '魔女の森', 3, 3, False, '魔女が住む森。眠りと呪いの魔法', None),
    ('ruins', '古代遺跡', 3, 99, True, '砂に埋もれた遺跡。古代の兵器が残る', (100, 6)),
    ('dragonnest', '竜の巣', 3, 99, True, '竜が眠る山頂の巣。強力な竜族', (150, 6)),
]

# モンスター：id, 名前, ランク, HP, 攻撃, 狙い, 特性
M = {}
def mon(place, rank, id, name, hp, atk, ai='random', **fl):
    M[id] = dict(place=place, rank=rank, name=name, hp=hp, atk=atk, ai=ai, **fl)

# ---- 森 ----
mon('forest', 1, 'slime', 'スライム', 45, 7, sticky=1)
mon('forest', 1, 'goblin', 'ゴブリン', 32, 10, 'thief', vs='thief')
mon('forest', 1, 'wolf', 'オオカミ', 36, 12, 'weakest', execute=0.25)
mon('forest', 1, 'bat', 'コウモリ', 22, 6, 'back', hits=2, fly=1)
mon('forest', 1, 'kinoko', 'キノコン', 34, 7, miasma=1)
mon('forest', 2, 'mandrake', 'マンドラゴラ', 28, 6, scream=1)
mon('forest', 2, 'grizzly', 'グリズリー', 60, 13, berserk=1, crit=0.15)
mon('forest', 2, 'hornet', 'キラービー', 24, 6, hits=2, poisonAtk=1, fly=1)
mon('forest', 3, 'treant', 'トレント', 70, 9, regen=0.12, trapper=0.3)
# ---- 廃坑 ----
mon('mine', 1, 'rat', '大ネズミ', 26, 8, 'weakest', armorbreak=1)
mon('mine', 1, 'mole', 'モグラ', 34, 9, 'back', surprise=1)
mon('mine', 1, 'kobold', 'コボルト', 32, 10, 'back', trapper=0.2)
mon('mine', 1, 'orecrab', '鉱石ガニ', 40, 8, armor=0.3, thorns=0.3)
mon('mine', 1, 'rockslime', '岩スライム', 50, 6, armor=0.2, grit=1)
mon('mine', 2, 'minerghost', '坑夫の亡霊', 34, 11, 'priest', evade=0.25, fly=1)
mon('mine', 2, 'cartmimic', 'トロッコミミック', 50, 9, surprise=1, stealth=1)
mon('mine', 2, 'rockworm', 'ロックワーム', 55, 7, 'all', stare=1)
mon('mine', 3, 'crystalgolem', 'クリスタルゴーレム', 80, 14, slow=1, armor=0.4, thorns=0.3)
# ---- 洞窟 ----
mon('cave', 1, 'spider', '大グモ', 34, 8, poisonAtk=1, sticky=1)
mon('cave', 1, 'slug', '大ナメクジ', 50, 6, weakAtk=1, regen=0.08)
mon('cave', 1, 'lizardman', 'リザードマン', 38, 10, 'front', guard=1)
mon('cave', 1, 'glowmoth', 'ヒカリガ', 24, 7, evade=0.3, lullaby=1, fly=1)
mon('cave', 1, 'cavefrog', 'ケイブフロッグ', 32, 9, 'mage', vs='mage')
mon('cave', 2, 'orc', 'オーク', 60, 14, frenzy=1, intimidate=0.15)
mon('cave', 2, 'eye', 'イビルアイ', 30, 12, 'back', stare=1, fly=1)
mon('cave', 2, 'troll', 'トロル', 70, 11, regen=0.15, grit=1)
mon('cave', 3, 'basilisk', 'バジリスク', 60, 10, 'all', weakAtk=1, stare=1)
# ---- 沼地 ----
mon('swamp', 1, 'zombie', 'ゾンビ', 40, 9, revive=1)
mon('swamp', 1, 'leech', '大ヒル', 30, 8, 'weakest', drain=1)
mon('swamp', 1, 'mosquito', '吸血ブヨ', 20, 5, hits=2, drain=1, fly=1)
mon('swamp', 1, 'mudman', 'マッドマン', 50, 7, regen=0.08, guard=1)
mon('swamp', 1, 'poisonslime', '毒スライム', 38, 6, poisonAtk=1, explode=1)
mon('swamp', 2, 'croc', '人食いワニ', 55, 13, surprise=1, execute=0.3)
mon('swamp', 2, 'wisp', 'ウィルオウィスプ', 28, 8, 'all', evade=0.3, fly=1, fire=1)
mon('swamp', 2, 'swampsnake', '沼の大蛇', 40, 10, 'weakest', poisonAtk=1)
mon('swamp', 3, 'hydra', 'ヒドラ', 65, 8, hits=3, poisonAtk=1, regen=0.08)
# ---- 墓地 ----
mon('grave', 1, 'skeleton', 'スケルトン', 55, 8, 'front', grit=1)
mon('grave', 1, 'ghost', 'ゴースト', 34, 11, 'priest', vs='priest', fly=1)
mon('grave', 1, 'ghoul', 'グール', 38, 9, weakAtk=1, berserk=1)
mon('grave', 1, 'crow', '墓場ガラス', 22, 6, 'weakest', hits=2, fly=1)
mon('grave', 1, 'skelarcher', '骨の弓兵', 30, 11, 'back', crit=0.2)
mon('grave', 2, 'vampire', 'ヴァンパイア', 45, 10, drain=1, intimidate=0.2)
mon('grave', 2, 'mummy', 'マミー', 55, 9, revive=1, weakAtk=1)
mon('grave', 2, 'banshee', 'バンシー', 30, 7, scream=1, weakAtk=1, fly=1)
mon('grave', 3, 'lich', 'リッチ', 50, 9, 'all', revive=1, miasma=1)
# ---- 古城 ----
mon('castle', 1, 'livingarmor', 'リビングアーマー', 50, 8, armor=0.3, guard=1)
mon('castle', 1, 'imp', 'インプ', 24, 8, 'mage', evade=0.25, fly=1)
mon('castle', 1, 'cursedoll', '呪い人形', 28, 6, weakAtk=1, thorns=0.4)
mon('castle', 1, 'candleghost', '燭台おばけ', 30, 8, 'all', stealth=1, fire=1)
mon('castle', 1, 'jester', '道化師', 32, 9, 'thief', surprise=1)
mon('castle', 2, 'mimic', 'ミミック', 55, 9, surprise=1, crit=0.2)
mon('castle', 2, 'golem', 'ゴーレム', 80, 13, slow=1, armor=0.25, grit=1)
mon('castle', 2, 'gargoyle', 'ガーゴイル', 45, 9, 'back', armor=0.5, fly=1)
mon('castle', 3, 'darkknight', '暗黒騎士', 60, 12, hits=2, armor=0.3, armorbreak=1)
# ---- 火山 ----
mon('volcano', 1, 'salamander', 'サラマンダー', 45, 7, 'all', fire=1)
mon('volcano', 1, 'magma', 'マグマスライム', 38, 8, explode=1, thorns=0.3)
mon('volcano', 1, 'hellhound', 'ヘルハウンド', 36, 11, 'weakest', opener=1)
mon('volcano', 1, 'ashbird', '灰かぶり鳥', 22, 6, hits=2, grit=1, fly=1)
mon('volcano', 1, 'lavaturtle', 'ヨウガンガメ', 55, 7, armor=0.35, mend=1)
mon('volcano', 2, 'ifrit', 'イフリート', 40, 8, 'all', frenzy=1, fire=1, fly=1)
mon('volcano', 2, 'lavagolem', '溶岩ゴーレム', 70, 12, slow=1, explode=1)
mon('volcano', 2, 'firedrake', 'ファイアドレイク', 50, 11, breath=1, opener=1)
mon('volcano', 3, 'phoenix', 'フェニックス', 45, 9, 'all', revive=1, mend=1, fire=1, fly=1)
# ---- 魔女の森 ----
mon('witchwood', 1, 'blackcat', '黒猫', 26, 8, evade=0.3, crit=0.2)
mon('witchwood', 1, 'pumpkin', 'カボチャおばけ', 32, 7, explode=1, surprise=1)
mon('witchwood', 1, 'owl', '使い魔フクロウ', 26, 10, 'back', execute=0.25, fly=1)
mon('witchwood', 1, 'broom', '空飛ぶほうき', 22, 6, 'thief', hits=2, fly=1)
mon('witchwood', 1, 'cauldron', '魔女の大鍋', 44, 6, 'all', poisonAtk=1)
mon('witchwood', 2, 'witch', 'ウィッチ', 34, 7, 'all', weakAtk=1, cheer=0.25)
mon('witchwood', 2, 'shadow', 'シャドウ', 34, 11, evade=0.3, surprise=1, fly=1)
mon('witchwood', 2, 'dryad', 'ドリアード', 40, 8, 'all', regen=0.1)
mon('witchwood', 3, 'nightmare', 'ナイトメア', 50, 10, 'all', evade=0.3, lullaby=1)
# ---- 古代遺跡 ----
mon('ruins', 1, 'stonesoldier', '石の兵士', 48, 8, 'front', armor=0.3)
mon('ruins', 1, 'scarab', 'スカラベ', 24, 6, hits=2, armor=0.2)
mon('ruins', 1, 'mummycat', 'ミイラ猫', 28, 8, 'priest', weakAtk=1)
mon('ruins', 1, 'sandsnake', '砂ヘビ', 30, 8, poisonAtk=1, surprise=1)
mon('ruins', 1, 'guardianorb', '守護の宝珠', 30, 11, evade=0.2, trapper=0.3, fly=1)
mon('ruins', 2, 'sphinx', 'スフィンクス', 45, 8, 'all', intimidate=0.2)
mon('ruins', 2, 'ancientweapon', '古代兵器', 70, 14, slow=1, armor=0.3, opener=1)
mon('ruins', 2, 'pharaoh', 'ファラオの亡霊', 40, 10, 'priest', drain=1, fly=1)
mon('ruins', 3, 'titan', 'タイタン', 85, 15, slow=1, armor=0.4, scream=1)
# ---- 竜の巣 ----
mon('dragonnest', 1, 'dragon', 'ドラゴンパピー', 45, 9, breath=1)
mon('dragonnest', 1, 'dragonegg', '竜の卵', 50, 5, armor=0.35, mend=1, cheer=0.2)
mon('dragonnest', 1, 'dragonfly', 'オニヤンマ', 22, 6, hits=2, evade=0.2, fly=1)
mon('dragonnest', 1, 'dragonewt', '竜人兵', 38, 10, 'warrior', vs='warrior')
mon('dragonnest', 1, 'gemlizard', '宝石トカゲ', 28, 8, evade=0.3, cheer=0.2)
mon('dragonnest', 2, 'wyvern', 'ワイバーン', 38, 7, 'back', poisonAtk=1, fly=1)
mon('dragonnest', 2, 'earthdragon', 'アースドラゴン', 70, 10, armor=0.3, breath=1)
mon('dragonnest', 2, 'dragonzombie', 'ドラゴンゾンビ', 55, 11, revive=1, breath=1)
mon('dragonnest', 3, 'dragonking', '竜王', 75, 14, breath=1, armor=0.3, intimidate=0.2)

# 罠：id, 名前, ランク, 狙い, 基本, 伸び, 演出の型, 特性
TR = {}
def trap(place, rank, id, name, target, base, grow, vis, **fl):
    TR[id] = dict(place=place, rank=rank, name=name, target=target, base=base, grow=grow, vis=vis, **fl)

# ---- 森 ----
trap('forest', 1, 'thorn', 'イバラの茂み', 'all', 7, 4, 'spike', wounded=1)
trap('forest', 1, 'log', '丸太落とし', 'one', 20, 11, 'rock', fresh=1)
trap('forest', 1, 'beehive', 'ハチの巣', 'multi', 4, 2, 'poison', shots=3, poison=1)
trap('forest', 1, 'snare', 'くくり罠', 'front', 10, 6, 'vine', stuck=1)
trap('forest', 1, 'acorn', 'どんぐり落とし', 'back2', 9, 5, 'arrow')
trap('forest', 2, 'sleepshroom', '眠りダケ', 'priest', 3, 2, 'flower', sleep=1)
trap('forest', 2, 'fallentree', '倒れる大木', 'front2', 14, 8, 'rock', stuck=1)
trap('forest', 2, 'whipvine', 'ムチヅタ', 'back', 12, 7, 'vine', weaken=1)
trap('forest', 3, 'oldroot', '大樹の根', 'all', 8, 5, 'vine', stuck=1, crowd=1)
# ---- 廃坑 ----
trap('mine', 1, 'spike', 'トゲ床', 'all', 8, 5, 'spike')
trap('mine', 1, 'rock', '落石', 'one', 22, 12, 'rock')
trap('mine', 1, 'arrow', '矢の罠', 'multi', 7, 4, 'arrow', shots=3)
trap('mine', 1, 'minecart', '暴走トロッコ', 'front2', 13, 7, 'saw', fresh=1)
trap('mine', 1, 'torchtrap', '松明の罠', 'front', 9, 5, 'fire', poison=1)
trap('mine', 2, 'pit', '落とし穴', 'one', 16, 9, 'pit', execute=0.3)
trap('mine', 2, 'saw', '回転ノコギリ', 'back', 24, 12, 'saw')
trap('mine', 2, 'barrel', '爆発樽', 'all', 12, 7, 'barrel', crowd=1)
trap('mine', 3, 'cavein', '大落盤', 'all', 12, 7, 'rock', crowd=1, vuln=1)
# ---- 洞窟 ----
trap('cave', 1, 'icicle', 'つらら', 'one', 18, 10, 'rock', freeze=1)
trap('cave', 1, 'stalag', '石筍の槍', 'front', 24, 12, 'spike')
trap('cave', 1, 'batswarm', 'コウモリの群れ', 'multi', 5, 3, 'arrow', shots=4)
trap('cave', 1, 'cobweb', 'クモの巣', 'all', 3, 2, 'glue', stuck=1)
trap('cave', 1, 'moss', 'すべる苔', 'all', 4, 2, 'glue', weaken=1)
trap('cave', 2, 'blade', '振り子の刃', 'front', 26, 13, 'blade', fresh=1)
trap('cave', 2, 'spikewall', '針の壁', 'front2', 14, 8, 'spikewall')
trap('cave', 2, 'darkness', '暗闇の罠', 'all', 5, 3, 'curse', weaken=1, undetectable=1)
trap('cave', 3, 'gpendulum', '大振り子', 'front2', 20, 11, 'blade', wounded=1)
# ---- 沼地 ----
trap('swamp', 1, 'glue', '粘着床', 'weakest', 6, 3, 'glue', stuck=1)
trap('swamp', 1, 'quicksand', '底なし沼', 'back', 14, 8, 'pit', execute=0.25)
trap('swamp', 1, 'swampgas', '沼ガス', 'all', 4, 2, 'poison', poison=1)
trap('swamp', 1, 'blowdart', '吹き矢', 'mage', 12, 7, 'arrow', poison=1)
trap('swamp', 1, 'leechpond', 'ヒルの池', 'weakest', 11, 6, 'pit', weaken=1)
trap('swamp', 2, 'flower', '眠りの花', 'one', 2, 1, 'flower', sleep=1)
trap('swamp', 2, 'vine', '吸血の蔦', 'strongest', 14, 8, 'vine', weaken=1)
trap('swamp', 2, 'acid', '酸の雨', 'all', 5, 3, 'acid', vuln=1)
trap('swamp', 3, 'toxicfog', '猛毒の霧', 'all', 6, 3, 'poison', poison=1, vuln=1)
# ---- 墓地 ----
trap('grave', 1, 'curse', '呪いの罠', 'all', 8, 5, 'curse', undetectable=1)
trap('grave', 1, 'poison', '毒ガス', 'back2', 6, 3, 'poison', poison=1)
trap('grave', 1, 'gravehand', '墓穴の手', 'back', 12, 7, 'vine', stuck=1)
trap('grave', 1, 'coffin', '人食い棺桶', 'one', 22, 12, 'tchest', undetectable=1)
trap('grave', 1, 'onibi', '鬼火', 'multi', 6, 3, 'arrow', shots=3, undetectable=1)
trap('grave', 2, 'mirror', '呪いの鏡', 'all', 10, 3, 'mirror', percent=1)
trap('grave', 2, 'scythe', '死神の鎌', 'weakest', 16, 9, 'blade', execute=0.3)
trap('grave', 2, 'bell', '怨念の鐘', 'all', 5, 3, 'curse', weaken=1, healcut=1)
trap('grave', 3, 'hellgate', '冥府の門', 'all', 12, 3, 'mirror', percent=1, undetectable=1)
# ---- 古城 ----
trap('castle', 1, 'ice', '氷の罠', 'all', 5, 3, 'ice', freeze=1)
trap('castle', 1, 'portcullis', '落とし格子', 'back2', 11, 6, 'blade', stuck=1)
trap('castle', 1, 'spearwall', '槍の壁', 'warrior', 24, 12, 'spikewall')
trap('castle', 1, 'chandelier', 'シャンデリア', 'all', 7, 4, 'rock', fresh=1)
trap('castle', 1, 'crossbow', '仕掛けボウガン', 'multi', 9, 5, 'arrow', shots=2, wounded=1)
trap('castle', 2, 'bolt', '雷の罠', 'strongest', 24, 13, 'bolt')
trap('castle', 2, 'tchest', '罠の宝箱', 'thief', 30, 15, 'tchest', undetectable=1)
trap('castle', 2, 'cannon', '大砲', 'strongest', 22, 12, 'barrel', vuln=1)
trap('castle', 3, 'guillotine', '断頭台', 'front', 22, 12, 'blade', execute=0.4)
# ---- 火山 ----
trap('volcano', 1, 'fire', '火炎罠', 'all', 9, 5, 'fire', deep=1)
trap('volcano', 1, 'lavapool', '溶岩だまり', 'strongest', 18, 10, 'pit', poison=1)
trap('volcano', 1, 'volcbomb', '火山弾', 'multi', 7, 4, 'rock', shots=3, vuln=1)
trap('volcano', 1, 'steam', '蒸気の噴出口', 'front2', 8, 5, 'poison', weaken=1)
trap('volcano', 1, 'hotfloor', '灼熱の床', 'all', 7, 4, 'spike', entry=1)
trap('volcano', 2, 'eruption', '噴火口', 'all', 11, 6, 'fire', lone=1)
trap('volcano', 2, 'firepillar', '炎の柱', 'front2', 14, 8, 'fire', poison=1)
trap('volcano', 2, 'magmarain', 'マグマの雨', 'all', 6, 3, 'acid', vuln=1, wounded=1)
trap('volcano', 3, 'furnace', '業火の炉', 'all', 10, 6, 'fire', weaken=1, deep=1)
# ---- 魔女の森 ----
trap('witchwood', 1, 'magiccircle', '魔法陣', 'all', 6, 4, 'curse', healcut=1)
trap('witchwood', 1, 'poisonapple', '毒リンゴ', 'one', 10, 6, 'flower', poison=1)
trap('witchwood', 1, 'lostfog', '迷いの霧', 'all', 4, 2, 'poison', weaken=1, entry=1)
trap('witchwood', 1, 'pumpkinbomb', 'カボチャ爆弾', 'multi', 7, 4, 'barrel', shots=3, fresh=1)
trap('witchwood', 1, 'stardust', '星くずの罠', 'multi', 5, 3, 'arrow', shots=4, healcut=1)
trap('witchwood', 2, 'incense', '眠りの香', 'one', 4, 2, 'flower', sleep=1, undetectable=1)
trap('witchwood', 2, 'thundercloud', '雷雲の魔法', 'strongest', 22, 12, 'bolt', fresh=1)
trap('witchwood', 2, 'shadowhand', '影の手', 'priest', 14, 8, 'vine', execute=0.3)
trap('witchwood', 3, 'grandcurse', '大魔女の呪い', 'all', 12, 3, 'mirror', percent=1, weaken=1)
# ---- 古代遺跡 ----
trap('ruins', 1, 'stonearrow', '石の矢', 'multi', 7, 4, 'arrow', shots=3, lone=1)
trap('ruins', 1, 'sandpit', '流砂の穴', 'back2', 10, 6, 'pit', execute=0.25)
trap('ruins', 1, 'boulder', '転がる石球', 'front2', 13, 7, 'saw', crowd=1)
trap('ruins', 1, 'tablet', '呪いの石板', 'all', 6, 4, 'curse', undetectable=1, healcut=1)
trap('ruins', 1, 'scarabnest', '虫の巣穴', 'all', 4, 2, 'poison', poison=1, entry=1)
trap('ruins', 2, 'laser', '光線の罠', 'strongest', 18, 4, 'bolt', percent=1)
trap('ruins', 2, 'bladecorridor', '刃の回廊', 'front2', 14, 8, 'saw', deep=1)
trap('ruins', 2, 'crushceiling', '吊り天井', 'all', 11, 6, 'rock', fresh=1, crowd=1)
trap('ruins', 3, 'ancienteye', '古代兵器の眼', 'all', 11, 6, 'bolt', undetectable=1, lone=1)
# ---- 竜の巣 ----
trap('dragonnest', 1, 'scalefloor', '竜鱗の床', 'front2', 10, 6, 'spike', vuln=1)
trap('dragonnest', 1, 'bonestake', '竜骨の杭', 'front', 22, 12, 'spike', wounded=1)
trap('dragonnest', 1, 'gempile', '宝石の山', 'thief', 22, 12, 'tchest', stuck=1)
trap('dragonnest', 1, 'breathvent', '火竜の吐息口', 'all', 6, 4, 'fire', poison=1, lone=1)
trap('dragonnest', 1, 'scalearrow', '竜鱗の矢', 'multi', 7, 4, 'arrow', shots=3, deep=1)
trap('dragonnest', 2, 'dragontail', '竜の尾', 'back2', 15, 8, 'blade', wounded=1)
trap('dragonnest', 2, 'goldslide', '金貨の雪崩', 'all', 8, 5, 'rock', stuck=1, entry=1)
trap('dragonnest', 2, 'roar', '竜の咆哮', 'all', 6, 3, 'curse', weaken=1, freeze=1)
trap('dragonnest', 3, 'kingflame', '竜王の炎', 'all', 12, 7, 'fire', crowd=1, deep=1)

# ---- 検証 ----
for pid, *_ in PLACES:
    for kind, D in (('mon', M), ('trap', TR)):
        cnt = [sum(1 for v in D.values() if v['place'] == pid and v['rank'] == r) for r in (1, 2, 3)]
        assert cnt == [5, 3, 1], (pid, kind, cnt)
assert len(M) == 90 and len(TR) == 90

# ---- 説明文 ----
AI = {'random': '', 'thief': '盗賊を優先して狙う', 'weakest': 'HPが一番低い相手を狙う', 'priest': '僧侶を優先して狙う',
      'back': '最後尾の相手を狙う', 'all': '全員を同時に攻撃する', 'front': '先頭の相手を狙う', 'mage': '魔法使いを優先して狙う',
      'warrior': '戦士・勇者を優先して狙う'}
CLS = {'thief': '盗賊', 'priest': '僧侶', 'mage': '魔法使い', 'warrior': '戦士'}
def mdesc(m):
    p = [AI[m['ai']]] if AI[m['ai']] else []
    if m.get('hits'): p.append(f"1ターンに{m['hits']}回攻撃する")
    if m.get('surprise'): p.append('最初の一撃は3倍の不意打ち')
    if m.get('slow'): p.append('2ターンに1回だけ攻撃')
    if m.get('scream'): p.append('出会った瞬間の叫び声で全員にダメージ')
    if m.get('drain'): p.append('与えたダメージの半分を回復')
    if m.get('poisonAtk'): p.append('攻撃で毒を与える')
    if m.get('weakAtk'): p.append('攻撃した相手の攻撃力を下げる')
    if m.get('breath'): p.append('3ターンごとに全員へ炎の息')
    if m.get('evade'): p.append(f"{round(m['evade'] * 10)}割の確率で反撃をかわす")
    if m.get('armor'): p.append('受けるダメージが半分' if m['armor'] >= 0.5 else f"受けるダメージを{round(m['armor'] * 10)}割減らす")
    if m.get('revive'): p.append('倒されても1度だけ起き上がる')
    if m.get('explode'): p.append('倒されると爆発して全員にダメージ')
    if m.get('regen'): p.append('毎ターンHPが回復する')
    if m.get('vs'): p.append(f"{CLS[m['vs']]}へのダメージ1.5倍")
    if m.get('crit'): p.append(f"{round(m['crit'] * 100)}%で会心（ダメージ2倍）")
    if m.get('berserk'): p.append('HPが半分を切ると攻撃1.6倍')
    if m.get('frenzy'): p.append('ターンごとに攻撃+15%')
    if m.get('opener'): p.append('最初のターンの攻撃2倍')
    if m.get('guard'): p.append('最初の反撃のダメージ半分')
    if m.get('thorns'): p.append(f"受けた反撃の{round(m['thorns'] * 100)}%を先頭に返す")
    if m.get('grit'): p.append('倒れるダメージを1度だけHP1で耐える')
    if m.get('mend'): p.append('HPが半分を切ると1度だけ40%回復')
    if m.get('intimidate'): p.append(f"この部屋の冒険者の攻撃-{round(m['intimidate'] * 100)}%")
    if m.get('stare'): p.append('冒険者の最初の反撃を封じる')
    if m.get('lullaby'): p.append('出会った瞬間、1人を眠らせる')
    if m.get('miasma'): p.append('出会った瞬間、全員を毒にする')
    if m.get('trapper'): p.append(f"この部屋の罠のダメージ+{round(m['trapper'] * 100)}%")
    if m.get('stealth'): p.append('この部屋の罠が見破られない')
    if m.get('cheer'): p.append(f"次の部屋のモンスターの攻撃+{round(m['cheer'] * 100)}%")
    if m.get('sticky'): p.append('冒険者を足止め（最初の攻撃+1回）')
    if m.get('armorbreak'): p.append('攻撃した相手は以後のダメージが増える')
    if m.get('execute'): p.append(f"HPが{round(m['execute'] * 100)}%以下の相手にとどめ")
    if not p: p.append('打たれ強い' if m['hp'] >= 45 else '一撃が重い' if m['atk'] >= 11 else '平均的な強さ')
    return '。'.join(p)
TG = {'all': '全員に', 'one': 'ランダムな1人に', 'strongest': 'HPが一番高い1人に', 'weakest': 'HPが一番低い1人に',
      'front': '先頭の1人に', 'back': '最後尾の1人に', 'front2': '前の2人に', 'back2': '後ろの2人に', 'thief': '盗賊を優先して',
      'mage': '魔法使いを優先して', 'priest': '僧侶を優先して', 'warrior': '戦士・勇者を優先して'}
def tdesc(t):
    if t['target'] == 'multi':
        head = f"ランダムな相手に{t['shots']}回ダメージ" if t['shots'] > 1 else 'ランダムな1人にダメージ'
    elif t.get('percent'):
        head = ('HPが一番高い1人から' if t['target'] == 'strongest' else '全員から') + '最大HPの一定割合を奪う'
    else:
        big = t['target'] not in ('all', 'front2', 'back2') and t['base'] >= 16
        head = TG[t['target']] + ('大ダメージ' if big else 'ダメージ')
    p = [head]
    if t.get('poison'): p.append('毒にする（部屋を進むたびにダメージ）')
    if t.get('freeze'): p.append('この部屋での最初の反撃を封じる')
    if t.get('stuck'): p.append('足止めし、この部屋のモンスターの最初の攻撃を1回増やす')
    if t.get('sleep'): p.append('眠らせて、この部屋と次の部屋で戦えなくする（眠っている間は受けるダメージ1.3倍）')
    if t.get('weaken'): p.append('攻撃力を下げる')
    if t.get('vuln'): p.append('以後モンスターから受けるダメージが増える')
    if t.get('execute'): p.append('弱った相手にはとどめを刺す')
    if t.get('wounded'): p.append('HPが半分以下の相手に1.6倍')
    if t.get('fresh'): p.append('無傷の相手に1.6倍')
    if t.get('crowd'): p.append('冒険者が多いほど強い')
    if t.get('lone'): p.append('冒険者が2人以下なら1.8倍')
    if t.get('entry'): p.append('入口に近い部屋ほど強い')
    if t.get('deep'): p.append('奥の部屋ほど強い')
    if t.get('healcut'): p.append('以後、僧侶の回復が大きく減る')
    if t.get('undetectable'): p.append('盗賊に見破られない')
    return '。'.join(p)

def mgood(m):
    g = []
    ai = m['ai']
    if ai == 'all' or m.get('scream') or m.get('miasma') or m.get('explode') or m.get('breath'): g.append('大人数')
    if ai in CLS: g.append(CLS[ai] + 'がいるとき')
    if ai in ('weakest',) or m.get('execute'): g.append('弱った相手のとどめ')
    if ai == 'back': g.append('後ろの魔法使い・僧侶')
    if ai == 'front' or m.get('guard') or m.get('armor', 0) >= 0.3 or m.get('grit'): g.append('攻撃の強い相手')
    if m.get('regen') or m.get('frenzy') or m.get('revive') or m.get('mend') or m.get('drain'): g.append('長い戦い')
    if m.get('surprise') or m.get('opener') or m.get('scream'): g.append('最初の一撃')
    if m.get('evade') or m.get('thorns'): g.append('大人数の反撃')
    if m.get('hits'): g.append('HPの低い相手が多いとき')
    if m.get('poisonAtk') or m.get('weakAtk') or m.get('armorbreak') or m.get('cheer'): g.append('奥の部屋の手助け')
    if m.get('trapper') or m.get('stealth') or m.get('sticky') or m.get('stare') or m.get('lullaby') or m.get('intimidate'): g.append('罠・仲間と組む')
    if m.get('berserk') or m.get('crit'): g.append('一発逆転')
    if m.get('slow'): g.append('強敵（一撃が重い）')
    out = []
    for x in g:
        if x not in out: out.append(x)
    return '・'.join(out[:2]) if out else '安定'

def tgood(t):
    g = []
    tg = t['target']
    if tg == 'all' or t.get('crowd'): g.append('大人数')
    if t.get('lone') or tg in ('one', 'front', 'strongest') and not t.get('crowd'): g.append('少人数')
    if tg in ('thief', 'mage', 'priest', 'warrior'): g.append({'thief': '盗賊', 'mage': '魔法使い', 'priest': '僧侶', 'warrior': '戦士・勇者'}[tg] + 'がいるとき')
    if tg in ('back', 'back2'): g.append('後ろの魔法使い・僧侶')
    if tg in ('front', 'front2'): g.append('先頭の戦士')
    if t.get('percent') or tg == 'strongest': g.append('HPの高い強敵')
    if t.get('wounded') or t.get('execute') or tg == 'weakest': g.append('弱った相手のとどめ')
    if t.get('fresh'): g.append('最初の罠')
    if t.get('entry'): g.append('入口の部屋')
    if t.get('deep'): g.append('奥の部屋')
    if t.get('healcut'): g.append('僧侶がいるとき')
    if t.get('stuck') or t.get('freeze') or t.get('sleep') or t.get('vuln') or t.get('weaken'): g.append('モンスターと組む')
    if t.get('poison'): g.append('部屋が多いとき')
    if t.get('undetectable'): g.append('盗賊がいるとき')
    out = []
    for x in g:
        if x not in out: out.append(x)
    return '・'.join(out[:2]) if out else '安定'

import os
BAL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bal.json'))) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bal.json')) else {'mon': {}, 'trap': {}}
ptier = {p[0]: p[2] for p in PLACES}
def js(v):
    return json.dumps(v, ensure_ascii=False)
out = []
out.append('  const RANK_MUL = ' + js(R) + ', TIER_MUL = ' + js(T) + ';')
out.append('  const TRAPS = {')
for id, t in TR.items():
    k = R[t['rank']] * T[ptier[t['place']]]
    d = dict(name=t['name'], ch=t['name'][0], desc=tdesc(t) + '（得意：' + tgood(t) + '）', rank=t['rank'], place=t['place'], target=t['target'], vis=t['vis'])
    b = BAL['trap'].get(id, 1.0)
    if t.get('percent'):
        d['base'] = max(1, round(t['base'] * (1 + 0.4 * (k - 1)) * b, 1)); d['grow'] = max(0.3, round(t['grow'] * b, 1))
    else:
        d['base'] = max(1, round(t['base'] * k * b, 1)); d['grow'] = max(0.3, round(t['grow'] * k * b, 1))
    for f in ('shots', 'poison', 'freeze', 'stuck', 'sleep', 'weaken', 'vuln', 'execute', 'undetectable', 'percent', 'wounded', 'fresh', 'crowd', 'lone', 'entry', 'deep', 'healcut'):
        if t.get(f): d[f] = t[f] if f in ('shots', 'execute') else True
    if t.get('execute'): d['execute'] = round(min(0.5, max(0.05, t['execute'] * b)), 2)
    out.append(f'    {id}: {js(d)},')
out.append('  };')
out.append('  const MONSTERS = {')
for id, m in M.items():
    k = R[m['rank']] * T[ptier[m['place']]]
    b = BAL['mon'].get(id, 1.0)
    d = dict(name=m['name'], ch=m['name'][0], desc=mdesc(m) + '（得意：' + mgood(m) + '）', rank=m['rank'], place=m['place'], hp=max(1, round(m['hp'] * k * b, 1)), atk=max(1, round(m['atk'] * k * b, 1)), ai=m['ai'])
    for f in ('hits', 'surprise', 'slow', 'scream', 'drain', 'poisonAtk', 'evade', 'revive', 'explode', 'regen', 'armor', 'weakAtk', 'breath', 'fly', 'fire',
              'vs', 'crit', 'berserk', 'frenzy', 'opener', 'guard', 'thorns', 'grit', 'mend', 'intimidate', 'stare', 'lullaby', 'miasma', 'trapper', 'stealth', 'cheer', 'sticky', 'armorbreak', 'execute'):
        if m.get(f): d[f] = m[f] if f in ('hits', 'evade', 'regen', 'armor', 'vs', 'crit', 'thorns', 'intimidate', 'trapper', 'cheer', 'execute') else True
    out.append(f'    {id}: {js(d)},')
out.append('  };')
out.append('  const PLACES = [')
for pid, name, tier, unlock, mp, desc, gold in PLACES:
    table = []
    for kind, D in (('trap', TR), ('mon', M)):
        for id, v in D.items():
            if v['place'] == pid: table.append([kind, id, W[v['rank']]])
    if gold: table.append(['gold', gold[0], gold[1]])
    d = dict(id=pid, name=name, desc=desc, tier=tier, unlock=unlock, table=table)
    if mp: d['map'] = True
    out.append(f'    {js(d)},')
out.append('  ];')
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
print('ok', len(M), len(TR))
