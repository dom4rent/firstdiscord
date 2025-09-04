import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True  # Needed to read messages

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name}')

@bot.command()
async def hello(ctx):
    await ctx.send('Hello! 👋')

# Replace YOUR_TOKEN_HERE with your actual bot token
bot.run('MTQwOTMyMjMxNzMzODY0MDQ0NA.GTRyOb.aw5kAeKtYtOAYrletIP-cf-Otp8Nq-VYor69CI')