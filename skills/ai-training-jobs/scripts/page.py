#!/usr/bin/env python3
"""Read AI Trainer Board pages (aitrainerboard.com) as plain text.

    python3 page.py <address> [<address> ...] [--full]

For each page: whether it says the role has closed, then the page's own text (a role's details, or a listing page's
tables and roles) without the site's menus. Links to roles keep their address. Uses only the standard library.

Output is cut at 6,000 characters a page unless --full is given.
"""
import argparse
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

SITE = "https://aitrainerboard.com"
HOSTS = {"aitrainerboard.com", "www.aitrainerboard.com"}
USER_AGENT = "ai-training-jobs-skill/1.0 (+https://aitrainerboard.com/guides/ai-trainer-jobs-in-your-ai-assistant)"
CLOSED_MARK = "This role has closed"
LIMIT = 6000
SKIPPED = {"script", "style", "svg", "nav", "noscript", "template"}
BLOCKS = {"p", "div", "section", "article", "ul", "ol", "table", "thead", "tbody", "dl", "dd", "figure", "figcaption", "pre", "header", "footer", "br"}
HEADINGS = {"h1": "# ", "h2": "## ", "h3": "### ", "h4": "#### "}


class MainText(HTMLParser):
    """The text inside <main>, one block per line, without scripts, icons and navigation lists."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_main = 0
        self.skipping = 0
        self.parts = []
        self.role_link = None

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.in_main += 1
            return
        if not self.in_main:
            return
        if tag in SKIPPED:
            self.skipping += 1
        if self.skipping:
            return
        if tag in HEADINGS:
            self.parts.append("\n\n" + HEADINGS[tag])
        elif tag == "li":
            self.parts.append("\n- ")
        elif tag == "tr":
            self.parts.append("\n")
        elif tag in ("td", "th"):
            self.parts.append(" | ")
        elif tag == "dt":
            self.parts.append("\n")
        elif tag in BLOCKS:
            self.parts.append("\n")
        elif tag == "a":
            href = dict(attrs).get("href") or ""
            self.role_link = urljoin(SITE, href) if href.startswith("/jobs/") else None

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = max(0, self.in_main - 1)
            return
        if not self.in_main:
            return
        if tag in SKIPPED:
            self.skipping = max(0, self.skipping - 1)
            return
        if self.skipping:
            return
        if tag == "a" and self.role_link:
            self.parts.append(f" ({self.role_link})")
            self.role_link = None
        elif tag in HEADINGS or tag in BLOCKS:
            self.parts.append("\n")
        elif tag == "dt":
            self.parts.append(": ")

    def handle_data(self, data):
        if self.in_main and not self.skipping:
            self.parts.append(data)

    def text(self):
        lines = [" ".join(line.split()) for line in "".join(self.parts).splitlines()]
        kept = []
        for line in lines:
            if line or (kept and kept[-1]):
                kept.append(line)
        return "\n".join(kept).strip()


def address(given):
    url = urljoin(SITE + "/", given) if not given.startswith("http") else given
    if urlparse(url).hostname not in HOSTS:
        raise ValueError(f"{given} is not an AI Trainer Board address")
    return url


def read(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html"})
    with urllib.request.urlopen(request, timeout=60) as response:
        html = response.read().decode("utf-8", errors="replace")
    parser = MainText()
    parser.feed(html)
    return parser.text()


def main():
    parser = argparse.ArgumentParser(description="Read AI Trainer Board pages as plain text.")
    parser.add_argument("addresses", nargs="+", help="page addresses, such as https://aitrainerboard.com/jobs/<id> or /professions/nurses")
    parser.add_argument("--full", action="store_true", help="print each page whole instead of its first 6,000 characters")
    args = parser.parse_args()
    for given in args.addresses:
        try:
            url = address(given)
            text = read(url)
        except urllib.error.HTTPError as error:
            print(f"=== {given}\nCould not read it: HTTP {error.code}." + (" The page no longer exists, so treat the role as closed." if error.code in (404, 410) else "") + "\n")
            continue
        except (urllib.error.URLError, TimeoutError, ValueError) as error:
            print(f"=== {given}\nCould not read it: {error}\n")
            continue
        status = "CLOSED: the page says this role has closed" if CLOSED_MARK in text else "no closed notice on the page"
        cut = not args.full and len(text) > LIMIT
        print(f"=== {url}\nStatus: {status}\n\n{text[:LIMIT] if cut else text}")
        if cut:
            print(f"\n[cut at {LIMIT:,} of {len(text):,} characters; add --full for the rest]")
        print()


if __name__ == "__main__":
    main()
