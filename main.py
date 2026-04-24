import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

import os
import time

import db #讀取與寫入
import get #取得資料
import economy as eco #收益相關
import upgrade as up #升級相關

guild = discord.Object(id = 1463327755490951180)

FILE1 = "user_bag.json" #預計改SQL

load_dotenv() #載入env
    
#本體 | 權限待確認有無需要擴增

class Mybot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.guilds = True
        intents.members = True
        super().__init__(command_prefix = "*", intents = intents)
    async def setup_hook(self):
        self.tree.copy_global_to(guild=guild)
        await self.tree.sync(guild = guild)
        print("slash command synced")
bot = Mybot()

#註冊(未開工, 再想想)
 
#確認內容物slash command | 已完工:背包升級、鎬子升級 || 未完工:minerals ui美化

@bot.tree.command(name = "account_info", description="confirm account status")
async def account(interaction : discord.Interaction):
    user_id = str(interaction.user.id)
    data = db.load_user_bag()
    user = get.get_user(data, user_id)   
    db.save_user_bag(data)

    msg = ""
    for k, v in user.items():
        msg += f"{k}: {v}\n"

    embed = discord.Embed(title = "Now you have:", description = msg)
    await interaction.response.send_message(embed=embed, ephemeral=True)
        
#收取slash command | 未達成目標:各式礦物獲取機率(random)、背包容量上限限制、提升基礎機率 || 已達成:增加、依時間獲取

@bot.tree.command(name = "claim_orbs", description="claim all the orbs you had collected")
async def claim(interaction : discord.Interaction):
    user_id = str(interaction.user.id)
    data = db.load_user_bag()
    now = int(time.time())
    user = get.get_user(data, user_id)

    gain, cooldown = eco.claim_count(user, now)

    if gain is None:
        await interaction.response.send_message(
            f"You claim it so fast! Come back later~\n cool down:`{cooldown}` sec",
            ephemeral=True
        )
        return

    db.save_user_bag(data)

    msg = ""

    for k, v in gain.items():
        if(v > 0):
            msg += f"**{k.capitalize()}** : {v} \n"

    embed = discord.Embed(title = "Mining Reword:", color=discord.Color.teal())
    embed.add_field(name = "Mined minerals", value = msg, inline = False)
    embed.set_footer(text = "Use `/sell` to sell your minerals!")

    await interaction.response.send_message(embed=embed)

#鎬子升級slash command | 已完工：升級、一次提升多級|| 未完工：升級曲線(待合理化)、最大化可升級數量

@bot.tree.command(name = "pickaxe_upgrade", description="upgrade your pickaxe")
@app_commands.describe(level = "要提升的等級")
async def pickaxe_upgrade(interaction : discord.Interaction, level : int):
    user_id = str(interaction.user.id)
    data = db.load_user_bag()
    user = get.get_user(data, user_id)
    done, need = up.try_pickaxe_upgrade(user, level) 

    if done: 
        db.save_user_bag(data)
        embed = discord.Embed(
            title = f"Pickaxe upgraded!", 
            description = f"Level: {user['pickaxe_level']}\n"
                          f"Remaining orbs: {user['orbs']}"
        )
        await interaction.response.send_message(embed = embed)
        return
    else:
        await interaction.response.send_message(f"You don't have enough orbs! You still need `{need}` orbs!", ephemeral=True)



#背包容量slash command | 已完工：升級、一次提升多級 || 未完工：升級曲線(待合理化)、最大化可升級數量

@bot.tree.command(name = "backpack_upgrade", description="upgrade your backpack")
@app_commands.describe(level = "要提升的等級")
async def backpack_upgrade(interaction : discord.Interaction, level : int):
    user_id = str(interaction.user.id)
    data = db.load_user_bag()
    user = get.get_user(data, user_id)

    done, need = up.try_backpack_upgrade(user, level)

    if done:
        db.save_user_bag(data)
        embed = discord.Embed(
            title = f"Backpack upgraded!", 
            description = f"Level: {user['backpack_level']}\n"
                          f"Remaining orbs: {user['orbs']}"
        )
        await interaction.response.send_message(embed = embed)
        return
    else:
        await interaction.response.send_message(f"You don't have enough orbs! You still need `{need}` orbs!", ephemeral=True)

#出售slash command | 礦物價值待訂

@bot.tree.command(name = "sell", description="sell your minerals")
async def sell(interaction : discord.Interaction):
    user_id = str(interaction.user.id)
    data = db.load_user_bag()
    user = get.get_user(data, user_id)

    eco.sell_minerals(user)
    db.save_user_bag(data)

    await interaction.response.send_message(f"Sell successfully~ Now you have {user['orbs']} orbs!", ephemeral=True)


#重生slash command(未開工, 極度後期，有空再說)

@bot.tree.command(name = "rebirth", description="use resource to rebirth")
async def rebirth(interaction : discord.Interaction):
    await interaction.response.send_message(f"Rebirth is still preparing~", ephemeral=True)


bot.run(os.getenv("DISCORD_TOKEN"))