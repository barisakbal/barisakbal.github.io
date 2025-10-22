#!/usr/bin/env python3
"""
Generate a minimal RSS feed from blog/*.html.
Run:  python scripts/build_rss.py --base https://barisakbal.github.io
"""
from pathlib import Path
from datetime import datetime
import argparse
from bs4 import BeautifulSoup

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--base", required=True)
    p.add_argument("--limit", type=int, default=10)
    args = p.parse_args()

    blog = Path("blog")
    items = []
    if blog.exists():
        for f in sorted(blog.rglob("*.html")):
            html = f.read_text(encoding="utf-8", errors="ignore")
            soup = BeautifulSoup(html, "lxml")
            title = soup.title.string.strip() if soup.title else f.stem
            # naive date from filename if present, else now
            # e.g., blog/2025-09-01-my-post.html
            try:
                dt = datetime.strptime(f.name[:10], "%Y-%m-%d")
            except Exception:
                dt = datetime.utcnow()
            link = args.base.rstrip("/") + "/" + f.as_posix()
            items.append((dt, title, link))

    items = sorted(items, key=lambda x: x[0], reverse=True)[:args.limit]
    now_rfc = datetime.utcnow().strftime("%a, %d %b %Y %H:%M:%S +0000")

    rss = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0"><channel>',
        '  <title>Baris Akbal</title>',
        f'  <link>{args.base}</link>',
        '  <description>Blog posts by Baris Akbal</description>',
        '  <language>en</language>',
        f'  <lastBuildDate>{now_rfc}</lastBuildDate>',
    ]
    for dt, title, link in items:
        pub = dt.strftime("%a, %d %b %Y %H:%M:%S +0000")
        rss += [
            "  <item>",
            f"    <title>{title}</title>",
            f"    <link>{link}</link>",
            f"    <guid>{link}</guid>",
            f"    <pubDate>{pub}</pubDate>",
            "  </item>",
        ]
    rss += ["</channel></rss>"]

    Path("rss.xml").write_text("\n".join(rss), encoding="utf-8")
    print("wrote rss.xml")

if __name__ == "__main__":
    main()
