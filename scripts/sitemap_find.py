#!/usr/bin/env python3
"""Find real component page URLs on a site via its sitemap.

Component sites are often client-rendered: any made-up route returns HTTP 200
with an empty shell, so a 200 is not proof a component exists. The sitemap is.

Usage:
  python3 sitemap_find.py <site-or-sitemap-url> <keyword> [keyword ...] [--any]

  By default a URL must contain every keyword (AND). Pass --any for OR.
  Keywords match the URL path, case-insensitive.

Examples:
  python3 sitemap_find.py https://reactbits.dev card
  python3 sitemap_find.py https://magicui.design/sitemap.xml text --any reveal
"""
import re
import sys
import urllib.parse
import urllib.request

UA = {"User-Agent": "presentation-builder/1.0 (+claude-code skill)"}
MAX_CHILD_SITEMAPS = 25


def _fetch_bytes(url, timeout=25):
    """urllib first; fall back to curl when Python lacks CA certs (common on macOS python.org builds)."""
    import subprocess
    import urllib.error
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except urllib.error.HTTPError:
        raise
    except Exception as e:
        if "CERTIFICATE" not in str(e).upper() and "SSL" not in str(e).upper():
            raise
        out = subprocess.run(["curl", "-sSLf", "-m", str(timeout), "-A", UA["User-Agent"], url],
                             capture_output=True)
        if out.returncode != 0:
            raise RuntimeError(f"curl failed ({out.returncode}): {out.stderr.decode(errors='replace').strip()}")
        return out.stdout


def get(url):
    return _fetch_bytes(url).decode("utf-8", "replace")


def sitemap_candidates(arg):
    if arg.endswith(".xml"):
        return [arg]
    base = arg if "://" in arg else "https://" + arg
    parsed = urllib.parse.urlparse(base)
    root = f"{parsed.scheme}://{parsed.netloc}"
    cands = []
    try:
        robots = get(root + "/robots.txt")
        cands += re.findall(r"(?im)^\s*sitemap:\s*(\S+)", robots)
    except Exception:
        pass
    cands += [root + "/sitemap.xml", root + "/sitemap-index.xml", root + "/sitemap_index.xml"]
    seen, out = set(), []
    for c in cands:
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out


def collect(url, depth=0):
    xml = get(url)
    locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", xml)
    if "<sitemapindex" in xml and depth == 0:
        urls = []
        for child in locs[:MAX_CHILD_SITEMAPS]:
            try:
                urls += collect(child, depth + 1)
            except Exception as e:
                print(f"  (skipped child sitemap {child}: {e})", file=sys.stderr)
        return urls
    return locs


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    if len(args) < 1 or "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    any_mode = "--any" in argv
    site, terms = args[0], [t.lower() for t in args[1:]]
    urls, used = [], None
    for cand in sitemap_candidates(site):
        try:
            urls = collect(cand)
            if urls:
                used = cand
                break
        except Exception:
            continue
    if not urls:
        print(f"No sitemap found for {site}. Fall back to the repo source tree or the site's registry JSON.")
        return 1
    def ok(u):
        p = urllib.parse.urlparse(u).path.lower()
        if not terms:
            return True
        return any(t in p for t in terms) if any_mode else all(t in p for t in terms)
    hits = sorted({u for u in urls if ok(u)})
    print(f"sitemap: {used}  ({len(urls)} URLs, {len(hits)} match)")
    for u in hits:
        print(u)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
