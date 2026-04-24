import count as cn

#最大化等級提升數量計算

def max_upgrade_levels(current_level, orbs, cost_func):
    low = 0
    high = 1000
    max_available_levels = 0

    while low <= high:
        mid = (low + high) // 2
        if cost_func(current_level, mid) <= orbs:
            low = mid + 1
        else:
            high = mid - 1
    max_available_levels = low - 1
    return max_available_levels

#鎬子升級計算
  
def try_pickaxe_upgrade(user, level):
    if level == 0: #最大化可提升等級
        level = max_upgrade_levels(user["pickaxe_level"], user["orbs"], cn.pickaxe_mulit_upgrade_cost)
        if level == 0:
            return False, cn.pickaxe_mulit_upgrade_cost(user["pickaxe_level"], 1) - user["orbs"]
    cost = cn.pickaxe_mulit_upgrade_cost(user["pickaxe_level"], level)
    if user["orbs"] >= cost:
        cn.upgrade_pickaxe(user, level) 
        cn.spend_orbs(user, cost)
        return True, 0
    else:
        need = cost - user["orbs"]
        return False, need
    
#背包升級計算

def try_backpack_upgrade(user, level):
    if level == 0: #最大化可提升等級
        level = max_upgrade_levels(user["backpack_level"], user["orbs"], cn.backpack_mulit_upgrade_cost)
        if level == 0:
            return False, cn.backpack_mulit_upgrade_cost(user["backpack_level"], 1) - user["orbs"]
    cost = cn.backpack_mulit_upgrade_cost(user["backpack_level"], level)
    if user["orbs"] >= cost:
        cn.upgrade_backpack(user, level)
        cn.spend_orbs(user, cost)
        return True, 0
    else:
        need = cost - user["orbs"]
        return False, need