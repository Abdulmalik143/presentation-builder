# Visual components: scout 4 options, then build the pick

Every new visual element in a deck (a card style, a background, a text effect, a
composition, a gallery, a 3D piece) is picked by the user from exactly 4 real,
licensed, modifiable options, then adapted to the deck. This file is the workflow. The
catalog behind it is in `references/components/`, and its scripts are in `scripts/`
(paths below are from the skill root).

Elements the user already approved are reused without asking again.

## The libraries the workshop deck used

| Library | Role in a deck | Engine |
|---|---|---|
| **React Bits** (reactbits.dev) | the first stop for backgrounds, text effects, cards and showpieces; copied as source you own, then restyled to the deck's tokens | Next only (React) |
| **motion** (`motion/react`) | click steps, arrivals, timed beats inside a click (`Show`, `useBeats`) | Next; installed at scaffold |
| **Hugeicons** (`@hugeicons/react` + `@hugeicons/core-free-icons`) | the one icon set for the whole deck | Next; installed at scaffold |
| **three.js / OGL** | real 3D or shader backgrounds, only when a slide needs it and the user agrees; load it only on its slide | Next (also works in plain HTML as a module) |

In a plain HTML deck, React Bits and React-only libraries don't apply directly: prefer CSS,
vanilla JS, Web Animations, or a framework-free library (GSAP, OGL, three.js as an ES
module). The catalog's "CSS tier" entries are written for this case.

Prefer what the deck already has. An option built on the installed stack beats one that
adds a competing library; a new dependency is a cost you state, and the user approves it
before it is installed.

## Phase 1: scout and shortlist, then stop

Show exactly 4 options plus your pick, then **stop and wait for the user's pick**, even if
the request says "just pick one", unless the user says to skip the shortlist. In this
phase don't install packages, don't run registry CLIs that write files and don't edit
project files. Reading the project and the web is fine.

### 1. Pin down the brief

From the request, `FLOW.md` and `DECISIONS.md`: what the element is, which slide it lives
on, what the clicks reveal, and the deck's identity (palette, type, radii). On a deck these
are always hard constraints:

- **No link affordances:** no clickable cards or logos, no URL text, no arrows or
  external-link icons, no underlined names, no "opens in a new tab".
- **Nothing depends on hover or the pointer.** Nobody hovers a projected slide. Prefer
  static beauty, an ambient loop, or motion stepped by the presenter's click.
- **Reads from the back of the room** at 1920×1080: large marks, few words, strong
  contrast, generous space.
- **The deck's identity wins** over the library's look.
- **Nothing already on screen moves** when the next click arrives.

If something is missing, state your assumption in one line and continue.

### 2. Read the project (read-only)

Run `python3 <skill>/scripts/detect_stack.py <project-root>`. It prints the framework,
styling, installed animation / 3D / icon libraries, shadcn setup, `dir` and `lang`,
fonts and tokens. Then read the deck's `CLAUDE.md`: its dependency rules come first.

### 3. Route to the catalog

Open `references/components/index.md`, find the request type, and read only that category
file in `references/components/categories/`. Look up a source's license, install route and
dependencies in `references/components/sources.md`. React Bits is usually the first stop,
but always compare it with at least one specialist source for that category.

### 4. Verify live, per candidate

The catalog was verified on 2026-11-22; sites rename, move and re-license things. Before an
option goes on the list, confirm:

- **It exists at that URL.** A 200 proves nothing on client-rendered sites. Use
  `python3 <skill>/scripts/sitemap_find.py <site> <keyword>`, the site's registry, or the repo.
- **What it really needs.** For shadcn registries:
  `python3 <skill>/scripts/registry_item.py <item-url>` (dependencies, size, WebGL,
  reduced-motion, off-screen pause, hard-coded left/right). Otherwise read the source.
- **The license of this item** (Pro tiers, per-item licenses, separately licensed assets):
  rules in `references/components/licensing.md`.
- **The preview.** With a browser tool, look at it yourself. With text fetching only, say
  you checked the code, not the visuals.

Pick options that differ in ways that matter: for example a zero-dependency CSS version, a
motion version, and a WebGL showpiece.

### 5. Filter

Leave out anything paid, non-commercial or unclear (it may go on a "reference only"
line), anything whose look depends on hover or links, and anything that needs a library
competing with an installed one (unless nothing else fits; then say so).

When no library fits a whole-slide composition, offer 4 original layouts instead.

### 6. Present and stop

```markdown
**What I understood:** <one line: element, slide, clicks, identity, stack>

### 1. <Component> (<Source>)
- Preview / code: <direct URL>
- On the slide: <how it reads from afar, what moves, and on which click>
- Needs changing: <deck colours and font, RTL, content, icon set, ...>
- Cost: <deps to add, or "none"; size; WebGL/GPU>
- License: <name, class, notice to keep>

### 2. ... (exactly 4 in total)

**My pick:** option <N>, because <one or two sentences tied to this slide>.
Which one should I build?
```

These URLs are for the user in the chat, never for the slide. Before sending, save the
draft to a scratch file and run `python3 <skill>/scripts/check_links.py <draft-file>`; fix
or drop every `BROKEN` or `NOT-IN-SITEMAP` link, and mark links you couldn't verify.

## Phase 2: build the pick

Read `references/components/implementation-checklist.md` first. In short:

1. Re-check the license; get the code through the source's documented route. Prefer
   source you own over a wrapper package. Ask before adding a dependency.
2. Adapt it: the deck's tokens from the theme file, the installed libraries, Arabic and
   RTL (never split Arabic text by characters), `prefers-reduced-motion`, and performance
   (pause off-screen or off-slide, cap DPR, load heavy WebGL only on its slide). Strip
   anything it brings for links or hover. Tie its motion to the slide's click steps.
3. Keep the license notice and a source link in the file header.
4. Verify it on the real slide (`references/verification.md`): every click forward and
   back, at full size.
5. Record the pick in `DECISIONS.md` (the element, the source, the options it beat) and
   report the source, what you changed, dependencies added, and what you couldn't test.

## No good match

Say so plainly and offer an original build as an explicit option, on what's installed,
held to the same RTL, reduced-motion and projector bar.
