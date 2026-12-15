# AssetArc

A multi-market wealth dashboard for tracking cryptocurrency and stock
valuations. Crypto prices are shown in Kenyan shillings (KSh), stock
prices in USD. Enter how much of an asset you hold (and optionally what
you paid per unit) to see its current value and profit/loss.

## Quick start

Requires Python 3.10 or newer (see `.python-version`). No other system
services are needed: Redis is optional (see Configuration).

```bash
# Linux / macOS
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py            # http://localhost:5000
```

```powershell
# Windows
py -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

For auto-reload during development: `FLASK_DEBUG=1 python app.py`
(`venv\Scripts\python` on Windows).

### Run with Docker (any architecture)

The image is built from `python:3.12-slim`, which exists for both
amd64 and arm64, so the same build runs on laptops, Raspberry Pis,
Apple Silicon, and cloud VMs:

```bash
docker build -t assetarc .
docker run -p 5000:5000 assetarc
```

## Configuration

Copy `.env.example` to `.env` to override defaults. Everything is
optional:

| Variable | Default | Purpose |
| --- | --- | --- |
| `PORT` | `5000` | Port to listen on |
| `HOST` | `0.0.0.0` | Interface to bind |
| `FLASK_DEBUG` | off | Flask reloader/debugger (local dev only) |
| `REDIS_URL` | unset | Redis cache URL. Unset or unreachable = in-memory cache |
| `COINGECKO_API_KEY` | unset | CoinGecko demo key for higher rate limits |

## How the data works

- **Crypto** (20 coins): live spot prices and 30-day history from the
  [CoinGecko API](https://www.coingecko.com/en/api), in KES. The
  history endpoint doesn't accept KES, so history is fetched in USD
  and converted at the current USD/KES rate.
- **Stocks** (20 US listings): daily closes from Nasdaq's public API,
  in USD. These are *delayed* (last available close), not real-time
  ticks, and the tracker says so.
- Prices are cached for 5 minutes (Redis or in-memory). A background
  job refreshes crypto prices every 5 minutes when run via
  `python app.py`.
- If a data source is unreachable, pages show "price unavailable"
  instead of a placeholder number.

## Project layout

```
app.py             Entrypoint: creates the Flask app, runs the server
routes.py          Pages and JSON endpoints (/tracker, /chart-data, ...)
assets.py          Asset registry -- the one list every page reads from
market.py          CoinGecko + Nasdaq fetching, caching, USD->KES
scheduler.py       Background crypto price refresh (every 5 minutes)
config.py          Environment-based settings
templates/
  base.html        Shared header, menus, and search bar
  home.html        Dashboard chart cards
  tracker.html     Valuation for one asset and your quantity
  account.html     Log in / sign up placeholder (accounts coming soon)
static/
  style.css
  js/charts.js     Home-page chart loader
  js/search.js     Asset search (keyboard navigable)
  js/nav.js        Mobile menu and dropdown behaviour
tests/             Unit tests:  python -m unittest discover -s tests
Dockerfile         Multi-arch production image (gunicorn)
Procfile           PaaS deployment (Render, Fly.io, Heroku): gunicorn
```

## Roadmap

- [ ] User accounts: sign up / log in, saved portfolios and buy prices
- [ ] Email alerts when an asset moves more than a set percentage
- [ ] Progressive Web App install/offline shell

## License

MIT — see [LICENSE](LICENSE).
