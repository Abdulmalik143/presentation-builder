# Index: route the request, then verify live

Catalog verified **2026-11-22**: **44 sources recommendable for implementation**,
7 reference-only, and 3 considered and excluded (54 checked in total). Full cards are in
`sources.md`; license rules are in `licensing.md`.

## 1. Route by request type
Read **only** the matching category file. Requests that span two categories (e.g. "hero
with animated headline") → read both, and keep the shortlist to 4 options in total.

| The user asks for... (AR / EN examples) | Read | Start with | Then compare with |
|---|---|---|---|
| كارد تفاعلي، بطاقة منتج، بنتو، كرت يتحرك مع الماوس · interactive / hover / tilt / spotlight / bento / flip card | `categories/cards.md` | React Bits | Motion Primitives or Magic UI (if `motion`), Aceternity, Kokonut, daisyUI / Uiverse (CSS), Atropos |
| خلفية هيرو متحركة، تدرج متحرك، شيدر، جزيئات · animated hero background, aurora, gradient, shader, particles | `categories/hero-backgrounds.md` | React Bits Backgrounds | Paper Shaders, Kokonut, Magic UI, Aceternity, CSS tier, OGL / three.js / tsParticles |
| تأثير على العنوان، نص يظهر، كتابة آلية، تدرج على النص · text reveal, split text, shiny or gradient text, typewriter, rotating words, counter | `categories/text.md` | React Bits Text Animations | Magic UI, Motion Primitives, Animata, GSAP SplitText, Anime.js, animate.css. **Arabic: never split by characters** |
| قائمة، ناف بار، منيو متحرك، تابات، دروار · navbar, mega menu, dock, tabs, drawer, full-screen menu | `categories/menus-navigation.md` | React Bits (visuals) + shadcn/ui or Radix (behaviour) | Animate UI, docks (Magic UI, Aceternity, Motion Primitives), HyperUI / daisyUI / Flowbite |
| معرض صور، سلايدر، كاروسيل، لايت بوكس · gallery, carousel, slider, lightbox, masonry, marquee | `categories/galleries.md` | React Bits (showpiece) or Embla / Swiper / PhotoSwipe (behaviour) | shadcn Carousel, Aceternity, Motion Primitives, CSS scroll-snap |
| حركة مع السكرول، انتقال بين الصفحات، ظهور العناصر · scroll reveal, parallax, pinning, smooth scroll, page or view transitions | `categories/scroll-transitions.md` | Native CSS scroll-driven + View Transitions; React Bits | Motion, GSAP ScrollTrigger, Anime.js, Lenis, Swup |
| ثلاثي الأبعاد، مجسم، كرة أرضية، نص ثلاثي الأبعاد · 3D, WebGL scene, model, globe, 3D text, parallax depth | `categories/3d.md` | React Bits + React Three Fiber / drei | three.js, OGL, cobe globes, CSS 3D (Atropos), Spline |
| حركة بالكود بدل فيديو · "make this motion in code instead of a video/GIF" | The category of the thing being animated | The engine already installed (Motion, GSAP, CSS) | Lottie (dotLottie) if a designer supplies a Lottie file |

## 2. Fast lookups (verify a candidate exists and see what it needs)
| Source | Exists? | Deps / code |
|---|---|---|
| React Bits | `python3 scripts/sitemap_find.py https://reactbits.dev <keyword>` | `python3 scripts/registry_item.py https://reactbits.dev/r/<Name>-TS-TW.json` · search with `.../r/registry.json --search <word>` |
| Magic UI | `sitemap_find.py https://magicui.design <kw>` | `registry_item.py https://magicui.design/r/<name>.json` |
| Aceternity UI | `sitemap_find.py https://ui.aceternity.com <kw>` | `registry_item.py https://ui.aceternity.com/registry/<name>.json` (slug ≠ registry name sometimes) |
| Motion Primitives | **Don't fetch the site** (robots.txt blocks AI agents) | `https://raw.githubusercontent.com/ibelick/motion-primitives/main/public/c/<name>.json` |
| shadcn/ui | `sitemap_find.py https://ui.shadcn.com <kw>` | `https://ui.shadcn.com/r/styles/radix-nova/<name>.json` · third-party registries: `https://ui.shadcn.com/r/registries.json` |
| Animate UI | `sitemap_find.py https://animate-ui.com <kw>` | `registry_item.py https://animate-ui.com/r/<name>.json` |
| Cult UI | `sitemap_find.py https://www.cult-ui.com <kw>` | `registry_item.py https://www.cult-ui.com/r/<name>.json` |
| Kokonut UI | `sitemap_find.py https://kokonutui.com <kw>` | `registry_item.py https://kokonutui.com/r/<slug>.json` (404 = Pro or unknown) |
| Animata | `sitemap_find.py https://animata.design <kw>` | `registry_item.py https://animata.design/r/<category>/<slug>.json` |
| Eldora UI | `sitemap_find.py https://www.eldoraui.site <kw>` | `registry_item.py https://www.eldoraui.site/r/<slug>.json` |
| Motion | `sitemap_find.py https://motion.dev examples <kw>` | Page shows "Source code" = free; "is part of Motion+" = paid |
| GSAP | `sitemap_find.py https://gsap.com/sitemap-docs.xml <kw>` | Docs pages |
| HyperUI | `sitemap_find.py https://hyperui.dev <kw>` | `https://hyperui.dev/components/<section>/<category>.md` or MCP `https://hyperui.dev/mcp` |
| Embla | Anchors on https://www.embla-carousel.com/docs/examples/predefined | Check the v8 vs v9 API against the installed version |
| three.js | `https://threejs.org/examples/files.json` | Read the example's `#info` asset credits |
| R3F examples | https://r3f.docs.pmnd.rs/getting-started/examples | `https://github.com/pmndrs/examples/tree/main/examples/<slug>` (`pmndrs.json`) |
| Paper Shaders | `https://shaders.paper.design/<slug>` | `https://registry.npmjs.org/@paper-design/shaders-react` → check the `license` of the version |
| Uiverse, CodePen, Codrops, Shadertoy | Cloudflare blocks curl: use a browser tool if available, otherwise say the item is unverified | Per-item license on the page |

Any npm package: `https://registry.npmjs.org/<pkg>/latest` (`license`, `version`,
`peerDependencies`). Any GitHub license: `https://raw.githubusercontent.com/<owner>/<repo>/HEAD/LICENSE`
(try `LICENSE.md`). Prefer raw files and `commits.atom` over `api.github.com`, which
has a low unauthenticated limit.

## 3. Things that change often (re-check every time)
- Pro/free boundaries (Cult UI open-sourced Pro on 2026-09-30; Kokonut and Skiper move
  items between tiers).
- License switches (animate.css → Hippocratic, Preline → Fair Use addendum, Paper
  Shaders → Apache-2.0 only from 0.0.77).
- Version splits in the docs (Embla v8 vs v9 RC, Motion 12 → 14, Animate UI needs
  `motion` ^14).
- Browser support for native APIs (scroll-driven animations went Baseline 2026-10-27;
  cross-document View Transitions aren't Baseline yet).
