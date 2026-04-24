import copy
import time

#更新資料 | 方便處理minerals

def merge_user(user, defaults):
    for k, v in defaults.items():
        if k not in user:
             user[k] = copy.deepcopy(v)
        else:
            if isinstance(v, dict) and isinstance(user[k], dict):
                merge_user(user[k], v)

#get_user | 方便之後更新內容

def get_user(data, user_id):
    if user_id not in data:
        data[user_id] = {}
    
    user = data[user_id]

    defaults = {
        "orbs" : 0,     #struct oop
        "last_claim" : int(time.time()),
        "pickaxe_level" : 1,
        "backpack_level" : 1,
        "rebirth" : 0,
        "minerals" : {
            "coal" : 0,
            "tin" : 0,
            "copper" : 0,
            "iron" : 0,
            "gold" : 0,
            "uranium" : 0
        }
    }

    merge_user(user, defaults)

    return user
        
#get各式資料 

def get_orbs(user):
    return user["orbs"]

def get_pickaxe_level(user):
    return user["pickaxe_level"]

def get_backpack_level(user):
    return user["backpack_level"]

