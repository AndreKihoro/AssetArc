---
name: AssetArc
description: Green-black broadsheet data desk for KES crypto and USD stock valuations.
colors:
  canvas: "#070a08"
  panel: "#0d120e"
  panel-raised: "#121a11"
  ink: "#f8f7f1"
  muted: "#a9b6a7"
  faint: "#7d8a7a"
  sky: "#38bdf8"
  sky-hover: "#7dd3fc"
  sky-ink: "#04121c"
  profit: "#4ade80"
  loss: "#f87171"
  unavailable-amber: "#f0bc55"
  border: "rgba(248, 247, 241, 0.08)"
  border-strong: "rgba(248, 247, 241, 0.16)"
  chart-teal: "#5eead4"
  chart-rose: "#fb7185"
typography:
  display:
    fontFamily: "'Bricolage Grotesque', 'Inter', system-ui, sans-serif"
    fontSize: "clamp(2.4rem, 5vw, 3.9rem)"
    fontWeight: 700
    lineHeight: 1.02
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "'Bricolage Grotesque', 'Inter', system-ui, sans-serif"
    fontSize: "1.7rem"
    fontWeight: 700
    letterSpacing: "-0.015em"
  title:
    fontFamily: "'Bricolage Grotesque', 'Inter', system-ui, sans-serif"
    fontSize: "1.55rem"
    fontWeight: 700
    letterSpacing: "-0.015em"
  body:
    fontFamily: "'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: "'IBM Plex Mono', ui-monospace, 'SF Mono', Consolas, monospace"
    fontSize: "0.72rem"
    fontWeight: 600
    letterSpacing: "0.14em"
  price:
    fontFamily: "'IBM Plex Mono', ui-monospace, 'SF Mono', Consolas, monospace"
    fontSize: "1.3rem"
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "-0.01em"
rounded:
  sm: "8px"
  md: "12px"
  lg: "16px"
  xl: "20px"
  card: "24px"
  pill: "999px"
spacing:
  gutter: "2rem"
  grid-gap: "1.25rem"
  stack: "1rem"
components:
  button-primary:
    backgroundColor: "{colors.sky}"
    textColor: "{colors.sky-ink}"
    rounded: "{rounded.pill}"
    padding: "16px"
    height: "52px"
  button-primary-hover:
    backgroundColor: "{colors.sky-hover}"
    textColor: "{colors.sky-ink}"
  button-auth-primary:
    backgroundColor: "{colors.sky}"
    textColor: "{colors.sky-ink}"
    rounded: "{rounded.pill}"
    padding: "10px 16px"
    height: "44px"
  input-search:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "13px 16px"
  input-form:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "14px 16px"
  chart-card:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: "22.4px 24px 19.2px"
    height: "390px"
  dashboard-card:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "35.2px 32px"
    width: "560px"
  badge-profit:
    backgroundColor: "rgba(74, 222, 128, 0.12)"
    textColor: "{colors.profit}"
    rounded: "{rounded.pill}"
    padding: "6px 14px"
  badge-loss:
    backgroundColor: "rgba(248, 113, 113, 0.12)"
    textColor: "{colors.loss}"
    rounded: "{rounded.pill}"
    padding: "6px 14px"
  status-live:
    backgroundColor: "rgba(56, 189, 248, 0.1)"
    textColor: "{colors.sky}"
    rounded: "{rounded.pill}"
    padding: "6px 12px"
  quick-link:
    backgroundColor: "transparent"
    textColor: "{colors.muted}"
    rounded: "{rounded.pill}"
    padding: "9px 14px"
    height: "44px"
---

# Design System: AssetArc

## Overview

**Creative North Star: "The Broadsheet Data Desk"**

AssetArc is a finance dashboard set like a data desk: a green-black canvas, off-white ink, and one sky accent, on which every number is labelled with its period and source. The first viewport is the product working — the wide logo lockup and CRYPTO / STOCKS menus in a fixed 72px header, search directly below, then the page heading and the first live chart cards, each carrying its latest price and period change. There is no marketing hero and no decorative imagery; the charts, the directory of all 40 tracked assets, and the tracker valuation are the page.

The system refuses the generic glassmorphism SaaS template: no purple or indigo gradients, no bento grid, no stock placeholder copy (per `CLAUDE.md`). Honesty is a visual feature — delayed stock closes are labelled as such, an unavailable price reads "PRICE UNAVAILABLE" with an em dash instead of a flattering invented number, and profit/loss appears only when a buy price was supplied.

**Key Characteristics:**

