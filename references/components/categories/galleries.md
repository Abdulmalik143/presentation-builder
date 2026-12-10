# Galleries: carousels, sliders, lightboxes, masonry, marquees, 3D image rings

Verified 2026-11-22. This is a map, not proof: confirm each pick live (`references/components.md` step 4).
License classes are in `../licensing.md`; source cards are in `../sources.md`.

## Behaviour library vs. visual component
A gallery that people navigate (carousel, slider, lightbox) needs robust behaviour:
drag and swipe physics, keyboard, focus, RTL, a live region and autoplay pause. Use a
**behaviour library** for that (Embla, Swiper, PhotoSwipe) and style it. Use a **visual
component** (React Bits Circular Gallery, Dome Gallery, Aceternity Apple Cards Carousel)
when the gallery is a showpiece and you're willing to add the a11y and RTL work
yourself.

## Where to start
1. **React Bits** for showpiece galleries: Circular Gallery, Dome Gallery, Masonry
   (with lightbox), Accordion Gallery, Carousel, Depth Carousel, Chroma Grid, Circular
   Carousel, Infinite Spiral.
2. **Behaviour libraries:**
   - **Embla** (MIT, zero deps, `direction: 'rtl'`). It's what shadcn/ui Carousel uses.
     Watch the v8/v9 docs split.
   - **Swiper** (MIT core with free effects: cards, coverflow, cube, creative; RTL via
     `dir="rtl"`; A11y module).
   - **PhotoSwipe** (MIT lightbox; reduced motion automatic; focus trap and return).
3. **Compare:** shadcn/ui Carousel (accessible, RTL documented), Aceternity Apple Cards
   Carousel (class C), Motion Primitives Infinite Slider, Magic UI Marquee, Cult UI 3D
   Carousel, Kokonut Lightbox Grid, Animata Images Reveal.
4. **CSS-only:** daisyUI hover-gallery and carousel, scroll-driven Cover Flow, CSS
   scroll-snap carousels.
5. **Showpiece 3D:** R3F Image Gallery, Infinite Scroll, Horizontal Tiles; Codrops
   On-Scroll 3D Carousel.

## Pick by situation
| Situation | Prefer | Why |
|---|---|---|
| Arabic RTL carousel | Embla `direction: 'rtl'` + `dir="rtl"`; Swiper `dir="rtl"`; shadcn Carousel `opts={{ direction: dir }}` | Documented RTL; check the start slide, drag and arrows |
| Product or photo lightbox | PhotoSwipe | Focus handling, reduced motion, zoom; lazy-loads its core |
| Already has shadcn/ui | shadcn Carousel (Embla underneath) | Stack-first |
| Logo or testimonial marquee | Magic UI Marquee, Motion Primitives Infinite Slider, React Bits Logo Loop | Reverse the direction for RTL; pause on hover and focus |
| Showpiece image wall | React Bits Dome Gallery, Circular Gallery, Infinite Spiral; R3F Image Gallery | Add keyboard access and a static fallback |
| Masonry with lightbox | React Bits Masonry | Uses `@hugeicons`: swap the icons |
| Zero JS | scroll-snap + scroll-driven Cover Flow; daisyUI carousel | No dependency |

