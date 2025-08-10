import os
import discord
from discord.ext import commands

BOT_TOKEN = os.getenv("BOT_TOKEN")
TARGET_CHANNEL_ID = int(os.getenv("TARGET_CHANNEL_ID"))
YOUR_USER_ID = int(os.getenv("YOUR_USER_ID"))

intents = discord.Intents.default()
intents.messages = True
intents.guilds = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if message.channel.id == TARGET_CHANNEL_ID:
        user = await bot.fetch_user(YOUR_USER_ID)
        await user.send(f"📢 New message in {message.channel.name} from {message.author}:\n{message.content}")

bot.run(BOT_TOKEN)
