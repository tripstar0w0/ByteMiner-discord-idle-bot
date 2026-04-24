import json

FILE1 = "user_bag.json"

#讀檔 | 後期改用SQL

def load_user_bag()->dict:
    try:
        with open(FILE1, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

#寫檔 | 後期改用SQL

def save_user_bag(data):
    with open(FILE1, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)