import requests, sys, os, json
from bs4 import BeautifulSoup
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from utils.tagging import auto_tag_topics
from utils.chunking import chunk_text
from langdetect import detect

def detect_language(text):
    try: return detect(text[:500])
    except: return "unknown"

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

def scrape_pubmed(pubmed_id):
    try:
        summary = requests.get(f"{BASE}esummary.fcgi?db=pubmed&id={pubmed_id}&retmode=json",timeout=10).json()
        if str(pubmed_id) not in summary.get("result",{}):
            print(f"PMID {pubmed_id} not found"); return None
        doc      = summary["result"][str(pubmed_id)]
        title    = doc.get("title","Unknown")
        authors  = ", ".join(a["name"] for a in doc.get("authors",[])) or "Unknown"
        pub_date = doc.get("pubdate","Unknown")
        xml_res  = requests.get(f"{BASE}efetch.fcgi?db=pubmed&id={pubmed_id}&retmode=xml",timeout=10)
        soup     = BeautifulSoup(xml_res.text,"lxml-xml")
        tag      = soup.find("AbstractText")
        abstract = tag.get_text(strip=True) if tag else "Abstract not available"
        return {"source_url":f"https://pubmed.ncbi.nlm.nih.gov/{pubmed_id}/",
                "source_type":"pubmed","author":authors,"published_date":pub_date,
                "language":detect_language(abstract),"region":"Unknown",
                "topic_tags":auto_tag_topics(abstract+" "+title),
                "trust_score":"","content_chunks":chunk_text(abstract)}
    except Exception as e:
        print(f"PubMed error: {e}"); return None

if __name__ == "__main__":
    result = scrape_pubmed("32410551")
    os.makedirs("../output", exist_ok=True)
    json.dump([result] if result else [], open("../output/pubmed.json","w"), indent=2)
    print("Saved PubMed article")
