#!/usr/bin/env python3
"""Summarize shadcn-style registry items without pasting their code into context.

Many component sources publish a shadcn registry (React Bits, Magic UI, Motion
Primitives, shadcn/ui, ...). Their JSON lists npm dependencies and embeds the
source, which is exactly what a shortlist needs: real deps, real size, and a
few behaviour hints.

Usage:
  python3 registry_item.py <registry-item-url>             # one item
  python3 registry_item.py <registry-index-url> --search card glow
  python3 registry_item.py <registry-item-url> --show-code  # print the source

Examples:
  python3 registry_item.py https://reactbits.dev/r/TiltedCard-TS-TW.json
  python3 registry_item.py https://reactbits.dev/r/registry.json --search card

The hints are regex heuristics. Use them to decide what to read, then confirm by
reading the code before you claim a behaviour in a shortlist.
"""
import json
import re
import sys
import urllib.request

UA = {"User-Agent": "presentation-builder/1.0 (+claude-code skill)"}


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

HINTS = [
    ("client component ('use client')", r"^\s*['\"]use client['\"]"),
    ("WebGL (raw, ogl, three or r3f)", r"getContext\(\s*['\"]webgl|WebGLRenderer|from ['\"](ogl|three)['\"]|@react-three/fiber"),
    ("canvas 2D", r"getContext\(\s*['\"]2d"),
    ("requestAnimationFrame loop", r"requestAnimationFrame"),
    ("handles prefers-reduced-motion", r"prefers-reduced-motion|useReducedMotion|reducedMotion"),
    ("pauses off-screen / hidden tab", r"IntersectionObserver|visibilitychange|document\.hidden"),
    ("caps devicePixelRatio", r"devicePixelRatio"),
    ("pointer / hover driven", r"onPointerMove|onMouseMove|pointermove|mousemove|onMouseEnter|onPointerEnter"),
    ("touch-aware", r"touchstart|onTouch|pointerType|matchMedia\(['\"]\(hover"),
    ("keyboard handling", r"onKeyDown|keydown|tabIndex|tabindex"),
    ("ARIA attributes", r"aria-[a-z]+"),
    ("physical left/right styles (review for RTL)", r"\b(left|right)\s*:|margin(Left|Right)|padding(Left|Right)|\b(ml|mr|pl|pr)-[0-9]|\b(left|right)-[0-9]"),
    ("splits text into characters (breaks Arabic joining)", r"split\(\s*['\"]{2}\s*\)|['\"]chars['\"]|Array\.from\(\s*text"),
    ("loads remote assets (images/models/fonts)", r"https?://[^'\"\s]+\.(png|jpe?g|webp|glb|gltf|hdr|woff2?|mp4)"),
]


def fetch_json(url):
    return json.loads(_fetch_bytes(url).decode("utf-8"))


def summarize(item, show_code=False):
    files = item.get("files", [])
    code = "\n".join(f.get("content", "") for f in files)
    print(f"name:         {item.get('name')}")
    if item.get("title"):
        print(f"title:        {item.get('title')}")
    if item.get("description"):
        print(f"description:  {item.get('description')}")
    deps = item.get("dependencies") or []
    print(f"npm deps:     {', '.join(deps) if deps else 'none'}")
    reg = item.get("registryDependencies") or []
    if reg:
        print(f"registry deps: {', '.join(reg)}")
    if item.get("devDependencies"):
        print(f"dev deps:     {', '.join(item['devDependencies'])}")
    css = item.get("cssVars") or item.get("css")
    if css:
        print("css/vars:     yes (check theme tokens it expects)")
    print("files:")
    for f in files:
        size = len(f.get("content", "")) / 1024
        print(f"  - {f.get('path') or f.get('target')}  ({size:.1f} KB)")
    if not code:
        print("hints:        (no embedded source; read the file from the repo)")
        return
    print(f"source size:  {len(code) / 1024:.1f} KB, {code.count(chr(10)) + 1} lines")
    found = [label for label, rx in HINTS if re.search(rx, code, re.M)]
    print("hints:        " + ("; ".join(found) if found else "none matched"))
    if show_code:
        for f in files:
            print(f"\n===== {f.get('path')} =====\n{f.get('content', '')}")


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    url = argv[1]
    show_code = "--show-code" in argv
    terms = []
    if "--search" in argv:
        terms = [t.lower() for t in argv[argv.index("--search") + 1:] if not t.startswith("--")]
    try:
        data = fetch_json(url)
    except Exception as e:  # network, 404, non-JSON
        print(f"ERROR fetching {url}: {e}")
        print("If this is a client-rendered site, look for its registry under /r/<name>.json or read the repo source.")
        return 1
    if "items" in data:  # registry index
        items = data["items"]
        if terms:
            items = [i for i in items if all(t in (i.get("name", "") + " " + i.get("title", "") + " " + i.get("description", "")).lower() for t in terms)]
        print(f"registry: {data.get('name', url)}  ({len(items)} matching items)")
        seen = set()
        for i in items:
            key = i.get("title") or i.get("name")
            if key in seen:
                continue  # collapse JS/TS/CSS/TW variants
            seen.add(key)
            deps = ", ".join(i.get("dependencies") or []) or "none"
            print(f"- {i.get('name')}: {i.get('description', '')[:110]}  [deps: {deps}]")
        return 0
    summarize(data, show_code)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
