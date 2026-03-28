from youtube_transcript_api import YouTubeTranscriptApi

def get_transcript(video_id: str):
    ytt_api = YouTubeTranscriptApi()
    try:
        transcript_list = ytt_api.fetch(video_id)
        transcript = " ".join(chunk.text for chunk in transcript_list)

        return {
            "text": transcript,
            "segments": transcript_list
        }

    except Exception as e:
        print(f"Transcript failed for {video_id}: {e}")
        return None