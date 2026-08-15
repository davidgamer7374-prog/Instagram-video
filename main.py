import yt_dlp

url = input("Instagram video URL: ").strip()

options = {
    "outtmpl": "downloads/%(title)s.%(ext)s",
    "format": "best",
}

try:
    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([url])
    print("Video download complete!")
except Exception as e:
    print("Download failed:", e)
