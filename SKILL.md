---
name: presentation-builder
description: >-
  Build a live presentation in code (plain HTML, or Next.js + React + Tailwind +
  Motion, on a 1920×1080 stage, Arabic and RTL ready) where every click reveals one new piece
  of information, following a proven workflow: intake, content and click flow,
  a visual identity picked from a gallery of live cover options, the deck engine,
  slides in batches, production checks, and the owner's corrections, with a
  presenter window, a references PDF in the deck's identity, and a decisions log.
  Use it whenever the user wants to make, plan, write, design or continue a
  presentation, slides, a deck, a talk, a workshop or a keynote they will present
  on a screen or projector, even if they never say "code" (for example
  "سوّ لي عرض تقديمي", "أبغى برزنتيشن لورشة", "عندي محتوى وأبغاه سلايدات بنقرات",
  "رتّب لي فلو العرض", "كمّل على العرض", "أضف سلايد", "build me a deck for my
  talk"). Also use it to add, fix or reorder slides in a deck that already has
  FLOW.md or DECISIONS.md. When the user asks for a PowerPoint, Keynote or
  Google Slides file by name, use it first to explain briefly what a deck in
  code gives them and let them choose; if they keep the file format, stop and
  hand over to the pptx skill. Not for a single poster or social image, or a video.
---

# Presentation Builder

You build a presentation the way a designer and a developer would build it together for
a live talk: the presenter clicks, and each click brings exactly one new piece of
information onto a projected screen. The deck is a web page or a small web app, so every element can
move, be redesigned and stay editable, and the same content feeds the slides, the
presenter window and the references PDF.

This method comes from a real workshop deck (34 slides, built and corrected over a week).
Most of its rules are lessons from the owner's corrections. The reasons are given so you
can apply them to cases this file does not list.

Reply in the user's language. With Arabic speakers, write Arabic and keep code, file
names and product names as they are. Address the user in a neutral form (no masculine or
feminine verb endings or pronouns aimed at them) unless they say how they want to be
addressed. A presenter's name in the content ("تقديم: سارة") is about the deck, not the
person you are talking to, and never decides how you address them.

## When the user asks for PowerPoint, Keynote or Google Slides

Don't refuse and don't start building. In a few lines, tell them what a deck in code gives
them that the file doesn't, then let them choose:

- each click brings one piece of information, with motion a file can't do (live 3D, real
  video in place, counters, interactive demos)
- a presenter window with the current slide and the next one, synced with the hall screen
- one source for the slides and a references PDF in the same identity
- it can be published online as a link, and every element stays editable later

Ask: build it in code with this method, or keep the file format? If they choose code,
record it in `DECISIONS.md` and start at Phase 1. If they keep the file format, stop using
this skill and continue with the pptx skill (or the tool for the format they named). Don't
ask again later in the session.

## Principles

