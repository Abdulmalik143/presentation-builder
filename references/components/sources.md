# Source directory

One card per source. Everything here was verified on **2026-11-22** from live license
files, sitemaps, registries and repos. Re-check before relying on it (`references/components.md` step 4).
License classes: **A** OSI package · **B** permissive copy-paste · **C** free with custom
restrictions · **D** paid, unclear or non-commercial, reference-only. See `licensing.md`.

Search for a heading (`## Magic UI`) instead of reading the whole file.

## Contents
- **React / Next.js copy-paste collections:** React Bits · Magic UI · Aceternity UI ·
  Motion Primitives · shadcn/ui · Animate UI · Cult UI · Kokonut UI · Animata · Eldora UI
- **Animation engines and platform APIs:** Motion · GSAP · Anime.js · React Spring ·
  AutoAnimate · Lenis · Lottie players (dotLottie) · View Transitions API · Swup
- **HTML / CSS / vanilla JS:** animate.css · Uiverse · Animista · CodePen · Codrops ·
  HyperUI · Flowbite · daisyUI · Preline UI · Splitting.js · AOS ·
  scroll-driven-animations.style · Atropos · vanilla-tilt.js
- **Galleries, primitives, 3D and backgrounds:** Embla Carousel · Swiper · PhotoSwipe ·
  Radix UI Primitives · Three.js · React Three Fiber + drei · troika-three-text · OGL ·
  tsParticles · Paper Shaders · Spline
- **Reference-only** (Skiper UI, 21st.dev, Hover.css, LottieFiles files, Shadertoy,
  Splide, Vanta.js, Motion+) and **excluded** (Barba.js, coss ui, HeroUI): at the end

---

## React Bits
- **Site / repo:** https://reactbits.dev · https://github.com/DavidHDev/react-bits (pushed 2026-11-19)
- **License:** MIT + Commons Clause (**C**). Read the LICENSE.md file; the GitHub API reports `NOASSERTION`. Free for any app, site or product, commercial included. You may not sell, sublicense or redistribute the components themselves (alone, bundled or ported). Tool exports (Background Studio and others) can't be sold on their own as packs. **React Bits Pro** (pro.reactbits.dev) is paid: **D**.
- **Get it:** `npx shadcn@latest add @react-bits/<Name>-<TS|JS>-<TW|CSS>` (needs `"registries": {"@react-bits": "https://reactbits.dev/r/{name}.json"}` in components.json) · `npx jsrepo@latest add https://reactbits.dev/r/<Name>-TS-TW` · or copy from the Code tab.
- **Deps:** varies per component; many need **none** (raw WebGL or canvas). Others use `gsap` (+`@gsap/react`), `motion`, `ogl`, `three`, `@react-three/fiber`+`drei`, `matter-js`, `@use-gesture/react`, `@hugeicons/*`.
- **Best for:** every category. 219 components: 64 backgrounds, 33 text, 38 animations, 48 components, 34 micro.
- **Perf / a11y / RTL:** client components. In a 48-component sample, 45 handle `prefers-reduced-motion` and most WebGL ones pause off-screen. BorderGlow, DomeGallery and StaggeredMenu don't handle reduced motion. RTL is undocumented; physical left/right appear in places. For Arabic split modes, see `categories/text.md`.
- **Lookup:** sitemap https://reactbits.dev/sitemap.xml · pages `/<text-animations|animations|components|backgrounds|micro>/<kebab-name>` · registry https://reactbits.dev/r/registry.json · item `/r/<Name>-TS-TW.json` (`scripts/registry_item.py`) · works with the shadcn MCP server.

## Magic UI
- **Site / repo:** https://magicui.design · https://github.com/magicuidesign/magicui (commit 2026-11-17)
- **License:** MIT (**B**). Magic UI Pro (pro.magicui.design, paid templates and blocks): **D**. Device mockups named after Apple products: use them as generic frames.
- **Get it:** `npx shadcn@latest add @magicui/<name>` (namespace → `https://magicui.design/r/{name}`).
- **Deps:** `motion` in about 30 items; `cobe` (Globe), `canvas-confetti`, `rough-notation`, etc. Docs site on React 19, Next 16, Tailwind 4.
- **Best for:** text, hero/backgrounds (patterns, particles, warp, light rays), cards (Magic Card), dock, marquee, scroll, globe.
- **Perf / a11y / RTL:** nearly all `"use client"`. Globe and Dither Field use WebGL; particles are canvas loops, so lazy-load them. Reduced motion only in icon-cloud, floating-3d-particles and scroll-based-velocity. No RTL guidance; marquee assumes LTR.
- **Lookup:** sitemap https://magicui.design/sitemap.xml (`/docs/components/<name>`) · registry https://magicui.design/r/registry.json · item `/r/<name>.json`.

