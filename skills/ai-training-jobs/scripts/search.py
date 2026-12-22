#!/usr/bin/env python3
"""Search AI Trainer Board (aitrainerboard.com) for open AI training jobs.

    python3 search.py "registered nurse" --country India --sort highest_pay [--max 10] [--json]
    python3 search.py --level beginner --country Kenya
    python3 search.py --job https://aitrainerboard.com/jobs/<id>

Prints the matching open roles with platform, listed pay, place and links, and the exact total. --job prints one role
in full. It calls the same tools as the board's MCP server. Uses only the standard library.
"""
import argparse
import json
import sys
import urllib.error
import urllib.request

SERVER = "https://aitrainerboard.com/mcp"
# The site refuses urllib's default User-Agent, so the script names itself.
USER_AGENT = "ai-training-jobs-skill/1.1 (+https://aitrainerboard.com/guides/ai-trainer-jobs-in-your-ai-assistant)"
FILTERS = ["country", "language", "platform", "field", "level", "job_type", "sort"]


def call(tool, arguments):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": tool, "arguments": arguments}}).encode()
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "User-Agent": USER_AGENT}
    with urllib.request.urlopen(urllib.request.Request(SERVER, data=body, headers=headers), timeout=60) as response:
        return json.load(response)["result"]


def main():
    parser = argparse.ArgumentParser(description="Search AI Trainer Board for open AI training jobs.")
    parser.add_argument("query", nargs="*", help="the work in a few words: a field, profession, skill or kind of work")
    parser.add_argument("--country", help="where the person lives")
    parser.add_argument("--language", help="a language the role should ask for")
    parser.add_argument("--platform", help="one platform, such as Mercor")
    parser.add_argument("--field", help="one field, such as legal or coding")
    parser.add_argument("--level", choices=["beginner", "expert"])
    parser.add_argument("--job-type", dest="job_type", help="contract, part-time or full-time")
    parser.add_argument("--min-pay", type=float, help="lowest hourly pay in US dollars")
    parser.add_argument("--days", type=int, help="posted within this many days")
    parser.add_argument("--sort", choices=["best_match", "highest_pay", "newest"])
    parser.add_argument("--max", type=int, default=10, help="roles to print, 1 to 20 (default 10)")
    parser.add_argument("--offset", type=int, default=0, help="roles to skip, for the next page")
    parser.add_argument("--job", help="read one role in full: its id or its address on the board")
    parser.add_argument("--json", action="store_true", help="print the answer as JSON")
    args = parser.parse_args()

    if args.job:
        tool, arguments = "get_job", {"job": args.job}
    else:
        tool, arguments = "search_jobs", {"limit": max(1, min(args.max, 20))}
        if args.query:
            arguments["query"] = " ".join(args.query)
        for name in FILTERS:
            if getattr(args, name):
                arguments[name] = getattr(args, name)
        if args.min_pay:
            arguments["min_hourly_pay"] = args.min_pay
        if args.days:
            arguments["posted_within_days"] = args.days
        if args.offset:
            arguments["offset"] = args.offset
        if len(arguments) == 1:
            parser.error("give a few words, a filter, or --job")
    try:
        result = call(tool, arguments)
    except urllib.error.HTTPError as error:
        sys.exit(f"Search failed: HTTP {error.code}.")
    except (urllib.error.URLError, TimeoutError, KeyError, ValueError) as error:
        sys.exit(f"Search failed: {error}")
    text = "\n".join(part.get("text", "") for part in result.get("content", []))
    if result.get("isError"):
        sys.exit(text or "Search failed.")
    print(json.dumps(result.get("structuredContent"), indent=2, ensure_ascii=False) if args.json else text)


if __name__ == "__main__":
    main()
