import count as cn

#鎬子升級計算 | 預計:upgrade_max
  
def try_pickaxe_upgrade(user, level):
    cost = cn.pickaxe_mulit_upgrade_cost(user["pickaxe_level"], level)
    if user["orbs"] >= cost:
        cn.upgrade_pickaxe(user, level) 
        cn.spend_orbs(user, cost)
        return True, 0
    else:
        need = cost - user["orbs"]
        return False, need
    
#背包升級計算 | 預計:upgrade_max

def try_backpack_upgrade(user, level):
    cost = cn.backpack_mulit_upgrade_cost(user["backpack_level"], level)
    if user["orbs"] >= cost:
        cn.upgrade_backpack(user, level)
        cn.spend_orbs(user, cost)
        return True, 0
    else:
        need = cost - user["orbs"]
        return False, need