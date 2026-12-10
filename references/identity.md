# Identity from live covers

The cover is slide 01 and the identity of the whole deck. The user picks it from a
gallery of live covers built in code, because a palette described in words looks very
different from the same palette moving on a 1920×1080 stage.

## Step 1: ask about a reference

Before designing anything, ask whether the user has something in mind: a website, a
deck, a brand, a photo, a film, an artist, a style name. Ask for a link, a screenshot or
a file if they have one. If they share an image or a page, look at it yourself and name
what you take from it (palette, type, density, shapes, motion) before designing.

- **No reference:** 5 directions, each inspired by the deck's content.
- **With a reference:** 10 directions: 5 drawn from the reference (each takes a different
  aspect of it: its palette, its type, its composition, its motion, its mood) and 5 of
  your own.

## Step 2: design the directions

Each direction is one idea that connects the look to what the talk is about. Write it as
a name and one line, then build it. Examples from the original workshop (a talk on AI in
creative fields, where the mind has the idea and the agent executes it):

| Name | Idea in one line |
|---|---|
| مجسّم | the title is a 3D object; the camera turns around it and the agent measures it |
| خط الزمن | the words are clips on a timeline; the agent snaps them and cuts at every edge |
| عدسة | the mind aims, the agent focuses on the word and blurs the rest |
| محرّر | the mind writes the first line, the agent suggests the rest in an editor |
| طبعة | two inks; where they overlap, a third colour is born: the work |

What a direction fixes:
- palette: background, surfaces, text, one or two accents
- type: the font family, the weights in use, the title size and letter treatment
- shapes: radii, line weights, surfaces (flat, outlined, glass…)
- motion: how things arrive (fade, rise, draw, type, scale) and the easing
- one signature element the slides can reuse (a grid, a glow, a frame, a texture)

Make the directions really different from each other. Vary at least: dark and light
grounds, a typographic cover and an illustrative one, quiet motion and bold motion.

Every cover must:
- show the deck's real title (and subtitle and presenter, if the user gave them), readable
  from the back of the room
- look finished without the pointer: ambient motion or a short intro, never hover-only
- respect `prefers-reduced-motion` with a still frame
- keep Arabic letters joined (animate words or lines, never single Arabic letters)

## Step 3: the gallery

Build it in the deck project, so the chosen cover moves into the deck without rework.
For a plain HTML deck: one file per cover (`covers/<id>.html`, drawn on the same
1920×1080 stage as the deck) and `covers/index.html`, a grid of scaled iframes with the
name and idea under each; the layout below is the Next.js version.

```
covers/
  registry.ts          // [{ id, name, idea, source: "content" | "reference" | "claude", Component }]
  <id>/<Name>.tsx      // one folder per direction, drawn on the 1920×1080 Stage
app/covers/page.tsx         // the grid: live thumbnail, name, idea, source badge
app/covers/[id]/page.tsx    // full screen; ←/→ next/previous (RTL), R replay, F full screen, Esc back
```

- Thumbnails render the same component on a smaller `Stage` (see `references/engine.md`).
  Pause heavy WebGL thumbnails until they are visible or hovered; the full-screen view
  plays them.
- Group the cards by source ("من المرجع" / "من المحتوى" / "من Claude") so the user can see
  which came from their reference.
- In Next.js 16, `params` in `app/covers/[id]/page.tsx` is a Promise:
  `export default async function Page({ params }: PageProps<"/covers/[id]">) { const { id } = await params; … }`.
  Add `generateStaticParams` if the deck will be exported statically.

Then run the production build, open `/covers` in the browser for the user (and take a
screenshot of the grid and of each cover full screen to check them yourself), and ask:
"Which direction fits the vibe best? Should I change anything in it before we carry it
through the slides?"

## Step 4: carry the pick through the deck

1. The picked cover becomes `deck/slides/S01Cover.tsx` (adapt it to the deck's slide
   props; the gallery copy stays untouched).
2. Write its tokens into `deck/theme.ts` (the shape the references PDF script expects is in
   `references/engine.md`, "Theme tokens").
3. Record in `DECISIONS.md`: the picked direction, any changes the user asked for, the
   directions shown, and anything the user said about the ones they didn't pick.
4. Keep the other covers in the gallery as references. Delete them only if the user asks.

When the user later asks for a radical change of look, treat it as a new decision: ask
what should change, show options, record it.

## Fonts

- Use the user's brand font if they have one (local files through `next/font/local`;
  keep the licence file next to the fonts).
- Otherwise offer Arabic families with a full range of weights, loaded through
  `next/font/google`, for example IBM Plex Sans Arabic, Readex Pro, Alexandria, Cairo,
  Tajawal, Almarai, Noto Kufi Arabic, El Messiri. Check that the weights you need exist.
- One family for the whole deck is usually enough; a second (display or mono) only with a
  clear job. A special font for one element (for example a pixel font for a character's
  speech bubbles) is a design decision: show the user candidates rendered on the real
  text, and record the pick.
- Check that the font has the glyphs you need: Arabic, Latin, digits in both forms, and
  punctuation such as «» and ؟.

## Colours, characters and logos

- Logo: ask whether the user wants a logo on the deck (their own, their company's, the
  event's) and where: the cover only, a small mark in a quiet corner of every slide, the
  closing slide. Use the official file as given (SVG preferred; a white or single-colour
  version for dark grounds if they have one), never redrawn or recoloured without asking.
  Put it on the covers you build so they judge it in context, and record the decision. No
  logo unless they want one.
- Colour meanings (for example "blue is the person, orange is the AI") are optional. Use
  them only when the user defines them, then apply them everywhere and record them.
- A character or mascot only when the user asks for one. If they do, design its states
  (idle, talk, react) and where it appears, and record them.
