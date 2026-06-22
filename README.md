# 🎬 Discord Audio Player
> *The echoes of a melody, captured and streamed through the digital void.*

This is an autonomous microsystem designed to bridge the gap between YouTube's vast library of sound and the intimate space of a Discord voice channel. A minimalist tool for those who appreciate the art of seamless streaming.

## 🎞️ The Vision
To provide a stable, high-quality audio experience without the clutter of complex interfaces. Just a URL, a stream, and the music.

## 🛠️ Technical Composition
- **Core**: Python 3.12
- **Engine**: `discord.py[voice]` with `FFmpeg`
- **Extraction**: `yt-dlp` for high-fidelity stream retrieval
- **Security**: `python-dotenv` for strict OPSEC (Token isolation)

## 🎭 The Scene (Setup)
1. **Prepare the Environment**:
   ```bash
   cd /opt/data/discord_audio_player/
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. **Set the Secrets**:
   Create a `.env` file and place your credentials:
   ```env
   DISCORD_BOT_TOKEN=your_secret_token_here
   ```

## 🚀 Playback
Run the script with a YouTube URL as your only argument:
```bash
python3 main.py https://youtu.be/dQw4w9WgXcQ
```

*Note: The system is configured to automatically disconnect upon completion of the stream.*
