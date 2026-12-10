# Scroll and transitions: reveals, scroll-linked motion, pinning, smooth scroll, page and view transitions

Verified 2026-11-22. This is a map, not proof: confirm each pick live (`references/components.md` step 4).
License classes are in `../licensing.md`; source cards are in `../sources.md`.

## Start with the platform
Two native APIs now cover much of this category with no dependency:
- **CSS scroll-driven animations** (`animation-timeline: view()` or `scroll()`):
  Baseline "newly available" since 2026-10-27 (Chrome/Edge 115, Firefox 159, Safari 26).
  They run off the main thread. Older browsers need a fallback or the `scroll-timeline`
  polyfill.
- **View Transitions**: same-document transitions are Baseline since 2025-10-14.
  Cross-document `@view-transition` is not Baseline yet (no Firefox). React 19.3 ships a
  stable `<ViewTransition>`. Next.js App Router supports it, and `Link transitionTypes`
  arrived in Next 16.2. React does **not** disable animations for reduced motion: add
  the CSS yourself.

Reach for a library when you need what the platform doesn't give you: pinning and
scrubbing timelines (GSAP ScrollTrigger), React-state-driven scroll values (Motion
`useScroll`), smooth scrolling (Lenis), or page transitions on multi-page sites (Swup).

## Where to start
1. **React Bits** for ready-made sections: Scroll Stack, Animated Content, Fade Content,
   Scroll Reveal, Pixel Transition.
2. **Native CSS:** the scroll-driven-animations.style demos (Apache-2.0, copy via
   view-source).
3. **The engine already installed:** Motion (`useScroll`, `AnimateView`), GSAP
   (ScrollTrigger, Flip), Anime.js (`onScroll`, `createLayout`).
4. **Page transitions:** View Transitions (MDN demos are CC0), React `<ViewTransition>`,
   Next.js guide; Swup for server-rendered multi-page sites (Laravel Blade or Livewire,
   Astro, static).
5. **Smooth scroll:** Lenis (MIT; `respectReducedMotion` defaults to true). Use it
   sparingly: it trades native feel for smoothness.

## Pick by situation
| Situation | Prefer | Why |
|---|---|---|
| Reveal sections as they enter | CSS `animation-timeline: view()`; React Bits Animated Content or Fade Content; animate.css plus IntersectionObserver | Native needs no JS |
| Scroll-linked progress or parallax | CSS `scroll()` timeline; Motion `useScroll`; Magic UI Scroll Based Velocity | |
| Pin a section and scrub a timeline | GSAP ScrollTrigger | Pinning and scrub are its strength (GSAP license, class C) |
| Horizontal scroll section | CSS horizontal-section demo; Motion scroll horizontal example; GSAP `containerAnimation` | Test under `dir="rtl"`: horizontal direction flips |
| Next.js route transitions | React `<ViewTransition>` + Next `Link transitionTypes`; Animate UI Page Transition | Native snapshot transitions, no JS animation loop |
| Multi-page (non-SPA) site | Cross-document View Transitions with a Swup fallback | Swup has an a11y plugin with reduced motion |
| Grid or gallery reorder or filter | GSAP Flip, Anime.js `createLayout`, Motion layout, AutoAnimate | FLIP technique |

