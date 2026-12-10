#!/usr/bin/env python3
"""Read-only snapshot of a web project's stack, for picking visual components.

Prints what a shortlist must respect: framework and router, styling system,
animation / 3D / carousel / icon libraries already installed, shadcn setup,
RTL and language, fonts, brand tokens, and project rule files to read.
It never writes anything.

Usage:
  python3 detect_stack.py [project-root]     (default: current directory)
"""
import json
import os
import re
import sys

SKIP_DIRS = {"node_modules", ".next", ".git", "dist", "build", "out", ".turbo", ".vercel", "coverage"}

GROUPS = {
    "framework": ["next", "react", "react-dom", "vite", "astro", "@remix-run/react", "gatsby", "vue", "nuxt", "svelte", "@sveltejs/kit", "solid-js"],
    "styling": ["tailwindcss", "@tailwindcss/postcss", "@tailwindcss/vite", "sass", "styled-components", "@emotion/react", "@vanilla-extract/css", "tw-animate-css", "tailwindcss-animate", "daisyui", "flowbite", "preline"],
    "animation": ["motion", "framer-motion", "gsap", "@gsap/react", "animejs", "@react-spring/web", "react-spring", "@formkit/auto-animate", "lenis", "@studio-freight/lenis", "lottie-web", "lottie-react", "@lottiefiles/dotlottie-react", "@lottiefiles/dotlottie-web", "aos", "animate.css", "split-type", "splitting", "matter-js"],
    "3d / webgl": ["three", "@react-three/fiber", "@react-three/drei", "@react-three/postprocessing", "ogl", "troika-three-text", "@splinetool/react-spline", "@splinetool/runtime", "vanta", "@tsparticles/react", "@tsparticles/engine", "@paper-design/shaders-react", "@paper-design/shaders"],
    "carousel / gallery": ["embla-carousel", "embla-carousel-react", "swiper", "@splidejs/splide", "@splidejs/react-splide", "photoswipe", "yet-another-react-lightbox", "keen-slider"],
    "ui primitives / kits": ["@radix-ui/react-navigation-menu", "@radix-ui/react-dialog", "radix-ui", "@headlessui/react", "@heroui/react", "@nextui-org/react", "@base-ui-components/react", "@base-ui/react", "@ark-ui/react", "react-aria-components", "class-variance-authority", "clsx", "tailwind-merge"],
    "icons": ["lucide-react", "@hugeicons/react", "react-icons", "@heroicons/react", "@tabler/icons-react", "@phosphor-icons/react", "@radix-ui/react-icons"],
}


def read(path, limit=200_000):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read(limit)
    except OSError:
        return ""


def walk(root, exts, max_files=400):
    out = []
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP_DIRS and not d.startswith(".")]
        for fn in fns:
            if fn.endswith(exts):
                out.append(os.path.join(dp, fn))
                if len(out) >= max_files:
                    return out
    return out


