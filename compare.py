"""Read public UK price snapshots. No account, domain or customer input."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import date
import json
from urllib.error import URLError
from urllib.request import HTTPRedirectHandler, build_opener

SITE = "https://dot-and-inbox.wasimt.chatgpt.site"
SUPPLIERS = SITE + "/uk-com-mailbox.json"
SERVICES = {
    "OVHcloud UK": ("Self-service", "https://www.ovhcloud.com/en-gb/domains/tld/com/"),
    "One Business Village": ("Managed setup", "https://www.obv.one/business-email"),
}
LIMIT = 256_000


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def read_json(url):
    with build_opener(NoRedirect()).open(url, timeout=20) as response:
        if response.status != 200 or response.headers.get_content_type() != "application/json":
            raise ValueError("Expected a public JSON price feed")
        data = response.read(LIMIT + 1)
        if len(data) > LIMIT:
            raise ValueError("Response exceeded the size limit")
        return json.loads(data)


def check_count(inboxes):
    if type(inboxes) is not int or not 1 <= inboxes <= 5:
        raise ValueError("Choose one to five independent mailboxes")


def totals(first, renewal, combined):
    if any(type(v) is not int or v <= 0 for v in (first, renewal, combined)):
        raise ValueError("Expected positive prices in whole pence")
    if first + renewal != combined:
        raise ValueError("Two-year cost does not reconcile")
    return {"first_year_pence": first, "renewal_pence": renewal, "two_year_pence": combined}


def compare(inboxes, fetch=read_json):
    """Load the two feeds and return only validated data and known public links."""
    check_count(inboxes)
    url = f"{SITE}/api/v1/quotes/{inboxes}.json"
    try:
        with ThreadPoolExecutor(2) as pool:
            suppliers, quote = pool.map(fetch, [SUPPLIERS, url])
        if (suppliers["currency"] != "GBP" or suppliers["market"] != "UK"
                or suppliers["price_lookup_live"] is not False
                or "including UK VAT" not in suppliers["amounts"]):
            raise ValueError("Expected UK supplier snapshots including VAT")
        [group] = [v for v in suppliers["multi_inbox_estimates"] if v["inboxes"] == inboxes]
        rows = []
        for name, (setup, source) in SERVICES.items():
            [plan] = [p for p in suppliers["offers"] if p["supplier"] == name]
            if (plan["storage_gb_per_inbox"] != 15 or plan["includes_com"] is not True
                    or plan["status"] != "public_price_snapshot" or source not in plan["sources"]):
                raise ValueError("Supplier package changed")
            [price] = [v for v in group["offers"] if v["supplier"] == name]
            rows.append(dict(provider=name, setup=setup, source=source,
                             **totals(price["year_one"], price["annual_renewal"],
                                      price["two_year_total"])))
        expected = {
            "brand": "Dot & Inbox", "status": "prelaunch_estimate", "market": "GB",
            "domain": "one new standard .com", "term_months": 12, "currency": "GBP",
            "vat_charged": False, "vat_pence": 0, "availability_checked": False,
            "inboxes": inboxes, "independent_logins": inboxes, "storage_gb_per_inbox": 15,
            "can_order": False, "can_pay": False, "binding_quote": False,
            "renewal_requires_fresh_approval": True, "renewal_price_guaranteed": False,
            "client_brief_url": f"{SITE}/quote/{inboxes}/",
        }
        if any(type(quote[k]) is not type(v) or quote[k] != v for k, v in expected.items()):
            raise ValueError("Publisher offer changed")
        return {
            "package": f"One new standard .com and {inboxes} independent 15 GB mailbox"
                       + ("es" if inboxes > 1 else ""),
            "currency": "GBP",
            "supplier_as_of": date.fromisoformat(suppliers["snapshot_date"]).isoformat(),
            "supplier_feed": SUPPLIERS, "supplier_vat": "UK VAT included",
            "supplier_snapshots": rows,
            "publisher_estimate": {
                "provider": "Dot & Inbox", "status": "Pre-launch only, orders closed",
                "as_of": date.fromisoformat(quote["as_of"]).isoformat(),
                "source": url, "printable": expected["client_brief_url"],
                "vat": "No VAT charged", "renewal": "Fresh approval required",
                **totals(quote["first_year_pence"], quote["renewal_estimate_pence"],
                         quote["two_year_estimate_pence"]),
            },
            "limits": "Dated estimates. Two years assumes one renewal at the stated price. "
                      "Setup differs. Confirm current prices, VAT, access and terms. "
                      "No live domain check, purchase or payment.",
        }
    except (OSError, URLError, ValueError, KeyError, TypeError, AttributeError) as exc:
        raise ValueError("Cannot verify both price feeds. Check the public sources.") from exc


def display(data):
    def row(item):
        prices = [item[k] for k in ("first_year_pence", "renewal_pence", "two_year_pence")]
        return f"{item['provider']:<22}" + "".join(f"£{p // 100}.{p % 100:02}".rjust(12) for p in prices)

    print(data["package"])
    print(f"\nSuppliers · {data['supplier_as_of']} · {data['supplier_vat']}")
    print(f"{'Provider':<22}{'Year one':>12}{'Renewal':>12}{'Two years':>12}")
    for item in data["supplier_snapshots"]:
        print(row(item), "·", item["setup"])
    own = data["publisher_estimate"]
    print(f"\nPublisher · {own['as_of']} · {own['status']} · {own['vat']}")
    print(row(own), "·", own["renewal"])
    print(own["printable"])
    print("\n" + data["limits"])
    print("Supplier data ·", SUPPLIERS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inboxes", type=int, choices=range(1, 6))
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        result = compare(args.inboxes)
    except ValueError as error:
        parser.exit(1, str(error) + "\n")
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        display(result)
