# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

The developer/owner of AssetArc tracking their own and followable
crypto and stock positions, primarily in a Kenyan context (KES).
_Inferred:_ small retail holders checking values on phone and desktop.

## Product Purpose

Show current values of crypto and US stock holdings in one place:
live CoinGecko crypto prices in KES, Nasdaq last-close stock prices
in USD, 30-day charts, and a tracker that values a quantity the user
enters, with profit/loss only when a buy price is supplied. Success
means the number on screen is accurate and understandable at a glance.

## Positioning

Kenya-first valuation: global assets priced in KSh by default, with
honest labelling (delayed stock closes, unavailable states) instead
of placeholder numbers.

## Operating Context

Solo-built portfolio project, deployed via gunicorn/Render and
Docker; must run on varied machines and architectures, desktop and
mobile browsers. No accounts yet (login/signup are placeholders).

## Capabilities and Constraints

- 20 crypto assets (CoinGecko) and 20 US stocks (Nasdaq daily closes).
- Tracker valuation = quantity × current price; optional buy price
  gives P/L. No persistence of quantities (stateless, URL-driven).
- Redis optional; in-memory cache fallback. Python 3.10+.
- Hakichain (sibling project) out of scope unless explicitly requested.

## Brand Commitments

- Name/wordmark: "AssetArc" with sky-blue second "A"
  (`static/logo.png`, original preserved; derived wide lockup used
  in UI). Binding visual reference (2026-12-15, user-approved):
  sublymedigital.com system translated to AssetArc — sky accent,
  not the reference's lime.

## Evidence on Hand

- Real assets: logo PNG, live API integrations, unit tests.
- No testimonials, photography, or marketing assets; none to invent.

## Product Principles

- Accurate numbers over flattering ones; say "unavailable" when data is.
- Dense with useful information, simple to scan.
- Runs anywhere without setup heroics.
