# AssetArc Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Restyle AssetArc after Sublyme Digital's design system (green-black canvas, off-white ink, Bricolage Grotesque + IBM Plex Mono) with AssetArc sky-blue as accent, a prominent cropped logo lockup, and denser useful information — backend untouched.

**Architecture:** Templates + CSS + JS only. `base.html` keeps its structure and JS contracts (search/nav); `charts.js` gains latest-price/period-change rendering from data it already fetches; a small `tracker.js` computes range stats from the existing chart endpoints. Logo assets are derived once with PIL and committed as files.

**Tech Stack:** Flask/Jinja (unchanged), vanilla CSS/JS, Chart.js 4.4.1 (existing CDN), Google Fonts, Pillow for one-off asset derivation.

**Spec:** `docs/superpowers/specs/2026-12-15-assetarc-redesign-design.md`

## Global Constraints

- Canvas `#070a08`; panels `#0d120e`–`#121a11`; borders `rgba(248,247,241,.08)`; ink `#f8f7f1`; muted `#a9b6a7`; faint `#77836f`.
- Accent sky `#38bdf8` (hover `#7dd3fc`); profit `#4ade80`, loss `#f87171` semantics only. Sublyme lime `#9be067` must not appear as a brand colour.
- Type: Bricolage Grotesque 600/700/800 display; Inter 400/500/600/700/800/900 body; IBM Plex Mono 400/500/600 labels/data. One Google Fonts request, `display=swap`, system fallbacks.
- No backend, routing, or API changes. No new runtime dependencies. Hakichain untouched.
- `CLAUDE.md` rules apply: smallest diff, why-only comments, no generic AI aesthetics.
- Existing tests green; pyright 0 errors. No commits unless the user asks.

## Review Focus

- Empty chart series (upstream down) → card shows "No data available", no JS crash, other cards unaffected. (Task 3 test.)
- Tracker with unavailable price → valuation shows unavailable state and the range row stays hidden, no fabricated stats. (Task 4 test.)
- Stock period labelling → change/range labelled by actual coverage ("last 30 trading days" + dates), never "30d" for stocks. (Tasks 3–4 tests.)
- Logo on dark canvas → alpha-0 corners in derived asset; a grey plate would be a visible failure. (Task 1 test.)
- Mobile/reduced-motion → viewport meta present, media queries and reduced-motion block present in CSS; search keyboard flow unchanged. (Tasks 2, 6 checks.)

---

### Task 1: Logo lockup + favicon assets

**Files:**
- Create: `static/logo-wide.png`, `static/favicon.ico`, `static/favicon-64.png`
- Test: `tests/test_app.py` (extend)

**Interfaces:**
- Produces: `logo-wide.png` (transparent corners, wordmark bbox + ~32px padding); `favicon-64.png` 64×64 of the "A" mark on transparency; `favicon.ico` derived from the 64px PNG.
- Original `static/logo.png` unchanged.

- [ ] **Step 1: Write failing test** — `test_logo_assets_exist_and_are_transparent`: files exist; `logo-wide.png` corners alpha 0; width/height ratio > 3.5.
- [ ] **Step 2: Run it** — `venv/bin/python -m unittest tests.test_app` → FAIL (files missing).
- [ ] **Step 3: Implement** — one-off Pillow script (kept in `/tmp`, not committed): load RGBA, estimate background from corners, threshold distance > 60 for content bbox, crop + 32px pad → `logo-wide.png`. For favicon: within bbox, find first >20px empty column run after the mark starts; crop mark region, pad to square, resize 64×64 → PNG + ICO.
- [ ] **Step 4: Run tests** — PASS. Verify corners alpha via PIL printout.

### Task 2: Design tokens + base shell

**Files:**
- Modify: `templates/base.html`, `static/style.css`
- Test: `tests/test_app.py` (extend)

**Interfaces:**
- Consumes: Task 1 assets.
- Produces: CSS custom properties exactly as Global Constraints; header markup with `<link rel="icon">` to favicon-64, logo `<img>` src `logo-wide.png` class `logo-image`; font link in `<head>`; existing IDs/classes preserved (`#assetSearch`, `#searchResults`, `#asset-search-data`, `.dropdown`, `.dropbtn`, `.nav-toggle`, `#mainNav`) so `search.js`/`nav.js` keep working unchanged.
- Styles: fixed header (logo left height 44px desktop/34px mobile, nav centre, auth right), search bar below header, `.page-main` offset, footer. Mobile breakpoint ≤900px with hamburger panel; dropdowns hover (hover-capable) + `.open` click; `:focus-visible` sky outline; `@media (prefers-reduced-motion: reduce)` block.

- [ ] **Step 1: Write failing test** — home page contains `logo-wide.png`, `favicon-64.png`, `Bricolage+Grotesque`, `IBM+Plex+Mono`, `Inter`.
- [ ] **Step 2: Run it** — FAIL.
- [ ] **Step 3: Implement** — rewrite `style.css` token block + header/search/footer styles in the new system, keeping component class names; update `base.html` head (fonts preconnect + single css2 URL, favicon links) and logo img.
- [ ] **Step 4: Run tests** — PASS (all suite).

