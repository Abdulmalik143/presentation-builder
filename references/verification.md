# Verifying a slide

There are no automated UI tests for a deck, so you check it by looking. Do it for every
slide you build or change, and write down what you saw.

## The routine

1. `npx tsc --noEmit`, then `npm run build`. Both must pass.
2. Start the **production** server on a free port (`npx next start -p 3200`). A
   long-running dev server served stale CSS in the original project (new keyframes and
   Tailwind classes missing), which made correct code look broken.
3. Open the slide by its hash (`/deck#07`) at **1920×1080**. Check a smaller laptop size
   (1440×900) too when the layout is tight.
4. Step through **every click forward, then back to the start**, and on to the
   neighbouring slides and back.
5. At each step check:
   - what is already visible has not moved (compare the bounding rects of a few elements
     between steps with a short script in the page)
   - nothing sits outside the 1920×1080 stage or overlaps the title
   - Arabic reads correctly: letters joined, numbers and Latin names in the right order,
     punctuation on the right side
   - no console errors
6. Take screenshots of the important steps and **look at them**. Judge them as the back of
   the room would: is the main thing readable at a glance?
7. Test replay (`R`) and the presenter window if the slide has media or timed beats.

## Recording it

In `progress.md`, under the session's entry: the commands you ran, the port, the sizes,
which steps you checked, numbers when you measured something, and what you did **not**
check and why (for example "motion not seen moving: the browser pane was hidden, so I
checked the end frames only"). Honest gaps are more useful than a clean-looking report.

## Traps met before

- **Hidden browser pane:** a hidden or background tab throttles timers and pauses
  animations, so timed beats look stuck. Check the end state, or seek CSS animations, or
  bring the pane to the front.
- **Two sessions on one project** fight over `.next` and the port, and one's half-written
  file breaks the other's typecheck. Use a different port, and reload after a rebuild if the
  console shows stale chunk errors.
- **A browser automation profile already in use** stops the automation tool from starting;
  close the other instance or use the other browser tool.
- **Pointer maths on the scaled stage:** pointer positions are in screen pixels; divide by
  the stage scale before comparing with authored positions.
- **Bidi:** a full stop or a number range ends up on the wrong side. See `arabic-rtl.md`.
- **Fonts:** synthetic bold when a weight file is missing; a display font's glyph that reads
  as another letter (one pixel font's "!" looked like an alef). Render the real text.
- **Images:** rounded corners and `object-cover` crop posters and logos; a "SVG" favicon can
  be a PNG wrapped in SVG.
- **Links inside a slide:** a click on a hidden link must not also advance the deck (the
  player ignores clicks that land on `a`, `button` and `[data-interactive]`).
