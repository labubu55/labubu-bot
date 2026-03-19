import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.voice_states = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.event
async def on_voice_state_update(member, before, after):
    if before.channel is None and after.channel is not None:

        # Ignore private channels
        if not after.channel.permissions_for(member.guild.me).view_channel:
            return

        # Change THIS to your bot channel name
        channel = discord.utils.get(member.guild.text_channels, name="labubu-bot")

        if channel:
            await channel.send(
                f"{member.name} joined **{after.channel.name}** "
            )

import os
bot.run(os.getenv("TOKEN"))