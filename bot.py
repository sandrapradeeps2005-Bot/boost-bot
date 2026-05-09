import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

# Paste command HERE
@bot.command()
async def boosts(ctx):
    await ctx.send(
        f"Server Boosts: {ctx.guild.premium_subscription_count}"
    )

# Keep this at bottom
bot.run("DISCORD_TOKEN")
