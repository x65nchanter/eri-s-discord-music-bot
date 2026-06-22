import asyncio
import sys
import os
import logging
import discord
from discord.ext import commands
from discord import FFmpegPCMAudio
from dotenv import load_dotenv
import yt_dlp

# Load environment variables
load_dotenv('/opt/data/.env')
TOKEN = os.getenv('DISCORD_BOT_TOKEN')
TARGET_CHANNEL_ID = 662425866319560704

# Disable default log handlers to prevent token leaks (OPSEC)
logging.getLogger('discord').setLevel(logging.CRITICAL)

class MusicBot(commands.Bot):
    def __init__(self, play_url, title):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(command_prefix='!', intents=intents)
        self.play_url = play_url
        self.title = title

    async def setup_logging(self):
        for handler in logging.getLogger('discord').handlers[:]:
            logging.getLogger('discord').removeHandler(handler)

    async def on_ready(self):
        print(f"Bot is ready. (Logged in as {self.user})")
        # Start the playback task
        self.loop.create_task(self.play_audio())

    async def play_audio(self):
        try:
            channel = self.get_channel(TARGET_CHANNEL_ID)
            if not channel:
                print(f"Error: Could not find channel {TARGET_CHANNEL_ID}")
                return

            print(f"Connecting to channel: {channel.name}")
            vc = await channel.connect()

            print(f"Playing: {self.title}")
            # Use the flattened FFmpegPCMAudio from discord module
            source = FFmpegPCMAudio(self.play_url, 
                                    options={
                                        'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_non_streamed 1 -reconnect_delay_max 5'
                                    })
            vc.play(source)

            while vc.is_playing():
                await asyncio.sleep(1)
            
            print("Finished playing.")
            if vc:
                await vc.disconnect()
            await self.close()
        except Exception as e:
            print(f"Playback error: {e}")
            await self.close()

async def main():
    if not TOKEN:
        print("Error: DISCORD_BOT_TOKEN not found in /opt/data/.env")
        sys.exit(1)

    if len(sys.argv) < 2:
        print("Usage: python main.py <youtube_url>")
        sys.exit(1)

    url = sys.argv[1]
    
    # Extract info first
    ydl_opts = {
        'format': 'bestaudio/best', 
        'quiet': True, 
        'no_warnings': True, 
        'extract_flat': False
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(url, download=False)
            video_info = info['entries'][0] if 'entries' in info else info
            stream_url = video_info.get('url')
            title = video_info.get('title', 'Unknown Title')
            print(f"Processing: {title}")
        except Exception as e:
            print(f"Error extracting info: {e}")
            sys.exit(1)

    # Initialize and start the bot
    bot = MusicBot(stream_url, title)
    await bot.setup_logging()
    
    # bot.start() blocks until the bot is closed
    try:
        await bot.start(TOKEN)
    except Exception as e:
        print(f"Bot start error: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"Critical error: {e}")
