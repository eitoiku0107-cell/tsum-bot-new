import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"ログイン成功: {bot.user}")

bot.run("MTU4NTg2NzY2MzQ3NTg2Nzc4MA.GJFJgD.gOzduNWgZOPeg1fIrin3-fgdcFtVC9tId52fbs")
