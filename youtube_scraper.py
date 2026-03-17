import requests, re, sys, os, json
from youtube_transcript_api import YouTubeTranscriptApi
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from utils.tagging import auto_tag_topics
from utils.chunking import chunk_text
from langdetect import detect

def detect_language(text):
    try: return detect(text[:500])
    except: return "unknown"

def get_video_id(url):
    match = re.search(r"(?:v=|youtu\.be/)([a-zA-Z0-9_-]{11})", url)
    return match.group(1) if match else None

def scrape_youtube(url):
    video_id = get_video_id(url)
    if not video_id: return None
    try:
        meta = requests.get(
            f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={video_id}&format=json",
            timeout=10).json()
        channel = meta.get("author_name","Unknown")
        title   = meta.get("title","Unknown")
    except: channel, title = "Unknown","Unknown"
    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        text = " ".join(t["text"] for t in transcript)
    except: text = title
    return {"source_url":url,"source_type":"youtube","author":channel,
            "published_date":"Unknown","language":detect_language(text),
            "region":"Unknown","topic_tags":auto_tag_topics(text+" "+title),
            "trust_score":"","content_chunks":chunk_text(text)}

if __name__ == "__main__":
    urls = ["https://youtu.be/67_aMPDk2zw","https://youtu.be/htZRCE2GgIs"]
    data = [r for url in urls if (r := scrape_youtube(url))]
    os.makedirs("../output", exist_ok=True)
    json.dump(data, open("../output/youtube.json","w"), indent=2)
    print(f"Saved {len(data)} videos")
