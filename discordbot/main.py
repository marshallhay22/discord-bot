# stuff to hide my api key
import os
from dotenv import load_dotenv

load_dotenv()  # loads variables from .env

API_KEY = os.getenv("DISCORD_API_KEY")

import discord # run pip install discord.py :D
from discord.ext import commands

# Enable intents (required for commands and message content)
intents = discord.Intents.default()
intents.message_content = True  # needed for bot commands

client = commands.Bot(command_prefix='!', intents=intents)

@client.event
# on_ready(): means the bot works whenever it is being hosted
async def on_ready():
    print("This bot is ready to use :D")
    print("----------------------------") # this line makes it easier to debug


@client.command()
# what user needs to type to exe the command (in this case being "hello")
async def hello(ctx):     
    await ctx.send("Hello, I am Valentine's bot")

# my bot token
client.run(API_KEY)



