# DeskAddiction.com — Complete Beginner's Guide

> Everything you need, step by step, from "I have a domain" to "my site is live."
> No steps skipped. No assumed knowledge.

---

## What We're Building

A website called **DeskAddiction.com** that shows off cool desk setups and recommends gear to Australians, earning you commission through Amazon affiliate links every time someone buys something you recommend.

**The tools:**

| Tool | What it does | Cost |
|------|-------------|------|
| Claude Code Max (GSD mode) | Builds the entire site for you | Already paying for it |
| VS Code | Where you see/edit the code | Free |
| GitHub | Stores your code online | Free |
| Cloudflare Pages | Hosts your website for free | Free |
| GoDaddy | Where your domain name lives | Already own it |
| Openclaw + OpenRouter | Automates ongoing content later | ~$0.50/week |

---

## Phase 1: Set Up Your Computer (One-Time)

### Step 1.1 — Install VS Code

1. Go to [https://code.visualstudio.com](https://code.visualstudio.com)
2. Download for your operating system (Mac/Windows/Linux)
3. Install it like any normal app
4. Open it up — you'll see a welcome screen

### Step 1.2 — Install Node.js

Node.js is what runs the website code on your computer during development.

1. Go to [https://nodejs.org](https://nodejs.org)
2. Download the **LTS** version (the green button — LTS means "stable")
3. Install it
4. To check it worked, open VS Code and press:
   - **Mac:** `Ctrl + ~` (backtick, the key above Tab)
   - **Windows:** `Ctrl + ~`
   - This opens the **Terminal** — a text area at the bottom of VS Code
5. Type this and press Enter:
   ```
   node --version
   ```
   You should see something like `v22.x.x`. If you do, you're good.

### Step 1.3 — Install Git

Git tracks changes to your code and lets you push it to GitHub.

1. Go to [https://git-scm.com/downloads](https://git-scm.com/downloads)
2. Download and install for your OS
3. In the VS Code terminal, type:
   ```
   git --version
   ```
   You should see something like `git version 2.x.x`

### Step 1.4 — Create a GitHub Account

1. Go to [https://github.com](https://github.com)
2. Sign up for a free account
3. In the VS Code terminal, set your identity (replace with your details):
   ```
   git config --global user.name "Your Name"
   git config --global user.email "your@email.com"
   ```

### Step 1.5 — Install Claude Code

Claude Code is the AI that will build your entire site. You already have Max with GSD.

1. In the VS Code terminal, type:
   ```
   npm install -g @anthropic-ai/claude-code
   ```
2. Once installed, type:
   ```
   claude
   ```
3. It will ask you to log in — follow the prompts to authenticate with your Anthropic account
4. Once you see the Claude Code prompt, type `/exit` to close it for now

---

## Phase 2: Create the Project Folder

### Step 2.1 — Create and open the project folder

In the VS Code terminal:

```bash
# Mac/Linux:
mkdir -p ~/projects/deskaddiction
cd ~/projects/deskaddiction

# Windows:
mkdir %USERPROFILE%\projects\deskaddiction
cd %USERPROFILE%\projects\deskaddiction
```

Then open this folder in VS Code:
- Click **File → Open Folder**
- Navigate to the `deskaddiction` folder you just created
- Click **Open**

### Step 2.2 — Initialise Git

In the VS Code terminal (make sure you're in the deskaddiction folder):

```bash
git init
```

This tells Git to start tracking this folder.

---

## Phase 3: Let Claude Code Build Everything

This is where the magic happens. You're going to give Claude Code one big prompt and let GSD mode build the entire site.

### Step 3.1 — Start Claude Code in GSD mode

In the VS Code terminal, make sure you're in your project folder, then:

```bash
claude
```

Once Claude Code is running, type:

```
/model opus
```

This ensures you're using the most capable model.

### Step 3.2 — Paste the Master Build Prompt

Copy and paste the ENTIRE prompt below into Claude Code. This is the single instruction that builds your whole site. It's long — that's okay. Just paste it all at once.

---

```
Build a complete Astro static site for "DeskAddiction.com" — an Australian affiliate site for desk setups and gear. I want the full site, ready to deploy to Cloudflare Pages. Build everything from scratch in this directory.

## TECH STACK
- Astro 4.x with content collections
- Tailwind CSS 3.x
- @astrojs/sitemap and @astrojs/mdx integrations
- TypeScript
- Site URL: https://deskaddiction.com

## DESIGN: "Dark Workshop"
Moody, near-black backgrounds with electric accent pops. Premium feel, not gamery.

Color palette (add to Tailwind config):
- void: #0a0a0f (background)
- surface: #141419 (cards)
- surface-hover: #1c1c24
- border: #2a2a35
- text-primary: #e8e8ed
- text-secondary: #8b8b99
- text-dim: #55556a
- volt: #c8ff00 (PRIMARY accent — electric lime)
- volt-dim: #a3cc00
- ember: #ff6b35 (secondary accent)
- ice: #00d4ff (tertiary accent)

Typography (import from CDN):
- Display/Headings: "Clash Display" from https://api.fontshare.com/v2/css?f[]=clash-display@400,500,600,700&display=swap
- Body: "Switzer" from https://api.fontshare.com/v2/css?f[]=switzer@400,500,600&display=swap
- Mono: "JetBrains Mono" from Google Fonts

Visual style:
- Cards: bg-surface, border border-border, rounded-xl, on hover: border-volt/30, shadow-[0_0_30px_rgba(200,255,0,0.1)], transition-all duration-300
- Subtle noise/grain texture overlay on backgrounds
- Volt accent on CTAs, prices, active states, hover effects
- Images: rounded-lg, hover scale effect with smooth easing

## SITE STRUCTURE & PAGES

### Layouts:
1. BaseLayout.astro — HTML shell, font imports, noise overlay, Nav + Footer, slot
2. SetupLayout.astro — Hero image, setup title, product sidebar, extends Base
3. BlogLayout.astro — Article header, date, reading time, prose styles, extends Base

### Components:
1. Nav.astro — Sticky nav, transparent to surface on scroll. Logo: "DESK" in text-primary + "ADDICTION" in volt, Clash Display font. Links: Setups, Gear, Blog, About. Mobile hamburger.
2. Footer.astro — Amazon Associates AU disclaimer text, site links, "Made with ☕ in Australia"
3. SEOHead.astro — Props: title, description, image, url. Meta tags, Open Graph, Twitter cards, JSON-LD
4. SetupCard.astro — Image with hover zoom, title overlay, style badge, budget badge, volt glow on hover
5. GearCard.astro — Product image, name, category badge, price in AUD (volt), star rating, "View on Amazon" CTA
6. AffiliateLink.astro — Props: asin, text. Generates https://www.amazon.com.au/dp/{asin}?tag=deskaddiction-22, opens new tab, rel="nofollow sponsored"
7. ProductGrid.astro — Responsive grid of GearCards
8. SetupGallery.astro — Grid of SetupCards with client-side tag filtering
9. BlogCard.astro — Thumbnail, title, excerpt, date, category badge

### Pages:
1. index.astro — Hero: "Feed Your Desk Addiction" (volt on "Addiction"), subtitle, CTA buttons, featured setups, featured gear, latest blog posts
2. setups/index.astro — All setups grid with style filter bar (All, Minimal, Battlestation, Cozy, etc.)
3. setups/[...slug].astro — Individual setup with hero image, description, product list with affiliate links
4. gear/index.astro — Category overview grid (monitors, keyboards, mice, desks, chairs, lighting, audio, accessories)
5. gear/[category].astro — Products filtered by category
6. gear/[...slug].astro — Product page: image, price, rating, pros/cons, specs table, "Buy on Amazon AU" CTA
7. blog/index.astro — Blog listing grid
8. blog/[...slug].astro — Blog post with prose styling
9. about.astro — About page with affiliate disclosure

## CONTENT COLLECTIONS (src/content/config.ts)

### setups collection:
- title, description, date, heroImage (string path), source (enum: reddit/instagram/original/submitted), sourceUrl (optional), sourceAuthor (optional), tags (string array), style (enum: minimal/battlestation/cozy/productivity/creative/gaming), budget (enum: budget/mid-range/premium/baller), estimatedCostAUD (number), featured (boolean), products (array of: name, category, amazonAsin, priceAUD, note)

### gear collection:
- title, description, date, category (enum: monitors/keyboards/mice/desks/chairs/lighting/audio/webcams/accessories/cables-management/decor), heroImage, amazonAsin, priceAUD, rating (1-5), proscons ({pros: string[], cons: string[]}), specs (record of string), tags, featured, bestFor (string)

### blog collection:
- title, description, date, updatedDate, heroImage, category (enum: guides/comparisons/news/tips), tags, featured, affiliateProducts (array of: name, amazonAsin, priceAUD)

## SAMPLE CONTENT — Create all of these:

### 6 Setups:
1. "The Zen Developer" — minimal, single ultrawide, ~$2,800 AUD, featured
2. "Cosy WFH Battlestation" — cozy style, warm tones, plants, ~$3,500 AUD, featured
3. "Budget Beast" — budget tier, impressive under $1,000 AUD
4. "The Creative Suite" — creative style, dual monitors, ~$4,000 AUD, featured
5. "RGB Command Centre" — gaming battlestation, ~$5,000 AUD
6. "The Standing Desk Convert" — productivity, ergonomic, ~$2,200 AUD

For each setup, include 4-6 real products available on Amazon AU with realistic ASINs and AUD prices. Write 200-400 words of engaging, opinionated content with Australian English (colour, favourite, centre, etc.).

### 8 Gear Reviews:
1. LG 27UP850N-W 27" 4K Monitor (~$449 AUD) — monitors category
2. Samsung Odyssey G7 32" (~$699 AUD) — monitors category
3. Keychron K2 Pro (~$149 AUD) — keyboards category, featured
4. Logitech ERGO K860 (~$179 AUD) — keyboards category
5. Logitech MX Master 3S (~$139 AUD) — mice category, featured
6. FlexiSpot E7 Standing Desk (~$599 AUD) — desks category
7. Secretlab Titan Evo (~$649 AUD) — chairs category
8. BenQ ScreenBar Halo (~$239 AUD) — lighting category

Each gear review should have: realistic pros/cons, specs, rating, 200-300 words of review content, bestFor tagline. Australian English.

### 3 Blog Posts:
1. "Best Monitors Under $500 AUD in 2025" — comparisons category, featured
2. "The Complete Desk Setup Starter Guide for Beginners" — guides category
3. "Mechanical Keyboards: Are They Worth It?" — guides category

Each 400-600 words with inline affiliate product mentions. Australian English.

## UTILITIES

### src/utils/affiliate.ts:
- AMAZON_AU_TAG constant = 'deskaddiction-22'
- buildAmazonUrl(asin) function
- Export both

### src/utils/seo.ts:
- generateProductSchema(product) — JSON-LD Product
- generateArticleSchema(post) — JSON-LD Article
- generateWebsiteSchema() — JSON-LD WebSite

## OTHER FILES
- public/robots.txt — allow all, sitemap at /sitemap-index.xml
- .gitignore — node_modules, dist, .astro, .env, .DS_Store
- README.md — project overview and dev commands

## IMPORTANT NOTES
- Use placeholder images (via https://placehold.co/800x600/141419/c8ff00?text=Setup+Name or similar) since we don't have real photos yet
- All Amazon links use tag=deskaddiction-22
- The affiliate disclaimer must appear in the footer on every page
- Make sure all pages are fully functional and connected — clicking through nav, cards, links should all work
- Run `npm install` after creating package.json
- Test with `npm run dev` and fix any build errors before finishing
- The writing voice should be: casual, opinionated, slightly cheeky, Australian-friendly. Like a mate who's really into desk setups.
```

---

### Step 3.3 — Let it cook

Claude Code will now:
1. Create all the files
2. Install dependencies
3. Build the entire site
4. Test it

**This will take 5-15 minutes.** GSD mode means it'll work autonomously with minimal questions. If it asks you anything, just answer and let it continue.

### Step 3.4 — Preview your site locally

Once Claude Code finishes, it should have already tested the build. But to see your site:

```bash
npm run dev
```

This starts a local development server. You'll see output like:
```
  🚀 astro  v4.x.x started
  ┃ Local    http://localhost:4321/
```

**Open your web browser and go to `http://localhost:4321`**

You should see your DeskAddiction site! Click around, check the pages work.

To stop the dev server, press `Ctrl + C` in the terminal.

---

## Phase 4: Push to GitHub

### Step 4.1 — Create a GitHub repository

1. Go to [https://github.com/new](https://github.com/new)
2. Repository name: `deskaddiction`
3. Keep it **Public** (or Private if you prefer)
4. Do NOT check "Add a README" (we already have one)
5. Click **Create repository**
6. You'll see a page with setup instructions — keep this tab open

### Step 4.2 — Push your code

In the VS Code terminal (make sure you're in the project folder):

```bash
git add .
git commit -m "Initial build of DeskAddiction"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/deskaddiction.git
git push -u origin main
```

**Replace `YOUR_USERNAME` with your actual GitHub username.**

It might ask you to log in to GitHub — follow the prompts. If it asks about authentication method, choose "browser" or set up a personal access token.

---

## Phase 5: Deploy to Cloudflare Pages (Free Hosting)

### Step 5.1 — Create a Cloudflare account

1. Go to [https://dash.cloudflare.com/sign-up](https://dash.cloudflare.com/sign-up)
2. Sign up with your email
3. You don't need to add a domain yet — just create the account

### Step 5.2 — Connect to GitHub and deploy

1. In the Cloudflare dashboard, go to **Workers & Pages** in the left sidebar
2. Click **Create** → then choose **Pages**
3. Click **Connect to Git**
4. Authorise Cloudflare to access your GitHub
5. Select the `deskaddiction` repository
6. Configure the build:

| Setting | Value |
|---------|-------|
| Project name | `deskaddiction` |
| Production branch | `main` |
| Framework preset | **Astro** |
| Build command | `npm run build` |
| Build output directory | `dist` |

7. Click **Save and Deploy**
8. Wait 2-3 minutes for it to build
9. Once done, you'll get a URL like `deskaddiction.pages.dev` — your site is now live!

### Step 5.3 — Add your custom domain

1. In Cloudflare Pages, go to your `deskaddiction` project
2. Click **Custom domains** tab
3. Click **Set up a custom domain**
4. Type `deskaddiction.com` and click **Continue**
5. Cloudflare will show you DNS instructions — it'll say something like:
   - Add a CNAME record pointing to `deskaddiction.pages.dev`

**Keep this page open** — you'll need these details for the next step.

---

## Phase 6: Point GoDaddy DNS to Cloudflare Pages

### Step 6.1 — Log into GoDaddy

1. Go to [https://dcc.godaddy.com](https://dcc.godaddy.com)
2. Log in
3. Click on `deskaddiction.com` to manage it
4. Find **DNS Management** or **DNS Records**

### Step 6.2 — Update DNS records

**Delete existing records first:**
- If there's an `A` record for `@`, delete it
- If there's a `CNAME` record for `www`, delete it

**Add these new records:**

| Type | Name | Value | TTL |
|------|------|-------|-----|
| CNAME | `@` | `deskaddiction.pages.dev` | 600 |
| CNAME | `www` | `deskaddiction.pages.dev` | 600 |

> **Note:** Some registrars (including GoDaddy) don't allow CNAME on the root `@`. If GoDaddy won't let you, you have two options:
>
> **Option A (easier):** Use Cloudflare's nameservers instead:
> 1. In Cloudflare dashboard, go to **Websites** → **Add a site** → enter `deskaddiction.com`
> 2. Choose the **Free** plan
> 3. Cloudflare will give you two nameservers (e.g., `ada.ns.cloudflare.com` and `bob.ns.cloudflare.com`)
> 4. In GoDaddy, go to **Domain Settings** → **Nameservers** → **Change** → **Custom** → paste Cloudflare's nameservers
> 5. This hands DNS control to Cloudflare (recommended — faster, free SSL, better performance)
>
> **Option B:** Use an `A` record instead of CNAME for `@`. But you'll need to find the IP for Cloudflare Pages. Option A is simpler.

### Step 6.3 — Wait for DNS propagation

- This can take **15 minutes to 48 hours** (usually under 1 hour)
- You can check progress at [https://dnschecker.org](https://dnschecker.org) — search for `deskaddiction.com`
- Once it's propagated, Cloudflare automatically gives you free SSL (https)

### Step 6.4 — Verify in Cloudflare

1. Go back to Cloudflare Pages → your project → Custom domains
2. The domain status should change to **Active**
3. Visit `https://deskaddiction.com` — your site should be live!

---

## Phase 7: Apply for Amazon Associates AU

You need a live site before applying (which you now have!).

### Step 7.1 — Sign up

1. Go to [https://affiliate-program.amazon.com.au](https://affiliate-program.amazon.com.au)
2. Click **Join Now for Free**
3. Fill in your details:
   - Your name and address
   - Website: `https://deskaddiction.com`
   - Describe your site: "Product review and recommendation site focused on desk setups, home office gear, and workspace accessories for Australian consumers"
   - Traffic methods: SEO, social media
4. Choose your tracking ID — try to get `deskaddiction-22` (Amazon adds the `-22` suffix)
5. They may ask for tax information

### Step 7.2 — Update your affiliate tag

If your tag ends up different from `deskaddiction-22`, you'll need to update it in the code:

1. Open VS Code
2. Press `Ctrl + Shift + H` (Find and Replace across all files)
3. Find: `deskaddiction-22`
4. Replace with: `your-actual-tag-22`
5. Click **Replace All**
6. Then push the change:
   ```bash
   git add .
   git commit -m "Update affiliate tag"
   git push
   ```
   Cloudflare will auto-deploy the update.

### Step 7.3 — Important Amazon Associates rules

- You must make at least 3 qualifying sales within your first 180 days or they close your account
- Every page with affiliate links must have a disclosure (our footer already has this)
- You can't use affiliate links in emails
- You can't cloak links or mislead people about where links go
- Prices change — you'll want to update them periodically

---

## Phase 8: Making Changes to Your Site

### How the auto-deploy works

Every time you push code to GitHub, Cloudflare automatically rebuilds and deploys your site. The workflow is:

```
Edit code in VS Code
        ↓
    Save files
        ↓
  git add .
  git commit -m "describe what changed"
  git push
        ↓
  Cloudflare auto-deploys (2-3 min)
        ↓
  Changes are live on deskaddiction.com
```

### Adding a new setup

1. Create a new file in `src/content/setups/` — e.g., `my-new-setup.md`
2. Copy the frontmatter format from an existing setup file
3. Fill in the details, write the content
4. Add a hero image to `public/images/setups/`
5. `git add . && git commit -m "Add new setup" && git push`

### Adding a new product review

Same process but in `src/content/gear/`.

### Using Claude Code for changes

You can always start Claude Code in your project folder and ask it to make changes:

```bash
cd ~/projects/deskaddiction
claude
```

Then just ask in plain English:
- "Add a new setup called 'The Minimalist WFH' with these products: ..."
- "Change the accent colour from volt to a warm amber"
- "Add a newsletter signup section to the homepage"
- "Create a new blog post about the best chairs under $500 AUD"

---

## Phase 9: Openclaw for Automated Content (Later)

This is the ongoing automation piece. Set this up once the site is live and you want to scale content.

### Step 9.1 — Get OpenRouter set up

1. Go to [https://openrouter.ai](https://openrouter.ai)
2. Create an account
3. Add credit ($5-10 is plenty to start)
4. Go to **Keys** → **Create Key** → copy it
5. Save this key somewhere safe

### Step 9.2 — Ask Claude Code to build the scraper tools

Start Claude Code in your project and paste:

```
Create a tools/ directory with these Python scripts:

1. tools/reddit_scraper.py — Scrapes top posts from r/battlestations, r/desksetup, r/macsetups using Reddit's public JSON API (no auth needed). For each post, fetches comments looking for gear lists. Accepts CLI args: --subreddits, --sort (top/hot/new), --time (day/week/month/year), --limit. Rate limits at 2 seconds between requests. Saves to tools/output/scraped_setups.json. Uses only the requests library.

2. tools/content_generator.py — Reads scraped_setups.json, uses OpenRouter API to process each post into a complete Astro content markdown file matching our setup schema. Uses OPENROUTER_API_KEY from .env file. Model: anthropic/claude-sonnet-4-20250514. Includes --dry-run flag. Saves generated .md files to src/content/setups/.

3. tools/asin_map.json — Manual mapping of 30+ common desk setup products to Amazon AU ASINs with prices. Products like Keychron keyboards, LG/Samsung/Dell monitors, Logitech mice, FlexiSpot/Autonomous desks, Secretlab chairs, BenQ ScreenBars, etc.

4. tools/requirements.txt — Python dependencies (requests, python-dotenv)

5. .env.example — Template with OPENROUTER_API_KEY=your_key_here

Also add .env to .gitignore if not already there.
```

### Step 9.3 — Set up and run the pipeline

```bash
# Install Python dependencies
cd tools
pip install -r requirements.txt

# Create your .env file
cp .env.example .env
# Edit .env and paste your OpenRouter API key

# Scrape Reddit for fresh setups
python reddit_scraper.py --subreddits battlestations desksetup macsetups --sort top --time week --limit 20

# Generate content from scraped data
python content_generator.py --dry-run  # Preview first
python content_generator.py            # Generate for real

# Push new content to the live site
cd ..
git add .
git commit -m "Add new setups from Reddit scrape"
git push
```

### Step 9.4 — Openclaw for scheduled/autonomous runs

Openclaw can run this pipeline on a schedule without you. Configure it to:

1. Run the Reddit scraper weekly
2. Process results through the content generator
3. Optionally review/edit generated content
4. Commit and push to GitHub

The Openclaw prompt for this:

```
You are managing content for DeskAddiction.com, an Australian desk setup affiliate site.

Your weekly task:
1. Run `python tools/reddit_scraper.py --subreddits battlestations desksetup macsetups --sort top --time week --limit 15`
2. Review the output in tools/output/scraped_setups.json
3. Run `python tools/content_generator.py` to generate new setup pages
4. Review the generated .md files in src/content/setups/ for quality
5. Remove any that are low quality or duplicate existing content
6. Git commit and push with message "Weekly content update: [date]"

Quality standards:
- Each setup must have at least 3 identified products with Amazon AU ASINs
- Content must be written in Australian English
- No duplicate setups (check existing files first)
- Minimum 200 words of engaging description per setup
```

---

## Phase 10: Ongoing Checklist

### Weekly (15 mins)
- [ ] Run the content pipeline (or let Openclaw do it)
- [ ] Review any new generated content
- [ ] Push updates

### Monthly (30 mins)
- [ ] Check Amazon AU for broken/changed ASINs
- [ ] Update product prices if they've shifted significantly
- [ ] Write 1-2 manual blog posts targeting SEO keywords
- [ ] Check Google Search Console for indexing issues
- [ ] Review analytics (add Google Analytics or Cloudflare Web Analytics)

### Quarterly
- [ ] Review top-performing content — create more like it
- [ ] Add new product categories if trends emerge
- [ ] Update "Best of" blog posts with new products
- [ ] Check Amazon Associates dashboard for commission reports

---

## Quick Reference Card

| What | Where/How |
|------|-----------|
| Edit the site | Open VS Code → edit files → `git add . && git commit -m "msg" && git push` |
| Preview locally | `npm run dev` → open `http://localhost:4321` |
| Add a setup | New `.md` file in `src/content/setups/` |
| Add a product | New `.md` file in `src/content/gear/` |
| Add a blog post | New `.md` file in `src/content/blog/` |
| Deploy changes | Just `git push` — Cloudflare auto-deploys |
| Use Claude Code | `cd ~/projects/deskaddiction && claude` |
| Affiliate tag | `deskaddiction-22` |
| Amazon link format | `amazon.com.au/dp/{ASIN}?tag=deskaddiction-22` |
| Scrape Reddit | `cd tools && python reddit_scraper.py` |
| Generate content | `cd tools && python content_generator.py` |
| Check site status | `https://dash.cloudflare.com` → Pages |
| Check DNS | `https://dnschecker.org` |

---

## Troubleshooting

### "npm run dev" shows errors
Start Claude Code and say: "The dev server has errors. Please check the terminal output and fix them."

### Site not loading after DNS change
DNS can take up to 48 hours. Check [dnschecker.org](https://dnschecker.org). If it's been over 48 hours, double-check your GoDaddy DNS records match exactly what Cloudflare told you.

### Cloudflare build fails
Go to Cloudflare Pages → your project → Deployments → click the failed deployment → read the build log. Then start Claude Code and paste the error.

### "git push" asks for password
GitHub now requires a Personal Access Token instead of your password:
1. Go to GitHub → Settings → Developer settings → Personal access tokens → Generate new token
2. Give it `repo` permissions
3. Use this token as your password when pushing

### Amazon Associates application rejected
Make sure your site has:
- Real content (not just placeholder text)
- Affiliate disclosure in footer
- At least 5-10 content pages
- An About page explaining what the site does
- Apply again after adding more content

---

## What This Will Look Like When Done

```
deskaddiction.com
├── Homepage — Hero banner, featured setups and gear
├── /setups/ — Grid of curated desk setups with filtering
│   └── /setups/the-zen-developer — Individual setup breakdown with products
├── /gear/ — Product categories overview
│   ├── /gear/monitors — All monitor reviews
│   └── /gear/keychron-k2-pro — Individual product review with Amazon link
├── /blog/ — SEO content and guides
│   └── /blog/best-monitors-under-500-aud — Comparison article
└── /about — About and affiliate disclosure
```

Every product link earns you commission when Australians click through and buy on Amazon AU. The content pipeline keeps fresh setups flowing in automatically.

---

*You've got this. Start at Phase 1 and work through. Each phase builds on the last. If you get stuck on any step, paste the error into Claude Code or this chat and we'll sort it out.*
