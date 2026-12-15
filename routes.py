"""Page and API routes."""

from flask import Blueprint, abort, jsonify, render_template, request

import assets
import market

main = Blueprint("main", __name__)

CURRENCY_SYMBOLS = {"KES": "KSh", "USD": "$"}

# The six cards on the home page, in display order.
HOME_CHARTS = [
    {"canvas_id": "chart-bitcoin", "title": "Crypto (Bitcoin)", "kind": "crypto",
     "key": "bitcoin", "color": "#38bdf8", "currency": "KES"},
    {"canvas_id": "chart-ethereum", "title": "Crypto (Ethereum)", "kind": "crypto",
     "key": "ethereum", "color": "#f8f7f1", "currency": "KES"},
    {"canvas_id": "chart-aapl", "title": "Stocks (AAPL)", "kind": "stock",
     "key": "AAPL", "color": "#4ade80", "currency": "USD"},
    {"canvas_id": "chart-googl", "title": "Stocks (GOOGL)", "kind": "stock",
     "key": "GOOGL", "color": "#f0bc55", "currency": "USD"},
    {"canvas_id": "chart-msft", "title": "Stocks (MSFT)", "kind": "stock",
     "key": "MSFT", "color": "#5eead4", "currency": "USD"},
    {"canvas_id": "chart-tsla", "title": "Stocks (TSLA)", "kind": "stock",
     "key": "TSLA", "color": "#fb7185", "currency": "USD"},
]


def _page_context(**extra):
    """Shared context every page needs (nav menus + search data)."""
    context = {
        "crypto_assets": assets.CRYPTO,
        "stock_assets": assets.STOCKS,
        "search_assets": assets.searchable_assets(),
    }
    context.update(extra)
    return context


def _parse_float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


@main.route("/")
def home():
    return render_template("home.html", **_page_context(charts=HOME_CHARTS))


@main.route("/tracker", methods=["GET", "POST"])
def tracker():
    asset_type = assets.normalize_asset_type(
        request.values.get("type", "crypto")
    )

    if asset_type == "stocks":
        asset = assets.stock_by_ticker(request.values.get("asset", "AAPL"))
        if asset is None:
            abort(404)
        currency = "USD"
        identifier = asset["ticker"]
        current_price = market.get_stock_price(identifier)
        price_note = "Last close (USD, delayed)"
    else:
        asset = assets.crypto_by_id(request.values.get("asset", "bitcoin"))
        if asset is None:
            abort(404)
        currency = "KES"
        identifier = asset["id"]
        current_price = market.get_crypto_price(identifier, currency.lower())
        price_note = "Current price (KES)"

    # Quantity defaults to 1 when the field is blank or invalid.
    qty_input = request.values.get("qty", "")
    qty = _parse_float(qty_input)
    if qty is None or qty < 0:
        qty = 1.0
        qty_input = "1"

    # Buy price is optional; without it there is no P/L figure to show,
    # so the template prompts for it instead of displaying a made-up one.
    buy_price = _parse_float(request.values.get("buy_price", ""))

    total_value = current_price * qty if current_price is not None else None
    profit_loss = None
    profit_loss_pct = None
    if current_price is not None and buy_price:
        profit_loss = (current_price - buy_price) * qty
        profit_loss_pct = (current_price - buy_price) / buy_price * 100

    return render_template(
        "tracker.html",
        **_page_context(
            asset_type=asset_type,
            asset=asset,
            asset_key=identifier,
            currency=currency,
            symbol=CURRENCY_SYMBOLS[currency],
            price_note=price_note,
            current_price=current_price,
            qty=qty,
            qty_input=qty_input,
            buy_price=request.values.get("buy_price", ""),
            total_value=total_value,
            profit_loss=profit_loss,
            profit_loss_pct=profit_loss_pct,
        ),
    )


@main.route("/chart-data/crypto/<asset_id>")
def crypto_chart_data(asset_id):
    if assets.crypto_by_id(asset_id) is None:
        abort(404)
    return jsonify({"prices": market.get_crypto_history(asset_id)})


@main.route("/chart-data/stock/<ticker>")
def stock_chart_data(ticker):
    if assets.stock_by_ticker(ticker) is None:
        abort(404)
    return jsonify({"prices": market.get_stock_history(ticker)})


@main.route("/api/assets")
def asset_search():
    return jsonify(assets.search(request.args.get("q", "")))


@main.route("/login")
def login():
    # Accounts are on the roadmap; this page is a placeholder for now.
    return render_template("account.html", **_page_context(heading="Log in"))


@main.route("/signup")
def signup():
    return render_template("account.html", **_page_context(heading="Sign up"))
