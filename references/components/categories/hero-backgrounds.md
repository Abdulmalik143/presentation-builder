# Hero sections and animated backgrounds: gradients, aurora, shaders, particles, grids, beams

Verified 2026-11-22. This is a map, not proof: confirm each pick live (`references/components.md` step 4).
License classes are in `../licensing.md`; source cards are in `../sources.md`.

## Decide the weight first
"Animated background" spans three orders of magnitude in cost. Pin it down before you
browse:

| Tier | What it is | Typical cost | Good when |
|---|---|---|---|
| **1. CSS only** | Animated gradients, blurred blobs, grain overlay, CSS patterns, conic sweeps | 0 KB JS; compositor-only if you animate transform and opacity | "Light", content sites, mobile-heavy audiences |
| **2. Single-shader WebGL, no deps** | One full-screen fragment shader (aurora, silk, mesh gradient, grain gradient) | 10-30 KB of source, one GPU draw per frame | A premium look that stays light; the best default for a "light but alive" hero |
| **3. Scene engines** | three.js or R3F scenes, particles with physics, postprocessing, Spline | 150 KB to several MB, plus a continuous GPU load | When the hero *is* the product moment, and only with a fallback |

In Next.js, tiers 2 and 3 are client components. Lazy-load them
(`next/dynamic(..., { ssr: false })` from a client component) and keep the headline and
CTA in server-rendered HTML, so LCP never waits for WebGL.

## Where to start
1. **React Bits Backgrounds** (64): most are **zero-dependency WebGL or canvas** that
   honour reduced motion and pause off-screen. First stop for tier 2.
2. **Paper Shaders** (Apache-2.0 from v0.0.77; pin it): zero-dep WebGL2 React
   components, pause off-viewport, cost caps (`minPixelRatio`, `maxPixelCount`). The
   strongest tier-2 alternative.
3. **Compare the shadcn collections:** Magic UI (patterns, warp, particles), Aceternity
   (beams, aurora, lamp, spotlight; class C), Kokonut UI (Background Paths, Caustics,
   Drape; reduced motion built in), Animate UI (stars, bubble, hole), Cult UI (Paper-based
   shader heroes), Eldora UI (Novatrix on OGL).
4. **Tier 1 CSS:** Uiverse patterns, Animista `bg-pan` and `ken-burns`, plain
   `@property`-animated gradients (write them yourself; no library needed).
5. **Tier 3 engines:** three.js examples, R3F examples (pmndrs), tsParticles presets,
   OGL examples, Spline (proprietary runtime, heavy).

## Pick by situation
| Situation | Prefer | Why |
|---|---|---|
| "Light" animated hero in Next.js | Tier 1 CSS gradient; React Bits Soft Aurora, Grainient, Silk; Paper Mesh Gradient or Grain Gradient | No npm deps (React Bits) or one small dep (Paper); off-screen pause |
| Brand colours must match exactly | React Bits backgrounds (colour props) or Paper Shaders (`colors` prop) | Pass CSS tokens as props |
| Mobile-heavy audience | Tier 1, or tier 2 with DPR capped and a static poster under reduced motion and on low-power devices | Battery and heat |
| Interactive (follows the cursor) | React Bits Dot Grid, Threads, Light Rays; OGL Mouse Flowmap | No hover on touch: the idle animation must look good alone |
| Particles or stars | React Bits Particles or Galaxy (no deps); tsParticles presets (add `@tsparticles/plugin-motion` for reduced motion) | |
| Showpiece 3D hero | R3F examples, React Bits Hyperspeed (`three`), Spline scene | Tier 3: lazy-load, provide a fallback |
| Static site or no React | CSS tier 1; OGL triangle screen shader; Paper Shaders vanilla `@paper-design/shaders` | |

