for k, kw, old, new in [('venom','poison',40,50),('powder','burn',45,55),('barbs','bleed',40,50),('hexmark','weaken',10,20),('acid','vuln',30,40),('frost','chill',25,35),('dust','sleep',55,65)]:
    setk(k, "{ %s: true, dmgUp: -%s }" % (kw, new/100), f'Damage -{old}%.', f'Damage -{new}%.', f'ダメージ-{old}%', f'ダメージ-{new}%')
setk('hidden', '{ undetectable: true, dmgUp: -0.5 }', 'Damage -45%.', 'Damage -50%.', 'ダメージ-45%', 'ダメージ-50%')
for k, f, old, new in [('ptooth','poisonAtk',35,40),('fclaw','burnAtk',25,30),('bclaw','bleedAtk',35,40),('cclaw','weakAtk',25,30),('ifang','chillAtk',20,25)]:
    setk(k, "{ set: { %s: true }, atk: -%s }" % (f, new/100), f'Attack -{old}%.', f'Attack -{new}%.', f'攻撃-{old}%', f'攻撃-{new}%')
setk('crush', '{ armorbreak: true, atk: -0.3 }', 'Attack -25%.', 'Attack -30%.', '攻撃-25%', '攻撃-30%')