## Examples (direct links)
| Gallery | Source (class) | Link | Deps | Notes |
|---|---|---|---|---|
| Circular Gallery | React Bits (C) | https://reactbits.dev/components/circular-gallery | none; WebGL, 44 KB | Drag, scroll or tab; reduced motion |
| Dome Gallery | React Bits (C) | https://reactbits.dev/components/dome-gallery | `@use-gesture/react` | **No reduced-motion handling found** |
| Masonry | React Bits (C) | https://reactbits.dev/components/masonry | `react-dom`, `@hugeicons/*` | Includes a lightbox |
| Accordion Gallery | React Bits (C) | https://reactbits.dev/components/accordion-gallery | `gsap` | Expands on hover or focus |
| Carousel | React Bits (C) | https://reactbits.dev/components/carousel | `@hugeicons/*` | Five transitions, autoplay timer |
| Depth Carousel | React Bits (C) | https://reactbits.dev/components/depth-carousel | `gsap` | Drag and keyboard |
| Right To Left example | Embla (A) | https://www.embla-carousel.com/docs/examples/predefined#right-to-left | `embla-carousel-react` | v9 docs; v8 copy at `/docs/v8/examples/predefined#right-to-left` |
| Thumbnails | Embla (A) | https://www.embla-carousel.com/docs/examples/predefined#thumbnails | same | |
| Parallax | Embla (A) | https://www.embla-carousel.com/docs/examples/predefined#parallax | same | Tween example |
| Effect cards | Swiper (A) | https://swiperjs.com/demos/255-effect-cards/core.html | `swiper` | Free built-in effect |
| Effect coverflow | Swiper (A) | https://swiperjs.com/demos/240-effect-coverflow/core.html | `swiper` | |
| RTL demo | Swiper (A) | https://swiperjs.com/demos/350-rtl/core.html | `swiper` | `dir="rtl"` on the container |
| Thumbs gallery | Swiper (A) | https://swiperjs.com/demos/300-thumbs-gallery/core.html | `swiper` | |
| React image gallery | PhotoSwipe (A) | https://photoswipe.com/react-image-gallery | `photoswipe` | Lightbox |
| Carousel | shadcn/ui (B) | https://ui.shadcn.com/docs/components/radix/carousel | `embla-carousel-react` | RTL via `opts.direction` |
| Apple Cards Carousel | Aceternity UI (C) | https://ui.aceternity.com/components/apple-cards-carousel | `motion`, `@tabler/icons-react` | |
| Infinite Slider | Motion Primitives (B) | https://motion-primitives.com/docs/infinite-slider | `motion`, `react-use-measure` | |
| Three D Carousel | Cult UI (B) | https://www.cult-ui.com/docs/components/three-d-carousel | `motion` | Hardcoded picsum images: replace them |
| Lightbox Grid | Kokonut UI (B) | https://kokonutui.com/docs/cards/lightbox-grid | `motion` | Demo uses Unsplash |
| Images Reveal | Animata (B) | https://animata.design/docs/image/images-reveal | `motion` | |
| Hover Gallery | daisyUI (A) | https://daisyui.com/components/hover-gallery/ | daisyUI, CSS only | |
| Cover Flow | scroll-driven-animations.style (B) | https://scroll-driven-animations.style/demos/cover-flow/css/ | none | Native CSS |
| Image Gallery | R3F + drei (A) | https://pmndrs.github.io/examples/image-gallery | fiber, drei, maath | Pexels images hotlinked: replace them |
| On-Scroll 3D Carousel | Codrops (B, GSAP inside) | https://tympanus.net/Development/3DCarousel/ | GSAP | Midjourney images: replace them |
| Viewpager | React Spring (A) | https://github.com/pmndrs/react-spring/tree/main/demo/src/sandboxes/viewpager | `@react-spring/web`, `@use-gesture/react` | |

## Reference only (don't copy)
- Motion+ `react-carousel-rtl`, `react-ticker-rtl`, `react-gallery-*`: paid.
- Swiper UI Initiative premium sliders and Swiper Studio effects: paid.
- Splide: unmaintained (it does have a built-in `direction: 'rtl'` and `reducedMotion`).
  Splide Premium is paid.
- Preline 3D Marquee (Pro), Skiper UI perspective carousel (`skiper47`).

## Checks specific to galleries
- Keyboard: arrows move between slides, Tab reaches the controls, focus is visible.
  Lightboxes trap focus, close on Escape and return focus.
- Autoplay: pause on hover, focus and `visibilitychange`; give a pause button (WCAG
  2.2.2). Under reduced motion, no autoplay.
- Labels: `aria-roledescription="carousel"` on the region, "2 / 5" slide labels
  (translated for Arabic), and a polite live region except during autoplay.
- RTL: the first slide sits at the right; "next" moves visually left and the arrow keys
  swap; mirror the marquee direction; test drag inertia.
- Images: real `alt`, width and height to prevent layout shift, `srcset`, lazy-load
  slides off-screen. Demo images are never part of the license.
