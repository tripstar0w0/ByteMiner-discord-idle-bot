import random
import copy

import count as cn
import config as co
import get

#計算機率

def get_random_mineral(user, times: int):
    multy = co.MINERALS_MULTY.copy()
    level = get.get_pickaxe_level(user)

    multy["coal_multy"] = 1000
    multy["tin_multy"] += int(level * 30)
    multy["copper_multy"] += int((max(0, level - 5) ** 1.5) * 4)
    multy["iron_multy"] += int((max(0, level - 10) ** 1.83) * 2)
    multy["gold_multy"] += int((max(0, level - 20) ** 2.35) * 0.15)
    multy["uranium_multy"] += int((max(0, level - 50) ** 2.9) * 0.006)

    minerals = ["coal", "tin", "copper", "iron", "gold", "uranium"]
    weights = [
        multy.get("coal_multy", 1000),
        multy["tin_multy"],
        multy["copper_multy"],
        multy["iron_multy"],
        multy["gold_multy"],
        multy["uranium_multy"]
    ]

    results = random.choices(minerals, weights=weights, k=times)
    
    gained = {m: 0 for m in minerals}
    for res in results:
        gained[res] += 1
        
    return gained

 #計算收益

def claim_count(user, now):
    past = cn.past_count(user, now)
    if past <= 30:
        return None, 30 - past
    max_storge = cn.count_backpack_storge(user)
    gained_minerals = get_random_mineral(user, times=min(past, max_storge))

    for k, v in gained_minerals.items():
        user["minerals"][k] += v

    cn.update_last_claim(user, now)
    return gained_minerals, 0

#sell計算

def sell_minerals(user):
    cost = co.MINERALS_COST.copy()
    for k, v in list(user["minerals"].items()):
          if(v != 0):
               cn.sell(user, k, v)
               got_orbs = v * cost[k]
               cn.add_orbs(user, got_orbs)
