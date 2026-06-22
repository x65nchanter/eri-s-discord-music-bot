import discord
import os
import asyncio
from dotenv import load_dotenv

load_dotenv('/opt/data/.env')
TOKEN=os.getenv('DISCORD_BOT_TOKEN')

class DebugBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        intents.guilds = True
        intents.voice_states = True
        super().__init__(intents=intents)

    async def on_ready(self):
        print(f"READY: {self.user}")
        channel = self.get_channel(662425866319560704)
        if channel:
            print(f"Channel Type: {type(channel)}")
            print(f"Attributes: {dir(channel)}")
        else:
            print("Channel not found.")
        await self.close()

async def run():
    client = DebugBot()
    if not TOKEN:
        print("No token.")
        return
    await client.start(TOKEN)

if __name__ == "__main__":
    asyncio.run(run())