## Examples (direct links)
| Example | Source (class) | Link | Deps | Notes |
|---|---|---|---|---|
| Scroll Stack | React Bits (C) | https://reactbits.dev/components/scroll-stack | none | Cards pin and stack |
| Animated Content | React Bits (C) | https://reactbits.dev/animations/animated-content | `gsap` | Scroll reveal wrapper |
| Fade Content | React Bits (C) | https://reactbits.dev/animations/fade-content | `gsap` | |
| Pixel Transition | React Bits (C) | https://reactbits.dev/animations/pixel-transition | none | Pixel dissolve between two states |
| Image Reveal | scroll-driven-animations.style (B) | https://scroll-driven-animations.style/demos/image-reveal/css/ | none | Native |
| Horizontal Scroll Section | scroll-driven-animations.style (B) | https://scroll-driven-animations.style/demos/horizontal-section/css/ | none | Check RTL |
| Scroll-linked animations | Motion (A, free) | https://motion.dev/examples/react-scroll-linked | `motion` | Uses the native ScrollTimeline where possible |
| Scroll horizontal gallery | Motion (A, free) | https://motion.dev/examples/react-scroll-horizontal | `motion` | RTL untested |
| Lenis smooth scroll | Motion (A, free) | https://motion.dev/examples/react-lenis-smooth-scroll | `motion`, `lenis` | |
| ScrollTrigger | GSAP (C) | https://gsap.com/docs/v3/Plugins/ScrollTrigger/ | `gsap` | Pin, scrub, snap |
| Flip | GSAP (C) | https://gsap.com/docs/v3/Plugins/Flip/ | `gsap` | Layout and shared-element transitions |
| `gsap.matchMedia()` | GSAP (C) | https://gsap.com/docs/v3/GSAP/gsap.matchMedia() | `gsap` | Reduced-motion branches |
| onScroll | Anime.js (A) | https://animejs.com/documentation/events/onscroll | `animejs` | |
| createLayout | Anime.js (A) | https://animejs.com/documentation/layout | `animejs` | Layout reorder |
| Scroll Based Velocity | Magic UI (B) | https://magicui.design/docs/components/scroll-based-velocity | `motion` | Handles reduced motion |
| Scroll Progress | Motion Primitives (B) | https://motion-primitives.com/docs/scroll-progress | `motion` | |
| Page Transition | Animate UI (C) | https://animate-ui.com/docs/primitives/animate-ui/page-transition | `@animate-ui/react`, `motion`, `next` | |
| Stacked Sections | Animata (B) | https://animata.design/docs/scroll/stacked-sections | none (CSS) | Handles reduced motion |
| View Transition API | MDN (B, CC0 samples) | https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API | none | |
| SPA gallery demo | MDN (B, CC0) | https://mdn.github.io/dom-examples/view-transitions/spa/ | none | |
| `<ViewTransition>` | React docs | https://react.dev/reference/react/ViewTransition | React 19.3+ | Only Transitions, Suspense or `useDeferredValue` updates trigger it |
| View transitions guide | Next.js docs | https://nextjs.org/docs/app/guides/view-transitions | Next 16.2+ | Directional slides assume LTR: reverse them for Arabic |
| Swup demos | Swup (A lib; demos repo has no license) | https://swup.js.org/getting-started/demos/ | `swup` | Copy patterns, not demo code |
| Swup a11y plugin | Swup (A) | https://swup.js.org/plugins/a11y-plugin/ | `@swup/a11y-plugin` | Reduced motion and focus |
| Image Grid Scroll Animations | Codrops (B, GSAP inside) | https://tympanus.net/Development/ScrollAnimationsGrid/ | GSAP, Lenis | Unsplash images: replace them |
| Seam Transitions | Codrops (B, GSAP inside) | https://tympanus.net/Demos/SeamTransitions/ | GSAP | Hero-to-content seams |

## Reference only / avoid
- Barba.js: MIT but stale since 2024-08. Use Swup or cross-document View Transitions.
- AOS: MIT, unmaintained since 2018, no reduced-motion support. Use only in an existing
  AOS project; otherwise prefer native `view()` timelines.
- Next.js `react-view-transitions-demo` repo (no license): learn from it, don't copy it.
- Motion+ `react-parallax` and similar paid examples.
- Skiper UI scroll items: closed source.

## Checks specific to scroll and transitions
- Reduced motion: no parallax, no smooth-scroll hijack, no long pinned scrubs. Reveal
  content immediately or with a fade. For View Transitions, zero the
  `::view-transition-*` animation durations under `prefers-reduced-motion: reduce`.
- Never hide content until JS runs: if the script fails, content must still be visible
  (progressive enhancement).
- RTL: horizontal scroll sections, "slide from left" reveals and page-slide directions
  all flip. Read the direction instead of hard-coding it.
- Back and forward navigation doesn't trigger Next.js view-transition animations;
  design for that.
- Smooth scroll breaks in nested scrollers and iframes (Lenis needs
  `data-lenis-prevent`). Test anchors and `position: sticky`.
