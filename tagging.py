def auto_tag_topics(text):
    keyword_map = {
        "AI": ["artificial intelligence", "ai ", "machine learning", "deep learning", "neural"],
        "Healthcare": ["health", "medical", "disease", "patient", "clinical"],
        "Data Science": ["data", "dataset", "analysis", "model", "prediction"],
        "Python": ["python", "programming", "code", "developer"],
        "Research": ["study", "research", "findings", "journal", "published"],
        "Technology": ["technology", "software", "digital", "algorithm"],
    }
    text_lower = text.lower()
    tags = [tag for tag, keywords in keyword_map.items()
            if any(kw in text_lower for kw in keywords)]
    return tags if tags else ["General"]
