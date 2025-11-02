import discord
from discord.ext import commands
import os
import asyncio
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')

# Check if the cogs directory exists, create it if not
cogs_dir = './cogs'
if not os.path.exists(cogs_dir):
    os.makedirs(cogs_dir)

# Define the bot's intents
intents = discord.Intents.default()
intents.message_content = True  # Required for reading message content
intents.members = True

# Initialize the bot with a command prefix
bot = commands.Bot(command_prefix='!', intents=intents)

# Load cogs
async def load_extensions():
    for filename in os.listdir('./cogs'):
        if filename.endswith('.py'):
            try:
                await bot.load_extension(f'cogs.{filename[:-3]}')
                print(f'Loaded extension: cogs.{filename[:-3]}')
            except Exception as e:
                print(f'Failed to load extension cogs.{filename[:-3]}.')
                print(f'Error: {e}')

# Event: Bot is ready
@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} ({bot.user.id})')
    print('------')
    await bot.change_presence(activity=discord.Game('Building Glossaries'))


async def main():
    async with bot:
        await load_extensions()
        await bot.start(DISCORD_TOKEN)


if __name__ == '__main__':
    asyncio.run(main())