# Cards: interactive, hover, tilt, spotlight, bento, flip, stack

Verified 2026-11-22. This is a map, not proof: confirm each pick live (`references/components.md` step 4).
License classes (A/B/C/D) are defined in `../licensing.md`; source cards are in `../sources.md`.

## Where to start
1. **React Bits**: the widest set of interactive cards. Most need no npm dependencies,
   and most handle reduced motion. It's the first stop for React projects.
2. **Compare with a specialist that matches the stack:**
   - Project already uses `motion`: Motion Primitives, Magic UI, Animate UI (needs
     `motion` ^14 and React 19), Kokonut UI.
   - Wants a shadcn-registry install with a different look: Aceternity UI (class C,
     closed source), Cult UI, Animata, Eldora UI.
3. **No-JS or framework-agnostic:** daisyUI `hover-3d` (if daisyUI is installed),
   Uiverse (per-element MIT), HyperUI (static Tailwind v4, RTL-checked).
4. **Small vanilla libraries:** Atropos (layered 3D parallax, touch-aware, about 2.6 KB
   gz) and vanilla-tilt (tilt plus glare, about 2.5 KB gz).
5. **Spring physics:** the React Spring examples, if the project already uses react-spring.

## Pick by situation
| Situation | Prefer | Why |
|---|---|---|
| React, no animation lib, wants zero added deps | React Bits Tilted Card, Spotlight Card, Chroma Grid, Bounce Cards | No npm deps; reduced motion and off-screen pause built in (Tilted Card) |
| Project has `motion` | Motion Primitives Tilt / Spotlight, Magic UI Magic Card | Reuses the installed engine |
| Static site, plain HTML, very light | daisyUI Hover 3D, Uiverse card, Atropos | CSS-only, or about 2.6 KB |
| Showpiece hero card (foil, holo, pixels) | React Bits Holo Card, Profile Card, Pixel Card | Heavier (canvas or WebGL); desktop-first |
| Touch-first or mobile-heavy | Flip or tap cards: Animata Flip Card, React Bits Bounce Cards and Card Swap; Atropos (touch-aware) | Hover-only effects do nothing on touch |
| Card grid that filters or reorders | AutoAnimate (cards example), Motion layout | One-line add/remove/move animation |
| Scroll-stacked cards | React Bits Scroll Stack, CSS stacking cards demo (scroll-driven-animations.style) | Native CSS version has no JS at all |
| Arabic RTL interface | Direction-neutral effects (tilt, spotlight, glow, border light, flip) | Nothing to mirror; check text alignment and content order only |

