# Data Scraping & Trust Scoring Assignment

## Project Structure
project/
├── scraper/
│   ├── blog_scraper.py       # Scrapes 3 blog posts using BeautifulSoup
│   ├── youtube_scraper.py    # Scrapes 2 YouTube videos via oEmbed + Transcript API
│   └── pubmed_scraper.py     # Scrapes 1 PubMed article via E-utilities API
├── scoring/
│   └── trust_score.py        # Trust score algorithm (0.0 – 1.0)
├── utils/
│   ├── tagging.py            # Keyword-based topic tagging
│   └── chunking.py           # Splits text into 300-word chunks
└── output/
    ├── scraped_data.json     # All 6 sources combined
    ├── blogs.json
    ├── youtube.json
    └── pubmed.json

## Tools and Libraries
- requests          : HTTP requests for all scrapers
- beautifulsoup4    : HTML/XML parsing
- lxml              : Fast parser backend
- youtube-transcript-api : YouTube transcript extraction
- langdetect        : Automatic language detection

## Scraping Approach
- Blogs   : HTTP GET + BeautifulSoup; removes nav/ads/scripts before extracting paragraphs
- YouTube : Free oEmbed API for metadata (no key needed); transcript API for content
- PubMed  : NCBI E-utilities REST API; esummary for metadata, efetch XML for abstract

## Trust Score Design
Trust Score = 0.20 x author_credibility
            + 0.25 x domain_authority
            + 0.20 x recency
            + 0.15 x medical_disclaimer_presence
            + 0.20 x citation_count
Range: 0.0 (low trust) to 1.0 (high trust)

## Limitations
- Blog scraping may fail on JavaScript-rendered pages
- YouTube publish date unavailable without API key
- Trust score uses rule-based heuristics, not real domain authority data
- langdetect can be inaccurate for very short texts

## How to Run
1. pip install requests beautifulsoup4 lxml youtube-transcript-api langdetect
2. Open Untitled26.ipynb in Google Colab and run all cells in order
3. Output files are saved to scraped_data/ and project/output/
