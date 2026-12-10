# Text effects: reveals, split text, gradients, shine, typewriter, rotating words, counters

Verified 2026-11-22. This is a map, not proof: confirm each pick live (`references/components.md` step 4).
License classes are in `../licensing.md`; source cards are in `../sources.md`.

## Arabic first
Arabic letters change shape to join their neighbours. Any effect that wraps each
**character** in its own element, usually `display: inline-block` so it can be
transformed, cuts those joins and shows isolated letter forms. GSAP SplitText,
Anime.js `splitText` and Splitting.js all wrap characters in inline-block. None of their
docs mention Arabic.

For Arabic text, choose one of these:
- **Whole-line effects**: gradient, shine, blur-in, fade or slide of the whole element,
  mask or clip-path reveals.
- **Word-level or line-level splitting**: set the split option to words or lines.
- Effects built on letter-spacing, monospace grids or glyph scrambling (decrypt,
  split-flap, ASCII, "tracking-in") are **Latin-only**. Use them on Latin words or
  numbers only.

| Arabic-safe as shipped | Needs a setting change | Latin-only |
|---|---|---|
| React Bits Blur Text (`animateBy='words'` default), Shiny Text, Gradient Text, Scroll Reveal (`splitBy='words'` default); daisyUI Text Rotate (whole lines); animate.css / Animista whole-element entrances; Motion scroll word reveal | React Bits Split Text (default `splitType='chars'`, so use `'words'` or `'lines'`), Scroll Float (default chars), Rotating Text (default `splitBy='characters'`); GSAP SplitText `type: "words"` / `"lines"`; Anime.js `splitText` words/lines | Decrypted / Scrambled Text, Split-Flap Text, ASCII Text, Text Pressure, Animista `tracking-in-*`, Codrops Text Character Animations, Eldora Letter Pull Up |

React Bits Text Type renders one span per character. Test it with real Arabic before
recommending it.

## Where to start
1. **React Bits**: 33 text animations with per-component props for split mode.
2. **Compare:** Magic UI Text Animate, Motion Primitives Text Effect (both `motion`),
   Animate UI texts, Animata (about 50 text items, MIT), Cult UI, Aceternity Text
   Generate Effect (class C).
3. **Engines, when the project has one:** GSAP SplitText (free under GSAP's own
   license), Anime.js `splitText` (MIT). Motion's `splitText` is **paid Motion+**.
4. **No-JS:** animate.css (license changed, see `sources.md`), Animista (BSD-2), daisyUI
   Text Rotate, scroll-driven CSS word reveals.

## Examples (direct links)
| Effect | Source (class) | Link | Deps | Arabic |
|---|---|---|---|---|
| Split Text | React Bits (C) | https://reactbits.dev/text-animations/split-text | `gsap`, `@gsap/react` | Set `splitType="words"` |
| Blur Text | React Bits (C) | https://reactbits.dev/text-animations/blur-text | `motion` | Safe (words by default) |
| Shiny Text | React Bits (C) | https://reactbits.dev/text-animations/shiny-text | none | Safe (whole line) |
| Gradient Text | React Bits (C) | https://reactbits.dev/text-animations/gradient-text | none | Safe |
| Rotating Text | React Bits (C) | https://reactbits.dev/text-animations/rotating-text | `motion` | Set `splitBy="words"` |
| Scroll Reveal | React Bits (C) | https://reactbits.dev/text-animations/scroll-reveal | `gsap` | Safe (words by default) |
| Text Type | React Bits (C) | https://reactbits.dev/text-animations/text-type | `gsap` | Test first |
| Text Animate | Magic UI (B) | https://magicui.design/docs/components/text-animate | `motion` | Use word or line mode |
| Text Generate Effect | Aceternity UI (C) | https://ui.aceternity.com/components/text-generate-effect | `motion` | Word-by-word fade |
| Text Effect | Motion Primitives (B) | https://motion-primitives.com/docs/text-effect | `motion` | Has a `per` prop; use word or line |
| Morphing Text | Animate UI (C) | https://animate-ui.com/docs/primitives/animate-ui/morphing-text | `@animate-ui/react`, `motion` ^14 | Test with Arabic |
| Text Animate | Cult UI (B) | https://www.cult-ui.com/docs/components/text-animate | `motion` | Check split mode |
| Split Text | Animata (B) | https://animata.design/docs/text/split-text | none | Character-based: Latin |
| Split Flap Text | Kokonut UI (B) | https://kokonutui.com/docs/texts/split-flap-text | none | Latin and numbers only |
| Scroll word reveal | Motion (A, free example) | https://motion.dev/examples/react-text-scroll-word-reveal | `motion` | Word-level; uses `useReducedMotion` |
| SplitText plugin | GSAP (C) | https://gsap.com/docs/v3/Plugins/SplitText/ | `gsap` | Use `type: "words"` or `"lines"`; `autoSplit`, `aria` options |
| `splitText` | Anime.js (A) | https://animejs.com/documentation/text/splittext | `animejs` | Words or lines; `accessible: true` keeps a readable clone |
| Text Rotate | daisyUI (A) | https://daisyui.com/components/text-rotate/ | daisyUI plugin, CSS only | Safe; pauses on hover |
| fadeInUp | animate.css | https://animate.style/#fading_entrances | CSS | Safe (whole element) |
| text-focus-in | Animista (B) | https://animista.net/play/text/focus-in/text-focus-in | generated CSS | Safe (blur on the whole element) |
| Text Character Animations | Codrops (B, GSAP inside) | https://tympanus.net/Demos/TextCharacterAnimations/ | GSAP SplitText | Character-based: Latin |
| Scroll-driven word reveal | CodePen (MIT public Pen) | https://codepen.io/kirkegaard/pen/azBBwKL | none (CSS) | Word-level; check the Pen's notes |

## Reference only (don't copy)
- Motion+ `react-split-text` and the `splitText` API: paid.
- Kokonut UI Pro Kinetic Type Hero: paid.
- 21st.dev items marked `no-license`.

## Checks specific to text effects
- Screen readers should get the sentence once: put the real text on the container
  (`aria-label`, or a visually hidden copy) and `aria-hidden` the animated pieces.
  GSAP SplitText `aria` and Anime.js `accessible` do this. Most copy-paste components
  don't.
- Measure after the font loads (`document.fonts.ready`), or splits land on the
  fallback font's metrics.
- Keep line-height and overflow masks generous enough for Arabic diacritics and dots.
- Reduced motion: show the final text right away. Keep at most a short opacity fade.
- Counters and numbers: pick Western or Arabic-Indic digits on purpose.
  `Intl.NumberFormat('ar-SA')` gives Arabic-Indic digits, and `-u-nu-latn` gives Western
  ones. React Bits Counter supports locales: https://reactbits.dev/components/counter
