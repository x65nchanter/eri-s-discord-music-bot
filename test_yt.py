import yt_dlp
try:
    ydl_opts = {'quiet': True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info('https://www.youtube.com/watch?v=dQw4w9WgXcQ', download=False)
        print(f"URL: {info['url']}")
        print("SUCCESS: yt-dlp working")
except Exception as e:
    print(f"Error: {e}")