- Green-black canvas (#070a08) with tonal panels, off-white ink, and sky (#38bdf8) as the only interactive accent.
- Bricolage Grotesque for display headings and the tracker balance; IBM Plex Mono, tabular, for every price, ticker, period label, and form label; Inter for body copy.
- Every chart card and tracker range row carries its real coverage dates (e.g. "Nov 18 – Dec 15 2025", "Last 30 trading days · Dec 1 – Dec 15, 2025").
- Flat tonal layering with hairline borders; a single dropdown shadow is the only drop shadow in the system.
- Wide logo lockup (`static/logo-wide.png`, 46px tall in the header, 36px at ≤900px) with the sky-blue second "A"; the original logo is preserved untouched.

## Colors

A near-black green field, warm off-white ink, and a single sky accent; green/red/amber are reserved for data semantics, never decoration.

### Primary

- **Sky Accent** (#38bdf8): The only interactive accent — primary buttons, auth pill, focus rings and `:focus-visible` outline, caret and text selection, active/hover states for nav, search results, directory links, chart title links, and the LIVE status. Its hover step is **Sky Hover** (#7dd3fc); text on sky is always **Sky Ink** (#04121c).
- **Profit Green** (#4ade80) and **Loss Red** (#f87171): Data semantics only — period-change pills on chart cards, the tracker P/L badge, and the range-stat change value, each on a 12% tint of itself. Never used for buttons or decoration.

### Neutral

- **Canvas Green-Black** (#070a08): Page background and the `theme-color` in `base.html`; also the fill of tracker form inputs.
- **Panel** (#0d120e): Chart cards, dashboard card, and the search input fill.
- **Panel Raised** (#121a11): Search-results list only.
- **Ink** (#f8f7f1): Primary text, tickers, and the Ethereum chart series.
- **Muted** (#a9b6a7): Secondary text — page sub-copy, nav buttons at rest, directory links, unit price, chart legend labels.
- **Faint** (#7d8a7a): Tertiary text — mono micro-labels, placeholders, chart axis ticks, footer, and the unavailable balance.
- **Hairline Border** (rgba(248, 247, 241, 0.08)): Card edges, header bottom edge, directory top rule, range-stats rules.
- **Hairline Strong** (rgba(248, 247, 241, 0.16)): Input borders, pill outlines at rest, dropdown and search-results edges.
- **Unavailable Amber** (#f0bc55): The PRICE UNAVAILABLE status pill (10% tint fill, 30% tint border) and the GOOGL chart series. It never signals an action.

### Named Rules

**The One Accent Rule.** Sky is the sole interactive accent: if it is coloured sky, it can be clicked, focused, or is live. Profit, loss, and amber carry data meaning only and never chrome.

**The Labelled Number Rule.** No bare numbers: every price and change is paired with its currency symbol and its coverage period (chart-card date range, tracker "Last 30 calendar/trading days · dates"), and a missing value renders as an em dash or "No data available", never as zero or a placeholder figure.

## Typography

**Display:** Bricolage Grotesque (600–800 loaded; 700 used), falling back to Inter and system-ui — tight, grotesque, editorial. **Body:** Inter (400–900 loaded; 400–800 used), system-ui fallback. **Data/Label:** IBM Plex Mono (400–600 loaded), ui-monospace fallback — every number, ticker, axis label, and micro-label is set in it with `font-variant-numeric: tabular-nums` where values align.

### Hierarchy

- **Display** (Bricolage Grotesque 700, clamp(2.4rem, 5vw, 3.9rem), line-height 1.02, letter-spacing −0.02em, `text-wrap: balance`): Page titles only ("Your markets today").
- **Balance** (Bricolage Grotesque 700, clamp(2.6rem, 9vw, 4rem), line-height 1.02, letter-spacing −0.025em, tabular): The tracker total valuation — the largest numeral on the site; rendered in Faint with an em dash when unavailable. The account/404 title reuses it at 2.2rem.
- **Headline** (Bricolage Grotesque 700, 1.7rem, letter-spacing −0.015em): The "All assets" directory heading.
- **Title** (Bricolage Grotesque 700, 1.55rem, letter-spacing −0.015em): The tracker asset heading ("Bitcoin (BTC)").
- **Body** (Inter 400, 1rem, line-height 1.55, measure capped at 62ch): Page subtitles and hints; 0.92–0.95rem at 1.55–1.65 line-height for card hints and directory copy.
- **Label** (IBM Plex Mono 600, 0.68–0.78rem, letter-spacing 0.12–0.16em): Functional data and form labels — nav buttons (0.72rem, 0.14em), chart-card titles (0.78rem, uppercase, Muted→sky on link hover), form labels (0.7rem, 0.14em, Muted), range-stat terms (0.68rem, uppercase, Faint), footer (0.72rem, 0.04em).
- **Price** (IBM Plex Mono 600, 1.3rem, tabular, −0.01em): Latest price on each chart card; range-stat values are 1.02rem tabular mono, dropping to 0.92rem at ≤480px.

Type loads from Google Fonts in `base.html`: Bricolage Grotesque (opsz 12..96, 600/700/800), IBM Plex Mono (400/500/600), Inter (400–900).

## Layout

A centred column capped at 1440px (`--wrap`) with a 2rem page gutter, collapsing to 1rem at ≤900px. The fixed header (72px, `rgba(7, 10, 8, 0.9)` with 16px backdrop blur) anchors the logo left and nav centred/right; the search bar is fixed directly beneath it (top: 72px), centred, `min(520px, 100vw − 2rem)` wide, with its bottom corners rounded to meet the header edge. `page-main` offsets content by header + 92px and animates in once.

Home is a dashboard grid, not a landing page: page head (title + one-line source-labelled sub), then chart cards in `repeat(auto-fit, minmax(min(440px, 100%), 1fr))` with a 1.25rem gap (1rem at ≤900px), each card a fixed 390px tall (340px at ≤900px, 310px at ≤480px) so canvases share a baseline. Below, the directory splits into two `minmax(min(340px, 100%), 1fr)` groups (Crypto · KES, Stocks · USD last close) whose links flow in `repeat(auto-fill, minmax(150px, 1fr))`. The tracker is a single centred `min(560px, 100vw − 2rem)` dashboard card; range stats are a 3-column grid. The account and 404 pages reuse that same card.

Breakpoints, observed: 1100px (dropdown narrows to 360px minimum, 3 columns), 900px (header/hamburger layout, 1rem gutters, shorter chart cards), 480px (2-column dropdown, tighter card padding, smaller range values). Interactive targets are at least 44px tall throughout; the primary submit button is 52px.

## Elevation & Depth

Flat, with tonal layering instead of shadow: canvas → panel → raised panel steps, separated by hairline borders (8% ink at rest, 16% for inputs and strong edges). Cards lift only 2px on hover (`translateY(-2px)` + border-strong), and buttons press 1px. The fixed header and search container use `rgba(7, 10, 8, 0.9–0.92)` with 16px backdrop blur so content scrolls under them — the one translucent surface treatment in the system, confined to that chrome.

**Shadow Vocabulary:**

- `box-shadow: 0 24px 50px rgba(0, 0, 0, 0.55)` — the dropdown menu only; the sole drop shadow in the system.
- `box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.18)` — the focus ring inside search and tracker inputs, paired with a sky border.
- Chart area fill: each series fills at 10% of its own colour under a 2px line (`tension: 0.4`, no points, 4px hover point), on a 5% ink grid — depth from the data, not from card shadow.

## Shapes

Soft, consistent, pill-forward for anything tappable: chart cards 20px radius, the dashboard card 24px, the dropdown 16px, search container 0 0 18px 18px (square where it meets the header), search results 14px, inputs and the mobile nav toggle 12px / 10px, dropdown links 8px. All actions — auth links, the submit button, P/L and change badges, the LIVE status, quick links — are full pills (999px). Borders are uniformly 1px hairlines; clipping is by overflow on the scrolling dropdown (62vh max) and search results (320px max).

## Components

**Buttons.** Character: one sky pill does all primary work. `.sync-btn` is full-width, sky fill, Sky Ink 800 0.82rem uppercase text at 0.1em tracking, 16px padding, 52px minimum height, pill radius; hover steps to Sky Hover, active presses `translateY(1px) scale(0.995)`. The header's Sign up pill is the same treatment at 10px 16px padding and 44px height; Log in is its outline sibling (transparent, 16% border, Muted text → Ink text + sky border on hover). The account/404 "Back to dashboard" reuses `.sync-btn` at auto width.

**Navigation.** Fixed 72px header, blurred green-black, hairline bottom border. Wide logo lockup left (46px tall; 36px at ≤900px, static-positioned above the hamburger breakpoint). CRYPTO and STOCKS are mono 0.72rem uppercase buttons (Muted → sky when open/hovered) opening a 440px-minimum, 4-column dropdown panel (3 columns ≤1100px and ≤900px, 2 at ≤480px) on a raised translucent fill with the system's one shadow; items highlight on a 12% sky tint. At ≤900px the nav collapses behind a bordered toggle into a full-width stacked panel with static dropdowns. Nav JS (`nav.js`) toggles `.open` / `.nav-open` and `aria-expanded`, closes on outside click and Escape; desktop hover/focus-within opening is pure CSS.

**Search.** Fixed under the header, centred, blurred. The input is a 12px-radius Panel field (13px 16px, 0.95rem Inter, Faint placeholder) whose focus state is a sky border plus the 3px sky focus ring. Results render in a Raised panel (14px radius, 320px max height) with rows at 12px 14px padding; the active/hovered row takes the 12% sky tint with sky text, and the asset-type suffix is 0.75rem Faint mono. `search.js` debounces 100ms, caps at 8 results, and supports ArrowUp/ArrowDown/Enter/Escape with combobox ARIA.

**Chart cards (signature).** Panel fill, 20px radius, 1px hairline border, fixed 390px height, padding 1.4rem 1.5rem 1.2rem; hover lifts 2px and strengthens the border. Anatomy, top to bottom: mono uppercase title link (Muted, animated underline drawing in sky on hover), a data row with the tabular 1.3rem latest price left and the profit/loss change pill right, the Chart.js line canvas (flex-1, max 300px; 2px stroke in the asset's series colour, 10% fill, tension 0.4, point radius 0 / hover 4, legend in Muted mono, axes in 10px Faint mono with 5% ink gridlines, 700ms animation), and a right-aligned Faint mono coverage range ("Nov 18 – Dec 15 2025" or "No data available"). Series colours come from `routes.py`, not CSS: BTC sky #38bdf8, ETH ink #f8f7f1, AAPL profit green #4ade80, GOOGL amber #f0bc55, MSFT teal #5eead4, TSLA rose #fb7185. `charts.js` fills price, change, and range from the same fetched series, so the card can never disagree with its chart.

**Tracker card.** Panel fill, 24px radius, 2.2rem 2rem padding (1.6rem 1.2rem at ≤480px), hairline border, `min(560px, 100vw − 2rem)` wide. Top: the LIVE status pill — mono 0.68rem sky on a 10% sky tint with a 6px blinking pulse dot (2s) — or its amber PRICE UNAVAILABLE form. Then the asset title, the "TOTAL VALUATION" mono label, and the clamp-sized tabular balance; below it the mono unit price with its source note ("· CoinGecko, KES" / delayed-close note) and either the P/L pill (profit/loss tint, signed value and percent) or a hint to enter a buy price. The range-stats block (hairline top/bottom rules, 1.2rem padding) labels its period with real dates and grids Low / High / Change in tabular mono; `tracker.js` hides the whole block on an empty or failed series. Quick links are 44px mono pills (Faint heading, Muted at rest → sky text/border on a 8% sky tint).

**Inputs.** Tracker fields sit on Canvas fill inside the Panel card: mono 1rem tabular numbers, 12px radius, 16% border, 14px 16px padding, labelled above with 0.7rem mono uppercase Muted labels. Focus mirrors search: sky border + 3px sky ring. There is no error or disabled state in the shipped forms — `required` on quantity is the only validation surface.

**Directory & footer.** Below the home grid, a hairline-topped section: Bricolage headline, Muted sub, then two groups headed by Faint mono ("Crypto · KES", "Stocks · USD last close"). Each link is a 44px row with a tabular mono ticker (Ink) followed by the muted name; hover turns ink and ticker sky. The footer is centred Faint mono 0.72rem naming both price sources — the labelling discipline extends to the page foot.

## Do's and Don'ts

### Do:

- **Do** keep sky (#38bdf8) as the only interactive accent, with Sky Hover (#7dd3fc) on hover and Sky Ink (#04121c) for text on sky.
- **Do** label every number: currency symbol plus coverage period on chart cards, the tracker's unit-price source note and dated range row, and "USD last close" in the directory heading.
- **Do** show unavailable data honestly — em dash, "PRICE UNAVAILABLE", "No data available" — and show profit/loss only when a buy price was supplied.
- **Do** set every price, ticker, change, and axis value in IBM Plex Mono with tabular figures; reserve Bricolage Grotesque for page titles, the directory headline, the asset heading, and the tracker balance.
- **Do** keep surfaces flat on the green-black canvas: Panel (#0d120e) cards, 1px hairlines at 8%/16% ink, pill actions, and the single dropdown shadow.
- **Do** keep targets at least 44px tall (52px for the primary submit) and visible focus on sky via the 3px ring or the 2px `:focus-visible` outline.
- **Do** respect `prefers-reduced-motion` — the shipped stylesheet collapses all animation and transition durations.

### Don't:

- **Don't** introduce purple/indigo gradients, glassmorphism cards, or generic SaaS bento layouts; no decorative imagery carries this product.
- **Don't** use profit green, loss red, or unavailable amber for buttons, links, or decoration — they are data semantics only.
- **Don't** invent, round away, or placeholder a price, change, or P/L figure; an empty series hides the range block and empties the change pill.
- **Don't** set data text in Inter or Bricolage, and don't set the big display/balance numerals in mono — the type roles are the hierarchy.
- **Don't** add drop shadows beyond the dropdown's `0 24px 50px rgba(0, 0, 0, 0.55)`; depth comes from tonal steps and hairlines.
- **Don't** recolour or replace the wide logo lockup; derive from `static/logo-wide.png` and preserve the original logo.
