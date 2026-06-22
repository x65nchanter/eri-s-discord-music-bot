import discord
import os
import asyncio
from dotenv import load_dotenv

load_dotenv('/opt/data/.env')
TOKEN=os.getenv('DISCORD_BOT_TOKEN')

class ListChannels(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        intents.guilds = True
        intents.voice_states = True
        super().__init__(intents=intents)

    async def on_ready(self):
        print(f"READY: {self.user}")
        for guild in self.guilds:
            print(f"Guild: {guild.name} ({guild.id})")
            for channel in guild.text_channels:
                print(f"  Channel: {channel.name} (ID: {channel.id})")
            for channel in guild.voice_channels:
                print(f"  Voice Channel: {channel.name} (ID: {channel.id})")
        await self.close()

async def run():
    if not TOKEN:
        print("Error: DISCORD_BOT_TOKEN not found in /opt/data/.env")
        return
    client = ListChannels()
    try:
        await client.start(TOKEN)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(run())
