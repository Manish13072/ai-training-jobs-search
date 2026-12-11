#!/usr/bin/env python3
"""Search AI Trainer Board (aitrainerboard.com) for open AI training jobs.

    python3 search.py "physics phd" [--max 10] [--json]

Prints one block per matching page: its title, address, the page's own one-line summary, how well it matched, whether
the stored copy says the role has closed, and the start of the matching text. Uses only the standard library.

The search matches by meaning, not by exact filters, and works from a copy of the site refreshed about once a day.
"""
import argparse
import html
import json
import sys
import urllib.error
import urllib.request

SEARCH_URL = "https://search.aitrainerboard.com/search"
# The service refuses urllib's default User-Agent, so the script names itself.
USER_AGENT = "ai-training-jobs-skill/1.0 (+https://aitrainerboard.com/guides/ai-trainer-jobs-in-your-ai-assistant)"
CLOSED_MARK = "This role has closed"


def search(query, limit):
    body = json.dumps({"query": query, "ai_search_options": {"retrieval": {"max_num_results": limit}}}).encode()
    request = urllib.request.Request(SEARCH_URL, data=body, headers={"Content-Type": "application/json", "User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)["result"]["chunks"]


def pages(chunks):
    """One entry per page, best match first: several chunks of the same page are folded together."""
    found = {}
    for chunk in chunks:
        item = chunk.get("item", {})
        url = item.get("key", "")
        text = chunk.get("text", "")
        page = found.setdefault(
            url,
            {
                "title": html.unescape((item.get("metadata") or {}).get("title", "")),
                "url": url,
                "summary": html.unescape((item.get("metadata") or {}).get("description", "")),
                "kind": "job" if "/jobs/" in url else "listing page",
                "score": round(chunk.get("score", 0), 3),
                "closed": False,
                "text": text,
            },
        )
        page["closed"] = page["closed"] or CLOSED_MARK in text
    return list(found.values())


def main():
    parser = argparse.ArgumentParser(description="Search AI Trainer Board for open AI training jobs.")
    parser.add_argument("query", nargs="+", help="a few words: a field, language, profession or kind of work")
    parser.add_argument("--max", type=int, default=10, help="matches to ask for, 1 to 50 (default 10)")
    parser.add_argument("--json", action="store_true", help="print the pages as JSON, with the full matching text")
    args = parser.parse_args()
    try:
        results = pages(search(" ".join(args.query), max(1, min(args.max, 50))))
    except urllib.error.HTTPError as error:
        hint = " The search is rate limited: wait a minute and try once more." if error.code == 429 else ""
        sys.exit(f"Search failed: HTTP {error.code}.{hint}")
    except (urllib.error.URLError, TimeoutError, KeyError, ValueError) as error:
        sys.exit(f"Search failed: {error}")
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
        return
    if not results:
        print("No matches. Try fewer or broader words.")
        return
    for page in results:
        print(f"{page['title'] or '(untitled)'}")
        print(f"  {page['url']}")
        if page["summary"]:
            print(f"  {page['summary']}")
        print(f"  {page['kind']} · match {page['score']}" + (" · STORED COPY SAYS CLOSED" if page["closed"] else ""))
        excerpt = " ".join(page["text"].split())
        print(f"  matched text: {excerpt[:300]}{'…' if len(excerpt) > 300 else ''}")
        print()


if __name__ == "__main__":
    main()
