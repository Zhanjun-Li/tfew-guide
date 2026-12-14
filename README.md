# Transformers: Eternal War Guide

A fan-made guide site for the mobile game **Transformers: Eternal War**, built and maintained by the YouTube channel [ChronoMirage](https://www.youtube.com/@chronomirageYT).

## What's on the site

- **Bot Database**: every bot's abilities, with a tier view and a sortable, filterable list view.
- **Tier Maker**: drag bots into your own tier list, save it in the browser, share it as a link or export it as an image.
- **Team Builder**: build a five-bot formation laid out like the in-game screen (drag and drop on desktop and touch), then share or export it.
- **Articles**: written versions of the channel's character guides and tier lists.
- **Daily Checklist**: daily and twice-daily tasks that reset on the game's schedule, shown in the visitor's local time.

## How it's built

- Plain HTML, CSS and JavaScript with no framework and no build step at deploy time. Everything in `site/` is served as is.
- Hosted on **Cloudflare Workers** (static assets, configured in `wrangler.jsonc`) at [tfew.guide](https://tfew.guide), deployed automatically from this repository:
  - `main` is the live site.
  - `preview` gets its own preview URL, so changes can be reviewed before they go live.
- Saved tier lists, teams and checklists stay in the visitor's browser (localStorage); share links encode the data in the URL, so there is no backend.

## Repository layout

```
wrangler.jsonc   Cloudflare Workers config (serves ./site)
site/            the deployed website
tools/
  build.py       generates article pages, the article index and the Daily Checklist page,
                 and keeps the header, navigation and footer the same on every page
  articles/      article bodies in Markdown (one file per article)
  daily.html     template for the Daily Checklist page
  upgrade_*.py   one-time patch scripts kept for reference
```

## Adding an article

1. Write `tools/articles/<slug>.md`.
2. Add an entry at the top of `ARTICLES` in `tools/build.py`.
3. Run `pip install markdown` and `python3 tools/build.py`, then commit the changes in `site/`.

---

Fan site, not affiliated with Hasbro or the game's publisher.
