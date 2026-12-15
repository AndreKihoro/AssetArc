"""Market data: live crypto prices/charts and stock history, with caching.

Crypto comes from CoinGecko (priced in KES). Stocks come from Nasdaq's
public API (USD, last available close -- delayed, not real-time ticks).
Results are cached in Redis when REDIS_URL is configured and reachable,
and in a small in-memory TTL cache otherwise, so the app works with or
without a Redis server installed.

All fetchers return ``None`` / ``[]`` on upstream failure instead of
raising, so routes can show an honest "unavailable" state rather than
a made-up number.
"""

import json
import logging
import time
from datetime import datetime, timedelta, timezone

import redis
import requests

import assets
import config

logger = logging.getLogger(__name__)

COINGECKO_BASE = "https://api.coingecko.com/api/v3"
NASDAQ_BASE = "https://api.nasdaq.com/api/quote"
HTTP_TIMEOUT = 10
PRICE_TTL = 300        # seconds a spot price stays cached
HISTORY_TTL = 300      # crypto chart data
STOCK_TTL = 3600       # stock daily closes only change once a day

# Nasdaq rejects requests without a browser-like user agent.
_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
}


# --------------------------------------------------------------------------
# Cache: Redis when available, in-memory otherwise (both best-effort).
# --------------------------------------------------------------------------
class PriceCache:
    def __init__(self, redis_url):
        self._redis = None
        self._memory = {}
        if redis_url:
            try:
                client = redis.from_url(
                    redis_url, socket_connect_timeout=2, socket_timeout=5
                )
                client.ping()
                self._redis = client
                logger.info("Price cache: using Redis")
            except redis.RedisError as exc:
                logger.warning("Price cache: Redis unavailable (%s); using memory", exc)
        if self._redis is None:
            logger.info("Price cache: using in-memory cache")

    def get(self, key):
        if self._redis is not None:
            try:
                value = self._redis.get(key)
                if value is not None:
                    return value.decode() if isinstance(value, bytes) else value
            except redis.RedisError:
                pass
        entry = self._memory.get(key)
        if entry and entry[0] > time.time():
            return entry[1]
        return None

    def set(self, key, value, ttl):
        self._memory[key] = (time.time() + ttl, value)
        if self._redis is not None:
            try:
                self._redis.set(key, value, ex=ttl)
            except redis.RedisError:
                pass


cache = PriceCache(config.REDIS_URL)


def _cached_json(key, ttl, producer):
    """Return parsed JSON for key, calling producer() on a cache miss."""
    raw = cache.get(key)
    if raw is not None:
        try:
            return json.loads(raw)
        except ValueError:
            pass
    result = producer()
    if result is not None:
        cache.set(key, json.dumps(result), ttl)
    return result


# --------------------------------------------------------------------------
# CoinGecko (crypto)
# --------------------------------------------------------------------------
def _coingecko_get(path, params):
    headers = dict(_HEADERS)
    if config.COINGECKO_API_KEY:
        headers["x-cg-demo-api-key"] = config.COINGECKO_API_KEY
    response = requests.get(
        f"{COINGECKO_BASE}{path}", params=params, headers=headers, timeout=HTTP_TIMEOUT
    )
    response.raise_for_status()
    return response.json()


def get_crypto_price(asset_id, currency="kes"):
    """Latest spot price for one coin, or None if unavailable."""
    def fetch():
        data = _coingecko_get(
            "/simple/price", {"ids": asset_id, "vs_currencies": currency}
        )
        return data.get(asset_id, {}).get(currency)

    try:
        price = _cached_json(f"crypto:{asset_id}:{currency}", PRICE_TTL, fetch)
        return float(price) if price is not None else None
    except (requests.RequestException, ValueError, TypeError) as exc:
        logger.warning("CoinGecko price failed for %s: %s", asset_id, exc)
        return None