def main(argv):
    root = os.path.abspath(argv[1] if len(argv) > 1 else ".")
    pkg_path = os.path.join(root, "package.json")
    if not os.path.exists(pkg_path):
        print(f"No package.json at {root}. Static HTML/CSS project? Check index.html and stylesheets manually.")
        pkg = {}
    else:
        pkg = json.loads(read(pkg_path) or "{}")
    deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
    print(f"project: {pkg.get('name', os.path.basename(root))}  ({root})")

    for group, names in GROUPS.items():
        found = [f"{n}@{deps[n]}" for n in names if n in deps]
        print(f"{group + ':':22}{', '.join(found) if found else '-'}")
    known = {n for names in GROUPS.values() for n in names}
    other = sorted(n for n in deps if n not in known and not n.startswith("@types/"))
    if other:
        print(f"{'other deps:':22}{', '.join(other[:30])}")

    # Router / structure
    app_dirs = [d for d in ("app", "src/app") if os.path.isdir(os.path.join(root, d))]
    pages_dirs = [d for d in ("pages", "src/pages") if os.path.isdir(os.path.join(root, d))]
    if "next" in deps:
        router = "App Router" if app_dirs else ("Pages Router" if pages_dirs else "unknown")
        print(f"{'next.js router:':22}{router} {app_dirs or pages_dirs}")
        print(f"{'':22}(App Router: interactive/WebGL components need 'use client'; heavy ones via next/dynamic)")

    # shadcn
    cj = os.path.join(root, "components.json")
    if os.path.exists(cj):
        try:
            c = json.loads(read(cj))
            regs = list((c.get("registries") or {}).keys())
            print(f"{'shadcn:':22}components.json found; style={c.get('style')}, aliases={c.get('aliases', {}).get('components')}, registries={regs or 'default only'}")
        except Exception:
            print(f"{'shadcn:':22}components.json found (unparsed)")
    else:
        print(f"{'shadcn:':22}no components.json (registry CLI would need `shadcn init` first, or copy files by hand)")

    # RTL / language, fonts
    src_files = walk(root, (".tsx", ".jsx", ".ts", ".js", ".html", ".astro", ".vue", ".svelte"))
    rtl_hits, lang_hits, fonts = set(), set(), set()
    for p in src_files:
        t = read(p, 60_000)
        rel = os.path.relpath(p, root)
        if re.search(r"dir\s*=\s*[{\"']*\s*['\"]?rtl", t) or re.search(r"\bdir=\{", t):
            rtl_hits.add(rel)
        for m in re.findall(r"lang\s*=\s*[{\"']+\s*['\"]?([a-zA-Z-]{2,7})", t):
            lang_hits.add(f"{m} ({rel})")
        for m in re.findall(r"import\s*\{([^}]+)\}\s*from\s*['\"]next/font/google['\"]", t):
            fonts.update(x.strip() for x in m.split(",") if x.strip())
    print(f"{'rtl:':22}{', '.join(sorted(rtl_hits)[:6]) if rtl_hits else 'no dir=rtl found'}")
    print(f"{'lang:':22}{', '.join(sorted(lang_hits)[:6]) if lang_hits else '-'}")
    print(f"{'next/font google:':22}{', '.join(sorted(fonts)) if fonts else '-'}")

    # Tailwind v4 CSS-first + tokens
    css_files = walk(root, (".css",))
    # brand tokens usually live in globals/theme/tokens files: list those first
    css_files.sort(key=lambda f: (0 if re.search(r"(global|theme|token|app|index|main)\.css$", f) else 1, f))
    tokens, tw4, reduced = [], [], []
    seen_tokens = set()
    for p in css_files:
        t = read(p)
        rel = os.path.relpath(p, root)
        if re.search(r"@import\s+['\"]tailwindcss['\"]", t):
            tw4.append(rel)
        if "prefers-reduced-motion" in t:
            reduced.append(rel)
        for name, val in re.findall(r"(?:^|[;{\s])(--[a-zA-Z0-9-]+)\s*:\s*([^;{}]{1,60});", t, re.M):
            if not name.startswith(("--tw-", "--webkit")) and name not in seen_tokens:
                seen_tokens.add(name)
                tokens.append(f"{name}: {val.strip()}  ({rel})")
    for cfg in ("tailwind.config.js", "tailwind.config.ts", "tailwind.config.mjs", "tailwind.config.cjs"):
        if os.path.exists(os.path.join(root, cfg)):
            print(f"{'tailwind config:':22}{cfg} (v3-style JS config)")
    if tw4:
        print(f"{'tailwind v4 css:':22}{', '.join(tw4)}")
    print(f"{'reduced-motion css:':22}{', '.join(reduced) if reduced else 'none found'}")
    if tokens:
        print(f"css tokens ({len(tokens)} unique, first 25):")
        for tok in tokens[:25]:
            print(f"  {tok}")

    rules = [f for f in ("CLAUDE.md", "AGENTS.md", ".cursorrules", "DESIGN.md", "README.md") if os.path.exists(os.path.join(root, f))]
    print(f"{'read before choosing:':22}{', '.join(rules) if rules else '-'}  (dependency rules, brand, escalation)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
