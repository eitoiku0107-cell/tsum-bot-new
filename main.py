import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"ログイン成功: {bot.user}")

bot.run("MTU4NTg2NzY2MzQ3NTg2Nzc4MA.G6o3vW.rCy-5NxxfKU8A4HgmPtPMPRXkUHuiZedWPB0bg")