## Aceternity UI
- **Site / repo:** https://ui.aceternity.com · **closed source** (the advertised github.com/aceternity/ui returns 404)
- **License:** custom "Aceternity License" (**C** for free components). Unlimited end products and client work are allowed. Prohibited: redistributing the item "or its source files, regardless of modifications", or selling it on a marketplace or as templates. The "open source" wording on the site is marketing, not a license. Pro blocks, templates, pages and interactions are paid: **D**.
- **Get it:** `npx shadcn@latest add @aceternity/<registry-name>` (the page slug can differ from the registry name: `/components/3d-card-effect` installs as `@aceternity/3d-card`), then `npm install motion`.
- **Deps:** `motion`, `@tabler/icons-react`; 3D items add `three`, `@react-three/fiber`, `@react-three/drei`.
- **Best for:** hero/backgrounds (beams, aurora, lamp, spotlight), cards (3D card, glare, focus cards), navbar and floating dock, galleries (Apple cards carousel, parallax scroll), scroll (container scroll, tracing beam), 3D globe.
- **Perf / a11y / RTL:** all sampled items are client components. No reduced-motion handling in the 8 sampled. No RTL guidance. Registry health is "degraded" (76/100 in the shadcn directory), so some installs need manual fixes. The 3D Globe hotlinks textures from unpkg: self-host them.
- **Lookup:** sitemap https://ui.aceternity.com/sitemap.xml · registry https://ui.aceternity.com/registry.json · item `/registry/<name>.json` · https://ui.aceternity.com/llms.txt marks the Pro sections.

## Motion Primitives
- **Site / repo:** https://motion-primitives.com · https://github.com/ibelick/motion-primitives (components unchanged since 2026-03-19; "beta")
- **License:** MIT (**B**); the file is spelled LICENCE.md. Motion-Primitives Pro is paid: **D**. Don't copy the brand logos and photos in the repo's `public/` folder.
- **Get it:** `npx motion-primitives@latest add <name>` or `npx shadcn@latest add "https://motion-primitives.com/c/<name>.json"`. Needs `motion`, a `cn` helper, and `lucide-react`.
- **Deps:** `motion` everywhere; `react-use-measure` for infinite-slider.
- **Best for:** text effects, tilt and spotlight cards, dock, infinite slider, image comparison, morphing dialog, scroll progress. 33 components, small, DOM-only.
- **Perf / a11y / RTL:** light; no WebGL. No reduced-motion handling in the samples. No RTL guidance.
- **Lookup:** **robots.txt disallows Claude agents on the site**, so verify through the repo: `public/c/<name>.json`, `components/core/<name>.tsx`, docs at `app/docs/<name>/`, which maps to `https://motion-primitives.com/docs/<name>`.

