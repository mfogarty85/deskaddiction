# DeskAddiction.com — Complete Build Guide

> Affiliate site for cool desk setups and gear, targeting Australians.
> Stack: Astro + Tailwind CSS | Hosted: Cloudflare Pages | DNS: GoDaddy | Monetisation: Amazon Associates AU

---

## Table of Contents

1. [Project Structure](#1-project-structure)
2. [Design System](#2-design-system)
3. [Content Schema](#3-content-schema)
4. [Content Pipeline (Reddit/Instagram → Site)](#4-content-pipeline)
5. [Openclaw Master Prompts](#5-openclaw-master-prompts)
6. [Deployment (Cloudflare Pages + GoDaddy DNS)](#6-deployment)
7. [SEO & Affiliate Strategy](#7-seo--affiliate-strategy)
8. [Build Order (Step-by-Step)](#8-build-order)

---

## 1. Project Structure

```
deskaddiction/
├── astro.config.mjs
├── tailwind.config.mjs
├── tsconfig.json
├── package.json
├── public/
│   ├── favicon.svg
│   ├── robots.txt
│   └── images/
│       ├── setups/          # Setup hero images
│       └── gear/            # Product images
├── src/
│   ├── layouts/
│   │   ├── BaseLayout.astro        # HTML shell, meta, nav, footer
│   │   ├── BlogLayout.astro        # Blog post wrapper
│   │   └── SetupLayout.astro       # Setup page wrapper
│   ├── components/
│   │   ├── Nav.astro               # Site navigation
│   │   ├── Footer.astro            # Footer with affiliate disclaimer
│   │   ├── Hero.astro              # Homepage hero
│   │   ├── SetupCard.astro         # Setup preview card (grid)
│   │   ├── GearCard.astro          # Product card with affiliate CTA
│   │   ├── AffiliateLink.astro     # Reusable Amazon AU affiliate link
│   │   ├── ProductGrid.astro       # Responsive product grid
│   │   ├── SetupGallery.astro      # Masonry/grid of setup images
│   │   ├── CategoryNav.astro       # Gear category sidebar/nav
│   │   ├── BlogCard.astro          # Blog post preview
│   │   ├── SEOHead.astro           # Meta tags, OG, structured data
│   │   └── NewsletterSignup.astro  # Email capture (optional)
│   ├── content/
│   │   ├── config.ts               # Content collection schemas (Zod)
│   │   ├── setups/                 # Markdown files for each setup
│   │   │   ├── minimal-developer-setup.md
│   │   │   ├── cozy-wfh-battlestation.md
│   │   │   └── ...
│   │   ├── gear/                   # Markdown files for each product
│   │   │   ├── keychron-k2-pro.md
│   │   │   ├── lg-27-4k-monitor.md
│   │   │   └── ...
│   │   └── blog/                   # Blog posts (MDX or MD)
│   │       ├── best-monitors-under-500-aud.md
│   │       └── ...
│   ├── pages/
│   │   ├── index.astro             # Homepage
│   │   ├── setups/
│   │   │   ├── index.astro         # All setups grid
│   │   │   └── [...slug].astro     # Dynamic setup pages
│   │   ├── gear/
│   │   │   ├── index.astro         # All gear / category overview
│   │   │   ├── [category].astro    # Category listing
│   │   │   └── [...slug].astro     # Individual product page
│   │   ├── blog/
│   │   │   ├── index.astro         # Blog listing
│   │   │   └── [...slug].astro     # Individual blog post
│   │   └── about.astro
│   ├── styles/
│   │   └── global.css              # Tailwind imports + custom styles
│   └── utils/
│       ├── affiliate.ts            # Amazon AU link builder
│       └── seo.ts                  # Structured data generators
```

---

## 2. Design System

### Aesthetic: "Dark Workshop" — moody, dark base with electric accent pops

**Color Palette (Tailwind config):**
```js
colors: {
  // Base
  void: '#0a0a0f',          // Near-black background
  surface: '#141419',        // Cards, elevated surfaces
  'surface-hover': '#1c1c24', // Hover states
  border: '#2a2a35',         // Subtle borders

  // Text
  'text-primary': '#e8e8ed',   // Main text
  'text-secondary': '#8b8b99', // Muted text
  'text-dim': '#55556a',       // Very muted

  // Accents — electric pops
  volt: '#c8ff00',             // PRIMARY accent — electric lime/volt
  'volt-dim': '#a3cc00',
  ember: '#ff6b35',            // Secondary accent — warm orange
  ice: '#00d4ff',              // Tertiary — cool cyan

  // Status
  success: '#00cc88',
  warning: '#ffaa00',
}
```

**Typography:**
- Display/Headings: `"Space Grotesk"` or `"Outfit"` (bold, geometric)
  - ACTUALLY per the frontend skill, avoid Space Grotesk. Use **"Clash Display"** from Fontshare or **"Satoshi"**
- Body: `"General Sans"` or `"Switzer"` from Fontshare (free, high quality)
- Mono (for specs/prices): `"JetBrains Mono"` or `"IBM Plex Mono"`

**Key Visual Elements:**
- Dark backgrounds with subtle noise/grain texture overlay
- Volt (#c8ff00) accent for CTAs, prices, highlights, hover states
- Cards with subtle glass-morphism (backdrop-blur, translucent borders)
- Hover effects: cards lift with a volt glow (`shadow-[0_0_20px_rgba(200,255,0,0.15)]`)
- Image treatment: slight rounded corners, on-hover scale with smooth easing
- Section dividers: subtle gradient lines (volt → transparent)

**Tailwind Config Skeleton:**
```js
// tailwind.config.mjs
export default {
  content: ['./src/**/*.{astro,html,js,jsx,md,mdx,svelte,ts,tsx,vue}'],
  theme: {
    extend: {
      colors: { /* paste palette above */ },
      fontFamily: {
        display: ['"Clash Display"', 'sans-serif'],
        body: ['"Switzer"', 'sans-serif'],
        mono: ['"JetBrains Mono"', 'monospace'],
      },
      backgroundImage: {
        'noise': "url('/images/noise.png')",
        'glow-volt': 'radial-gradient(ellipse at center, rgba(200,255,0,0.08) 0%, transparent 70%)',
      },
    },
  },
  plugins: [],
}
```

---

## 3. Content Schema

### `src/content/config.ts`

```typescript
import { defineCollection, z } from 'astro:content';

const setups = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    description: z.string(),
    date: z.date(),
    heroImage: z.string(),                    // Path to setup photo
    thumbnailImage: z.string().optional(),
    source: z.enum(['reddit', 'instagram', 'original', 'submitted']),
    sourceUrl: z.string().url().optional(),    // Original post URL
    sourceAuthor: z.string().optional(),       // u/username or @handle
    tags: z.array(z.string()),                 // ['minimal', 'developer', 'dual-monitor']
    style: z.enum(['minimal', 'battlestation', 'cozy', 'productivity', 'creative', 'gaming']),
    budget: z.enum(['budget', 'mid-range', 'premium', 'baller']).optional(),
    estimatedCostAUD: z.number().optional(),
    featured: z.boolean().default(false),
    products: z.array(z.object({
      name: z.string(),
      category: z.string(),                   // 'monitor', 'keyboard', etc.
      amazonAsin: z.string().optional(),       // ASIN for AU affiliate link
      affiliateUrl: z.string().url().optional(),
      priceAUD: z.number().optional(),
      note: z.string().optional(),             // "The hero piece of this setup"
    })),
  }),
});

const gear = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    description: z.string(),
    date: z.date(),
    category: z.enum([
      'monitors', 'keyboards', 'mice', 'desks',
      'chairs', 'lighting', 'audio', 'webcams',
      'accessories', 'cables-management', 'decor',
    ]),
    heroImage: z.string(),
    amazonAsin: z.string(),
    affiliateUrl: z.string().url().optional(),
    priceAUD: z.number(),
    rating: z.number().min(1).max(5),          // Our rating
    proscons: z.object({
      pros: z.array(z.string()),
      cons: z.array(z.string()),
    }),
    specs: z.record(z.string()).optional(),     // { "Size": "27\"", "Resolution": "4K" }
    tags: z.array(z.string()),
    featured: z.boolean().default(false),
    bestFor: z.string().optional(),             // "Best budget 4K monitor for Mac"
  }),
});

const blog = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    description: z.string(),
    date: z.date(),
    updatedDate: z.date().optional(),
    heroImage: z.string().optional(),
    category: z.enum(['guides', 'comparisons', 'news', 'tips']),
    tags: z.array(z.string()),
    featured: z.boolean().default(false),
    affiliateProducts: z.array(z.object({
      name: z.string(),
      amazonAsin: z.string(),
      priceAUD: z.number().optional(),
    })).optional(),
  }),
});

export const collections = { setups, gear, blog };
```

### Example Setup Content: `src/content/setups/minimal-developer-setup.md`

```markdown
---
title: "The Zen Developer"
description: "A clean, minimal developer setup built around a single ultrawide and mechanical keyboard. Pure focus energy."
date: 2025-01-15
heroImage: "/images/setups/zen-developer.jpg"
source: reddit
sourceUrl: "https://reddit.com/r/battlestations/..."
sourceAuthor: "u/cleandesk_dev"
tags: ["minimal", "developer", "ultrawide", "mechanical-keyboard"]
style: minimal
budget: mid-range
estimatedCostAUD: 2800
featured: true
products:
  - name: "LG 34WN80C-B 34\" UltraWide"
    category: "monitors"
    amazonAsin: "B086XLLG28"
    priceAUD: 699
    note: "The centrepiece — curved ultrawide gives immersive coding real estate"
  - name: "Keychron K2 Pro"
    category: "keyboards"
    amazonAsin: "B0BF65MSFT"
    priceAUD: 149
    note: "Wireless mechanical with hot-swappable switches"
  - name: "Logitech MX Master 3S"
    category: "mice"
    amazonAsin: "B0B172NY6P"
    priceAUD: 139
  - name: "Autonomous SmartDesk Core"
    category: "desks"
    amazonAsin: "B08L4GCG3W"
    priceAUD: 599
    note: "Standing desk — the unsung hero"
  - name: "BenQ ScreenBar Halo"
    category: "lighting"
    amazonAsin: "B08WT889V3"
    priceAUD: 239
---

This setup proves you don't need a wall of RGB to have a desk that slaps.

Built around a single 34" ultrawide mounted on a gas-spring arm, everything here serves a purpose. The Keychron K2 Pro delivers satisfying thocks without the cable clutter, and the BenQ ScreenBar keeps the workspace lit without screen glare.

The real MVP? Cable management. Whoever built this clearly spent a Saturday afternoon routing everything through the desk's cable tray. The result is chef's-kiss clean.

**Who this is for:** Developers and writers who want zero distractions and maximum focus.
```

### Example Gear Content: `src/content/gear/keychron-k2-pro.md`

```markdown
---
title: "Keychron K2 Pro"
description: "A compact wireless mechanical keyboard with hot-swappable switches that punches way above its price. Perfect for desk setups that need to look clean."
date: 2025-01-10
category: keyboards
heroImage: "/images/gear/keychron-k2-pro.jpg"
amazonAsin: "B0BF65MSFT"
priceAUD: 149
rating: 4.5
proscons:
  pros:
    - "Hot-swappable switches — customise without soldering"
    - "Bluetooth + USB-C + 2.4GHz wireless"
    - "Excellent build quality for the price"
    - "Mac and Windows compatible out of the box"
  cons:
    - "Stock keycaps are just okay"
    - "No wrist rest included"
    - "75% layout takes adjustment if you're used to full-size"
specs:
  Layout: "75% (84 keys)"
  Switches: "Gateron G Pro (Red/Blue/Brown)"
  Connectivity: "Bluetooth 5.1 / USB-C / 2.4GHz"
  Battery: "4000mAh (up to 200hrs)"
  Weight: "663g"
tags: ["mechanical", "wireless", "hot-swap", "compact", "mac-compatible"]
featured: true
bestFor: "Best mid-range wireless mechanical keyboard for Mac users"
---

The Keychron K2 Pro has become the default recommendation in desk setup communities for good reason — it nails the sweet spot between price, build quality, and features.

## Why It's Everywhere

Scroll through r/battlestations for five minutes and you'll spot at least three K2s. The 75% layout keeps it compact without losing function keys, and the wireless connectivity means one less cable cluttering your desk.

## The Hot-Swap Factor

The killer feature is hot-swappable switches. Don't like the stock Gaterons? Pop them out and drop in your favourites — no soldering required. This means your $149 keyboard can sound and feel like a $300+ custom board.

## Australian Pricing

At around $149 AUD on Amazon AU, it's a steal compared to importing from the US. Stock levels can be inconsistent though, so grab one when you see it.

## Verdict

If you're building a clean desk setup and want a mechanical keyboard that looks great, sounds great, and won't require a second mortgage — the K2 Pro is it.
```

### Example Blog Content: `src/content/blog/best-monitors-under-500-aud.md`

```markdown
---
title: "Best Monitors Under $500 AUD for Your Desk Setup in 2025"
description: "We tested and compared the top monitors under $500 AUD. Whether you're coding, creating, or just want a gorgeous display — here are our picks."
date: 2025-02-01
category: comparisons
tags: ["monitors", "budget", "comparison", "4k", "ultrawide"]
heroImage: "/images/blog/monitors-under-500.jpg"
featured: true
affiliateProducts:
  - name: "LG 27UP850N-W"
    amazonAsin: "B09BP3K2HM"
    priceAUD: 449
  - name: "Dell S2722QC"
    amazonAsin: "B09DTDRJWX"
    priceAUD: 399
  - name: "Samsung M7 Smart Monitor"
    amazonAsin: "B09Y1MJXLZ"
    priceAUD: 479
---

Finding a great monitor under $500 AUD used to mean serious compromises. Not anymore.

The 2025 monitor market has gotten seriously competitive, with 4K panels dropping below $450 and ultrawide options hovering just above the $500 mark. We've rounded up the best options currently available on Amazon AU.

## Our Testing Criteria

...rest of blog content...
```

---

## 4. Content Pipeline (Reddit/Instagram → Site)

This is the secret weapon. Instead of manually creating content, use a pipeline to discover setups and products, then use AI to turn them into structured content.

### 4a. Reddit Scraping Strategy

**Target Subreddits:**
- r/battlestations (600K+ members — the goldmine)
- r/desksetup
- r/macsetups
- r/workspaces
- r/AverageBattlestations (budget-friendly content)
- r/cozyplaces (crossover desk content)

**What to Scrape:**
- Post title, image URLs, upvote count
- Comments (users often list their gear in comments)
- Author username (for attribution)
- Post URL (for sourceUrl in schema)

**Technical Approach:**
```
Reddit JSON API (no auth needed for public posts):
https://www.reddit.com/r/battlestations/top/.json?t=month&limit=50

Each post → extract:
  - data.title
  - data.url (image)
  - data.permalink
  - data.author
  - data.score (upvotes)
  - data.num_comments
  
Then fetch comments:
https://www.reddit.com/r/battlestations/comments/{post_id}/.json

Look for OP's comment listing gear (often the first or most upvoted comment)
```

**Python Scraper Script (for Openclaw to build):**
```python
# scraper/reddit_scraper.py
import requests
import json
import time

SUBREDDITS = ['battlestations', 'desksetup', 'macsetups']
HEADERS = {'User-Agent': 'DeskAddiction/1.0'}

def scrape_subreddit(sub, sort='top', time_filter='month', limit=50):
    url = f'https://www.reddit.com/r/{sub}/{sort}.json?t={time_filter}&limit={limit}'
    resp = requests.get(url, headers=HEADERS)
    data = resp.json()

    posts = []
    for child in data['data']['children']:
        post = child['data']
        # Only image posts
        if post.get('post_hint') == 'image' or post['url'].endswith(('.jpg', '.png')):
            posts.append({
                'title': post['title'],
                'image_url': post['url'],
                'permalink': f"https://reddit.com{post['permalink']}",
                'author': post['author'],
                'score': post['score'],
                'post_id': post['id'],
                'subreddit': sub,
            })
    return posts

def get_gear_from_comments(post_id, subreddit):
    url = f'https://www.reddit.com/r/{subreddit}/comments/{post_id}.json'
    resp = requests.get(url, headers=HEADERS)
    comments = resp.json()[1]['data']['children']

    # Get OP's comments and top-level comments mentioning gear
    gear_comments = []
    for c in comments:
        body = c['data'].get('body', '')
        # Look for gear-listing patterns
        if any(kw in body.lower() for kw in ['monitor', 'keyboard', 'mouse', 'desk', 'chair', 'keychron', 'ikea', 'lg', 'samsung', 'logitech']):
            gear_comments.append(body)
    return gear_comments

# Main
all_posts = []
for sub in SUBREDDITS:
    posts = scrape_subreddit(sub)
    for post in posts:
        post['gear_comments'] = get_gear_from_comments(post['post_id'], sub)
        time.sleep(2)  # Rate limit
    all_posts.extend(posts)

with open('scraped_setups.json', 'w') as f:
    json.dump(all_posts, f, indent=2)

print(f"Scraped {len(all_posts)} setups")
```

### 4b. Instagram Strategy

Instagram scraping is harder (API restrictions), but options include:

1. **Manual curation** — follow accounts like @minimalsetups, @setupinspiration, @desksetupofficial, browse hashtags (#desksetup #battlestation #wfhsetup)
2. **Apify or similar** — Use Apify's Instagram Scraper actor for hashtag/profile scraping
3. **Embed approach** — Instagram oEmbed API can generate embed codes for posts (with permission/attribution)

**Key Instagram accounts to monitor:**
- @minimalsetups (300K+)
- @setupinspiration
- @desksetupofficial
- @workspacegoals
- @setupscene

**Best approach:** Manually curate Instagram setups into a spreadsheet/JSON, then feed into the AI pipeline. This avoids TOS issues and lets you pick the best content.

### 4c. AI Processing Pipeline (scraped data → Astro content)

This is where Openclaw shines. Take the raw scraped data and transform it:

```
scraped_setups.json
        ↓
   [Openclaw/AI]
        ↓
   For each setup:
   1. Analyse the image (if possible) or gear comments
   2. Identify products mentioned
   3. Look up Amazon AU ASINs for each product
   4. Generate a compelling setup title & description
   5. Assign tags, style, budget tier
   6. Estimate total cost in AUD
   7. Write 200-400 word setup description
   8. Output as frontmatter + markdown matching the schema
        ↓
   src/content/setups/{slug}.md
```

---

## 5. Openclaw Master Prompts

These are the prompts to give to Openclaw (via OpenRouter) for autonomous site building. Run them in order.

---

### PROMPT 1: Project Scaffolding

```
You are building an Astro static site called "DeskAddiction" — an Australian affiliate site for desk setups and gear.

Tech stack:
- Astro 4.x with content collections
- Tailwind CSS 3.x
- @astrojs/sitemap, @astrojs/mdx
- Deployed to Cloudflare Pages

Create the full project from scratch with:

1. `package.json` with all dependencies
2. `astro.config.mjs` with sitemap (site: 'https://deskaddiction.com'), tailwind, and mdx integrations
3. `tailwind.config.mjs` with this custom theme:
   - Colors: void (#0a0a0f), surface (#141419), surface-hover (#1c1c24), border (#2a2a35), text-primary (#e8e8ed), text-secondary (#8b8b99), text-dim (#55556a), volt (#c8ff00), volt-dim (#a3cc00), ember (#ff6b35), ice (#00d4ff)
   - Fonts: display ("Clash Display"), body ("Switzer"), mono ("JetBrains Mono")
   - Custom backgroundImage for noise texture and volt glow radial gradient
4. `src/styles/global.css` with Tailwind directives and base styles (dark background, noise overlay, smooth scrolling)
5. `tsconfig.json` with strict mode and path aliases
6. `public/robots.txt` allowing all crawlers, pointing to sitemap

The site aesthetic is "Dark Workshop" — moody near-black backgrounds, electric lime/volt (#c8ff00) accent pops, glass-morphic cards, and premium typography. Import fonts from Fontshare CDN.

Do NOT create any pages or components yet — just the config and foundation files.
```

---

### PROMPT 2: Content Collections Schema

```
In the DeskAddiction Astro project, create `src/content/config.ts` with three content collections:

[Paste the full content schema from Section 3 above]

Make sure to import defineCollection and z from 'astro:content'.
```

---

### PROMPT 3: Layout & Core Components

```
Create the layout and core components for DeskAddiction. The design is "Dark Workshop" — near-black backgrounds (#0a0a0f), volt (#c8ff00) accents, glass-morphic cards.

LAYOUTS:
1. `src/layouts/BaseLayout.astro` — Full HTML shell with:
   - SEOHead component integration (title, description, og:image props)
   - Fontshare font imports (Clash Display, Switzer)
   - JetBrains Mono from Google Fonts
   - Background noise texture overlay (CSS pseudo-element)
   - Nav and Footer components
   - Slot for page content
   - Smooth scroll, selection color = volt

2. `src/layouts/SetupLayout.astro` — Extends BaseLayout, adds:
   - Full-width hero image with gradient overlay
   - Setup title, description, source attribution
   - Product list sidebar/section
   - Back to setups link

3. `src/layouts/BlogLayout.astro` — Extends BaseLayout, adds:
   - Article header with date, category badge, reading time
   - Prose styles (light text on dark, links in volt)
   - Table of contents (auto-generated from headings)
   - Related products sidebar

COMPONENTS:
1. `Nav.astro` — Sticky top nav, transparent → surface on scroll (needs tiny JS)
   - Logo text "DESK ADDICTION" in Clash Display, "DESK" in text-primary, "ADDICTION" in volt
   - Links: Setups, Gear, Blog, About
   - Mobile hamburger menu

2. `Footer.astro` — Dark footer with:
   - Amazon Associates AU affiliate disclaimer (legally required)
   - "DeskAddiction is a participant in the Amazon Services LLC Associates Program"
   - Site links, copyright
   - "Made with ☕ in Australia"

3. `SEOHead.astro` — Props: title, description, image, url, type
   - Standard meta tags
   - Open Graph tags
   - Twitter card tags
   - JSON-LD structured data (WebSite schema)
   - Canonical URL

4. `SetupCard.astro` — Card for setup grid
   - Image with hover zoom effect
   - Title overlay at bottom
   - Style badge (e.g. "Minimal", "Battlestation")
   - Budget badge
   - Hover: lift + volt glow shadow

5. `GearCard.astro` — Product card
   - Product image
   - Name, category badge
   - Price in AUD (volt color)
   - Star rating
   - "View on Amazon" CTA button (volt bg, dark text)

6. `AffiliateLink.astro` — Props: asin, text, class
   - Generates Amazon AU affiliate URL: https://www.amazon.com.au/dp/{asin}?tag=deskaddiction-22
   - Opens in new tab, rel="nofollow sponsored"
   - Default styled as volt button

7. `ProductGrid.astro` — Responsive grid of GearCards
   - Props: products array, columns (default 3)

8. `SetupGallery.astro` — Responsive masonry-style grid of SetupCards
   - Filterable by style/tag (client-side JS)

9. `BlogCard.astro` — Blog post preview
   - Hero image thumbnail
   - Title, description excerpt
   - Date, category badge
   - Read more link

Use Tailwind classes throughout. All cards should have:
- bg-surface border border-border rounded-xl
- hover:border-volt/30 transition-all duration-300
- hover:shadow-[0_0_30px_rgba(200,255,0,0.1)]
```

---

### PROMPT 4: Pages

```
Create all pages for DeskAddiction:

1. `src/pages/index.astro` — Homepage
   - Hero section: Large headline "Feed Your Desk Addiction" with volt highlight on "Addiction"
   - Subtitle: "Curated desk setups and gear for Australians who take their workspace seriously"
   - CTA buttons: "Browse Setups" (volt) and "Shop Gear" (outline)
   - Featured setups section (3-4 cards from featured: true)
   - Featured gear section
   - Latest blog posts section
   - Newsletter signup (optional)

2. `src/pages/setups/index.astro` — All Setups
   - Page title with count
   - Filter bar: All, Minimal, Battlestation, Cozy, Productivity, Creative, Gaming
   - SetupGallery component with all setups
   - Sorted by date desc

3. `src/pages/setups/[...slug].astro` — Individual Setup
   - Uses SetupLayout
   - getStaticPaths from setups collection
   - Full setup page with hero, description, product list with affiliate links

4. `src/pages/gear/index.astro` — All Gear
   - Category grid (monitors, keyboards, mice, desks, chairs, etc.)
   - Each category shows icon/image and count
   - Featured products below

5. `src/pages/gear/[category].astro` — Category Page
   - getStaticPaths from unique categories in gear collection
   - Category title and description
   - ProductGrid of all products in category
   - Sort by: Featured, Price, Rating

6. `src/pages/gear/[...slug].astro` — Individual Product
   - Product hero image
   - Name, price, rating
   - Pros/Cons list
   - Specs table
   - Full review content
   - Large "Buy on Amazon AU" CTA
   - "Seen in these setups" section (cross-reference)

7. `src/pages/blog/index.astro` — Blog listing
   - BlogCards in grid
   - Filter by category

8. `src/pages/blog/[...slug].astro` — Individual blog post
   - Uses BlogLayout
   - Renders MDX content
   - Inline affiliate product cards

9. `src/pages/about.astro` — About page
   - What DeskAddiction is about
   - Affiliate disclosure
   - Contact info
```

---

### PROMPT 5: Sample Content Generation

```
Generate 6 desk setup content files for DeskAddiction matching this schema:

[paste setup schema]

Create these setups:
1. "The Zen Developer" — minimal single-ultrawide dev setup (~$2,800 AUD)
2. "Cosy WFH Battlestation" — warm-toned home office with plants (~$3,500 AUD)
3. "Budget Beast" — impressive setup under $1,000 AUD
4. "The Creative Suite" — dual-monitor creative/design setup (~$4,000 AUD)
5. "RGB Command Centre" — full gaming battlestation (~$5,000 AUD)
6. "The Standing Desk Convert" — ergonomic standing desk setup (~$2,200 AUD)

For each:
- Use real products available on Amazon AU with realistic ASINs
- Write 200-400 words of engaging, opinionated content
- Assign appropriate tags, style, budget tier
- Source: 'original' for now
- All products should have realistic AUD prices (check Amazon AU pricing)
- Make the writing voice casual, opinionated, Australian-friendly (use "colour" not "color", "$AUD" etc.)

Also generate 8 gear/product review files covering:
- 2 monitors (one budget, one premium)
- 2 keyboards (one mechanical, one ergonomic)
- 1 mouse
- 1 desk
- 1 chair
- 1 lighting product

And 3 blog posts:
- "Best Monitors Under $500 AUD in 2025"
- "The Complete Desk Setup Starter Guide for Beginners"
- "Mechanical Keyboards: Are They Worth It?"
```

---

### PROMPT 6: Reddit Scraper Tool

```
Create a Python script at `tools/reddit_scraper.py` that:

1. Scrapes top posts from r/battlestations, r/desksetup, r/macsetups
2. For each post, fetches comments looking for gear lists
3. Outputs structured JSON matching this format:

{
  "posts": [
    {
      "title": "My minimal setup",
      "image_url": "https://i.redd.it/...",
      "permalink": "https://reddit.com/r/battlestations/...",
      "author": "u/username",
      "score": 1234,
      "subreddit": "battlestations",
      "gear_comments": ["Monitor: LG 27\" 4K\nKeyboard: Keychron K2\n..."]
    }
  ]
}

Requirements:
- Use only requests library (no PRAW, keep it simple)
- Rate limit: 2 second delay between requests
- Accept CLI args: --subreddits, --sort (top/hot/new), --time (day/week/month), --limit
- Save to tools/output/scraped_setups.json
- Handle errors gracefully
- No Reddit API auth needed (use .json endpoints)
```

---

### PROMPT 7: Content Generator (AI-Powered)

```
Create a Python script at `tools/content_generator.py` that:

1. Reads `tools/output/scraped_setups.json` (from Reddit scraper)
2. For each scraped post, uses the OpenRouter API to:
   a. Parse the gear_comments to extract product names and categories
   b. Generate a setup title, description, tags, style, budget tier
   c. Write 200-400 words of engaging content
   d. Output a complete Astro content markdown file matching the setup schema
3. Saves generated files to `src/content/setups/{slug}.md`

OpenRouter API setup:
- Base URL: https://openrouter.ai/api/v1/chat/completions
- API key from env var: OPENROUTER_API_KEY
- Model: anthropic/claude-sonnet-4-20250514 (or configurable)

The AI prompt for each setup should:
- Generate Australian-friendly copy (colour, favourite, etc.)
- Be opinionated and engaging, not generic
- Correctly identify products and suggest Amazon AU ASINs
- Assign realistic AUD prices

Include a --dry-run flag that prints output without saving files.
```

---

### PROMPT 8: Amazon ASIN Lookup Utility

```
Create a utility at `tools/asin_lookup.py` that:

1. Takes a product name as input
2. Searches Amazon AU for the product
3. Returns the ASIN, current price in AUD, product title, and image URL
4. Can be used as a module by content_generator.py

Approach: Use Amazon's Product Advertising API (PA-API 5.0) if credentials are available,
otherwise fall back to a simple scraping approach or manual ASIN mapping.

Also create `tools/asin_map.json` — a manual mapping of common desk setup products to ASINs:
{
  "Keychron K2 Pro": { "asin": "B0BF65MSFT", "priceAUD": 149 },
  "Logitech MX Master 3S": { "asin": "B0B172NY6P", "priceAUD": 139 },
  ...
}

Include 30+ common desk setup products with real Amazon AU ASINs.
```

---

### PROMPT 9: Affiliate Link Infrastructure

```
Create the affiliate link utility for DeskAddiction:

1. `src/utils/affiliate.ts`:
   - AMAZON_AU_TAG = 'deskaddiction-22' (or your actual tag)
   - buildAmazonUrl(asin: string): string — returns https://www.amazon.com.au/dp/{asin}?tag={AMAZON_AU_TAG}
   - Exports tag constant for use in components

2. Update the AffiliateLink.astro component to use this utility

3. Create `src/utils/seo.ts`:
   - generateProductSchema(product) — JSON-LD Product schema
   - generateArticleSchema(post) — JSON-LD Article schema
   - generateBreadcrumbSchema(items) — JSON-LD BreadcrumbList
   - generateWebsiteSchema() — JSON-LD WebSite schema with SearchAction
```

---

## 6. Deployment

### Cloudflare Pages Setup

1. Push project to GitHub repo
2. In Cloudflare Dashboard → Pages → Create Project → Connect to GitHub
3. Build settings:
   - Framework preset: Astro
   - Build command: `npm run build`
   - Build output directory: `dist`
4. Deploy

### GoDaddy DNS → Cloudflare Pages

1. In Cloudflare Pages, go to Custom Domains → Add `deskaddiction.com`
2. Cloudflare will give you a CNAME target (e.g., `deskaddiction-com.pages.dev`)
3. In GoDaddy DNS:
   - Delete any existing A records for `@`
   - Add CNAME record: `@` → `deskaddiction-com.pages.dev`
   - Add CNAME record: `www` → `deskaddiction-com.pages.dev`
4. Wait for DNS propagation (up to 48hrs, usually faster)

**Alternative (recommended):** Transfer DNS to Cloudflare entirely for faster propagation and free SSL.

### Environment Variables (Cloudflare Pages)

```
SITE_URL=https://deskaddiction.com
AMAZON_AU_TAG=deskaddiction-22
```

---

## 7. SEO & Affiliate Strategy

### On-Page SEO Checklist

- [ ] Unique title tag per page (<60 chars)
- [ ] Meta description per page (<155 chars)
- [ ] Open Graph tags (og:title, og:description, og:image)
- [ ] JSON-LD structured data (Product, Article, BreadcrumbList, WebSite)
- [ ] Canonical URLs
- [ ] XML sitemap (auto-generated by @astrojs/sitemap)
- [ ] robots.txt
- [ ] Alt text on all images
- [ ] Internal linking between setups ↔ gear ↔ blog
- [ ] Fast load times (static site + Cloudflare CDN = sorted)

### Content Strategy for Traffic

**High-Intent Blog Posts (target purchase-ready searchers):**
- "Best [product] in Australia 2025" (e.g., "Best Standing Desk Australia 2025")
- "Best [product] Under $[price] AUD"
- "[Product A] vs [Product B] Australia"
- "[Product] Review Australia"

**Informational Content (top of funnel):**
- "How to Set Up the Perfect Home Office"
- "Desk Setup Ideas for Small Spaces"
- "Cable Management Guide"
- "Ergonomic Desk Setup Checklist"

**Setup Galleries (shareable, social traffic):**
- Curated setup collections by style
- "Setup of the Week" series
- Budget challenge setups

### Affiliate Compliance

**Required on every page with affiliate links:**
> "DeskAddiction is a participant in the Amazon Services LLC Associates Program, an affiliate advertising program. We earn from qualifying purchases. Prices are in AUD and may vary."

**In the footer AND on a dedicated disclosure page.**

### Amazon Associates AU Notes

- Tag format: `deskaddiction-22` (apply at https://affiliate-program.amazon.com.au)
- Link format: `https://www.amazon.com.au/dp/{ASIN}?tag=deskaddiction-22`
- Cookie duration: 24 hours
- Commission rates vary by category (typically 1-10%)
- Must disclose affiliate relationship on every page with links

---

## 8. Build Order (Step-by-Step)

Run these Openclaw prompts in this exact order:

```
Step 1: PROMPT 1 → Project scaffolding (config files, tailwind, astro config)
Step 2: PROMPT 2 → Content collection schemas
Step 3: PROMPT 3 → Layouts and all components
Step 4: PROMPT 4 → All pages
Step 5: PROMPT 5 → Sample content (setups, gear, blog posts)
Step 6: PROMPT 9 → Affiliate link utility and SEO utils
Step 7: Test locally with `npm run dev`
Step 8: Fix any build errors
Step 9: PROMPT 6 → Reddit scraper tool
Step 10: PROMPT 7 → AI content generator
Step 11: PROMPT 8 → ASIN lookup utility
Step 12: Run scraper → Generate content → Build → Deploy
```

### Post-Launch Automation

Once the site is live, the ongoing workflow is:

```
Weekly:
1. Run reddit_scraper.py → fresh setups
2. Run content_generator.py → AI-written content from scraped data
3. Review generated content, edit if needed
4. git push → auto-deploys via Cloudflare Pages

Monthly:
- Check Amazon AU prices are still accurate
- Update any broken ASINs
- Write 2-3 manual blog posts targeting SEO keywords
- Check Google Search Console for indexing issues
```

---

## Quick Reference

| Item | Value |
|------|-------|
| Domain | deskaddiction.com |
| DNS | GoDaddy (consider migrating to Cloudflare) |
| Hosting | Cloudflare Pages |
| Framework | Astro 4.x |
| Styling | Tailwind CSS 3.x |
| Affiliate Program | Amazon Associates AU |
| Affiliate Tag | deskaddiction-22 |
| Link Format | `amazon.com.au/dp/{ASIN}?tag=deskaddiction-22` |
| Primary Accent | #c8ff00 (volt/electric lime) |
| Target Audience | Australians building desk setups |
| Content Sources | Reddit, Instagram, Original |
| AI Tools | Openclaw via OpenRouter |

---

*Built with a deep, possibly unhealthy appreciation for clean desk setups.*