def _usd_to_kes_rate():
    """KES per 1 USD, derived from Bitcoin's pair of spot prices."""
    def fetch():
        data = _coingecko_get(
            "/simple/price",
            {"ids": "bitcoin", "vs_currencies": "kes,usd"},
        )
        btc = data.get("bitcoin", {})
        if btc.get("usd"):
            return btc["kes"] / btc["usd"]
        return None

    try:
        return _cached_json("fx:usd-kes", PRICE_TTL, fetch)
    except requests.RequestException as exc:
        logger.warning("USD/KES rate lookup failed: %s", exc)
        return None


def get_crypto_history(asset_id, days=30, currency="kes"):
    """[[timestamp_ms, price], ...] for the last `days` days, in KES.

    CoinGecko's market_chart endpoint rejects kes as a vs_currency, so
    history is fetched in USD and converted with the current USD/KES
    rate. Returns [] if the rate is unavailable rather than silently
    returning USD points labelled as KES.
    """
    def fetch():
        data = _coingecko_get(
            f"/coins/{asset_id}/market_chart",
            {"vs_currency": "usd", "days": days},
        )
        return data.get("prices", [])

    try:
        points = _cached_json(
            f"crypto-history-usd:{asset_id}:{days}", HISTORY_TTL, fetch
        ) or []
        if currency == "usd":
            return points
        rate = _usd_to_kes_rate()
        if not rate:
            return []
        return [[ts, price * rate] for ts, price in points]
    except requests.RequestException as exc:
        logger.warning("CoinGecko history failed for %s: %s", asset_id, exc)
        return []


def refresh_crypto_prices():
    """Warm the cache with one batched request for every tracked coin."""
    ids = ",".join(asset["id"] for asset in assets.CRYPTO)
    try:
        data = _coingecko_get(
            "/simple/price", {"ids": ids, "vs_currencies": "kes"}
        )
    except requests.RequestException as exc:
        logger.warning("Scheduled price refresh failed: %s", exc)
        return
    for asset_id, price_data in data.items():
        if "kes" in price_data:
            cache.set(
                f"crypto:{asset_id}:kes",
                json.dumps(price_data["kes"]),
                PRICE_TTL,
            )
    logger.info("Scheduled price refresh complete (%s coins)", len(data))


# --------------------------------------------------------------------------
# Nasdaq (stocks, USD; daily closes)
# --------------------------------------------------------------------------
def parse_nasdaq_rows(payload):
    """Turn a Nasdaq historical payload into [[timestamp_ms, close], ...].

    Rows arrive newest-first; the result is chronological. Kept separate
    from the HTTP call so it can be unit-tested with a saved payload.
    """
    try:
        rows = payload["data"]["tradesTable"]["rows"]
    except (KeyError, TypeError):
        return []
    points = []
    for row in rows:
        try:
            day = datetime.strptime(row["date"], "%m/%d/%Y").replace(
                tzinfo=timezone.utc
            )
            close = float(row["close"].replace("$", "").replace(",", ""))
        except (KeyError, ValueError, TypeError):
            continue
        points.append([int(day.timestamp() * 1000), close])
    points.reverse()
    return points


def get_stock_history(ticker, points_wanted=30):
    """[[timestamp_ms, close], ...] for the last ~30 trading days."""
    ticker = ticker.upper()

    def fetch():
        fromdate = (datetime.now() - timedelta(days=75)).strftime("%Y-%m-%d")
        response = requests.get(
            f"{NASDAQ_BASE}/{ticker}/historical",
            params={"assetclass": "stocks", "fromdate": fromdate, "limit": 9999},
            headers=_HEADERS,
            timeout=HTTP_TIMEOUT,
        )
        response.raise_for_status()
        return parse_nasdaq_rows(response.json())

    try:
        # Always cache the full history and slice after retrieval, so a
        # 1-point price lookup can't poison the 30-point chart cache.
        history = _cached_json(f"stock:{ticker}", STOCK_TTL, fetch) or []
        return history[-points_wanted:]
    except requests.RequestException as exc:
        logger.warning("Nasdaq history failed for %s: %s", ticker, exc)
        return []


def get_stock_price(ticker):
    """Most recent close for a ticker, or None if unavailable."""
    history = get_stock_history(ticker, points_wanted=1)
    return history[-1][1] if history else None
