import yt_dlp

def get_channel_videos(channel_url: str, max_videos=10):
    ydl_opts = {
        "quiet": True,
        "extract_flat": "in_playlist"
    }

    videos = []

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        result = ydl.extract_info(channel_url, download=False)

        entries = result.get("entries", [])

        for entry in entries[:max_videos]:
            if entry.get("id"):
                videos.append({
                    "video_id": entry["id"],
                    "title": entry.get("title", ""),
                    "url": f"https://www.youtube.com/watch?v={entry['id']}"
                })

    return videos