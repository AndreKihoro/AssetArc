# AssetArc

Flask dashboard for crypto (KES, CoinGecko) and stock (USD last close,
Nasdaq) valuations. Hakichain (sibling folder) is out of scope unless
explicitly requested.

## Code style

- Write direct, minimal, idiomatic code. Never create unnecessary
  wrapper classes, abstract factories, or speculative helpers.
- Only add comments for non-obvious "why" logic — never narrate what
  the code does.
- Make the smallest diff that solves the request.

## UI style

- Avoid generic AI aesthetics: no default purple/indigo gradients,
  generic SaaS bento grids, or stock placeholder copy.
- Use intentional typography, clear visual hierarchy, and restrained
  color accents.
- Design system (2026-12-15): green-black canvas, off-white ink,
  sky-blue accent, Bricolage Grotesque display + IBM Plex Mono for
  data, wide logo lockup (`static/logo-wide.png`). Don't drift from
  it unless told otherwise.
