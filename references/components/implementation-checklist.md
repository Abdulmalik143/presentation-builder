# Phase 2: implementation checklist

Read this after the user picks an option. It is ordered the way the work goes. Skip
sections that don't apply (a static background has no keyboard model). Library-specific
options (carousel RTL flags, reduced-motion APIs) are confirmed in `sources.md`; check
the live docs if the version you install differs.

## Contents
1. Get the code
2. Fit the stack
3. Brand
4. Arabic and RTL
5. Accessibility
6. Reduced motion
7. Responsive and performance
8. Test
9. Report

## 1. Get the code
- Re-read the license for the exact item (see `licensing.md`). If it changed since
  phase 1, stop and tell the user.
- Use the source's documented route. Run a shadcn registry CLI
  (`npx shadcn@latest add ...`) only if the project already has `components.json` or the
  user agrees to `shadcn init`; otherwise copy the files by hand. The CLI also installs
  the dependencies the registry lists, so read them first with `scripts/registry_item.py`.
- Pick the variant that matches the project: React Bits ships JS or TS and CSS or
  Tailwind (`-TS-TW`, `-TS-CSS`, `-JS-TW`, `-JS-CSS`).
- Put copied code where the project keeps components. If the project has a vendor
  convention (e.g. a `vendor/` folder with a LICENSE file that says "don't edit"),
  follow it: keep the vendored file pristine and adapt in a wrapper, or ask.

## 2. Fit the stack
- Icons: if the component imports an icon set the project doesn't use (React Bits uses
  `@hugeicons/*` in some components), swap to the installed set (e.g. `lucide-react`)
  instead of adding a second icon library.
- Animation engine: if the component uses GSAP and the project already has Motion (or
  the reverse), say so. Port it when the port is small; keep the original engine when
  the effect depends on it (ScrollTrigger pinning, SplitText) and the user agreed to
  the dependency.
- Styling: match Tailwind major version (v4 is CSS-first with `@theme`, no
  `tailwind.config.js` by default) or the project's CSS approach. Don't add a second
  styling system.
- Next.js App Router: anything with state, effects, pointer events, canvas or WebGL is
  a client component (`'use client'`). Keep the surrounding section a server component
  so headline text still renders on the server.
- Remove demo-only code: sample images, placeholder logos, hard-coded demo text,
  debug controls.

## 3. Brand
- Map colours to the project's CSS variables or Tailwind theme tokens instead of
  hex values. Shaders take colours as uniforms, so read the token at runtime
  (`getComputedStyle(document.documentElement).getPropertyValue('--accent')`) or pass
  it as a prop.
- Use the project's fonts. Text effects that measure glyphs need the font loaded
  first (`document.fonts.ready`) or they measure the fallback font.
- Match the project's motion language: reuse its easing and duration tokens if it
  has them (e.g. `--motion: cubic-bezier(...)`).

## 4. Arabic and RTL
- Use logical properties: `margin-inline-start`, `padding-inline-end`,
  `inset-inline-start`, `text-align: start`; in Tailwind `ms-* me-* ps-* pe-* start-*
  end-*` and the `rtl:` and `ltr:` variants. `registry_item.py` flags physical
  left/right in a component's source; review those lines.
- Mirror motion that has a direction: X translations, swipe and drag direction,
  marquee direction, "next" and "previous" arrows and the keys that move them, and
  progress fills. Read the direction from the element
  (`getComputedStyle(el).direction`) instead of hard-coding it, so one component works
  in both languages. Don't mirror things with no direction (tilt, glow, radial effects)
  or media such as logos and photos.
- **Don't split Arabic text into characters.** Arabic letters change shape to join
  their neighbours. Per-character effects wrap each letter in its own
  `inline-block`, which cuts the joins and shows isolated letter forms. Split by
  words or lines instead, or animate the whole line with a mask, clip-path, gradient
  or blur. Test with real Arabic copy, not Lorem ipsum.
- Don't add `letter-spacing` to Arabic: it breaks the visual joins. Effects built on
  tracking, uppercase or monospace glyph grids (ASCII, decrypt or scramble, split-flap)
  are Latin-first. Keep their glyph sets Latin or symbolic, or use them only on Latin
  words.
- Arabic usually needs a taller `line-height` than the Latin defaults in demos. Check
  that clipping masks and `overflow: hidden` reveals don't cut off ascenders,
  descenders or dots.
- Numbers: decide between Western (0-9) and Arabic-Indic digits and keep it
  consistent. `Intl.NumberFormat('ar-SA')` produces Arabic-Indic digits, and the `-u-nu-latn`
  extension keeps Western digits.
- Carousels and sliders: turn on the library's RTL mode (the flag is in `sources.md`)
  and set `dir="rtl"` on the root. Check the start position, drag direction, and
  arrow keys.
