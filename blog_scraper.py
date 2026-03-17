import requests
from bs4 import BeautifulSoup
import sys, os, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from utils.tagging import auto_tag_topics
from utils.chunking import chunk_text
from langdetect import detect

def detect_language(text):
    try: return detect(text[:500])
    except: return "unknown"

def scrape_blog(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        res  = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(res.text, "lxml")
        title = soup.find("title")
        title = title.text.strip() if title else "Unknown"
        author, pub_date = "Unknown", "Unknown"
        for sel in ["[class*='author']","[rel='author']","[class*='byline']"]:
            tag = soup.select_one(sel)
            if tag: author = tag.get_text(strip=True); break
        for sel in ["time","[class*='date']","[class*='published']"]:
            tag = soup.select_one(sel)
            if tag: pub_date = tag.get("datetime") or tag.get_text(strip=True); break
        for tag in soup(["script","style","nav","header","footer","aside"]):
            tag.decompose()
        content = " ".join(p.get_text(strip=True) for p in soup.find_all("p") if len(p.get_text())>50)
        return {"source_url":url,"source_type":"blog","author":author,
                "published_date":pub_date,"language":detect_language(content),
                "region":"Unknown","topic_tags":auto_tag_topics(content+" "+title),
                "trust_score":"","content_chunks":chunk_text(content)}
    except Exception as e:
        print(f"Error: {e}"); return None

if __name__ == "__main__":
    urls = [
        "https://www.aifalabs.com/blog/self-learning-ai",
        "https://www.aifalabs.com/blog/computer-vision-manufacturing",
        "https://www.aifalabs.com/blog/what-is-an-llm-agent"
    ]
    data = [r for url in urls if (r := scrape_blog(url))]
    os.makedirs("../output", exist_ok=True)
    json.dump(data, open("../output/blogs.json","w"), indent=2)
    print(f"Saved {len(data)} blogs")
