#!/usr/bin/env python3
"""
Content generator for DeskAddiction desk setup posts.

Reads scraped Reddit posts from tools/output/scraped_setups.json and uses
OpenRouter API (Claude) to generate Astro-compatible MDX content files.

Usage:
    python tools/content_generator.py
    python tools/content_generator.py --dry-run
    python tools/content_generator.py --limit 3
    python tools/content_generator.py --min-score 500
"""

import argparse
import io
import json
import os
import re
import sys
import time
from datetime import date
from pathlib import Path

import requests
from dotenv import load_dotenv

# Fix Windows console encoding for emoji/unicode
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

TOOLS_DIR = Path(__file__).parent
PROJECT_DIR = TOOLS_DIR.parent

# Load .env from project root
load_dotenv(PROJECT_DIR / ".env")

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "anthropic/claude-sonnet-4"

INPUT_FILE = TOOLS_DIR / "output" / "scraped_setups.json"
ASIN_MAP_FILE = TOOLS_DIR / "asin_map.json"
OUTPUT_DIR = PROJECT_DIR / "src" / "content" / "setups"

VALID_STYLES = ["minimal", "battlestation", "cozy", "productivity", "creative", "gaming"]
VALID_BUDGETS = ["budget", "mid-range", "premium", "baller"]


def load_asin_map() -> dict:
    """Load the ASIN mapping file."""
    with open(ASIN_MAP_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Flatten all categories into a single lookup dict
    flat = {}
    for category_key, products in data.items():
        if category_key.startswith("_"):
            continue
        if isinstance(products, dict):
            for product_key, product_data in products.items():
                if isinstance(product_data, dict) and "asin" in product_data:
                    flat[product_key.lower()] = product_data

    return flat


def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text[:60].rstrip("-")


def build_prompt(post: dict, asin_map: dict) -> str:
    """Build the prompt for the AI content generator."""
    # Summarise available ASIN products for the prompt
    available_products = {}
    for key, val in asin_map.items():
        name = val.get("name", key)
        if name not in available_products:
            available_products[name] = val

    product_list = "\n".join(
        f"  - {v['name']} (ASIN: {v['asin']}, ${v['price']} AUD, category: {v['category']})"
        for v in sorted(available_products.values(), key=lambda x: x["name"])
    )

    comment_text = ""
    if post.get("comment_snippets"):
        snippets = post["comment_snippets"][:5]
        comment_text = "\n\n".join(
            f"Comment by u/{c['author']} (score: {c['score']}):\n{c['body']}"
            for c in snippets
        )

    gear_keywords = ", ".join(post.get("gear_mentions", [])) or "none detected"

    return f"""You are writing content for DeskAddiction.com, an Australian affiliate site for desk setups.

Given this Reddit post, generate a complete Astro MDX setup page. The output must be ONLY the raw file content — frontmatter + markdown — with no code fences or extra text.

## Reddit Post
- Title: {post['title']}
- Author: u/{post['author']}
- Subreddit: r/{post['subreddit']}
- Score: {post['score']}
- URL: {post['permalink']}
- Image: {post['image_url']}
- Gear keywords found: {gear_keywords}

## Comments mentioning gear:
{comment_text or "No gear-related comments found."}

## Available products in our ASIN database:
{product_list}

## Instructions:
1. Create a catchy, descriptive title (not the Reddit title verbatim).
2. Classify the style as one of: {', '.join(VALID_STYLES)}
3. Classify the budget as one of: {', '.join(VALID_BUDGETS)}
4. Estimate total cost in AUD based on visible/mentioned gear.
5. Pick 4-6 products from the ASIN database above that likely match this setup. Use the exact ASIN and price from the database. Only include products you're reasonably confident are in the photo or mentioned in comments.
6. Generate relevant tags (5-8 lowercase strings).
7. Write 200-400 words of engaging, opinionated content in Australian English (colour, favourite, centre, etc.). Write like a mate who's really into desk setups — casual, slightly cheeky, knowledgeable.
8. Set source to "reddit", sourceUrl to the permalink, sourceAuthor to "u/{post['author']}".

## Required frontmatter format (YAML):
---
title: "Your Title Here"
description: "One sentence description"
date: {date.today().isoformat()}
heroImage: "{post['image_url']}"
source: reddit
sourceUrl: "{post['permalink']}"
sourceAuthor: "u/{post['author']}"
tags: ["tag1", "tag2"]
style: minimal
budget: mid-range
estimatedCostAUD: 2500
featured: false
products:
  - name: "Product Name"
    category: keyboards
    amazonAsin: "B0BF65KYFM"
    priceAUD: 149
    note: "Brief note about this product in the setup"
---

Your markdown content here...

IMPORTANT:
- Output ONLY the frontmatter + markdown. No code fences, no explanations.
- The frontmatter must be valid YAML between --- markers.
- estimatedCostAUD must be a number, not a string.
- Products array must use exact ASINs and prices from the database above.
- Use Australian English throughout."""


def call_openrouter(prompt: str) -> str | None:
    """Call OpenRouter API and return the response text."""
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://deskaddiction.com",
        "X-Title": "DeskAddiction Content Generator",
    }

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": "You are a content writer for DeskAddiction.com, an Australian desk setup affiliate site. You write in Australian English with a casual, opinionated, slightly cheeky tone.",
            },
            {"role": "user", "content": prompt},
        ],
        "max_tokens": 2000,
        "temperature": 0.7,
    }

    try:
        resp = requests.post(
            OPENROUTER_URL, headers=headers, json=payload, timeout=60
        )
        resp.raise_for_status()
        data = resp.json()
        return data["choices"][0]["message"]["content"]
    except requests.RequestException as e:
        print(f"  [ERROR] API call failed: {e}", file=sys.stderr)
        if hasattr(e, "response") and e.response is not None:
            print(f"  Response: {e.response.text[:500]}", file=sys.stderr)
        return None
    except (KeyError, IndexError) as e:
        print(f"  [ERROR] Unexpected API response format: {e}", file=sys.stderr)
        return None


