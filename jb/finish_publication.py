"""Prepare clean Cloudflare Pages URLs and verify the rendered Korean book."""
from pathlib import Path
from xml.etree import ElementTree as ET

from bs4 import BeautifulSoup
import yaml


OUTPUT = Path("_build/html")
BASE = yaml.safe_load(Path("_config.yml").read_text())["html"]["baseurl"]
NAMESPACE = "http://www.sitemaps.org/schemas/sitemap/0.9"


def prepare_page(page):
    path = OUTPUT / f"{page}.html"
    original = path.read_text(encoding="utf-8")
    head, separator, body = original.partition("</head>")
    url = BASE if page == "index" else BASE + page
    # Change absolute metadata URLs only; preserve notebook code and output verbatim.
    head = head.replace(f'"{BASE}{page}.html"', f'"{url}"')
    soup = BeautifulSoup(head + separator, "html.parser")
    if not separator or soup.html.get("lang") != "ko":
        raise ValueError(f"{page}: expected a Korean HTML document")

    def values(selector, attribute):
        return [tag.get(attribute) for tag in soup.select(selector)]

    description = values('meta[name="description"]', "content")
    if len(description) != 1 or not description[0] or not description[0].strip():
        raise ValueError(f"{page}: missing or duplicate description")
    if (values('link[rel="canonical"]', "href") != [url]
            or values('meta[property="og:url"]', "content") != [url]
            or values('meta[property="og:description"]', "content") != description
            or values('meta[property="og:locale"]', "content") != ["ko_KR"]
            or soup.select_one('meta[name="robots"][content*="noindex"]')):
        raise ValueError(f"{page}: invalid search or sharing metadata")
    if not soup.title or not soup.title.get_text(strip=True):
        raise ValueError(f"{page}: missing title")
    if head.count("GTM-MLPJL5VL") != 1 or 'greenteapress.com/gh.gif' in original:
        raise ValueError(f"{page}: check the shared analytics tag")
    result = head + separator + body
    if result != original:
        path.write_text(result, encoding="utf-8")
    return url, soup.title.get_text(strip=True), description[0]


def main():
    toc = yaml.safe_load(Path("_toc.yml").read_text())
    pages = [toc["root"]]
    for part in toc["parts"]:
        pages.extend(chapter["file"] for chapter in part["chapters"])

    locations, titles, descriptions = zip(*(prepare_page(page) for page in pages))
    for values in (locations, titles, descriptions):
        if len(set(values)) != len(pages):
            raise ValueError("Duplicate book URL, title, or search description")

    for name in ("search", "genindex", "404"):
        source = (OUTPUT / f"{name}.html").read_text(encoding="utf-8")
        if not BeautifulSoup(source, "html.parser").select_one('meta[name="robots"][content="noindex"]'):
            raise ValueError(f"{name}: missing noindex")

    sitemap = ET.Element("urlset", xmlns=NAMESPACE)
    for url in locations:
        ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = url
    ET.indent(sitemap)
    ET.ElementTree(sitemap).write(OUTPUT / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    (OUTPUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
    print(f"Verified SEO and analytics for {len(pages)} book pages")


if __name__ == "__main__":
    main()