- WebGL text: plain three.js text geometry doesn't shape Arabic. Use a renderer that
  does shaping and bidi (see `sources.md`, troika-three-text), or render the text in
  HTML on top of the canvas.

## 5. Accessibility
- Decorative layers (backgrounds, particles, glows): `aria-hidden="true"`,
  `pointer-events: none` unless they're interactive, and keep text contrast at
  4.5:1 over the brightest frame. Add a scrim or gradient behind text if needed.
- Hover effects need a keyboard path: mirror them on `:focus-visible` or
  `focus-within`. Make a clickable card one link: stretch the link over the card,
  with no nested buttons inside it.
- Pointer-only effects (tilt, spotlight, magnet, cursor trails) have no meaning on
  touch. Check `(hover: none)` / `(pointer: coarse)` and swap in a still state, a tap
  state, or a gentle autoplay.
- Text effects: screen readers must get the full sentence once. Put the real text on
  the container (an `aria-label`, or a visually hidden copy) and `aria-hidden` the split
  pieces.
- Carousels and galleries: reachable controls, arrow keys, visible focus, and slide
  labels ("2 of 5"). Anything that moves on its own for more than 5 seconds needs
  pause, stop or hide (WCAG 2.2.2), and autoplay should pause on hover and focus.
  Lightboxes trap focus, close on Escape, and return focus to the thumbnail.
- Menus: `aria-expanded` and `aria-controls` on the trigger. Escape closes, focus
  moves into an opened full-screen menu and returns to the trigger, and a
  full-screen menu traps focus while it's open. Prefer an accessible primitive
  (e.g. Radix) for behaviour and copy only the visuals.

## 6. Reduced motion
- Respect `prefers-reduced-motion: reduce` everywhere you add motion. Reduced
  doesn't mean nothing: keep opacity and colour changes, and drop large movement,
  parallax, zooms, autoplay and continuous loops.
- CSS: put long or large animations inside `@media (prefers-reduced-motion: no-preference)`,
  or neutralise them inside `reduce`.
- Motion: `<MotionConfig reducedMotion="user">` at the app or section root, or
  `useReducedMotion()` for custom logic.
- GSAP: `gsap.matchMedia()` with `(prefers-reduced-motion: no-preference)` for the
  animated branch, and set the final state in the other branch.
- Canvas and WebGL loops: render one still frame (or a static gradient or poster) and
  stop the `requestAnimationFrame` loop. Many React Bits components already do this;
  `registry_item.py` reports it. Confirm it in the code.
- Smooth scroll (Lenis and similar): don't initialise it under reduced motion.

## 7. Responsive and performance
- Size from the container, not the viewport, so it works in a grid cell, a slide or a
  hero. Check 360-400 px wide, landscape phones, and very wide screens.
- Animate `transform` and `opacity`. Don't animate layout properties (`width`,
  `height`, `top`, `left`, `margin`).
- WebGL and canvas:
  - Cap device pixel ratio (around 1.5-2) and lower it on small screens.
  - Pause when off-screen (IntersectionObserver) and when the tab is hidden
    (`visibilitychange`).
  - Dispose of programs, buffers, textures and the context on unmount. Avoid several
    WebGL contexts on one page; browsers cap them.
  - Give it a static fallback (gradient or poster) while it loads, if WebGL is
    unavailable, and under reduced motion.
- Next.js: load heavy client effects with `next/dynamic(() => import('./Effect'), { ssr: false })`,
  called from a client component. Keep the hero's text and CTA in the server-rendered
  HTML so LCP doesn't wait on the effect.
- Say what you added: dependency names and approximate size (registry source size,
  package size from npm or bundlephobia), and whether it runs a continuous GPU loop.

## 8. Test
Follow the project's Definition of Done if it has one. Otherwise:
- Typecheck and production build.
- Run the dev server, open the real route, and look at it with a browser tool if you
  have one:
  - desktop and about 375 px wide
  - RTL (and LTR if the site has both)
  - keyboard only: Tab, Enter, Escape, arrows
  - reduced motion: emulate `prefers-reduced-motion: reduce` (Chrome DevTools >
    Rendering, or the browser tool's emulation)
  - the console has no errors or warnings from the component
  - for WebGL, a short performance trace or an FPS check, and CPU and GPU idle when
    it's off-screen
- If you couldn't run a check (no browser, no dev server), say which one.

## 9. Report
```markdown
**Built:** <component> from <source> (<direct URL>)
**License:** <name> - notice kept in <file path>
**Changed:** <brand tokens, RTL fixes, icon swap, a11y, reduced motion, perf, ...>
**Added dependencies:** <list with versions, or "none">
**Tested:** <what you checked and how> / **Not tested:** <what and why>
```