## Examples (direct links)
| Background | Source (class) | Link | Deps / cost | Notes |
|---|---|---|---|---|
| Soft Aurora | React Bits (C) | https://reactbits.dev/backgrounds/soft-aurora | none; WebGL | Reduced motion and off-screen pause found in the code |
| Aurora | React Bits (C) | https://reactbits.dev/backgrounds/aurora | none; WebGL, 17 KB | Drifts toward the cursor |
| Silk | React Bits (C) | https://reactbits.dev/backgrounds/silk | none; WebGL, 21 KB | Satin folds; `paused`, `dpr` props |
| Grainient | React Bits (C) | https://reactbits.dev/backgrounds/grainient | none | Grainy gradient |
| Dark Veil | React Bits (C) | https://reactbits.dev/backgrounds/dark-veil | none; WebGL | |
| Light Rays | React Bits (C) | https://reactbits.dev/backgrounds/light-rays | none; WebGL | Rays from any edge: pick the edge for RTL composition |
| Dot Grid | React Bits (C) | https://reactbits.dev/backgrounds/dot-grid | none | Springy dots, cursor-driven |
| Threads | React Bits (C) | https://reactbits.dev/backgrounds/threads | none | |
| Particles | React Bits (C) | https://reactbits.dev/backgrounds/particles | none | 33 KB |
| Gradient ASCII | React Bits (C) | https://reactbits.dev/backgrounds/gradient-ascii | none | Latin glyph set: don't put Arabic in the character grid |
| Hyperspeed | React Bits (C) | https://reactbits.dev/backgrounds/hyperspeed | `three` | Tier 3 |
| Mesh Gradient | Paper Shaders (A, pin >= 0.0.77) | https://shaders.paper.design/mesh-gradient | `@paper-design/shaders-react` | Map reduced motion to `speed={0}` |
| Grain Gradient | Paper Shaders (A) | https://shaders.paper.design/grain-gradient | same | |
| God Rays | Paper Shaders (A) | https://shaders.paper.design/god-rays | same | |
| Dithering | Paper Shaders (A) | https://shaders.paper.design/dithering | same | |
| Warp Background | Magic UI (B) | https://magicui.design/docs/components/warp-background | `motion` | No reduced-motion handling found |
| Background Beams | Aceternity UI (C) | https://ui.aceternity.com/components/background-beams | `motion` | Closed source; no reduced-motion handling in samples |
| Background Paths | Kokonut UI (B) | https://kokonutui.com/docs/backgrounds/background-paths | none (canvas 2D) | Reduced motion built in |
| Caustics Background | Kokonut UI (B) | https://kokonutui.com/docs/backgrounds/caustics-background | none (WebGL2, 2D fallback) | Reduced motion built in |
| Stars Background | Animate UI (C) | https://animate-ui.com/docs/backgrounds/stars | `@animate-ui/react`, `motion` ^14 | |
| Hero Dithering | Cult UI (B) | https://www.cult-ui.com/docs/components/hero-dithering | `@paper-design/shaders-react` | Remove the embedded promo link |
| Novatrix Background | Eldora UI (B*) | https://www.eldoraui.site/docs/components/novatrix-background | `ogl` | *Keep attribution (site terms) |
| Shooting Stars | Animata (B) | https://animata.design/docs/background/shooting-stars | none (CSS) | Reduced motion built in |
| Geometric pattern | Uiverse (B per element) | https://uiverse.io/aadium/soft-panda-93 | none (CSS) | Tier 1 |
| kenburns-top | Animista (B) | https://animista.net/play/background/ken-burns/kenburns-top | generated CSS | Tier 1, for hero photos |
| Triangle Screen Shader | OGL (A) | https://oframe.github.io/ogl/examples/triangle-screen-shader.html | `ogl` | Starter for a custom shader |
| Mouse Flowmap | OGL (A) | https://oframe.github.io/ogl/examples/mouse-flowmap.html | `ogl` | The demo texture has no license: replace it |
| Particles waves | three.js (A) | https://threejs.org/examples/webgl_points_waves.html | `three` | No external assets |
| Clouds | R3F + drei (A) | https://pmndrs.github.io/examples/clouds | fiber, drei | Tier 3 |
| Links preset | tsParticles (A) | https://particles.js.org/demos/recipes/links | `@tsparticles/*` | Add plugin-motion |
| Space Header | Spline community (CC BY 4.0 label) | https://community.spline.design/file/7bc002ef-6dcf-4aab-91dd-e763467c71f2 | Spline runtime (proprietary, heavy) | Attribute; watermark on the Free plan |

## Reference only (don't copy)
- Shadertoy shaders: non-commercial default (unverified); rebuild the technique or use
  Paper Shaders.
- Vanta.js: unmaintained, needs a global three r134.
- Kokonut UI Pro heroes (rhythm-hero, dither-reveal-hero, kinetic-type-hero), Aceternity
  Pro blocks, Magic UI Pro templates: paid.
- Swiper UI Initiative "Shaders Slider": paid.

## Checks specific to backgrounds
- Decorative: `aria-hidden="true"` and `pointer-events: none` (unless interactive). It
  sits behind the content (`-z-10` or `isolate`); the text stays real DOM.
- Contrast: check text over the brightest frame, and add a scrim or gradient overlay if
  needed.
- Reduced motion: render one still frame (or the CSS gradient) and stop the loop. Many
  React Bits backgrounds already do this; Paper Shaders, three.js, R3F, OGL and
  tsParticles (without plugin-motion) don't.
- Performance: cap DPR at about 1.5-2, pause off-screen and in hidden tabs, dispose on
  unmount, one WebGL context per page if possible, and lower the resolution on small
  screens.
- Fallback: a CSS gradient in the brand colours behind the canvas, visible while it
  loads, without WebGL, and under reduced motion.
- RTL: most backgrounds have no direction. Mirror composition-driven ones (light from
  one side, flow direction) only if the design calls for it.
