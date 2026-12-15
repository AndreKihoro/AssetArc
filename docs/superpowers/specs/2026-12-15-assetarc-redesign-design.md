# AssetArc redesign — Sublyme-inspired, AssetArc-integrated

Date: 2026-12-15. Status: approved by user with one modification
(sky-blue accent instead of the reference site's lime-green).

## Intent and why

AssetArc works (live CoinGecko/Nasdaq data, accurate tracker valuations)
but looks like a generic dark dashboard. The user asked to remake the
UI with the newly installed design plugins (impeccable, taste-skill),
borrowing the design language of https://sublymedigital.com/ while
adapting it to a finance dashboard: beautiful, simple, and dense with
useful information. The logo must be prominent. No broken pages.

## Goals

- Adopt Sublyme's system: near-black green-tinted canvas, off-white
  ink, Bricolage Grotesque display type, IBM Plex Mono for labels and
  numbers, numbered section eyebrows, pill CTAs, equal-edged panels,
  restrained scroll reveals.
- Keep AssetArc's sky-blue (`#38bdf8`, from the logo) as the primary
  accent for interactive elements, focus, and highlights. Lime appears
  nowhere as a brand colour; green/red remain only as profit/loss
  semantics.
- Make the logo prominent: new cropped wide lockup shown large in the
  header, favicon derived from the "A" mark.
- Increase useful information on existing pages without new backend
  endpoints:
  - Home chart cards show latest price and change over the chart
    period, computed in JS from data already fetched.
  - Tracker shows the asset's 30-day range (low/high/change) from the
    existing chart endpoint, and quick links to sibling assets.
- Keep every existing behaviour: search (keyboard navigable), dropdown
  menus, mobile nav, tracker quantity/buy-price maths, login/signup
  placeholders, charts.
- Responsive and accessible: mobile layouts, visible focus, contrast
  for muted text on the new canvas, `prefers-reduced-motion` respected.

## Non-goals

- No backend, routing, data-source, or API changes. No new pages.
- No logo redesign — crop/derive only, original `logo.png` kept.
- No landing-page/marketing rewrite of the home page; it stays a
  working dashboard first.
- Hakichain untouched. Auth remains a placeholder (separate project).

## Constraints

- Project rules in `CLAUDE.md`: direct minimal code, smallest diff,
  no speculative abstractions; no generic AI aesthetics (no purple
  gradients, bento grids, placeholder copy); intentional typography,
  clear hierarchy, restrained accents.
- Must run anywhere the current app runs: no new runtime dependencies
  (vanilla JS + IntersectionObserver instead of a GSAP-style library;
  Google Fonts is the only new external request, with system-font
  fallbacks).
- Existing tests must keep passing; pyright must stay clean.

## Approaches considered

1. **Translate Sublyme's system into AssetArc's brand (chosen).**
   Structure, type, spacing, and motion from the reference; palette
   neutrals adapted, accent stays AssetArc sky-blue. Trade-off: less
   literally "like the reference" at first glance, but coherent with
   the logo and finance semantics. User approved this with the sky
   modification.
2. **Copy Sublyme wholesale, including lime (`#9be067`).** Rejected by
   the user explicitly: lime clashes with the sky-blue "A" in the
   logo and reads as a marketing-agency accent, not a finance one.
3. **Add a marketing hero/landing section above the dashboard.**
   Rejected: it would push the actual product down the page and
   dilute useful information — the opposite of the brief. A compact
   dashboard heading band carries the brand moment instead.

## Design

### Palette and type

- Canvas `#070a08`; panels `#0d120e` to `#121a11`; borders
  `rgba(248,247,241,.08)`; ink `#f8f7f1`; muted `#a9b6a7` (checked
  for contrast on canvas); faint `#77836f`.
- Accent sky `#38bdf8` (hover `#7dd3fc`); profit `#4ade80` / loss
  `#f87171` semantics only.
- Type: Bricolage Grotesque (700/800) for page titles, valuations,
  section numbers; Inter for body/UI (existing); IBM Plex Mono
  (400/500) for eyebrows, tickers, prices, and stats. Prices use
  tabular figures. Google Fonts single request, `display=swap`,
  fallbacks: `system-ui`, `ui-monospace`.

### Logo

- Analysis: `static/logo.png` is 1536×1024 RGBA with alpha-0
  background; the wordmark occupies roughly x 384–1140, y 404–568.
  Displayed at 120×120 with `object-fit: contain`, the visible
  wordmark is only ~59×13px — hence "logo too small".
- Generate `static/logo-wide.png`: cropped to content bbox plus
  ~32px padding, alpha preserved. Original `logo.png` stays in the
  repo untouched (git history also preserves it).
- Generate `static/favicon.ico` + 64px PNG from the "A" mark region.
- Header: wordmark at height 44px desktop / 34px mobile, left-aligned,
  replacing the 120px square treatment.

### Layout — home

- Header unchanged in structure (logo, CRYPTO/STOCKS dropdowns,
  Log in / Sign up), restyled; search bar directly below header as
  today.
- Dashboard heading band: eyebrow `01 · MARKET OVERVIEW` (IBM Plex
  Mono, sky), large Bricolage headline in plain AssetArc words
  (e.g. "Your markets today") — kept short so charts stay above the
  fold on desktop.
- Six chart cards in the existing grid/order. Each card gains a data
  row under the title: latest price (mono, tabular) and period change
  badge (computed first→last point of the fetched series), populated
  by the existing chart loader. Card titles still link to tracker.
- Below the grid, an "assets directory" strip: every crypto and stock
  as a text link grouped by type (mono tickers), so all 40 assets are
  reachable without menus — useful, cheap, no extra requests.

### Layout — tracker

- Same card, restyled: asset name as Bricolage heading, valuation as
  oversized Bricolage numerals, unit price and price note in mono,
  P/L badge as today (real maths only).
- New info row under the form (or above it): 30-day low / high /
  change from the existing `/chart-data/...` endpoint, fetched by a
  small `tracker.js`; hidden if data unavailable.
- "More crypto / More stocks" quick-link row (first 6 of the type)
  under the card.
- Account and 404 pages get the same shell and type treatment.

### Motion and components

- Reveal on scroll via IntersectionObserver adding a `.revealed`
  class (fade/translateY, staggered per card index), disabled under
  `prefers-reduced-motion`. No animation library.
- Panels: 1px borders, radius 18–24px, flat fills (drop heavy blur/
  glass stacking), subtle hover border brightening. Buttons pill or
  12px radius sky; focus-visible sky outline everywhere.
- Dropdowns, search results, mobile nav: same behaviour, restyled
  tokens. Search result active state sky-tinted (existing JS contract
  preserved).

### Files touched

- `templates/base.html`, `home.html`, `tracker.html`, `account.html`,
  `404.html` (markup/classes/data hooks only).
- `static/style.css` (token rewrite), `static/js/charts.js` (price/
  change rendering), new `static/js/tracker.js` (range stats),
  `static/js/search.js` + `nav.js` (only if class hooks require).
- New assets: `static/logo-wide.png`, `static/favicon.ico`,
  `static/favicon-64.png`.
- `routes.py`: chart colours in `HOME_CHARTS` may be harmonised
  (values only).
- No Python logic changes; tests unchanged except any assertions
  tied to changed markup.

## Verification

- `python -m unittest discover -s tests` green.
- Pyright clean on all modules (venv python path).
- `node --check` on all JS.
- Live server: home, tracker (crypto + stock, qty + buy price),
  login, signup, 404, chart endpoints, search API — all exercised;
  HTML checked for the new hooks (logo-wide, favicon, data rows).
- No browser screenshot tooling is available in this environment;
  visual QA is limited to markup/CSS inspection plus the checks
  above. This limitation is stated rather than papered over.

## Left to the builder

- Exact spacing/stroke values within the token system.
- Directory strip grouping/presentation details.
- Chart-series colour harmonisation values.
- Whether the tracker range row sits above or below the form
  (choose by visual hierarchy; keep valuation dominant).

## Builder-check resolutions (2026-12-15)

Settled by the author after independent builder review; each is the
builder's call, recorded here so the plan doesn't re-derive them:

1. **Range labelling.** Crypto history covers 30 calendar days; stock
   history is the last 30 trading points (~42 calendar days). Stats
   use all fetched points as-is and are labelled with the actual
   covered period (e.g. "30-day" for crypto, "last 30 trading days"
   for stocks) plus concrete start–end dates where shown. Home card
   badges likewise read as change over the chart period, never a
   bare "30d" claim for stocks.
2. **Fonts.** Inter is included in the single Google Fonts request
   (weights actually used), instead of relying on the current
   un-loaded declaration that silently falls back to system-ui.
   This also serves the run-anywhere goal: same metrics everywhere.
3. **CLAUDE.md.** Its "keep the existing dark glass look" line is
   superseded by this redesign and will be updated to describe the
   shipped design system. Added to Files touched.
