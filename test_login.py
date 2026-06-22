import discord
import os
import asyncio
from dotenv import load_dotenv

load_dotenv('/opt/data/.env')
TOKEN = os.getenv('DISCORD_BOT_TOKEN')

class TestBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        intents.guilds = True
        intents.voice_states = True
        super().__init__(intents=intents)
    async def on_ready(self):
        print(f"SUCCESS: Logged in as {self.user}")
        await self.close()

async def test():
    client = TestBot()
    try:
        await client.login(TOKEN)
        await client.wait_until_ready()
    except Exception as e:
        print(f"Error: {e}")
    finally:
        await client.close()

if __name__ == "__main__":
    asyncio.run(test())
