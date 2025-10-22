#!/usr/bin/env python3
"""
Generate sitemap.xml for GitHub Pages (static).
Run:  python scripts/build_sitemap.py --base https://barisakbal.github.io
"""
from pathlib import Path
from datetime import date
import argparse

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--base", required=True, help="Base URL, e.g., https://barisakbal.github.io")
    args = p.parse_args()

    root = Path(".").resolve()
    today = date.today().isoformat()

    # seed with common top-level pages (add/remove as needed)
    candidates = [
        Path("index.html"),
        Path("projects/index.html"),
        Path("blog/index.html"),
        Path("resume/index.html"),
        Path("gear.html"),
    ]

    # discover blog & projects html
    for folder in ("blog", "projects"):
        if Path(folder).exists():
            candidates += sorted(Path(folder).rglob("*.html"))

    # only include files that actually exist
    urls = []
    for f in candidates:
        if f.exists():
            # turn "index.html" to root path; others keep their path
            if f.name == "index.html":
                loc = f"/{f.parent.as_posix()}" if f.parent.as_posix() != "." else "/"
            else:
                loc = f"/{f.as_posix()}"
            urls.append((args.base.rstrip("/") + loc, today))

    # write sitemap.xml
    out = root / "sitemap.xml"
    with out.open("w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        fh.write('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for loc, lastmod in urls:
            fh.write("  <url>\n")
            fh.write(f"    <loc>{loc}</loc>\n")
            fh.write(f"    <lastmod>{lastmod}</lastmod>\n")
            fh.write("  </url>\n")
        fh.write("</urlset>\n")
    print(f"wrote {out}")

if __name__ == "__main__":
    main()
