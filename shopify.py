"""Scrape a Shopify collection to CSV. No AI or API key needed."""
import csv, sys, time
import requests
from agent import AGENT, allowed


def rows_from(products, site):
    for p in products:
        variants = p.get("variants") or [{}]
        v = min(variants, key=lambda x: float(x.get("price") or 0))
        yield {
            "name": p.get("title"),
            "price": v.get("price"),
            "regular_price": v.get("compare_at_price"),
            "in_stock": any(x.get("available") for x in variants),
            "url": f"{site}/products/{p.get('handle')}",
        }


def main():
    if len(sys.argv) < 2:
        sys.exit("Usage: python shopify.py <collection url> [output.csv]")
    url = sys.argv[1].split("?")[0].rstrip("/")
    out = sys.argv[2] if len(sys.argv) > 2 else "products.csv"
    site = url.split("/collections/")[0]
    rows = []
    for page in range(1, 41):
        api = f"{url}/products.json?limit=250&page={page}"
        if not allowed(api):
            sys.exit("robots.txt does not allow this address.")
        r = requests.get(api, headers={"User-Agent": AGENT}, timeout=20)
        r.raise_for_status()
        products = r.json()["products"]
        if not products:
            break
        rows += rows_from(products, site)
        print(f"Page {page}: {len(products)} products")
        time.sleep(2)
    if not rows:
        sys.exit("No products found.")
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    print(f"Saved {len(rows)} products to {out}")


if __name__ == "__main__":
    main()