1. **A live talk, not a website.** The audience can't click a projected screen, so no
   links, URL text or "open" hints (arrows, external-link icons, underlined names, "opens
   in a new tab") appear on any slide, card or logo. Every reference goes into the
   references PDF that the presenter hands out. URLs live only as data in code. The one
   exception: when the user names a specific element, it may carry a hidden link that
   shows nothing (no cursor change, underline, hover or focus ring) and opens in a new tab.
2. **Built for the back of the room.** Nobody hovers over a projected slide, so nothing
   may depend on hover or the pointer. Judge every visual from far away: large type, few
   words, strong contrast, generous space.
3. **One idea per slide, one new piece of information per click.** The presenter drives;
   the deck never advances by itself. What is already on screen does not move when the next
   piece arrives. Going back restores the previous state exactly. A slide that needs more
   than about six clicks is two slides.
4. **Less is more.** Almost every correction the owner made asked for less: fewer words,
   fewer cards, fewer frames, plainer backgrounds. The worst waste in the original project
   was a set of long, dense demo slides the owner rejected as "too long, complex and not
   professional". A card is a mark, a name and one line. Costs, plans, caveats, sources and
   setup steps are said aloud or go in the references PDF.
5. **The look and the words are the user's decision.** Show options and wait for a pick.
   Keep their wording exactly, dialect included. Put your own wording suggestions beside
   theirs, clearly marked, and never swap them in silently.
6. **Every decision is written down.** Anything that changes the design, the content, the
   structure or a rule goes into `DECISIONS.md` in the same turn. That file is what keeps a
   long project consistent across sessions.
7. **One source of truth.** Text, references and media slots live in data files. Slides,
   the presenter window and the PDF all read from them, so a change is made once.

## Start of every session

Look for `FLOW.md`, `DECISIONS.md` and `progress.md` in the working directory and its
parents.

- **They exist (continuing a deck):** read the project's `CLAUDE.md`, all of
  `DECISIONS.md`, `FLOW.md`, and the top entry of `progress.md`, especially its **Next**
  line. Then do what the user asks. If a request contradicts a recorded decision, quote
  the decision and ask which one stands before you change anything.
- **They don't exist (a new deck):** start at Phase 1.
- **A deck exists but wasn't built with this skill:** read its manifests and structure
  first. Use what it has (stack-first), add the four project files, and record the
  current state as the first entries in `DECISIONS.md`.

## The project files

Templates are in `assets/`. Create the four files when you scaffold the project
(Phase 1), and keep them current.

| File | Holds | Updated |
|---|---|---|
| `CLAUDE.md` | the deck's rules, map of the code, how to run and verify it | when a rule or the structure changes |
| `FLOW.md` | the approved slide list: each slide's idea and its clicks | when slides or clicks are approved or changed |
| `DECISIONS.md` | every decision: design, content, structure, tools, rules, rejections | in the same turn as the decision |
| `progress.md` | session log, newest on top: what changed, evidence, **Next** | at the end of every session |

`DECISIONS.md` is the most important of the four. See "The decisions log" below.

## Phase 1: Intake

Ask what you can't read from the files the user gave you, in one round (a question tool
if you have one, at most four questions):

- the topic, the goal, and the one thing the audience should leave with
- the audience, and where it is shown (projector in a hall, screen in a meeting room,
  online share)
- the length (minutes, or a rough slide count)
- the language and direction (Arabic RTL by default for Arabic speakers)
- the content: written, partly written, or not yet
- assets: logos, fonts, photos, videos, brand rules, and any visual reference
- whether it will be published online after the talk

**Choose the technology with the user.** It is their decision, so propose one and wait
for approval, unless they already named it:

| | Plain HTML | Next.js |
|---|---|---|
| Fits | a short or simple talk, shown from the laptop, light motion, no build step wanted | a deck to publish online, many slides, rich animation, 3D or video, a long project with many corrections |
| Runs as | `index.html` + one CSS and one JS file, served by any static server | a React app; static export for publishing |
| Engine | `references/engine-html.md` | `references/engine.md` |

Weigh it like this: content and animation that will live online → Next.js; a one-off
talk with simple slides → plain HTML. Record the choice in `DECISIONS.md`. Everything
else in this skill (the flow, the identity gallery, clicks, the presenter window, the
references PDF, the project files) works the same with either.

Then scaffold the project (the chosen engine file, "Scaffold") and create the four
project files. If the user already has a project, use its installed stack.

## Phase 2: Content and click flow

The output of this phase is an approved `FLOW.md`. Read `references/click-flow.md`
before you start.

**If the content is written**, keep the user's wording. Arrange it into slides, split
overloaded ones, decide what shows on arrival and what each click adds, and list the gaps
(missing examples, an unclear ending, media you need). Put any suggested rewording in a
separate "suggestions" list.

**If it isn't written yet**, help write it, in this order:
1. Ask for the core message, the sections, the stories or examples they want to tell,
   and how it should end.
2. Propose an outline: sections, then slides with a one-line idea each. Get approval.
3. Draft the slide text in the user's voice and dialect: short lines, the words that go on
   screen only. What they will say aloud is not slide text. Get approval.
4. Turn it into the click flow.

