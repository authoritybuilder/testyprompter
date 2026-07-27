# The Prompt Studio — v10.1.0

**4,437 professional image prompts across 151 niches** · Authority Builder™ · Owner: Yasmin Cronin

**Repository:** https://github.com/authoritybuilder/ThePromptStudio

---

## What changed in v10.1.0

Every prompt is now reachable in every view. Search (was silently capped at
60) and destination views (capped at 200) are uncapped and paginated with
honest "Showing X of Y" counts plus Load more / Show all buttons; Browse All
gets a one-click "Show all 4,437"; tile-filter chip counts were reading the
wrong field inside niches and always showed zero — fixed, and the
Background/Render filters now have real data to count. Verified in-browser:
all 4,437 tiles render, category counts match the database exactly, zero
console errors.

## What changed in v10.0.0 (the "elite database" release)

### 1. The prompt library is now actually deployed

The single biggest bug in every previous version: the rich per-prompt JSONs
(`prompts/{niche}/{id}.json` — the files that hold the 10 platform-specific
prompt variants, the cinematic scenario, wardrobe, lighting, rich brief) only
existed **inside zip archives** that were never extracted into the deployed
site. The live app's `fetchScene()` 404'd on every tile, fell back to the slim
search index (which has none of that data), and every prompt collapsed to the
same generic fallback. **That is why everything "created the same thing."**

v10 ships the full `prompts/` directory — 4,437 files, one per prompt, served
statically next to `index.html`.

### 2. Every prompt was rebuilt to be contextual to its niche AND its asset

A hand-crafted knowledge base (`tools/niche_kb.py`) now gives each of the 151
niches its own visual world: environments, authentic props, two wardrobe
directions, emotional register, clientele, a signature in-action moment, and a
colour accent. A staging layer (`tools/staging.py`) defines how ~130 asset
types stage that world (a Cohort Photo ≠ a Stage Hero ≠ a Hook Frame ≠ a
Product Mockup). The enrichment engine (`tools/enrich.py`) recomposes every
prompt from **niche × asset × seeded variation**.

Verified results:

- **4,437 / 4,437 prompts are unique** — even after normalising away the niche
  name and all digits, zero duplicate prompt bodies remain (previous versions
  had whole niches sharing one opening scene across 15+ assets).
- All 10 AI-platform variants (Claude, ChatGPT/DALL·E, Midjourney, Flux,
  Imagen, Firefly, Leonardo, SDXL, Ideogram, Sora) regenerated per prompt in
  each platform's native syntax.
- `richBrief` rebuilt for every prompt, so the in-app "enriched context" block
  that gets appended to the final copy-out is niche-true.

### 3. Numbers can no longer lie

- **Fixed:** the UI claimed "132 niches" — there are **151**.
- All counts (header subtitle, browse-all CTA, nav badge, loading strings,
  i18n dictionaries) are now driven by `v10SyncCounts()`, which reads the
  **actual loaded data** at runtime and rewrites every displayed number. Add or
  remove prompts and the UI follows automatically.
- `index.json` now carries `totalPrompts`, `totalScenes` and `totalNiches`,
  all generated — never hand-typed.

### 4. Search & platform filters actually work

Every one of the 4,437 slim index entries previously had an **empty
`keywords` array**, so keyword-based destination filtering had almost nothing
to match. All entries now carry ~20 generated keywords (niche tokens, asset
tokens, platform tags, aspect-ratio platform inferences).

### 5. Netlify-ready

`netlify.toml` included: publishes the repo root, `index.json` served
no-cache (so data updates appear instantly), `prompts/*` cached for a day and
CORS-open. No build step.

---

## Files

| File | What it is |
|---|---|
| `index.html` | The whole app (single file) |
| `index.json` | Slim search/browse index + categories + counts (v10.0.0) |
| `prompts/{niche}/{id}.json` | 4,437 rich per-prompt files (10 platform variants each) |
| `PromptStudioPro-v10-database.xlsx` | Master spreadsheet regenerated from the live data |
| `netlify.toml` | Netlify deploy config |
| `tools/` | The enrichment pipeline (niche KB, staging layer, engine) |

The old zip archives and v9 spreadsheets were removed — their contents are now
extracted/regenerated in the repo (and remain available in git history).

## Deploy to Netlify

**Option A — Git-connected (recommended):**
1. Netlify → *Add new site* → *Import an existing project* → pick this GitHub repo.
2. Build command: *(leave empty)* · Publish directory: `.` (netlify.toml already says so).
3. Deploy. Every future `git push` auto-deploys.

**Option B — Drag & drop:** download the repo, drag the folder onto
https://app.netlify.com/drop.

### Verify a deploy

1. Open the site in a private/incognito window.
2. DevTools console should log:
   `[PromptStudio] Loaded 4437 scenes for search (data version: v10.0.0)` and
   `[PromptStudio] Counts synced: 4437 prompts across 151 niches`.
3. Open any tile → the prompt should mention that niche's real environment and
   props (e.g. Nail Salons → "gradient polish wall", Trauma Coaches →
   "grounding tools", Podcasters → "boom-arm mic"). Two tiles in the same niche
   must produce clearly different prompts.

## Regenerating the database

```bash
python3 tools/enrich.py   # rewrites prompts/*/*.json + index.json from the KB
```

Edit `tools/niche_kb.py` to change a niche's visual world, or
`tools/staging.py` to change how an asset type is staged, then re-run.
