"""Visit every item linked under a listing page and save its title and description. No AI."""
import csv, sys, time
from urllib.parse import urljoin
import requests
from agent import allowed, fetch


def item_links(soup, url):
    prefix = url.rstrip("/") + "/"
    links = (urljoin(url, a["href"]).split("#")[0].split("?")[0] for a in soup.find_all("a", href=True))
    return list(dict.fromkeys(l for l in links if l.startswith(prefix) and l != prefix))


def details(soup, url):
    title = soup.title.get_text(strip=True) if soup.title else ""
    h1 = soup.find("h1")
    meta = soup.find("meta", attrs={"name": "description"})
    return {"title": title, "heading": h1.get_text(" ", strip=True) if h1 else "",
            "description": meta.get("content", "") if meta else "", "url": url}


def main():
    if len(sys.argv) < 2:
        sys.exit("Usage: python details.py <listing url> [output.csv]")
    url = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else "details.csv"
    if not allowed(url):
        sys.exit("robots.txt does not allow this address.")
    links = item_links(fetch(url), url)
    print(f"Found {len(links)} items")
    rows = []
    for link in links:
        if not allowed(link):
            continue
        try:
            rows.append(details(fetch(link), link))
            print(f"  {rows[-1]['title']}")
        except requests.RequestException as e:
            print(f"  Failed: {link}: {e}")
        time.sleep(2)
    if not rows:
        sys.exit("No items collected.")
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    print(f"Saved {len(rows)} rows to {out}")


if __name__ == "__main__":
    main()