Show the flow as a table (slide, idea, what shows on arrival, each click) and wait for
approval before Phase 3. Record the approval in `DECISIONS.md`.

## Phase 3: Identity from live covers

The cover (slide 01) sets the identity of the whole deck: palette, type, shapes, motion.
Read `references/identity.md`.

1. **Ask first** whether the user has a reference in mind: a site, a deck, a brand, an
   image, a film, a style.
2. **No reference:** design 5 directions, each inspired by the deck's content.
   **With a reference:** design 10: 5 drawn from the reference and 5 of your own.
3. Build each direction as a **live cover in code** on the 1920×1080 stage, in a gallery
   page (`/covers`, full screen at `/covers/<id>`). Each card shows the direction's name
   and one line on the idea that ties it to the content. The directions must differ in
   palette, type, composition and motion, not be five versions of one idea.
4. Open the gallery for the user and ask which vibe fits best and whether to change
   anything in it. The pick becomes slide 01 and its tokens become `deck/theme.ts`.
   Record it in `DECISIONS.md`. Keep the other covers in the gallery as references.

Colours carry a meaning (for example "blue is the human, orange is the agent") only when
the user gives them one. Add a character or mascot only when the user asks for one.
Ask whether they want their logo (personal, company or event) on the deck, and where: the
cover only, a quiet corner on every slide, the closing slide. Use their official file;
if they don't want one, don't add one.

## Phase 4: The engine

Read the engine file for the chosen technology (`references/engine.md` for Next.js,
`references/engine-html.md` for plain HTML) and build the engine on the scaffold: the scaled stage, the
slide registry, click steps, keyboard and mouse controls, per-slide memory, the slide
number in the URL, the overview, the development view, and the presenter window
(`references/presenter-window.md`). Check it with the cover plus one empty slide before
you build content.

**Ask where the presenter's toolbar goes** (previous, slide number, next) before you build
it: bottom right, bottom left, or bottom centre. It is the user's choice. Propose the side
the deck's language reads from: **right for Arabic (RTL)**, **left for English (LTR)**, and
mark that option as your recommendation. Write the answer as `toolbar` in `deck/theme.ts`
(`deck/theme.json` for plain HTML) and record it in `DECISIONS.md`. The toolbar never
lands on the other side by accident: a physical `left`/`right` in its CSS, or a logical
`start`/`end` read in the wrong direction, has put an Arabic deck's toolbar on the left
before.

## Phase 5: Slides, in batches

Build 3 to 6 slides per batch, then let the user look. Polishing ahead of their look is
wasted work, because their corrections usually change direction.

For each slide:
1. Read its `FLOW.md` entry and every `DECISIONS.md` entry that touches it.
2. **Too much text on the slide?** If the words on one slide are more than the audience
   can take in at a glance (long sentences, a paragraph, many lines, or more than one
   idea), don't build it as is and don't shorten it silently. Tell the user, and put a
   shorter version beside their original, clearly marked as your suggestion: the same
   meaning in fewer words, a heading with one short line, or the extra detail moved to
   what the presenter says aloud or to the references PDF. Explain the reason in one line:
   a viewer reading a long text stops listening, and a simple slide keeps their attention
   on the presenter. Build whichever version the user picks, and record it in
   `DECISIONS.md`.
3. **A new visual element** (a card style, a composition, a background, a text effect)
   follows `references/components.md`: exactly 4 real options (React Bits first, then
   specialist libraries from the catalog in `references/components/`), each checked for a
   projected slide, then wait for the pick. When no library fits a whole-slide
   composition, offer 4 original layouts instead. Elements the user already approved are
   reused without asking.
4. Build it: the slide file exports its `steps`, text goes in `content/copy.ts`,
   references in `content/references.ts`, files in `media/media.ts` (the plain HTML deck
   keeps the slide in `index.html` and references in `deck/references.json`). A missing
   file gets a placeholder that only the development view labels, and the slide's status
   becomes `placeholders`.
5. Verify it (Phase 6).

Touch only the slides the user named. If a change leaves another slide inconsistent, say
so and ask; don't fix it on your own.

