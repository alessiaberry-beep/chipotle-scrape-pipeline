import os
import re
from pathlib import Path
from dotenv import load_dotenv
import requests
from datetime import date

def url_to_slug(url: str) -> str:
    """Convert URL to filesystem-safe slug.

    Example: https://ir.chipotle.com/news-releases -> ir-chipotle-com-news-releases
    """
    # Remove protocol
    slug = re.sub(r'^https?://', '', url)
    # Replace non-alphanumeric with hyphens
    slug = re.sub(r'[^a-zA-Z0-9]+', '-', slug)
    # Collapse multiple hyphens and strip
    slug = re.sub(r'-+', '-', slug).strip('-')
    return slug

load_dotenv()

api_key = os.getenv("FIRECRAWL_API_KEY")

# --- Step 01: Search + scrape with Firecrawl ---

api_url = "https://api.firecrawl.dev/v2/search"

headers = {
    "Authorization": f"Bearer {api_key}"
}

payload = {
    "query": "Chipotle investor relations press releases",
    "limit": 5,
    "scrapeOptions": {"formats": ["markdown"]}
}

response = requests.post(api_url, headers=headers, json=payload)

data = response.json() #convert response to json 
results = data["data"]["web"] #get the results from the response 
print(f"Firecrawl returned {len(results)} results")

for r in results:
    print(f"  - {r['title']}")
    print(f"    {r['url']}")
    print(f"    markdown length: {len(r.get('markdown') or '')} chars")

# --- Step 02: Save results to markdown files ---

output_dir = Path("knowledge/raw")
output_dir.mkdir(parents=True, exist_ok=True)

today = date.today().isoformat()

for r in results:
    slug = url_to_slug(r["url"])
    filename = f"{slug}.md"
    filepath = output_dir / filename

    markdown_content = r.get("markdown") or ""

    content = f"""---
title: "{r.get('title', 'Untitled')}"
url: "{r['url']}"
fetched_at: "{today}"
---

{markdown_content}
"""

    filepath.write_text(content)
    print(f"Saved: {filepath} ({len(markdown_content)} chars)")