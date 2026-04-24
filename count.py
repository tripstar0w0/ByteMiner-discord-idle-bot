import config as co
import get

#各式運算 | 避免改SQL麻煩

def add_orbs(user, amount : int):
    user["orbs"] += amount

def spend_orbs(user, amount : int):
    user["orbs"] -= amount

def upgrade_pickaxe(user, amount : int):
    user["pickaxe_level"] += amount

def upgrade_backpack(user, amount : int):
    user["backpack_level"] += amount

def sell(user, mineral : str, amount : int):
    user["minerals"][mineral] -= amount

#升級花費統整 | 未完工:多等級提升cost計算

def pickaxe_upgrade_cost(level : int, base = co.pickaxe_base, growth = co.pickaxe_growth, linear = co.pickaxe_linear):
    cost = int(base * (growth ** level) + level * linear)
    return cost

def backpack_upgrade_cost(level : int, base = co.backpack_base, growth = co.backpack_growth, linear = co.backpack_linear):
    cost = int(base * (growth ** level) + level * linear)
    return cost

def pickaxe_mulit_upgrade_cost(level : int, up_level : int ,base = co.pickaxe_base, growth = co.pickaxe_growth, linear = co.pickaxe_linear):
    if growth == 1:
        geo_sum = base * up_level
    else:
        geo_sum = (base * (growth ** level) * (growth ** up_level) - 1) / (growth - 1)
    
    ari_sum = linear * (up_level * (2 * level + level - 1)) / 2

    return int(geo_sum + ari_sum)

def backpack_mulit_upgrade_cost(level : int, up_level : int ,base = co.backpack_base, growth = co.backpack_growth, linear = co.backpack_linear):
    if growth == 1:
        geo_sum = base * up_level
    else:
        geo_sum = (base * (growth ** level) * (growth ** up_level) - 1) / (growth - 1)
    
    ari_sum = linear * (up_level * (2 * level + level - 1)) / 2

    return int(geo_sum + ari_sum)

#修改收益時間

def update_last_claim(user, now):
    user["last_claim"] = now

#背包容量計算 | 未完工

def count_backpack_storge(user):
    bp_level = get.get_backpack_level(user)
    
    basic_storge = 1800 #基礎容量
    exponent = 1.7 #每等提升指數
    multiplier = 170 #提升倍率

    level = max(0, bp_level - 1)
    storge = int(basic_storge + ((level ** exponent) * multiplier))

    return storge

#時間計算 

def past_count(user, now):
    last = user.get("last_claim", now)
    past = now - last
    return past
