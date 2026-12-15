"""Route and valuation tests. Run with:  python -m unittest discover -s tests

Market-data functions are mocked so the suite needs no network and
valuation arithmetic is checked against known numbers.
"""

import unittest
from unittest.mock import patch

import assets
import market
from app import create_app


class TrackerValuationTests(unittest.TestCase):
    def setUp(self):
        self.client = create_app().test_client()

    @patch.object(market, "get_crypto_price", return_value=1000.0)
    def test_crypto_total_uses_quantity(self, _mock):
        resp = self.client.get("/tracker?type=crypto&asset=bitcoin&qty=0.5")
        self.assertEqual(resp.status_code, 200)
        self.assertIn("KSh500.00", resp.get_data(as_text=True))

    @patch.object(market, "get_crypto_price", return_value=1000.0)
    def test_profit_loss_from_buy_price(self, _mock):
        resp = self.client.get(
            "/tracker?type=crypto&asset=bitcoin&qty=2&buy_price=800"
        )
        body = resp.get_data(as_text=True)
        self.assertIn("+400.00", body)
        self.assertIn("+25.00%", body)

    @patch.object(market, "get_crypto_price", return_value=1000.0)
    def test_no_buy_price_means_no_fake_profit_loss(self, _mock):
        resp = self.client.get("/tracker?type=crypto&asset=bitcoin&qty=1")
        body = resp.get_data(as_text=True)
        self.assertNotIn("pnl-badge", body)
        self.assertIn("Enter your buy price", body)

    @patch.object(market, "get_crypto_price", return_value=None)
    def test_unavailable_price_shows_unavailable_state(self, _mock):
        resp = self.client.get("/tracker?type=crypto&asset=bitcoin")
        body = resp.get_data(as_text=True)
        self.assertEqual(resp.status_code, 200)
        self.assertIn("PRICE UNAVAILABLE", body)

    @patch.object(market, "get_stock_price", return_value=200.0)
    def test_stock_type_alias_and_quantity(self, _mock):
        # The legacy singular "stock" must keep working.
        resp = self.client.get("/tracker?type=stock&asset=AAPL&qty=3")
        body = resp.get_data(as_text=True)
        self.assertEqual(resp.status_code, 200)
        self.assertIn("$600.00", body)
        self.assertIn("STOCKS", body)

    def test_unknown_asset_is_404(self):
        self.assertEqual(
            self.client.get("/tracker?type=crypto&asset=nope").status_code, 404
        )
        self.assertEqual(
            self.client.get("/tracker?type=stocks&asset=NOPE").status_code, 404
        )
        self.assertEqual(
            self.client.get("/chart-data/crypto/nope").status_code, 404
        )


class PageTests(unittest.TestCase):
    def setUp(self):
        self.client = create_app().test_client()

    def test_home_links_use_canonical_stock_type(self):
        body = self.client.get("/").get_data(as_text=True)
        self.assertIn("type=stocks&amp;asset=AAPL", body)
        self.assertNotIn("type=stock&amp;", body)

    def test_search_api(self):
        results = self.client.get("/api/assets?q=bit").get_json()
        symbols = [r["symbol"] for r in results]
        self.assertIn("BTC", symbols)

    def test_login_and_signup_pages_exist(self):
        for path in ("/login", "/signup"):
            resp = self.client.get(path)
            self.assertEqual(resp.status_code, 200)
            self.assertIn("Coming soon", resp.get_data(as_text=True))


class RegistryTests(unittest.TestCase):
    def test_every_search_result_points_at_a_real_asset(self):
        for entry in assets.searchable_assets():
            if entry["type"] == "crypto":
                self.assertIsNotNone(
                    assets.crypto_by_id(entry["href"].split("asset=")[-1])
                )
            else:
                self.assertIsNotNone(
                    assets.stock_by_ticker(entry["href"].split("asset=")[-1])
                )

    def test_nasdaq_row_parsing(self):
        payload = {"data": {"tradesTable": {"rows": [
            {"date": "12/12/2026", "close": "$338.65"},
            {"date": "12/11/2026", "close": "$340.00"},
        ]}}}
        points = market.parse_nasdaq_rows(payload)
        self.assertEqual([p[1] for p in points], [340.00, 338.65])


if __name__ == "__main__":
    unittest.main()
