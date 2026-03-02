#!/usr/bin/env python3
"""
Reddit scraper for desk setup posts.

Uses Reddit's public JSON API (no auth required) to scrape top posts
from desk setup subreddits and extract gear mentions from comments.

Usage:
    python tools/reddit_scraper.py
    python tools/reddit_scraper.py --subreddits battlestations macsetups --sort top --time week --limit 10
"""

import argparse
import io
import json
import re
import sys
import time
from pathlib import Path

import requests

# Fix Windows console encoding for emoji/unicode in Reddit titles
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

DEFAULT_SUBREDDITS = ["battlestations", "desksetup", "macsetups"]
OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_FILE = OUTPUT_DIR / "scraped_setups.json"

GEAR_KEYWORDS = [
    "monitor", "keyboard", "mouse", "desk", "chair", "headphone", "headset",
    "webcam", "microphone", "mic", "speaker", "light", "lamp", "screenbar",
    "keychron", "logitech", "razer", "corsair", "steelseries", "hyperx",
    "dell", "samsung", "lg", "asus", "benq", "aoc",
    "ikea", "flexispot", "autonomous", "uplift",
    "secretlab", "herman miller", "steelcase",
    "rode", "blue yeti", "elgato", "sony", "bose", "apple",
    "mx master", "mx keys", "g pro", "g502",
    "ultrawide", "4k", "1440p", "144hz", "240hz",
    "mechanical", "hot-swap", "cherry mx", "gateron",
    "usb-c", "thunderbolt", "hub", "dock",
    "arm", "mount", "stand", "riser", "mat", "pad",
]

USER_AGENT = "DeskAddiction/1.0 (content research bot)"
REQUEST_DELAY = 2  # seconds between requests


def fetch_json(url: str) -> dict | None:
    """Fetch JSON from a URL with rate limiting and error handling."""
    headers = {"User-Agent": USER_AGENT}
    try:
        resp = requests.get(url, headers=headers, timeout=15)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as e:
        print(f"  [ERROR] Failed to fetch {url}: {e}", file=sys.stderr)
        return None


def scrape_subreddit(subreddit: str, sort: str, time_filter: str, limit: int) -> list[dict]:
    """Scrape posts from a single subreddit."""
    print(f"\n--- Scraping r/{subreddit} ({sort}/{time_filter}, limit={limit}) ---")

    url = f"https://www.reddit.com/r/{subreddit}/{sort}.json"
    params = {"t": time_filter, "limit": min(limit, 100)}

    data = fetch_json(f"{url}?{'&'.join(f'{k}={v}' for k, v in params.items())}")
    if not data or "data" not in data:
        print(f"  No data returned for r/{subreddit}")
        return []

    posts = []
    children = data["data"].get("children", [])
    print(f"  Found {len(children)} posts")

    for child in children[:limit]:
        post_data = child.get("data", {})

        # Skip non-image posts
        url_hint = post_data.get("post_hint", "")
        is_image = url_hint == "image" or post_data.get("is_gallery", False)
        has_image_url = any(
            post_data.get("url", "").endswith(ext)
            for ext in (".jpg", ".jpeg", ".png", ".webp")
        )

        if not is_image and not has_image_url:
            continue

        # Extract image URL
        image_url = ""
        if post_data.get("is_gallery"):
            # Gallery post — grab the first image from media_metadata
            media = post_data.get("media_metadata", {})
            for item in media.values():
                if item.get("status") == "valid" and "s" in item:
                    image_url = item["s"].get("u", "").replace("&amp;", "&")
                    break
        else:
            image_url = post_data.get("url", "")
            # Use preview image if main URL isn't a direct image
            if not has_image_url:
                try:
                    previews = post_data["preview"]["images"][0]["source"]
                    image_url = previews["url"].replace("&amp;", "&")
                except (KeyError, IndexError):
                    pass

        if not image_url:
            continue

        post = {
            "subreddit": subreddit,
            "title": post_data.get("title", ""),
            "author": post_data.get("author", "[deleted]"),
            "score": post_data.get("score", 0),
            "permalink": f"https://reddit.com{post_data.get('permalink', '')}",
            "image_url": image_url,
            "created_utc": post_data.get("created_utc", 0),
            "num_comments": post_data.get("num_comments", 0),
            "gear_mentions": [],
            "comment_snippets": [],
        }

        posts.append(post)
        print(f"  + {post['title'][:60]}... (score: {post['score']})")

    return posts


