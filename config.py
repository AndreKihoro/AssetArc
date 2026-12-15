"""Runtime configuration, read from environment variables.

Everything has a sane local default so the app runs with a bare
``python app.py`` on any machine. See ``.env.example`` for overrides.
"""

import os

from dotenv import load_dotenv

load_dotenv()


def _bool(name, default=False):
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in ("1", "true", "yes", "on")


PORT = int(os.getenv("PORT", "5000"))
HOST = os.getenv("HOST", "0.0.0.0")

# Debug mode (Flask reloader + debugger). Keep off in production.
FLASK_DEBUG = _bool("FLASK_DEBUG", default=False)

# Redis is optional: when unset or unreachable, prices fall back to an
# in-process cache (see market.py), so no server needs to be installed.
REDIS_URL = os.getenv("REDIS_URL") or None

# Optional CoinGecko demo API key (raises rate limits).
COINGECKO_API_KEY = os.getenv("COINGECKO_API_KEY") or None

# Run the background price-refresh job. app.py enables this automatically
# for `python app.py`; set it explicitly only when running under a WSGI
# server with a single worker.
ENABLE_SCHEDULER = _bool("ENABLE_SCHEDULER", default=False)
