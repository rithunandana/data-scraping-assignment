from datetime import datetime

CREDIBLE_DOMAINS = ["ncbi.nlm.nih.gov","pubmed.ncbi.nlm.nih.gov","nature.com",
    "sciencedirect.com","harvard.edu","who.int","bbc.com","reuters.com"]
SPAM_INDICATORS = ["free-traffic","seo-hack","make-money-fast","clickbait"]

def score_author_credibility(author, url):
    if not author or author == "Unknown": return 0.3
    if any(d in url for d in CREDIBLE_DOMAINS): return 0.9
    if len(author.split()) >= 2: return 0.7
    return 0.5

def score_domain_authority(url):
    if any(d in url for d in CREDIBLE_DOMAINS): return 0.95
    if any(s in url for s in SPAM_INDICATORS): return 0.1
    if url.endswith(".edu") or url.endswith(".gov"): return 0.9
    return 0.5

def score_recency(pub_date_str):
    if not pub_date_str or pub_date_str == "Unknown": return 0.4
    try:
        for fmt in ["%Y","%Y %b","%Y-%m-%d","%Y-%m-%dT%H:%M:%SZ"]:
            try:
                d = datetime.strptime(pub_date_str[:10], fmt[:len(pub_date_str[:10])]); break
            except: continue
        else: return 0.4
        age = (datetime.now() - d).days / 365
        if age < 1: return 1.0
        if age < 2: return 0.85
        if age < 5: return 0.65
        if age < 10: return 0.4
        return 0.2
    except: return 0.4

def score_medical_disclaimer(chunks, tags):
    if "Healthcare" not in tags: return 1.0
    text = " ".join(chunks).lower()
    phrases = ["consult a doctor","not medical advice","medical disclaimer","healthcare professional"]
    return 1.0 if any(p in text for p in phrases) else 0.3

def score_citation_count(source_type, chunks):
    if source_type == "pubmed": return 0.9
    if source_type == "youtube": return 0.5
    text = " ".join(chunks).lower()
    hints = ["according to","study shows","research found","source:","reference"]
    return min(0.5 + sum(text.count(h) for h in hints) * 0.05, 0.85)

def calculate_trust_score(entry):
    url, author = entry.get("source_url",""), entry.get("author","Unknown")
    pub_date = entry.get("published_date","Unknown")
    src_type = entry.get("source_type","")
    tags, chunks = entry.get("topic_tags",[]), entry.get("content_chunks",[])
    if not chunks: return 0.1
    score = (score_author_credibility(author,url) * 0.20 +
             score_domain_authority(url)           * 0.25 +
             score_recency(pub_date)               * 0.20 +
             score_medical_disclaimer(chunks,tags) * 0.15 +
             score_citation_count(src_type,chunks) * 0.20)
    return round(min(max(score,0.0),1.0),2)