def scrape_comments(post: dict, max_comments: int = 50) -> dict:
    """Fetch comments for a post and extract gear mentions."""
    permalink = post["permalink"]
    if permalink.endswith("/"):
        permalink = permalink[:-1]

    url = f"{permalink}.json?limit={max_comments}&sort=top"
    print(f"  Fetching comments for: {post['title'][:50]}...")

    data = fetch_json(url)
    if not data or len(data) < 2:
        return post

    gear_mentions = set()
    comment_snippets = []

    def walk_comments(node):
        """Recursively walk the comment tree."""
        if isinstance(node, dict):
            if node.get("kind") == "t1":
                body = node.get("data", {}).get("body", "")
                body_lower = body.lower()

                # Check for gear keyword matches
                matches = [kw for kw in GEAR_KEYWORDS if kw in body_lower]
                if matches:
                    gear_mentions.update(matches)
                    # Keep the comment snippet (first 500 chars)
                    comment_snippets.append({
                        "author": node["data"].get("author", "[deleted]"),
                        "body": body[:500],
                        "score": node["data"].get("score", 0),
                        "matched_keywords": matches,
                    })

                # Walk replies
                replies = node.get("data", {}).get("replies", "")
                if isinstance(replies, dict):
                    walk_comments(replies)

            elif node.get("kind") == "Listing":
                for child in node.get("data", {}).get("children", []):
                    walk_comments(child)

    for listing in data:
        walk_comments(listing)

    post["gear_mentions"] = sorted(gear_mentions)
    # Keep the top 10 most relevant comment snippets by score
    post["comment_snippets"] = sorted(
        comment_snippets, key=lambda c: c["score"], reverse=True
    )[:10]

    keyword_count = len(gear_mentions)
    snippet_count = len(post["comment_snippets"])
    print(f"    Found {keyword_count} gear keywords in {snippet_count} relevant comments")

    return post


def main():
    parser = argparse.ArgumentParser(
        description="Scrape desk setup posts from Reddit"
    )
    parser.add_argument(
        "--subreddits",
        nargs="+",
        default=DEFAULT_SUBREDDITS,
        help=f"Subreddits to scrape (default: {', '.join(DEFAULT_SUBREDDITS)})",
    )
    parser.add_argument(
        "--sort",
        choices=["top", "hot", "new"],
        default="top",
        help="Sort method (default: top)",
    )
    parser.add_argument(
        "--time",
        choices=["day", "week", "month", "year", "all"],
        default="week",
        help="Time filter for 'top' sort (default: week)",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=10,
        help="Max posts per subreddit (default: 10)",
    )
    parser.add_argument(
        "--skip-comments",
        action="store_true",
        help="Skip comment scraping (faster, less data)",
    )

    args = parser.parse_args()

    print(f"DeskAddiction Reddit Scraper")
    print(f"Subreddits: {', '.join(args.subreddits)}")
    print(f"Sort: {args.sort} | Time: {args.time} | Limit: {args.limit}/sub")

    all_posts = []

    for subreddit in args.subreddits:
        posts = scrape_subreddit(subreddit, args.sort, args.time, args.limit)
        all_posts.extend(posts)
        time.sleep(REQUEST_DELAY)

    if not args.skip_comments:
        print(f"\n--- Fetching comments for {len(all_posts)} posts ---")
        for i, post in enumerate(all_posts):
            all_posts[i] = scrape_comments(post)
            time.sleep(REQUEST_DELAY)

    # Sort by score descending
    all_posts.sort(key=lambda p: p["score"], reverse=True)

    # Save output
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(all_posts, f, indent=2, ensure_ascii=False)

    print(f"\n--- Done ---")
    print(f"Scraped {len(all_posts)} posts total")
    print(f"Saved to {OUTPUT_FILE}")

    # Quick stats
    with_gear = sum(1 for p in all_posts if p["gear_mentions"])
    print(f"Posts with gear mentions: {with_gear}/{len(all_posts)}")


if __name__ == "__main__":
    main()
