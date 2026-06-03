import discord
from discord.ext import commands
import os
from datetime import datetime, timedelta
from dotenv import load_dotenv

# Classes
from Models.User import User

load_dotenv()
        
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True

client = commands.Bot(command_prefix='/', intents=intents, activity=discord.Activity(
    type=discord.ActivityType.listening,
    name='A.D.I DevOps'
), status=discord.Status.do_not_disturb)
client.remove_command('help')

# Variables
persistent_time = datetime(2026, 6, 3, 0, 0)
current_time = datetime.now()
reset = (current_time - persistent_time) >= timedelta(hours=24)
user = User()

@client.event
async def on_ready():
    synced = await client.tree.sync()
    print(f'Logged in as {client.user.name}')
    print(f'Synced with {len(synced)} commands.')

@client.tree.command(name='wordle', description='To get info about today\'s Wordle.')
async def wordle(touch=discord.Interaction):
    await touch.response.defer(ephemeral=False)
    current_user = user.getByID(str(touch.user.id)) or user.store(str(touch.user.id), touch.user.display_name, 0)
    embed = discord.Embed(title='Wordle', description=f'Hello, {current_user[1]}.\nGuess the fuckin word.', color=discord.Color.blurple())
    # embed.add_field(name='Rules', value='use `/guess <word>` to answer.', inline=False)
    embed.add_field(name='Your points', value=f'{current_user[2]}')
    embed.timestamp = datetime.now()
    await touch.followup.send(embed=embed)

if __name__ == '__main__':
    client.run(os.getenv('BOT_TOKEN_SECRET'))