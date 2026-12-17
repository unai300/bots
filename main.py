import discord
from discord.ext import commands
import random



bot = commands.Bot(command_prefix='#', intents=discord.Intents.all())

@bot.event
async def on_ready():
    print('¡Mi bot está conectado!')

@bot.command()
async def hola(ctx):
    await ctx.send('¡Hola! Soy tu robot 🤖')

@bot.command()
async def dado(ctx):
    numero = random.randint(1, 6)
    await ctx.send('🎲 Sacaste un ' + str(numero))

@bot.command()
async def chiste(ctx):
    await ctx.send('¿Qué hace un pez? ¡Nada! 🐟')

@bot.command()
async def contraseña(ctx, longitud: int):
    my_list = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "A", "S", "D", "F", "G", "H", "J", "K", "L", "Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P", "Z", "X", "C", "V", "B", "N", "M"]
    almacenamiento = ""
    for i in range(longitud):
        almacenamiento += random.choice(my_list)
    await ctx.send('Tu contraseña generada es: ' + almacenamiento)

@bot.command()
async def add(ctx, left: int, right: int):
    """Adds two numbers together."""
    await ctx.send(left + right)

@bot.group()
async def cool(ctx):
    """Says if a user is cool.

    In reality this just checks if a subcommand is being invoked.
    """
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} is not cool')

@cool.command(name='bot')
async def _bot(ctx):
    """Is the bot cool?"""
    await ctx.send('Yes, the bot is cool.')

@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')

@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeats a message multiple times."""
    for i in range(times):
        await ctx.send(content)

bot.run('token')
