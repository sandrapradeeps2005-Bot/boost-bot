import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command()
async def boosts(ctx):
    await ctx.send(
        f"Server Boosts: {ctx.guild.premium_subscription_count}"
    )

bot.run(os.getenv("DISCORD_TOKEN"))