def clean_response(text: str) -> str:
    """Clean up the AI response to ensure it's valid MDX."""
    # Remove code fences if the AI wrapped the output
    text = text.strip()
    if text.startswith("```"):
        # Remove opening fence
        first_newline = text.index("\n")
        text = text[first_newline + 1:]
    if text.endswith("```"):
        text = text[:-3].rstrip()

    # Ensure it starts with ---
    if not text.startswith("---"):
        # Try to find the frontmatter
        idx = text.find("---")
        if idx >= 0:
            text = text[idx:]

    return text


def validate_frontmatter(content: str) -> bool:
    """Basic validation that the content has valid-looking frontmatter."""
    if not content.startswith("---"):
        return False
    # Find closing ---
    second_marker = content.find("---", 3)
    if second_marker < 0:
        return False
    frontmatter = content[3:second_marker].strip()
    # Check required fields exist
    required = ["title:", "description:", "date:", "heroImage:", "source:", "products:"]
    return all(field in frontmatter for field in required)


def main():
    parser = argparse.ArgumentParser(
        description="Generate setup content from scraped Reddit posts"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be generated without calling the API or writing files",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Max posts to process (0 = all)",
    )
    parser.add_argument(
        "--min-score",
        type=int,
        default=100,
        help="Minimum Reddit score to include (default: 100)",
    )
    parser.add_argument(
        "--skip-existing",
        action="store_true",
        default=True,
        help="Skip posts that already have generated content (default: true)",
    )

    args = parser.parse_args()

    if not args.dry_run and not OPENROUTER_API_KEY:
        print("ERROR: OPENROUTER_API_KEY not set in .env file", file=sys.stderr)
        print("Copy .env.example to .env and add your key", file=sys.stderr)
        sys.exit(1)

    # Load inputs
    if not INPUT_FILE.exists():
        print(f"ERROR: No scraped data found at {INPUT_FILE}", file=sys.stderr)
        print("Run reddit_scraper.py first", file=sys.stderr)
        sys.exit(1)

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        posts = json.load(f)

    asin_map = load_asin_map()
    print(f"Loaded {len(posts)} scraped posts and {len(asin_map)} product mappings")

    # Filter by score
    posts = [p for p in posts if p.get("score", 0) >= args.min_score]
    print(f"Posts with score >= {args.min_score}: {len(posts)}")

    if args.limit > 0:
        posts = posts[: args.limit]
        print(f"Limited to {args.limit} posts")

    # Ensure output directory exists
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Get existing slugs to skip
    existing_slugs = set()
    if args.skip_existing:
        existing_slugs = {f.stem for f in OUTPUT_DIR.glob("*.mdx")}
        print(f"Existing content files: {len(existing_slugs)}")

    generated = 0
    skipped = 0
    failed = 0

    for i, post in enumerate(posts):
        slug = slugify(post["title"])

        # Skip if already exists
        if slug in existing_slugs:
            print(f"\n[{i+1}/{len(posts)}] SKIP (exists): {slug}")
            skipped += 1
            continue

        print(f"\n[{i+1}/{len(posts)}] Processing: {post['title'][:60]}...")
        print(f"  Score: {post['score']} | Comments: {post['num_comments']}")
        print(f"  Gear mentions: {', '.join(post.get('gear_mentions', []))[:80]}")
        print(f"  Slug: {slug}")

        if args.dry_run:
            print("  [DRY RUN] Would generate content and save to:")
            print(f"  {OUTPUT_DIR / f'{slug}.mdx'}")
            generated += 1
            continue

        # Build prompt and call API
        prompt = build_prompt(post, asin_map)
        response = call_openrouter(prompt)

        if not response:
            print("  [FAILED] No response from API")
            failed += 1
            continue

        # Clean and validate
        content = clean_response(response)

        if not validate_frontmatter(content):
            print("  [FAILED] Invalid frontmatter in response")
            print(f"  First 200 chars: {content[:200]}")
            failed += 1
            continue

        # Write the file
        output_path = OUTPUT_DIR / f"{slug}.mdx"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)

        print(f"  [OK] Saved to {output_path.name}")
        generated += 1

        # Rate limit between API calls
        if i < len(posts) - 1:
            time.sleep(2)

    print(f"\n--- Summary ---")
    print(f"Generated: {generated}")
    print(f"Skipped:   {skipped}")
    print(f"Failed:    {failed}")
    print(f"Output:    {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
