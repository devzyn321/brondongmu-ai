
import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

@bot.event
async def on_ready():
    print(f"BRONDONGMU ONLINE: {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("BRONDONGMU hadir! 💜")

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN belum diatur!")

bot.run(TOKEN)
