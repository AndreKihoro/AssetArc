"""Asset registry: the single source of truth for everything the UI lists.

Templates, search, charts, and the tracker all read from here, so a new
asset only needs to be added in one place. ``id`` values are CoinGecko
coin ids; stock tickers are exchange symbols (prices are fetched from
Nasdaq, see ``market.py``).
"""

CRYPTO = [
    {"id": "bitcoin", "name": "Bitcoin", "symbol": "BTC", "icon": "₿"},
    {"id": "ethereum", "name": "Ethereum", "symbol": "ETH", "icon": "Ξ"},
    {"id": "cardano", "name": "Cardano", "symbol": "ADA", "icon": "₳"},
    {"id": "solana", "name": "Solana", "symbol": "SOL", "icon": "◎"},
    {"id": "ripple", "name": "Ripple", "symbol": "XRP", "icon": "✕"},
    {"id": "polkadot", "name": "Polkadot", "symbol": "DOT", "icon": "●"},
    {"id": "dogecoin", "name": "Dogecoin", "symbol": "DOGE", "icon": "Ð"},
    {"id": "litecoin", "name": "Litecoin", "symbol": "LTC", "icon": "Ł"},
    {"id": "chainlink", "name": "Chainlink", "symbol": "LINK", "icon": "🔗"},
    {"id": "bitcoin-cash", "name": "Bitcoin Cash", "symbol": "BCH", "icon": "💰"},
    {"id": "binancecoin", "name": "Binance Coin", "symbol": "BNB", "icon": "⧠"},
    {"id": "avalanche-2", "name": "Avalanche", "symbol": "AVAX", "icon": "▲"},
    {"id": "polygon-ecosystem-token", "name": "Polygon", "symbol": "POL", "icon": "◆"},
    {"id": "vechain", "name": "VeChain", "symbol": "VET", "icon": "⚓"},
    {"id": "cosmos", "name": "Cosmos", "symbol": "ATOM", "icon": "⚛"},
    {"id": "uniswap", "name": "Uniswap", "symbol": "UNI", "icon": "🦄"},
    {"id": "monero", "name": "Monero", "symbol": "XMR", "icon": "ɱ"},
    {"id": "stellar", "name": "Stellar", "symbol": "XLM", "icon": "★"},
    {"id": "tron", "name": "Tron", "symbol": "TRX", "icon": "🔶"},
    {"id": "zcash", "name": "Zcash", "symbol": "ZEC", "icon": "ⓩ"},
]

STOCKS = [
    {"ticker": "AAPL", "name": "Apple", "icon": "🍎"},
    {"ticker": "GOOGL", "name": "Google", "icon": "🔍"},
    {"ticker": "MSFT", "name": "Microsoft", "icon": "💻"},
    {"ticker": "TSLA", "name": "Tesla", "icon": "⚡"},
    {"ticker": "AMZN", "name": "Amazon", "icon": "📦"},
    {"ticker": "META", "name": "Meta", "icon": "👍"},
    {"ticker": "NVDA", "name": "NVIDIA", "icon": "🎮"},
    {"ticker": "JPM", "name": "JPMorgan Chase", "icon": "🏦"},
    {"ticker": "IBM", "name": "IBM", "icon": "💡"},
    {"ticker": "CSCO", "name": "Cisco", "icon": "🌐"},
    {"ticker": "ORCL", "name": "Oracle", "icon": "📊"},
    {"ticker": "AMD", "name": "AMD", "icon": "🔧"},
    {"ticker": "INTC", "name": "Intel", "icon": "🖥️"},
    {"ticker": "BA", "name": "Boeing", "icon": "✈️"},
    {"ticker": "CAT", "name": "Caterpillar", "icon": "🏗️"},
    {"ticker": "GE", "name": "GE Aerospace", "icon": "⚙️"},
    {"ticker": "WMT", "name": "Walmart", "icon": "🛒"},
    {"ticker": "HD", "name": "Home Depot", "icon": "🏠"},
    {"ticker": "MCD", "name": "McDonald's", "icon": "🍔"},
    {"ticker": "NKE", "name": "Nike", "icon": "👟"},
]

CRYPTO_BY_ID = {asset["id"]: asset for asset in CRYPTO}
STOCKS_BY_TICKER = {asset["ticker"]: asset for asset in STOCKS}


def crypto_by_id(asset_id):
    return CRYPTO_BY_ID.get((asset_id or "").lower())


def stock_by_ticker(ticker):
    return STOCKS_BY_TICKER.get((ticker or "").upper())


def normalize_asset_type(value):
    """Accept the legacy ``type=stock`` as well as ``type=stocks``."""
    return "stocks" if (value or "").lower() in ("stock", "stocks") else "crypto"


def searchable_assets():
    """Flat list used by search (server API and the in-page search box)."""
    results = []
    for asset in CRYPTO:
        results.append(
            {
                "label": asset["name"],
                "symbol": asset["symbol"],
                "type": "crypto",
                "href": f"/tracker?type=crypto&asset={asset['id']}",
            }
        )
    for asset in STOCKS:
        results.append(
            {
                "label": asset["name"],
                "symbol": asset["ticker"],
                "type": "stocks",
                "href": f"/tracker?type=stocks&asset={asset['ticker']}",
            }
        )
    return results


def search(query, limit=10):
    q = (query or "").strip().lower()
    if not q:
        return []
    matches = [
        asset
        for asset in searchable_assets()
        if q in asset["label"].lower() or q in asset["symbol"].lower()
    ]
    return matches[:limit]