### Task 3: Home dashboard — heading, chart card data, directory

**Files:**
- Modify: `templates/home.html`, `static/js/charts.js`, `routes.py` (chart colours only)
- Test: `tests/test_app.py` (extend)

**Interfaces:**
- Consumes: base shell (Task 2); existing `/chart-data/{crypto,stock}/<key>` responses `{"prices": [[ts_ms, price], ...]}`.
- Produces: per card `[data-chart-price]` (latest value, mono) and `[data-chart-change]` (signed % first→last, class `profit`/`loss`) inside `.chart-data-row`; when prices empty → `[data-chart-range]` text `No data available`, price/change elements hidden. Directory strip: two groups (Crypto/Stocks) of links built from `crypto_assets`/`stock_assets` context, mono tickers.
- Heading band: eyebrow `01 · MARKET OVERVIEW`, Bricolage H1 "Your markets today", one-line subline naming sources (CoinGecko KES · Nasdaq USD last close).

- [ ] **Step 1: Write failing test** — home contains `01 · MARKET OVERVIEW`, `data-chart-price`, directory links for all 40 assets (spot-check `asset=bitcoin`, `asset=INTC`), and CSCO/ORCL/INTC tickers present.
- [ ] **Step 2: Run it** — FAIL.
- [ ] **Step 3: Implement** — home.html heading + card data row + directory section; charts.js: after fetch, compute last/first, format with currency symbol, set price + signed % with profit/loss class; harmonise `HOME_CHARTS` colours in routes.py (keep distinct, muted).
- [ ] **Step 4: Run tests** — PASS. `node --check static/js/charts.js`.

### Task 4: Tracker redesign + range stats

**Files:**
- Modify: `templates/tracker.html`, `static/style.css` (tracker sections), `templates/base.html` only if a scripts hook is needed
- Create: `static/js/tracker.js`
- Test: `tests/test_app.py` (extend)

**Interfaces:**
- Consumes: existing tracker context (`asset`, `asset_type`, `current_price`, `total_value`, `profit_loss`, `symbol`, `currency`); chart endpoint for `asset_key`.
- Produces: section `[data-range-endpoint="/chart-data/<kind>/<asset_key>"]`, `[data-range-currency]`, rows `[data-range-low]`, `[data-range-high]`, `[data-range-change]`, `[data-range-period]` (label: `Last 30 days` crypto / `Last 30 trading days` stocks + start–end dates). Row hidden when series empty. Sibling quick links: first 6 assets of same type from context lists.
- Valuation in Bricolage; unit price/note in mono; form fields unchanged names (`qty`, `buy_price`, hidden `type`/`asset`).

- [ ] **Step 1: Write failing test** — tracker page contains `data-range-endpoint="/chart-data/crypto/bitcoin"`, quick-link hrefs, and stock tracker labels `Last 30 trading days` (server-rendered period label element present).
- [ ] **Step 2: Run it** — FAIL.
- [ ] **Step 3: Implement** — tracker.html markup + `tracker.js` (fetch, min/max/first/last, format, hide on empty/error); tracker styles in style.css.
- [ ] **Step 4: Run tests** — PASS. `node --check static/js/tracker.js`.

### Task 5: Account/404 polish, CLAUDE.md, final CSS pass

**Files:**
- Modify: `templates/account.html`, `templates/404.html`, `CLAUDE.md`, `static/style.css`
- Test: existing suite

**Interfaces:**
- Account/404 use the new shell/type (no content change beyond classes already styled in Task 2/4 where possible).
- `CLAUDE.md`: replace "Keep the existing dark glass look and logo unless told otherwise." with the shipped-system line (green-black canvas, sky accent, wide logo lockup; update only when told).

- [ ] **Step 1: Implement** — account/404 restyle via shared classes; CLAUDE.md line update.
- [ ] **Step 2: Run tests** — PASS.

### Task 6: Full verification

**Files:** none (checks only)

- [ ] **Step 1:** `venv/bin/python -m unittest discover -s tests` → OK.
- [ ] **Step 2:** `venv/bin/python -m pyright app.py routes.py market.py assets.py config.py scheduler.py` (venv pythonpath) → 0 errors. (`pyright` binary is at `~/.local/bin/pyright`; adjust invocation to what exists.)
- [ ] **Step 3:** `node --check` on `static/js/*.js`.
- [ ] **Step 4:** Live server on a spare port: curl `/`, `/tracker?type=crypto&asset=bitcoin&qty=0.00009644`, `/tracker?type=stocks&asset=AAPL&qty=3`, `/login`, `/signup`, unknown asset 404, both chart endpoints, `/api/assets?q=btc`; grep HTML for `logo-wide`, favicon, `data-chart-price`, `data-range-endpoint`. Stop the test server.
- [ ] **Step 5:** `git status --short` review — only intended files changed; Hakichain untouched.
