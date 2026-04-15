# Save Firecrawl Results to Markdown Files

## Overview

Extend `scrape_pipeline.py` to save each Firecrawl search result as a markdown file in `knowledge/raw/`.

## Decisions

- **File naming**: URL-based slugs (e.g., `ir-chipotle-com-news-releases.md`)
- **Metadata**: YAML frontmatter with title, url, fetched_at (ISO date: YYYY-MM-DD)
- **Re-runs**: Overwrite existing files
- **Code organization**: Inline in existing script

## File Format

```markdown
---
title: "News Releases - Chipotle Mexican Grill"
url: "https://ir.chipotle.com/news-releases"
fetched_at: "2026-04-15"
---

[markdown content from Firecrawl]
```

## Filename Generation

1. Parse URL to extract domain + path
2. Replace non-alphanumeric characters with hyphens
3. Collapse multiple consecutive hyphens
4. Strip leading/trailing hyphens
5. Append `.md` extension

Example: `https://ir.chipotle.com/news-releases` becomes `ir-chipotle-com-news-releases.md`

## Implementation

Add the following after the existing results loop in `scrape_pipeline.py`:

1. Create `knowledge/raw/` directory using `Path.mkdir(parents=True, exist_ok=True)`
2. For each result in `results`:
   - Generate filename from URL
   - Build file content with YAML frontmatter + markdown
   - Write to `knowledge/raw/{filename}`
   - Print confirmation with character count

## Output

The script will print:
```
Firecrawl returned 5 results
  - News Releases - Chipotle Mexican Grill
    https://ir.chipotle.com/news-releases
    markdown length: 6315 chars
  ...
Saved: knowledge/raw/ir-chipotle-com-news-releases.md (6315 chars)
Saved: knowledge/raw/newsroom-chipotle-com-press-releases.md (7837 chars)
...
