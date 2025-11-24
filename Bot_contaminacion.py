import discord
import os 
from discord.ext import commands
from Bot_logicc import *

from Bot_logicc import *
# La variable intents almacena los privilegios del bot
intents = discord.Intents.default()
# Activar el privilegio de lectura de mensajes
intents.message_content = True
# Crear un bot en la variable cliente y transferirle los privilegios
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Hemos iniciado sesión como {bot.user}')

@bot.command()
async def mejorar(ctx):
    await ctx.send(gen_mejorar())

@bot.command()
async def basura(ctx):
    await ctx.send(gen_basura())    

@bot.command()
async def ejemplo(ctx):
    lista_imagenes = os.listdir("Ejemplos")
    random_image = random.choice(lista_imagenes)


    with open(f"Ejemplos/{random_image}", "rb") as file:
        imagen = discord.File(file)
    
    await ctx.send(file=imagen)

@bot.command()
async def que_hacer(ctx):
    await ctx.send(f'Estas son unas responsabilidades que deberías hacer:')
    await ctx.send(f'1. Guardar energía. No dejes las luces prendidas, además, es preferible de no usar muchos dispositivos electrónicos a la vez.')
    await ctx.send(f'2. Usar las 3 R. Recilar, Reusar y Reutilizar. Usa materiables como plástico para hacer manualidades! No los desperdicies.')
    await ctx.send(f'3. No usar tanta agua. Usa solo la necesaria cantidad de agua, ¡y asegúrate de apagar el grifo!')

@bot.command()
async def manual(ctx):
    mensaje = manualidades()
    await ctx.send(mensaje)





bot.run("MTQ0MDExMDczNTI1MzQ0Mjc1MQ.GMzyOl.7bEE_pZyh45Yel3xFFWDcUykGR03G35m52_wys")
