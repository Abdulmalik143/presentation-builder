# The references PDF (and the optional slides PDF)

The deck shows no links, so the audience gets every tool, source and link in a PDF the
presenter shares (often over WhatsApp, so keep it light). It wears the deck's identity:
the same font, colours and logo, and it is built from the same data the slides use.

## The data: `deck/content/references.ts`

Data only: no runtime imports (type imports are fine), because the script reads the file
on its own.

```ts
export type Ref = {
  id: string;
  /** the slide it belongs to; leave out for a "general references" page */
  slide?: number;
  name: string;
  url: string;
  kind?: "official" | "community" | "video" | "article" | "tool" | "course";
  /** one line: what it is for */
  what?: string;
  /** a short caveat (plan needed, beta, paid) */
  note?: string;
  /** official mark, public path, e.g. "/deck/logos/remotion.svg" */
  logo?: string;
  /** tile colour behind a mark that needs it (a black mark on white) */
  tile?: string;
};

export const REFERENCES_DOC = {
  title: "الذكاء الاصطناعي في المجالات الإبداعية",
  presenter: "تقديم: …",
  logo: "/brand/logo-white.svg",   // optional
  deckUrl: "",                     // the published deck, once it exists
  // eyebrow, subtitle, footer, kindLabels, dir, lang: optional overrides
};

export const REFERENCES: Ref[] = [
  { id: "remotion", slide: 24, name: "Remotion", url: "https://www.remotion.dev", kind: "official", what: "فيديو بالـReact", logo: "/deck/logos/remotion.svg" },
];
```

- Slides read the same list to show a reference's mark and name (never its URL).
- Check every URL and claim live before it goes in, and note in a comment the date you
  checked and where a logo came from.
- When a slide moves, update the `slide` fields (see "Renumbering" in `engine.md`).

## Build it

```bash
node <this-skill-dir>/scripts/references_pdf.mjs --project <deck-root>
```

It writes `exports/references/` in the project: `references.html`, `references.pdf`,
`preview/page-NN.png` (one PNG per page), and `assets/` (the fonts and logos it used).
Options: `--out <dir>`, `--no-pdf`, `--no-preview`. It needs the project's `typescript`
package and Chrome, Chromium or Edge (`CHROME_PATH` if unusual).

What it reads: `THEME` from `deck/theme.ts` (colours, `font.files` or `font.css`,
`radius`, `dir`, `lang`), the references and `REFERENCES_DOC`, and slide titles from
`deck/registry.ts` lines shaped `no: 7, title: "…"`.

What it makes: a cover (logo, title, a line on how to use it, the deck's link if set, the
presenter), then one page per slide with references, titled with that slide's number and
title, up to 9 cards per page (2 columns up to 4 cards, 3 above), with "(تابع)" pages for
longer lists, and a last page for references without a slide. Every card is a link: mark,
name, kind badge, one line, a caveat, and the address. Addresses are fine here: it is a
document, not the projected screen.

Always look at the preview PNGs before you hand it over: long names, a mark that vanishes
on the dark tile (give it a `tile`), a page that is too full.

If the deck needs a page the script doesn't make (a downloadable prompt file, a QR code
to the deck), copy the script into the project (`scripts/references-pdf.mjs`), change it
there, and note the copy in `CLAUDE.md`. Use paths relative to the project inside it:
the original workshop's script broke when the project folder moved because it hard-coded
an absolute path.

## The slides PDF (only on request)

Every slide at its final click, one per page, for people who want to flip through it
later.

1. Add `app/deck/print/page.tsx`: a client page that renders every slide in `SLIDES`, each
   on its own `Stage` inside a 1920×1080 block with `break-after: page`, at
   `step = slide.steps.length - 1` and `dev = false`. Components that use `Show` or
   `useBeats` mount already in their final state at that step.
2. Give it `@page { size: 1920px 1080px; margin: 0 }` and a body background in the deck's
   `bg`, with `print-color-adjust: exact`.
3. Build and start the production server, then print:
   `"<chrome>" --headless=new --no-pdf-header-footer --virtual-time-budget=15000 --print-to-pdf=exports/slides.pdf http://localhost:<port>/deck/print`
4. Check the pages: WebGL slides may print blank (give them a poster image in print), and
   videos print their poster frame.
5. Keep the print page out of a public static export unless the user wants it there.