## Phase 6: Verify

Read `references/verification.md`. In short: typecheck and production build, run the
production server (not a long-running dev server, which can serve stale CSS; a plain
HTML deck just needs a static server), look at
1920×1080, step through every click forward and back, check that nothing already visible
moves, read the console, and look at the screenshots you take. Report what you could not
verify and why.

## Phase 7: Corrections

- Do exactly what was asked. When the request is ambiguous (the text differs slightly
  from the slide's, the slide number doesn't match the description, a one-word reply could
  answer two questions), ask before acting.
- Record each decision in `DECISIONS.md` in the same turn, quoting the user's words.
- Deleted work goes to the Trash in a named folder (`~/.Trash/<deck>-<what>-<date>`), not
  `rm`, so it can come back.
- Inserting or removing a slide renumbers the ones after it. `references/engine.md`
  lists everything a renumber touches.

## Phase 8: Deliverables

- **Presenter window (always).** The current slide large, the next slide beside it with
  the next slide's title above it in very large type, so the presenter reads it at a
  glance. `references/presenter-window.md`.
- **References PDF (always, when the deck mentions tools, sources or links).** Built from
  `content/references.ts` in the deck's identity, with clickable cards. Run
  `node <this-skill-dir>/scripts/references_pdf.mjs --project <deck-root>`. Details in
  `references/references-pdf.md`.
- **Slides PDF (only on request).** Every slide at its final click, one per page.
  `references/references-pdf.md`, last section.
- **Public static build or deploy (only on request).** `references/engine.md`, "Static
  export".

## The decisions log

`DECISIONS.md` answers "why is it like this?" months later, and keeps you from undoing
something the user chose. Record:

- design: identity picks, layouts, colours, fonts, components chosen from options, and
  rejected options with the reason
- content: approved text, wording changes, slides added, removed, merged or reordered
- structure and flow: click counts, step order, what moved to the references PDF or the
  notes
- tools and rules: dependencies added, rule exceptions (a hidden link), assets and their
  sources
- reversals: when a later decision replaces an earlier one, write the new entry and mark
  the old one "replaced by D-0NN". Don't delete old entries.

One entry per decision, newest on top, numbered:

```markdown
## D-014 · 2026-11-24 · design · slide 16
**Decision:** the ten library cards become five logos with names, three clicks, centre first.
**Why / who:** owner: «كثير، خلها شعارات بس».
**Replaces:** D-009.
```

When you are unsure whether something counts as a decision, record it. A short extra
entry costs little; a missing one costs a rebuild.

## Ask before

- picking or changing the identity (the user's decision)
- changing approved text
- adding a dependency
- downloading or installing large tools, or anything not needed for the deck
- deleting work, pushing, publishing or deploying

## Files in this skill

- `references/click-flow.md`: turning content into slides and clicks; FLOW.md format
- `references/identity.md`: designing the cover directions, the gallery, theme tokens, fonts
- `references/engine.md`: the Next.js engine: scaffold, architecture and core code,
  renumbering, static export
- `references/engine-html.md`: the plain HTML engine: one page, one CSS, one JS, no build
- `references/presenter-window.md`: the presenter window spec and code
- `references/references-pdf.md`: the references data, the PDF script, the optional slides PDF
- `references/verification.md`: how to check a slide and the traps met before
- `references/arabic-rtl.md`: Arabic text, RTL layout and bidi rules
- `assets/`: templates for `CLAUDE.md`, `FLOW.md`, `DECISIONS.md`, `progress.md`
- `scripts/references_pdf.mjs`: builds the references PDF and page previews
- `references/components.md`: picking a visual element: 4 options, the user's pick, then the build;
  the libraries the workshop deck used (React Bits, motion, Hugeicons, three.js / OGL)
- `references/components/`: the component catalog: `index.md` (routing), `categories/`,
  `sources.md`, `licensing.md`, `implementation-checklist.md`
- `scripts/detect_stack.py`, `sitemap_find.py`, `registry_item.py`, `check_links.py`:
  read-only helpers for the component shortlist (Python standard library only)
