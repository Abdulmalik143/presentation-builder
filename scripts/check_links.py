#!/usr/bin/env python3
"""Check every URL in a draft shortlist (or any text) before showing it to the user.

For each URL it reports one of:
  OK        HTTP 2xx/3xx and, on client-rendered component sites, listed in the sitemap
  NOT-IN-SITEMAP  page answered 200 but the sitemap doesn't list it (likely made up)
  BROKEN    HTTP 4xx/5xx or network error
  BROWSER   host blocks automated checks (Cloudflare / robots); open it in a browser
            tool, or verify via the repo, and say so if you couldn't
  SKIP      template URL with <placeholders>

Usage:
  python3 check_links.py draft.md
  cat draft.md | python3 check_links.py -
"""
import re
import subprocess
import sys
import urllib.parse

UA = "presentation-builder/1.0 (+claude-code skill)"

# Client-rendered sites: a made-up route still returns 200, so check the sitemap.
SITEMAPS = {
    "reactbits.dev": "https://reactbits.dev/sitemap.xml",
    "magicui.design": "https://magicui.design/sitemap.xml",
    "ui.aceternity.com": "https://ui.aceternity.com/sitemap.xml",
    "animate-ui.com": "https://animate-ui.com/sitemap.xml",
    "www.cult-ui.com": "https://www.cult-ui.com/sitemap.xml",
    "kokonutui.com": "https://kokonutui.com/sitemap.xml",
    "animata.design": "https://animata.design/sitemap.xml",
    "www.eldoraui.site": "https://www.eldoraui.site/sitemap.xml",
    "ui.shadcn.com": "https://ui.shadcn.com/sitemap.xml",
    "motion.dev": "https://motion.dev/sitemap.xml",
}
# Hosts that refuse automated fetching. Don't try to get around that.
BROWSER_ONLY = {
    "uiverse.io": "Cloudflare",
    "codepen.io": "Cloudflare",
    "tympanus.net": "Cloudflare",
    "www.shadertoy.com": "Cloudflare",
    "shadertoy.com": "Cloudflare",
    "motion-primitives.com": "robots.txt disallows AI agents; verify via github.com/ibelick/motion-primitives (public/c/<name>.json)",
    "21st.dev": "ToS bans scraping; open the single page in a browser",
}

_sitemap_cache = {}


def curl(url, method_head=False, timeout=20):
    args = ["curl", "-sS", "-L", "-m", str(timeout), "-A", UA, "-o", "/dev/null" if method_head else "-", "-w", "\n%{http_code}"]
    if method_head:
        args.insert(1, "-I")
    out = subprocess.run(args + [url], capture_output=True)
    text = out.stdout.decode("utf-8", "replace")
    code = text.rsplit("\n", 1)[-1].strip() if text else "000"
    body = text.rsplit("\n", 1)[0] if "\n" in text else ""
    return code, body, out.stderr.decode(errors="replace").strip()


def sitemap_urls(host):
    if host in _sitemap_cache:
        return _sitemap_cache[host]
    urls = set()
    code, body, _ = curl(SITEMAPS[host])
    locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", body)
    if "<sitemapindex" in body:
        for child in locs[:25]:
            _, b, _ = curl(child)
            urls.update(re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", b))
    else:
        urls.update(locs)
    norm = {u.rstrip("/") for u in urls}
    _sitemap_cache[host] = norm
    return norm


def check(url):
    if "<" in url or "{" in url or "*" in url:
        return "SKIP", "template"
    p = urllib.parse.urlparse(url)
    host = p.netloc.lower()
    if host in BROWSER_ONLY:
        return "BROWSER", BROWSER_ONLY[host]
    code, _, err = curl(url)
    if code == "405":  # endpoint exists but wants another method (e.g. an MCP POST endpoint)
        return "OK", "HTTP 405 (endpoint exists)"
    if not code.startswith(("2", "3")):
        return "BROKEN", f"HTTP {code} {err}".strip()
    is_page = not re.search(r"\.(xml|json|txt|md|js|css)$|/r/|/registry", p.path)
    if host in SITEMAPS and is_page:
        base = url.split("#")[0].split("?")[0].rstrip("/")
        sm = sitemap_urls(host)
        if sm and base not in sm and base.replace("://", "://www.") not in sm:
            return "NOT-IN-SITEMAP", f"HTTP {code} but missing from {SITEMAPS[host]}"
    return "OK", f"HTTP {code}"


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    text = sys.stdin.read() if argv[1] == "-" else open(argv[1], encoding="utf-8").read()
    urls = []
    for u in re.findall(r"https?://(?:\(\)|<[A-Za-z0-9_|. -]+>|\{[A-Za-z0-9_]+\}|[^\s()<>\[\]\"'`|{}])+", text):
        u = u.rstrip(".,;:")
        if u not in urls:
            urls.append(u)
    bad = 0
    for u in urls:
        status, note = check(u)
        if status in ("BROKEN", "NOT-IN-SITEMAP"):
            bad += 1
        print(f"{status:15} {u}  ({note})")
    print(f"\n{len(urls)} URLs, {bad} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