## shadcn/ui
- **Site / repo:** https://ui.shadcn.com · https://github.com/shadcn-ui/ui (release shadcn@4.23.0, 2026-10-27)
- **License:** MIT (**B**). Third-party registries listed in its directory carry their own licenses.
- **Get it:** `npx shadcn@latest init`, then `npx shadcn@latest add card carousel navigation-menu sheet drawer`. Third-party: `npx shadcn add @<registry>/<item>`.
- **Deps:** Radix (`radix-ui`), Base UI (`@base-ui/react`) or React Aria bases; Carousel uses `embla-carousel-react`; Drawer uses `vaul` (Radix variant); `tw-animate-css`.
- **Best for:** the accessible base for cards, carousels, navigation menus, sheets and drawers. Not a source of flashy effects.
- **Perf / a11y / RTL:** light, with CSS animations. **RTL is documented** (https://ui.shadcn.com/docs/rtl, plus `/docs/rtl/next`): `"rtl": true` in components.json, or `npx shadcn@latest migrate rtl [path]`. It converts physical classes to logical ones and directional animations to start/end. Carousel needs `opts={{ direction: dir }}`; pass `dir` to portal content.
- **Lookup:** sitemap https://ui.shadcn.com/sitemap.xml (`/docs/components/{radix|base|aria}/<name>`) · registry items `/r/styles/<style>/<name>.json` · **directory of all third-party registries with health scores:** https://ui.shadcn.com/r/registries.json.

## Animate UI
- **Site / repo:** https://animate-ui.com · https://github.com/imskyleen/animate-ui (release 2.4.6, 2026-11-15)
- **License:** MIT + Commons Clause (**C**). Fine in apps; no selling or redistributing the components themselves. No Pro tier.
- **Get it:** `npm install @animate-ui/react motion`, then `npx @animate-ui/cli@latest animate <name>`, which swaps primitives inside your shadcn components. Registry items: `npx shadcn@latest add @animate-ui/<name>` (e.g. `backgrounds-stars`).
- **Deps:** **React 19 and `motion` ^14 are required peers**; optional radix-ui, @base-ui/react, react-aria-components, embla.
- **Best for:** animated Radix or Base UI menus, tabs, sheets and drawers; backgrounds (stars, gravity stars, hole, bubble); text (morphing, rolling, typing); tilt; page transition.
- **Perf / a11y / RTL:** reduced motion is **documented and global** (https://animate-ui.com/docs/accessibility). Hover effects are gated on `(hover: hover) and (pointer: fine)`. No RTL guidance.
- **Lookup:** sitemap https://animate-ui.com/sitemap.xml · registry https://animate-ui.com/r/registry.json.

## Cult UI
- **Site / repo:** https://www.cult-ui.com · https://github.com/nolly-studio/cult-ui (commit 2026-10-29)
- **License:** MIT (**B**). Cult Pro stopped selling on 2026-09-30, and its 58 Pro components are now in the free MIT registry. The remaining Pro templates and blocks are **D**. Uses `@paper-design/shaders-react` (Apache-2.0) in about 10 items: keep its notice. Some demos hardcode picsum.photos images and a promo link: remove them.
- **Get it:** `npx shadcn@latest add @cult-ui/<name>` · search with `npx shadcn@latest search @cult-ui --query card`.
- **Deps:** `motion` (65 items), `lucide-react`, `@paper-design/shaders-react` (WebGL heroes), `cobe`, `vaul`, `react-use-measure`.
- **Best for:** texture and halo cards, shader heroes (hero dithering, liquid metal), dock, direction-aware tabs, 3D carousel, text animate.
- **Perf / a11y / RTL:** shader heroes are WebGL: lazy-load them and give a static fallback. No reduced motion in the samples. Dock and direction-aware tabs assume LTR.
- **Lookup:** sitemap https://www.cult-ui.com/sitemap.xml · registry https://www.cult-ui.com/r/registry.json.

## Kokonut UI
- **Site / repo:** https://kokonutui.com · https://github.com/kokonut-labs/kokonutui (commit 2026-11-21)
- **License:** MIT (**B**) for the free `@kokonutui/*` registry. Kokonut UI Pro (`@kokonutui-pro/*`, paid) is **D**. Some Pro items have pages in the free docs: https://kokonutui.com/llms.txt marks them "Part of Kokonut UI Pro", and they return 404 from the free registry.
- **Get it:** add `"@kokonutui": "https://kokonutui.com/r/{name}.json"` to components.json, then `npx shadcn@latest add @kokonutui/<name>`.
- **Deps:** `motion`, `lucide-react`; several backgrounds need no deps (hand-written canvas or WebGL). **Requires Tailwind v4.**
- **Best for:** cards (Throw Deck), backgrounds (Background Paths, Caustics, Drape), text (Split Flap), navigation (Split Nav), lightbox grid.
- **Perf / a11y / RTL:** **all 8 sampled items contain reduced-motion code.** The Caustics background is WebGL2 with a 2D fallback. RTL is undocumented.
- **Lookup:** sitemap https://kokonutui.com/sitemap.xml (`/docs/<category>/<slug>`) · registry https://kokonutui.com/r/registry.json · Markdown docs at `/docs/<category>/<slug>.md`.

## Animata
- **Site / repo:** https://animata.design · https://github.com/codse/animata (commit 2026-10-26)
- **License:** MIT (**B**). Effects are "sourced from across the internet" (see /credits); avoid brand-identifying items (Duolingo, Algolia, GitHub look-alikes). Some registry items import repo-internal files they don't ship.
- **Get it:** `npx shadcn@latest add https://animata.design/r/<category>/<slug>.json` (there's no registry index). Base deps: `tailwind-merge clsx lucide-react`.
- **Deps:** many need none (CSS keyframes); some use `motion`.
- **Best for:** text effects (about 50), cards (flip), backgrounds, scroll (stacked sections), tabs, image reveals.
- **Perf / a11y / RTL:** no WebGL. Several hook-using files lack `"use client"`: add it for the App Router. Reduced motion only in shooting-stars and stacked-sections among the samples.
- **Lookup:** sitemap https://animata.design/sitemap.xml · item `/r/<category>/<slug>.json` · repo `animata/<category>/<slug>.tsx`.

## Eldora UI
- **Site / repo:** https://www.eldoraui.site · https://github.com/karthikmudunuri/eldoraui (commit 2026-09-26)
- **License:** MIT repo (**B**), **but** the site's terms add: no redistributing it "as a standalone component library", and keep attribution and copyright notices. Keep the header and don't repackage it.
- **Get it:** `npx shadcn@latest add @eldoraui/<name>`.
- **Deps:** `motion`; `three` + postprocessing (Photon Beam, heavy); `ogl` (Novatrix, light WebGL); `cobe` + `react-spring` (Globe).
- **Best for:** text, WebGL hero backgrounds, globe, flip cards, device mockups.
- **Perf / a11y / RTL:** none of the 8 sampled items handle reduced motion. The testimonial slider imports `next/image`, so it's Next-only.
- **Lookup:** sitemap https://www.eldoraui.site/sitemap.xml · registry https://www.eldoraui.site/r/registry.json.

---

## Motion
- **Site / repo:** https://motion.dev · https://github.com/motiondivision/motion (v14.14.0, 2026-11-13)
- **License:** library MIT (**A**). **Motion+** (paid, one-time) covers 520+ examples plus splitText, Carousel, Ticker, Cursor, AnimateNumber, Typewriter, ScrambleText and more: **D** unless the user owns it. Its terms forbid redistributing Motion+ source. Free example pages show a "Source code" block; paid ones say "is part of Motion+".
- **Get it:** `npm install motion` · `import { motion } from "motion/react"` · RSC-friendly `motion/react-client` · slim `m` + `LazyMotion` (about 5 KB initial; the full `motion` component is about 43 KB) · `AnimateView` from `motion/react-animate-view` (React 19.3+).
- **Best for:** cards, menus, galleries, scroll-linked (`useScroll`), layout and shared-element (`layoutId`), page transitions.
- **Perf / a11y / RTL:** hybrid WAAPI + JS; scroll-linked animations use the native ScrollTimeline where possible. Client components only. **Reduced motion:** `<MotionConfig reducedMotion="user">` (the default is `"never"`, so opt in) or `useReducedMotion()`. RTL is documented only for the paid Carousel and Ticker.
- **Lookup:** https://motion.dev/sitemap.xml (`/examples/<slug>`, `/docs/<slug>`); check the page for "Source code" (free) or "is part of Motion+" (paid).

## GSAP
- **Site / repo:** https://gsap.com · https://github.com/greensock/GSAP (3.15.1, 2026-11-04)
- **License:** "Standard 'No Charge' License" by Webflow (**C**). Free, including commercial use and **all plugins** (ScrollTrigger, SplitText, Flip, MorphSVG...). Prohibited: use in no-code visual animation builders that compete with Webflow, and removing notices. https://gsap.com/standard-license
- **Get it:** `npm install gsap` (+ `@gsap/react` for `useGSAP`) · `import { ScrollTrigger } from "gsap/ScrollTrigger"` · `gsap.registerPlugin(...)`. The old private npm registry is retired.
- **Best for:** pinning and scrubbing (ScrollTrigger), SplitText, Flip layout transitions, timelines, SVG.
- **Perf / a11y / RTL:** main-thread rAF ticker; animate transforms and opacity. In Next.js, put `'use client'` on files that use `useGSAP`. **Reduced motion:** `gsap.matchMedia()` with `(prefers-reduced-motion: ...)`; it isn't automatic. SplitText wraps pieces in inline-block: for Arabic use `type: "words"` or `"lines"`.
- **Lookup:** https://gsap.com/sitemap-docs.xml.

## Anime.js
- **Site / repo:** https://animejs.com · https://github.com/juliangarnier/anime (v4.5.0, 2026-06-22; v5 in beta)
- **License:** MIT (**A**). No paid tier.
- **Get it:** `npm install animejs` · `import { animate } from 'animejs'` · `import { splitText } from 'animejs/text'` · WAAPI build `animejs/waapi` (about 3 KB).
- **Best for:** text splitting, `onScroll` observers, `createLayout` (FLIP for grid and DOM-order changes), SVG, draggable.
- **Perf / a11y / RTL:** modular (full build 24.5 KB). **Reduced motion:** manual, via `createScope({ mediaQueries: { reduceMotion: '(prefers-reduced-motion)' } })`. `splitText` chars use inline-block; `accessible: true` keeps a readable clone.
- **Lookup:** no sitemap; use the nav of https://animejs.com/documentation/.

## React Spring
- **Site / repo:** https://www.react-spring.dev · https://github.com/pmndrs/react-spring (`@react-spring/web` 10.1.2)
- **License:** MIT (**A**); the example sandboxes in the repo are MIT too.
- **Get it:** `npm install @react-spring/web` (use v9 for React < 19) · parallax via `@react-spring/parallax`.
- **Best for:** spring-physics cards (tilt, flip, stack), viewpager galleries, parallax.
- **Perf / a11y / RTL:** main-thread spring loop. **Reduced motion:** `useReducedMotion()` from `@react-spring/web`, or `Globals.assign({ skipAnimation: true })`.
- **Lookup:** examples at `https://github.com/pmndrs/react-spring/tree/main/demo/src/sandboxes/<slug>`.

## AutoAnimate
- **Site / repo:** https://auto-animate.formkit.com · https://github.com/formkit/auto-animate (v0.10.3, 2026-11-22)
- **License:** MIT (**A**).
- **Get it:** `npm install @formkit/auto-animate` · React `useAutoAnimate()` from `@formkit/auto-animate/react`.
- **Best for:** list, grid, accordion and dropdown add/remove/move animations in one line.
- **Perf / a11y / RTL:** WAAPI with zero deps. **Respects reduced motion automatically.** Direction-agnostic.

## Lenis
- **Site / repo:** https://lenis.dev · https://github.com/darkroomengineering/lenis (v1.3.27, 2026-10-15)
- **License:** MIT (**A**).
- **Get it:** `npm i lenis` + `import 'lenis/dist/lenis.css'` · React `<ReactLenis root />` from `lenis/react`.
- **Best for:** a smooth-scroll base for parallax and scroll-synced WebGL; pairs with ScrollTrigger.
- **Perf / a11y / RTL:** runs on native scroll (sticky and anchors keep working). Capped at 60 fps in Safari; breaks over iframes and nested scrollers without `data-lenis-prevent`. **`respectReducedMotion` defaults to true.** Use it sparingly.

## Lottie players (dotLottie)
- **Site / repo:** https://github.com/LottieFiles/dotlottie-web (`dotlottie-react` 0.22.3, 2026-11-18) · legacy https://github.com/airbnb/lottie-web (no commits since 2024-11)
- **License:** players MIT (**A**). **The animation files are licensed separately**: see "LottieFiles free animations" under reference-only.
- **Get it:** `npm install @lottiefiles/dotlottie-react` → `<DotLottieReact src=... />`. There's a Next.js App Router example in the repo's `examples/next`.
- **Perf / a11y / RTL:** WASM renderer (about 500 KB compressed, fetched from a CDN on first use; self-host it with `setWasmUrl()`); `DotLottieWorker` renders off the main thread. **Reduced motion is manual** (autoplay off, or a static frame). Artwork direction is baked into the file.

## View Transitions API
- **Docs:** https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API · https://react.dev/reference/react/ViewTransition · https://nextjs.org/docs/app/guides/view-transitions
- **License:** platform API. MDN code samples and `mdn/dom-examples` are CC0 (**B**). The `nextjs/react-view-transitions-demo` repo has **no license** (**D**: learn from it, don't copy it).
- **Get it:** `document.startViewTransition(...)`; cross-document `@view-transition { navigation: auto; }`; React `import { ViewTransition } from 'react'` (19.3+); Next `<Link transitionTypes={[...]}>` (16.2+).
- **Perf / a11y / RTL:** same-document is Baseline since 2025-10-14; cross-document is not (no Firefox). Snapshot-based. **Reduced motion is manual:** zero the `::view-transition-*` durations. Directional slides in the Next guide assume LTR, so reverse them for Arabic.

## Swup
- **Site / repo:** https://swup.js.org · https://github.com/swup/swup (4.10.0, 2026-09-03)
- **License:** MIT (**A**). The official demos repo has **no license**: copy patterns, not code.
- **Get it:** `npm install swup` (+ `@swup/a11y-plugin`, `@swup/livewire-plugin`).
- **Best for:** page transitions on server-rendered multi-page sites (Laravel Blade or Livewire, Astro, static). Not for the Next.js App Router.
- **Perf / a11y / RTL:** **the a11y plugin respects reduced motion by default**, announces page changes and restores focus. The slide theme has a `reversed` option for RTL.

---

## animate.css
- **Site / repo:** https://animate.style · https://github.com/animate-css/animate.css (npm 4.1.1, 2020; dormant)
- **License:** **split.** The repo HEAD and the site have been Hippocratic-2.1 since 2021-09-13 (ethical license, not OSI: **C**). The published npm/cdnjs 4.1.1 build still ships MIT text. Pin 4.1.1 if MIT matters, or tell the user it's Hippocratic.
- **Get it:** `npm install animate.css` or the cdnjs link · `class="animate__animated animate__fadeInUp"` · copy a single effect from `source/<group>/<name>.css`.
- **Perf / a11y / RTL:** plain CSS (about 5 KB gz for everything). **Built-in reduced motion** (durations drop to 1 ms). Left and right effect names are physical: swap them for RTL.

## Uiverse
- **Site / repo:** https://uiverse.io (7,400+ community elements) · mirror https://github.com/uiverse-io/galaxy (stale since 2024-09)
- **License:** MIT per element (**B**). Copyright belongs to each author, so keep their name. Some elements are variations of others: credit both. Hotlinked images and fonts aren't covered.
- **Get it:** copy the HTML + CSS or Tailwind from the element page (it also offers "Export > React").
- **Perf / a11y / RTL:** varies per element; most ignore reduced motion and RTL, so add both. The site is Cloudflare-protected: use a real browser.
- **Lookup:** https://uiverse.io/sitemaps/elements.xml · tags at `https://uiverse.io/tags/<tag>`.

## Animista
- **Site:** https://animista.net (closed-source web app; data from 2019, site still live)
- **License:** BSD-2-Clause ("FreeBSD License") (**B**). Free for commercial use; keep the notice when you redistribute source.
- **Get it:** open `https://animista.net/play/<category>/<group>/<variation>`, adjust it, and copy the keyframes.
- **Perf / a11y / RTL:** CSS only. No reduced-motion handling, so wrap it in `prefers-reduced-motion: no-preference`. `tracking-in-*` uses letter-spacing: Latin only.
- **Lookup:** https://animista.net/animista.json lists every valid slug (the site is an SPA).

## CodePen
- **Site:** https://codepen.io
- **License:** **public Pens are MIT** by platform policy (**B**), with the author's copyright line. Private Pens have no license (**D**). External libraries and assets a Pen loads keep their own licenses. Check "inspired by" and fork credits.
- **Get it:** copy the panes; raw files at `https://codepen.io/<user>/pen/<id>.html|.css|.js`.
- **Lookup:** tag pages `https://codepen.io/tag/<tag>`. The site is Cloudflare-protected, so use a browser.

## Codrops
- **Site / repo:** https://tympanus.net/codrops · https://github.com/codrops (one repo per demo; very active)
- **License:** downloadable demos are MIT "if not specifically mentioned otherwise" (**B per demo**). Most recent demos bundle **GSAP under its own license**. Some repos lack a LICENSE file, so confirm in the README. Images are often Unsplash or AI-generated, and fonts are OFL: replace or re-license them. "Design freebies" can't be redistributed as-is.
- **Get it:** clone the demo repo and serve it statically.
- **Perf / a11y / RTL:** showpieces with WebGL and smooth scroll: check mobile. Reduced motion varies (5 of 6 sampled had it). No RTL.

## HyperUI
- **Site / repo:** https://hyperui.dev · https://github.com/markmead/hyperui (commit 2026-11-22)
- **License:** MIT (**B**); attribution not required. Preview images are Unsplash.
- **Get it:** copy from the page, its `.md` version, https://hyperui.dev/llms-full.txt, or the MCP server at https://hyperui.dev/mcp.
- **Perf / a11y / RTL:** Tailwind v4 only. **Checked for RTL** (logical utilities, `rtl:` variants, a direction toggle on each page). No `motion-reduce` utilities, so gate transitions yourself. Mostly static: a base you add motion to.

## Flowbite
- **Site / repo:** https://flowbite.com · https://github.com/themesberg/flowbite (npm 4.0.2)
- **License:** library MIT (**A**). **Code copied from the docs pages is CC BY 3.0**, which needs attribution. Pro blocks and Figma are EULA (**D**). The license of free blocks is unclear: attribute them or confirm first.
- **Get it:** `npm install flowbite` + `@plugin "flowbite/plugin"` in CSS (Tailwind v4).
- **Perf / a11y / RTL:** JS about 30 KB gz, CSS about 28 KB gz. **RTL documented** (https://flowbite.com/docs/customize/rtl/). No reduced-motion handling.

## daisyUI
- **Site / repo:** https://daisyui.com · https://github.com/saadeghi/daisyui (5.8.2, 2026-11-20)
- **License:** MIT (**A**). The daisyUI Store templates are paid (**D**).
- **Get it:** `npm i -D daisyui@latest` + `@plugin "daisyui";` (Tailwind v4).
- **Perf / a11y / RTL:** CSS only. **Motion is gated behind `prefers-reduced-motion`.** It ships `:dir(rtl)` rules. The best fit when the project already uses daisyUI.

## Preline UI
- **Site / repo:** https://preline.co · https://github.com/htmlstreamofficial/preline (5.1.0, 2026-11-11)
- **License:** MIT **plus the "Preline UI Fair Use License"** since v2.4.0 (2024-07-22) (**C**). No competing products; derivative templates need attribution and a link. Pro is **D**. Blocks are marked Free or Pro.
- **Get it:** `npm i preline` + `@source` / `@import` in CSS; JS plugins for interactive parts (the full bundle is about 106 KB gz, so import per plugin).
- **Perf / a11y / RTL:** logical utilities; the carousel has an RTL example. Reduced motion is manual.

## Splitting.js
- **Site / repo:** https://splitting.js.org · https://github.com/shshaw/Splitting (1.1.0, 2024-05)
- **License:** MIT (**A**).
- **Get it:** `npm install splitting` + `splitting/dist/splitting.css`.
- **Perf / a11y / RTL:** about 1.75 KB gz. Exposes CSS variables for staggered effects. Chars use inline-block, which breaks Arabic joining: use `words` or `lines`. No reduced-motion handling.

## AOS
- **Site / repo:** https://michalsnik.github.io/aos/ · https://github.com/michalsnik/aos (**unmaintained since 2018-10**)
- **License:** MIT (**A**).
- **Use only** when a project already has it. **No reduced-motion handling**: pass `disable: () => matchMedia('(prefers-reduced-motion: reduce)').matches`. Prefer native `animation-timeline: view()`.

## scroll-driven-animations.style
- **Site:** https://scroll-driven-animations.style (by Bramus; source via view-source)
- **License:** Apache-2.0 per the site footer (**B**). Keep the license and mark your changes. Some demos use third-party 3D models.
- **Get it:** view-source a demo and copy its CSS. Each demo has a CSS and a WAAPI version. Polyfill: https://github.com/flackr/scroll-timeline
- **Perf / a11y / RTL:** off the main thread. Baseline since 2026-10-27. The demos have no reduced-motion handling, so add it. Test horizontal timelines under `dir="rtl"`.
- **Lookup:** `https://scroll-driven-animations.style/demos/<slug>/css/`.

## Atropos
- **Site / repo:** https://atroposjs.com · https://github.com/nolimits4web/atropos (v2.0.2, 2023; repo still tended)
- **License:** MIT (**A**). The showcase artwork (game boxes, movie logos) is trademarked: don't copy it.
- **Get it:** `npm i atropos` + `atropos/css` · React `atropos/react` · web component `<atropos-component>`.
- **Perf / a11y / RTL:** about 2.6 KB gz, zero deps, mouse and touch. **No reduced-motion handling**: skip init, or set `rotate: false`. Direction-neutral.

## vanilla-tilt.js
- **Site / repo:** https://micku7zu.github.io/vanilla-tilt.js/ · https://github.com/micku7zu/vanilla-tilt.js (v1.8.1, 2023)
- **License:** MIT (**A**).
- **Get it:** `npm install vanilla-tilt` · `VanillaTilt.init(el, { max, glare: true, "max-glare": 0.5 })`.
- **Perf / a11y / RTL:** about 2.5 KB gz. The gyroscope option is on by default. **No reduced-motion handling**: skip `init` when it's set.

---

## Embla Carousel
- **Site / repo:** https://www.embla-carousel.com · https://github.com/davidjerleke/embla-carousel
- **License:** MIT (**A**). The demo photos have no stated license: use your own.
- **Get it:** `npm install embla-carousel-react` → `useEmblaCarousel(options, plugins)`. Plugins are separate packages (autoplay, fade, auto-scroll, class-names; v9 adds `accessibility` and `ssr`).
- **Version trap:** the site's default docs are **v9 RC** (`goToPrev()`), but `npm install` gives **v8.6.0** (`scrollPrev()`; docs at `/docs/v8`). Match the docs to the version you install.
- **Perf / a11y / RTL:** zero deps; you write the CSS. **RTL: `{ direction: 'rtl' }` plus `dir="rtl"` on the root.** Reduced motion: `breakpoints: { '(prefers-reduced-motion: reduce)': { duration: 0 } }`. v9 has an official a11y plugin; on v8, add ARIA and keyboard support yourself. No `"use client"` in the build: wrap it in a client component. shadcn/ui Carousel is built on it.
- **Lookup:** anchors on https://www.embla-carousel.com/docs/examples/predefined (v9) or `/docs/v8/examples/predefined`.

## Swiper
- **Site / repo:** https://swiperjs.com · https://github.com/nolimits4web/swiper (14.4.0, 2026-10-30)
- **License:** MIT (**A**) for the core, all modules, and the built-in effects (fade, cube, coverflow, flip, cards, creative). **UI Initiative premium sliders and Swiper Studio are paid** (**D**). The demos page links premium alternatives next to free demos, so check before copying. The homepage carries spam sponsor links: ignore them.
- **Get it:** `npm i swiper` · `import { Swiper, SwiperSlide } from 'swiper/react'` + `swiper/css` + `swiper/modules`.
- **Perf / a11y / RTL:** **RTL: `dir="rtl"` on the `.swiper` container** (`direction` means horizontal or vertical, not RTL); `changeLanguageDirection()` at runtime. The A11y module provides labels, a live region and slide labels; keyboard is a separate module. **No reduced-motion handling**: set `speed: 0` and stop autoplay yourself. Wrap it in a client component.
- **Lookup:** https://swiperjs.com/demos anchors · standalone pages `/demos/<NNN-name>/core.html`.

## PhotoSwipe
- **Site / repo:** https://photoswipe.com · https://github.com/dimsemenov/PhotoSwipe (5.4.4)
- **License:** MIT (**A**).
- **Get it:** `npm i photoswipe` → `new PhotoSwipeLightbox({ gallery, children: 'a', pswpModule: () => import('photoswipe') }).init()`.
- **Perf / a11y / RTL:** zero deps, and it lazy-loads the core when an image opens. **Animations turn off automatically under reduced motion.** Focus trap and return, Esc and arrow keys on by default; translate the labels for Arabic. RTL is undocumented: check swipe and arrow direction. Each image needs `data-pswp-width` and `data-pswp-height`.

## Radix UI Primitives
- **Site / repo:** https://www.radix-ui.com/primitives · https://github.com/radix-ui/primitives (radix-ui 1.8.1)
- **License:** MIT (**A**).
- **Get it:** `npm install radix-ui` → `import { NavigationMenu, Dialog, Tabs, Direction } from "radix-ui"`.
- **Perf / a11y / RTL:** ships `"use client"`. **RTL: `dir` prop, or `<Direction.Provider dir="rtl">`.** WAI-ARIA patterns with full keyboard support for Navigation Menu, Dialog (focus trap, Esc) and Tabs. `data-motion="from-start|from-end|..."` hooks for CSS animation. Reduced motion is yours to add in the keyframes.

## Three.js
- **Site / repo:** https://threejs.org · https://github.com/mrdoob/three.js (r187, 2026-10-30)
- **License:** MIT (**A**) for the code, including the examples. **Example assets are licensed separately**: models are often CC BY (credited in each example's `#info` line), some textures state no license, and fonts have their own LICENSE. Replace anything you can't attribute.
- **Get it:** `npm install three` · addons from `three/addons/...`.
- **Perf / a11y / RTL:** GPU-bound: cap DPR, pause off-screen, client-only (`dynamic(..., { ssr: false })`). No reduced-motion handling. `TextGeometry` doesn't shape Arabic: use troika-three-text. The canvas is opaque to assistive tech.
- **Lookup:** https://threejs.org/examples/files.json → `https://threejs.org/examples/<id>.html`.

## React Three Fiber + drei
- **Site / repo:** https://r3f.docs.pmnd.rs · https://drei.docs.pmnd.rs · examples https://github.com/pmndrs/examples (fiber 9.8.2, drei 10.7.9)
- **License:** MIT (**A**). Per-example `pmndrs.json` lists assets, but an empty list doesn't mean asset-free (image-gallery hotlinks Pexels). drei `<Environment preset>` HDRIs are Poly Haven CC0 from a CDN: self-host them for production.
- **Get it:** `npm install three @react-three/fiber @react-three/drei` · template `npx degit pmndrs/examples/examples/<slug> my-app`.
- **Perf / a11y / RTL:** fiber 9 pairs with React 19. Put `<Canvas>` in a client component and lazy-load it. Postprocessing, shadows and env maps are heavy on mobile. Reduced motion: gate `useFrame` yourself. drei `<Text>` is troika, so `direction="rtl"` and Arabic shaping work.
- **Lookup:** https://r3f.docs.pmnd.rs/getting-started/examples · live demos `https://pmndrs.github.io/examples/<slug>`.

## troika-three-text
- **Site / repo:** https://protectwise.github.io/troika/troika-three-text/ · https://github.com/protectwise/troika (0.53.1)
- **License:** MIT (**A**). Fonts are separate: the default is Roboto from the Google CDN, with Noto fallbacks from jsDelivr. Self-host a licensed Arabic font.
- **Why it's here:** **the only verified way to render Arabic (RTL, bidi, joined letters) inside WebGL.** `direction: 'auto'|'ltr'|'rtl'`. Supports .ttf, .otf and .woff; **.woff2 is not supported**.
- **Perf / a11y:** layout runs in a worker. Canvas text is invisible to screen readers: mirror it in the DOM.

## OGL
- **Site / repo:** https://oframe.github.io/ogl/examples/ · https://github.com/oframe/ogl (1.0.11, 2025-01)
- **License:** Unlicense (**A**), declared **only** in package.json (there's no LICENSE file). Example assets have no stated license.
- **Get it:** `npm i ogl`. Core about 8 KB, full build about 29 KB min+gz.
- **Perf / a11y / RTL:** much lighter than three.js, but you write GLSL. Many React Bits backgrounds use it. Its text extra has no RTL or shaping. Reduced motion is manual.

## tsParticles
- **Site / repo:** https://particles.js.org · https://github.com/tsparticles/tsparticles (4.6.0, 2026-11-13)
- **License:** MIT (**A**), including the presets.
- **Get it:** `@tsparticles/react` (or `@tsparticles/nextjs`) + `@tsparticles/engine` + `@tsparticles/slim`; presets `@tsparticles/preset-<name>`.
- **Perf / a11y / RTL:** canvas 2D, client-only. **Reduced motion works only with `@tsparticles/plugin-motion`** (not included in slim). Disable hover on mobile and lower the particle count.

## Paper Shaders
- **Site / repo:** https://shaders.paper.design · https://github.com/paper-design/shaders (0.0.82, 2026-10-21)
- **License:** **Apache-2.0 from v0.0.77** (**A**). **v0.0.47-0.0.76 were PolyForm Shield** (non-compete, not OSI), so require **>= 0.0.77 and pin the exact version** (0.0.x ships breaking changes). Keep LICENSE and NOTICE if you redistribute it as a library or tool; end products need no visible attribution.
- **Get it:** `npm i @paper-design/shaders-react` → `<MeshGradient colors={[...]} speed={0.2} />`.
- **Perf / a11y / RTL:** zero-dep WebGL2, ships `"use client"`, **pauses off-viewport since 0.0.80**, cost caps via `minPixelRatio` and `maxPixelCount`. **No reduced-motion handling**: map it to `speed={0}`. Decorative: `aria-hidden`.
- **Lookup:** `https://shaders.paper.design/<slug>` (mesh-gradient, grain-gradient, god-rays, dithering, warp, waves, liquid-metal...); check the npm `license` for your version.

## Spline
- **Site / repo:** https://spline.design · https://github.com/splinetool/react-spline (wrapper 4.2.0)
- **License:** the wrapper is MIT, but **`@splinetool/runtime` is proprietary** (no license; ToS §15). **C**, and plan-gated: the Free plan exports with a watermark, code export is Pro+, self-hosted export is Enterprise. Community files show "Licensed under CC BY 4.0" (attribute them), but the ToS names a different default: follow the file page's label, and watch for remixes of third-party IP.
- **Get it:** `npm install @splinetool/react-spline @splinetool/runtime` → `<Spline scene="https://prod.spline.design/<id>/scene.splinecode" />` (`/next` import for an SSR placeholder).
- **Perf / a11y / RTL:** the runtime tarball is about 19 MB and scenes load from Spline's CDN: heavy. Use it for one hero object at most, with a poster fallback. Reduced motion is undocumented.

---

## Reference-only (verified, but don't copy code from them)
| Source | Why |
|---|---|
| **Skiper UI** (https://skiper-ui.com) | Closed source with paid tiers. Its ToS forbids copying site material, and its FAQ calls the collection "recreated" from others (Apple and Vercel navbars). The registry says "MIT", which contradicts the ToS |
| **21st.dev** (https://21st.dev) | Marketplace with a license per component; 2 of 5 sampled had `no-license` and 1 had none. Account and metering required; the ToS bans scraping. Copy only items whose page shows a license, and prefer the original source it names |
| **Hover.css** (https://ianlunn.github.io/Hover/) | Dual license: MIT for personal or open-source use only; commercial use needs a paid license |
| **LottieFiles free animations** (https://lottiefiles.com/free-animations) | The Lottie Simple License allows commercial use, but the LottieFiles Terms limit Free and Individual plans to non-commercial use. Ambiguous: confirm with the user per file |
| **Shadertoy** (https://www.shadertoy.com) | Per-shader licensing with a reported non-commercial default (CC BY-NC-SA 3.0). **Couldn't be verified** (the site blocks automated access). Use only a shader whose own header grants a permissive license; otherwise learn the technique and rebuild it |
| **Splide** (https://splidejs.com) | MIT, but unmaintained since 2023. It does have built-in `direction: 'rtl'` and `reducedMotion` options and a good a11y guide. Splide Premium is paid |
| **Vanta.js** (https://www.vantajs.com) | MIT, but unmaintained since 2023 and needs a global three.js r134 (current is r187). Prefer Paper Shaders, OGL or React Bits backgrounds |
| **Motion+** examples and components | Paid. Free Motion examples are fine (see Motion) |
| Pro or paid tiers of React Bits, Magic UI, Aceternity, Kokonut, Motion Primitives, Flowbite, Preline, daisyUI Store, HeroUI, Swiper (UI Initiative or Studio) | Paid |

## Considered and excluded
| Source | Why |
|---|---|
| **Barba.js** | MIT, but no release or commit since 2024-08-12 and no reduced-motion handling. Use Swup or cross-document View Transitions |
| **coss ui** (formerly Origin UI) | MIT and good, but an app-UI primitive kit (forms, menus, dialogs), not a visual-effects source. Use it as an accessible base only if a project needs one |
| **HeroUI** (formerly NextUI) | Apache-2.0 app-UI design system with no visual-effect components. Stack-first choice only if `@heroui/react` is already installed |