## Examples (direct links)
| Component | Source (class) | Link | Deps / cost | Notes |
|---|---|---|---|---|
| Tilted Card | React Bits (C) | https://reactbits.dev/components/tilted-card | none; 25 KB source | 3D tilt, glare, flip side; reduced motion, off-screen pause, keyboard. Physical left/right in places |
| Spotlight Card | React Bits (C) | https://reactbits.dev/components/spotlight-card | none | Pointer spotlight; reduced motion; direction-neutral |
| Chroma Grid | React Bits (C) | https://reactbits.dev/components/chroma-grid | none | Grid of photo cards; spotlight restores colour |
| Magic Bento | React Bits (C) | https://reactbits.dev/components/magic-bento | `@hugeicons/*`; 59 KB | Bento feature grid; swap icons to the project's set |
| Profile Card | React Bits (C) | https://reactbits.dev/components/profile-card | `@hugeicons/*` | Holographic tilt |
| Holo Card | React Bits (C) | https://reactbits.dev/components/holo-card | none; WebGL | Trading-card foil; showpiece |
| Pixel Card | React Bits (C) | https://reactbits.dev/components/pixel-card | none; canvas | Pixels ripple on hover |
| Border Glow | React Bits (C) | https://reactbits.dev/components/border-glow | none | **No reduced-motion handling found**: add it |
| Bounce Cards | React Bits (C) | https://reactbits.dev/components/bounce-cards | none | Fan of photo cards |
| Card Swap | React Bits (C) | https://reactbits.dev/components/card-swap | `@hugeicons/*` | 3D stack on a timer or fling; mirror the fling direction in RTL |
| Magic Card | Magic UI (B) | https://magicui.design/docs/components/magic-card | `motion` | Gradient spotlight; no reduced-motion handling found |
| 3D Card Effect | Aceternity UI (C) | https://ui.aceternity.com/components/3d-card-effect | none (CSS perspective) | Closed source; custom license bans redistribution |
| Tilt | Motion Primitives (B) | https://motion-primitives.com/docs/tilt | `motion` | Small, DOM-only. The site blocks AI fetches: verify via the GitHub repo |
| Spotlight | Motion Primitives (B) | https://motion-primitives.com/docs/spotlight | `motion` | |
| Tilt | Animate UI (C) | https://animate-ui.com/docs/primitives/animate-ui/tilt | `@animate-ui/react`, `motion` ^14 | Global reduced-motion support; React 19 only |
| Texture Card | Cult UI (B) | https://www.cult-ui.com/docs/components/texture-card | none | Tactile static card; light |
| Throw Deck (`card-stack`) | Kokonut UI (B) | https://kokonutui.com/docs/cards/card-stack | `motion`, `lucide-react` | Has reduced-motion code |
| Flip Card | Animata (B) | https://animata.design/docs/card/flip-card | none | Add `'use client'` in the App Router |
| Card Flip Hover | Eldora UI (B*) | https://www.eldoraui.site/docs/components/card-flip-hover | React only | *Site terms: keep attribution |
| Hover 3D Card | daisyUI (A) | https://daisyui.com/components/hover-3d/ | daisyUI plugin, CSS only | 8 hover zones; motion behind `prefers-reduced-motion` |
| 3D tracker glow card | Uiverse (B, per element) | https://uiverse.io/00Kubi/cowardly-eagle-56 | none (CSS) | A variation of another author's card: credit both |
| Cards | HyperUI (B) | https://hyperui.dev/components/marketing/cards/ | Tailwind v4 | Static and RTL-checked: a base to add motion to |
| Atropos | Atropos (A) | https://atroposjs.com/docs | `atropos`, about 2.6 KB gz | Layered parallax (`data-atropos-offset`); touch; add reduced motion yourself. Demo art is trademarked |
| vanilla-tilt | vanilla-tilt (A) | https://micku7zu.github.io/vanilla-tilt.js/ | `vanilla-tilt`, about 2.5 KB gz | Glare and parallax; gyroscope on by default |
| Card / Flip Card examples | React Spring (A) | https://github.com/pmndrs/react-spring/tree/main/demo/src/sandboxes/card | `@react-spring/web`, `@use-gesture/react` | For projects already on react-spring |
| Stacking Cards | scroll-driven-animations.style (B, Apache-2.0) | https://scroll-driven-animations.style/demos/stacking-cards/css/ | none (native CSS) | Baseline since 2026-10-27; add reduced motion |
| Lookbook Hover Effects | Codrops (B per demo) | https://tympanus.net/Demos/LookbookHoverEffects/ | GSAP (own license), WebGL | Editorial showpiece; replace the images |

## Reference only (don't copy)
- Motion+ examples `react-tilt-card` and `react-card-stack` (paid Motion+).
- Hover.css `hvr-float-shadow` and the rest: commercial use needs a paid license.
- Skiper UI card-stack (`skiper16`): closed source, and its site terms forbid copying.
- Magic UI Pro, Aceternity Pro, Kokonut UI Pro blocks: paid.

## Checks specific to cards
- Hover-only effects need a `:focus-visible` equivalent and a touch fallback
  (`@media (hover: none)`).
- A clickable card has one link: stretch it over the card, with no nested buttons
  inside it.
- Cap tilt angles (8-12 degrees reads well). Under reduced motion, drop the tilt and
  keep the glow or colour change.
- RTL: tilt, glow and flip are direction-neutral. Mirror swipe or fling directions,
  stack offsets and any "slide in from" reveal. Align text with `start` and use
  logical padding.
- Demo photos and logos are not part of the license; use the project's images.
