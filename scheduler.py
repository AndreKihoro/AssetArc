"""Background job that keeps crypto spot prices warm in the cache."""

import logging

from apscheduler.schedulers.background import BackgroundScheduler

import market

logger = logging.getLogger(__name__)

_scheduler = None


def start_scheduler():
    """Start the 5-minute price refresh job (idempotent)."""
    global _scheduler
    if _scheduler is not None and _scheduler.running:
        return _scheduler

    # Warm the cache immediately so the first page view is fast, then
    # refresh every 5 minutes (prices are cached for 5 minutes).
    market.refresh_crypto_prices()

    _scheduler = BackgroundScheduler(daemon=True)
    _scheduler.add_job(
        func=market.refresh_crypto_prices,
        trigger="interval",
        minutes=5,
        id="crypto_price_refresh",
        replace_existing=True,
    )
    _scheduler.start()
    logger.info("Scheduler: started (crypto prices every 5 minutes)")
    return _scheduler
