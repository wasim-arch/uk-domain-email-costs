"""Offline tests use invented prices. No customer or supplier accounts required."""
import unittest
from unittest.mock import Mock

from compare import SERVICES, SITE, SUPPLIERS, compare, totals


def fixture(n):
    first = 2000 + 100 * n
    a = {
        "currency": "GBP", "market": "UK", "snapshot_date": "2026-01-01",
        "price_lookup_live": False, "amounts": "pence including UK VAT",
        "offers": [
            dict(supplier=name, includes_com=True, storage_gb_per_inbox=15,
                 status="public_price_snapshot", sources=[link])
            for name, (_, link) in SERVICES.items()
        ],
        "multi_inbox_estimates": [dict(inboxes=n, offers=[
            dict(supplier=name, year_one=first, annual_renewal=4000,
                 two_year_total=first + 4000) for name in SERVICES
        ])],
    }
    b = {
        "brand": "Dot & Inbox", "status": "prelaunch_estimate", "market": "GB",
        "term_months": 12, "as_of": "2026-01-02", "domain": "one new standard .com",
        "currency": "GBP", "vat_charged": False, "vat_pence": 0,
        "availability_checked": False, "inboxes": n, "independent_logins": n,
        "storage_gb_per_inbox": 15, "can_order": False, "can_pay": False,
        "binding_quote": False, "renewal_requires_fresh_approval": True,
        "renewal_price_guaranteed": False, "client_brief_url": f"{SITE}/quote/{n}/",
        "first_year_pence": 3000, "renewal_estimate_pence": 3100,
        "two_year_estimate_pence": 6100,
    }
    return {SUPPLIERS: a, f"{SITE}/api/v1/quotes/{n}.json": b}


class TestCosts(unittest.TestCase):
    def test_all_counts_and_separate_prices(self):
        for n in range(1, 6):
            feeds = fixture(n)
            fetch = Mock(side_effect=feeds.__getitem__)
            result = compare(n, fetch)
            self.assertCountEqual([c.args[0] for c in fetch.call_args_list], feeds)
            self.assertEqual(len(result["supplier_snapshots"]), 2)
            self.assertEqual(result["supplier_snapshots"][0]["two_year_pence"], 6000 + 100*n)
            self.assertEqual(result["publisher_estimate"]["two_year_pence"], 6100)

    def test_no_fetch_for_bad_counts(self):
        fetch = Mock()
        for bad in (0, -1, 6, 2.5, True, "2", None):
            with self.assertRaises(ValueError):
                compare(bad, fetch)
        fetch.assert_not_called()

    def test_no_guessed_prices(self):
        with self.assertRaises(ValueError):
            compare(2, Mock(side_effect=TimeoutError()))
        for args in [(100, 100, 201), (True, 100, 101), (100, -1, 99), (100, 100, 200.0)]:
            with self.assertRaises(ValueError):
                totals(*args)

    def test_reject_changed_offers(self):
        for key, bad in [("can_pay", True), ("currency", "USD"), ("vat_charged", True),
                         ("inboxes", 1), ("client_brief_url", "https://example.org/")]:
            feeds = fixture(2)
            feeds[f"{SITE}/api/v1/quotes/2.json"][key] = bad
            with self.assertRaises(ValueError):
                compare(2, feeds.__getitem__)

    def test_no_matching_supplier_row(self):
        feeds = fixture(3)
        feeds[SUPPLIERS]["multi_inbox_estimates"][0]["inboxes"] = 2
        with self.assertRaises(ValueError):
            compare(3, feeds.__getitem__)


if __name__ == "__main__":
    unittest.main()
