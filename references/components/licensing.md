# Licensing: what you may copy, and what to keep

Last verified 2026-11-22. This is a working guide, not legal advice. When terms are
ambiguous, treat the item as reference-only and tell the user why.

## Classes

| Class | What it is | Can you recommend copying it? | What to keep |
|---|---|---|---|
| **A** | OSI open-source package (MIT, Apache-2.0, ISC, BSD, Unlicense...) installed from npm/CDN | Yes | Nothing extra for an installed package; if you copy its source, keep its header and license |
| **B** | Permissive copy-paste source (MIT etc.) that you paste into the project | Yes | The copyright and permission notice with the copied code |
| **C** | Free to use, with custom restrictions (e.g. "don't resell the components themselves", ethical-use clauses, no redistribution as-is, vendor's own standard license) | Yes, for building the user's own site or app. Say the restriction in the shortlist | The notice, plus a one-line note of the restriction in the header |
| **D** | Paid or Pro tier, non-commercial (e.g. CC BY-NC), no license at all, or unclear | **No.** Reference-only. You may describe the visual idea and offer an original build | n/a |

Class C becomes D if the user's project is itself redistribution: a UI kit, a template
or theme for sale, a component library, or a "background pack". Ask what the project
is if it isn't obvious.

## Decision rules
1. **License per item, not per site.** Before recommending, check: is this item in a
   Pro or paid tier? Is it community-submitted with its own license (Uiverse, CodePen,
   21st.dev)? Are its assets (photos, 3D models, HDRIs, textures, fonts, sounds, Lottie
   files) under separate terms?
2. **A repo license covers what's in the repo.** Components shown on the site but
   missing from the repo (Pro, "premium", "templates") are not covered by it.
3. **No license means all rights reserved.** That makes it class D, even if the code is
   publicly visible.
4. **Demo content isn't part of the component.** Stock photos, logos, avatars and
   sample copy in previews get replaced with the user's own.
5. **Read the license text, not the badge.** Badges and package.json fields can be
   stale or simplified ("MIT" when the LICENSE file says MIT + Commons Clause).
6. **Record it in the shortlist:** license name, class, and what notice to keep.

## Keeping notices (phase 2)
For copied source, put a header at the top of the file:

```ts
/*!
 * TiltedCard: adapted from React Bits (https://reactbits.dev/components/tilted-card)
 * Original (c) David Haz, MIT + Commons Clause. See ./LICENSE.md
 * Changes: brand tokens, RTL-aware layout, lucide-react icons, reduced-motion still frame.
 */
```

If the license requires the full notice to travel with the code (MIT does: "the above
copyright notice and this permission notice shall be included"), save the full license
text next to the copied files (e.g. `components/vendor/react-bits/LICENSE.md`) and point
to it from the header. Never strip an existing license header from vendored code.

## Known terms by source (verified 2026-11-22)
Full cards are in `sources.md`. This table is the quick filter.

| Source | Class | What to know |
|---|---|---|
| React Bits | C | MIT + Commons Clause: use it in products, but don't resell or redistribute the components. Pro is D |
| Animate UI | C | MIT + Commons Clause (same idea) |
| Aceternity UI | C | Custom license, closed source: no redistribution "regardless of modifications". Pro is D |
| GSAP (all plugins) | C | Webflow "no charge" license: free commercially; not for no-code animation builders competing with Webflow |
| Preline UI | C | MIT plus a Fair Use addendum (no competing product; attribution on derivative templates) since v2.4.0 |
| Eldora UI | B, with site terms | MIT repo; site terms: keep attribution, no repackaging as a component library |
| animate.css | C, or MIT if pinned | Repo and site are Hippocratic-2.1 (ethical license); the npm/cdnjs 4.1.1 file says MIT |
| Spline | C | Runtime is proprietary; exports are plan-gated; community files carry their own (CC BY 4.0) label |
| Flowbite | A library; docs code CC BY 3.0 | Snippets copied from the docs need attribution. Pro is D |
| Codrops | B per demo | MIT unless stated; bundled GSAP keeps its own license; replace the images |
| CodePen | B (public Pens) | MIT with the author's copyright; private Pens have no license; external assets aren't covered |
| Uiverse | B per element | MIT, keep the author's name; credit the original for variations |
| Paper Shaders | A from 0.0.77 | v0.0.47-0.0.76 were PolyForm Shield: pin >= 0.0.77 |
| OGL | A | Unlicense, declared only in package.json |
| scroll-driven-animations.style | B | Apache-2.0: keep the notice, mark your changes |
| MDN samples | B | CC0 |
| Magic UI, Motion Primitives, shadcn/ui, Cult UI, Kokonut UI, Animata, HyperUI | B | MIT; their Pro tiers are D |
| Motion, Anime.js, React Spring, AutoAnimate, Lenis, dotLottie, Swup, Embla, Swiper core, PhotoSwipe, Radix, three.js, R3F, drei, troika, tsParticles, daisyUI, Splitting.js, AOS, Atropos, vanilla-tilt | A | MIT (and similar) packages. Paid add-ons are D: Motion+, Swiper UI Initiative and Studio, daisyUI Store |
| Hover.css | D for commercial | MIT only for personal or open-source use |
| LottieFiles animation files | D (ask) | The Simple License and the platform terms conflict for Free-plan commercial use |
| Shadertoy | D | Per-shader; reported default is CC BY-NC-SA 3.0 (couldn't verify) |
| Skiper UI, 21st.dev items without a license | D | See `sources.md` |
| Demo repos with no LICENSE (nextjs/react-view-transitions-demo, swup/demos, some Codrops repos) | D for code | Learn from them; don't copy verbatim (except Codrops, where the site-wide MIT default applies; confirm in the README) |
