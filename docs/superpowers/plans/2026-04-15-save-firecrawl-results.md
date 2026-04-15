# Save Firecrawl Results Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Save each Firecrawl search result as a markdown file with YAML frontmatter in `knowledge/raw/`.

**Architecture:** Add a `url_to_slug()` helper function for filename generation, then extend the existing results loop to write files. Keep everything in the single script file.

**Tech Stack:** Python 3, pathlib, datetime, re (all stdlib - no new dependencies)

---

## File Structure

- Modify: `scrape_pipeline.py` - add slug helper and file-writing logic
- Create: `knowledge/raw/` - output directory (created at runtime)

---

### Task 1: Add URL-to-Slug Helper Function

**Files:**
- Modify: `scrape_pipeline.py:1-11` (add import and helper function after imports)

- [ ] **Step 1: Add datetime import and url_to_slug function**

Add after the existing imports (line 6), before `load_dotenv()`:

```python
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
```

- [ ] **Step 2: Verify the function works**

Run in Python REPL to test:
```bash
./venv/bin/python -c "
import re

def url_to_slug(url: str) -> str:
    slug = re.sub(r'^https?://', '', url)
    slug = re.sub(r'[^a-zA-Z0-9]+', '-', slug)
    slug = re.sub(r'-+', '-', slug).strip('-')
    return slug

# Test cases
assert url_to_slug('https://ir.chipotle.com/news-releases') == 'ir-chipotle-com-news-releases'
assert url_to_slug('https://newsroom.chipotle.com/press-releases') == 'newsroom-chipotle-com-press-releases'
assert url_to_slug('https://ir.chipotle.com/sec-filings') == 'ir-chipotle-com-sec-filings'
print('All tests passed!')
"
```

Expected: `All tests passed!`

- [ ] **Step 3: Commit**

```bash
git add scrape_pipeline.py
git commit -m "feat: add url_to_slug helper for filename generation"
```

---

### Task 2: Add File-Writing Logic

**Files:**
- Modify: `scrape_pipeline.py:30-35` (add file-writing after the print loop)

- [ ] **Step 1: Add output directory setup and file-writing code**

Add after the existing `for` loop (after line 35), at the end of the file:

```python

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
```

- [ ] **Step 2: Run the script to verify it works**

```bash
./venv/bin/python scrape_pipeline.py
```

Expected output includes lines like:
```
Saved: knowledge/raw/ir-chipotle-com-news-releases.md (6315 chars)
Saved: knowledge/raw/newsroom-chipotle-com-press-releases.md (7837 chars)
```

- [ ] **Step 3: Verify files were created with correct format**

```bash
ls knowledge/raw/
head -10 knowledge/raw/ir-chipotle-com-news-releases.md
```

Expected: Files exist, first 10 lines show YAML frontmatter with title, url, fetched_at fields.

- [ ] **Step 4: Commit**

```bash
git add scrape_pipeline.py
git commit -m "feat: save Firecrawl results as markdown files in knowledge/raw/"
```

---

### Task 3: Add knowledge/raw to .gitignore

**Files:**
- Modify: `.gitignore`

- [ ] **Step 1: Add knowledge directory to .gitignore**

The scraped content shouldn't be committed. Add to `.gitignore`:

```
knowledge/
```

- [ ] **Step 2: Commit**

```bash
git add .gitignore
git commit -m "chore: ignore knowledge/ directory (scraped content)"
```
