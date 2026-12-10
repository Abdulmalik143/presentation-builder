# Arabic and RTL

## Layout

- `html` gets `lang="ar" dir="rtl"`, and so does the stage's inner box. Content flows from
  the right, and reveals go from right to left (the first column, card or stage is the
  rightmost).
- In comparisons, keep each side where the user expects it; the word order of an English
  title ("A vs B") doesn't move the columns.
- Keyboard: in an RTL deck, ← and ↓ go forward and → and ↑ go back. Clickers send PageDown
  and PageUp; support both.
- Icons that point a direction (arrows, chevrons, "next") are mirrored in RTL.

## Text

- Animate Arabic by word or by line, never letter by letter: putting letters in separate
  elements breaks their joins. A typing effect grows a substring of one text node.
- Keep the user's dialect and exact words. Don't "correct" colloquial wording into formal
  Arabic.
- Product names, code and English terms stay in Latin script. Set a Latin name inside
  Arabic text in its own `dir="ltr"` element (a chip) or wrap it in `<bdi>`.
- Number ranges and mixed runs («13–15», «v2.1», «60 × 30fps») go inside LRI…PDI
  (`⁦…⁩`) or `<bdi dir="ltr">`, or they flip.
- Watch where the full stop lands after a Latin word at the end of an Arabic sentence; move
  the word or wrap it.
- Use real spaces between words (not margins) so `text-wrap: balance` can balance lines.
  A no-break space (` `) keeps a short term with its neighbour.
- Quotation marks: «» for quotes in Arabic. A character's speech bubble needs no quotes.
- Check the font for ؟ ، ؛ «» and both digit forms, and decide which digits the deck uses
  (record it in DECISIONS.md).

## Positions in code

- Prefer logical properties (`ms-`, `me-`, `ps-`, `pe-`, `start`, `end`, `inset-inline-*`)
  so a layout survives a direction change.
- When you position absolutely with `left` in authored pixels (common on a fixed 1920×1080
  stage), remember that "first" is on the right, and say so in a comment.
