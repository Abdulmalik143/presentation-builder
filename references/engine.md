# The deck engine

The engine is small: a scaled stage, a list of slides, each slide's click steps, and a
player that owns the keys, the URL and the presenter channel. The code below is the core
of the engine that ran the original 34-slide workshop, trimmed to what every deck needs.
Copy it, then adapt names, colours and direction to the deck you are building.

Contents: Scaffold · Layout of the code · Theme tokens · Types · State · Stage · Reveals
(Show, timed beats) · The player · A slide · The registry · Content and media files ·
Controls · Development view · Heavy media · Renumbering · Static export

## Scaffold

New project (Next.js App Router, TypeScript, Tailwind):

```bash
npx create-next-app@latest <deck-name> --ts --tailwind --eslint --app --no-src-dir --import-alias "@/*" --use-npm --yes
cd <deck-name>
npm i motion @hugeicons/react @hugeicons/core-free-icons
```

- Next.js 16 changed APIs and conventions. Before writing routes or config, read the
  relevant guide in `node_modules/next/dist/docs/`, and follow `AGENTS.md` if the
  scaffold wrote one.
- Stack-first: in an existing project use what `package.json` already has (its icon set,
  its animation library). Never add a second library for the same job, a state manager,
  or a test runner.
- Add `three` only when a slide needs real 3D, and only after the user agrees.
- Create `CLAUDE.md`, `FLOW.md`, `DECISIONS.md` and `progress.md` from the templates in
  this skill's `assets/`.

## Layout of the code

```
app/
  layout.tsx                 html lang/dir, the font variable
  deck/page.tsx              the deck (the home page can redirect here)
  deck/presenter/page.tsx    the presenter window (references/presenter-window.md)
  deck/print/page.tsx        optional: every slide at its last click, for the slides PDF
  covers/…                   the identity gallery (references/identity.md)
deck/
  theme.ts                   tokens: colours, font, radius, type scale, easing (no imports)
  types.ts                   SlideDef, StepDef, SlideProps, stepper()
  registry.ts                the slides in order, with number, title, status
  engine/state.ts            reducer, presenter channel messages
  engine/Deck.tsx            the player
  engine/Stage.tsx           the 1920×1080 stage scaled to fit
  kit/Show.tsx, kit/beats.ts reveals and timed beats
  kit/ui.tsx                 SlideTitle, Panel, Chip, PlaceholderTag … (the deck's own parts)
  slides/<Topic>.tsx         one slide per file, named by topic, not by number
  content/copy.ts            every word the audience reads
  content/references.ts      tools, sources and links, per slide (data only)
  media/media.ts             media slots: real file or placeholder
public/deck/…                images, videos, logos
```

Name slide files and ids by topic (`slides/NewHire.tsx`, id `new-hire`), never by
number. In the original deck, files named by number (`S27DataEntry.tsx` showing slide 32)
caused confusion after every insert.

## Theme tokens

`deck/theme.ts` has no imports, so the references PDF script can read it on its own.

```ts
export const THEME = {
  name: "مجسّم",                 // the picked direction
  lang: "ar",
  dir: "rtl",
  colors: {
    bg: "#05080d", surface: "#0a1018", surface2: "#101924",
    text: "#e8eef6", muted: "#8093a6", line: "rgba(165,216,255,0.14)",
    accent: "#ff7a00", accent2: "#a5d8ff",
  },
  font: {
    family: "Thmanyah",
    // local files (paths from the project root) …
    files: [
      { src: "public/fonts/thmanyahsans-Regular.woff2", weight: 400 },
      { src: "public/fonts/thmanyahsans-Bold.woff2", weight: 700 },
      { src: "public/fonts/thmanyahsans-Black.woff2", weight: 900 },
    ],
    // … or a Google Fonts stylesheet: css: "https://fonts.googleapis.com/css2?family=Readex+Pro:wght@400;700&display=swap",
  },
  radius: 24,
  // the presenter's toolbar: the user's pick (SKILL.md, Phase 4). Default proposal:
  // "right" for an Arabic/RTL deck, "left" for an English/LTR deck. "center" is also allowed.
  toolbar: "right",
} as const;

/** Type scale, authored on the 1920×1080 stage. */
export const TYPE = { display: 132, title: 74, h2: 54, h3: 40, body: 34, small: 26, tiny: 20 } as const;
export const EASE = "cubic-bezier(.2,.8,.2,1)";
export const C = THEME.colors;
```

## Types

```ts
// deck/types.ts
import type { ComponentType } from "react";

/** One click-stage. `key` is for code; `label` is what the presenter sees. */
export type StepDef = { key: string; label: string };

export type SlideStatus = "ready" | "pending" | "placeholders";

export type SlideProps = {
  /** current click-stage, 0-based; 0 is what shows when the slide arrives */
  step: number;
  /** development view: placeholder tags visible */
  dev: boolean;
};

export type SlideDef = {
  id: string;
  no: number;
  title: string;
  steps: readonly StepDef[];
  status: SlideStatus;
  Component: ComponentType<SlideProps>;
};

/** Read the step list by key, so adding a click never shifts the conditions by number. */
export function stepper(steps: readonly StepDef[], step: number) {
  const idx = (key: string) => {
    const i = steps.findIndex((s) => s.key === key);
    if (i < 0) throw new Error(`unknown step "${key}"`);
    return i;
  };
  return {
    idx,
    at: (key: string) => step >= idx(key),   // reached (now or behind us)
    is: (key: string) => step === idx(key),  // the current one
    past: (key: string) => step > idx(key),  // behind us
  };
}
```

## State

Each slide remembers its own step, so going back to a slide shows it as it was left.
Only replay rewinds a slide; it also bumps an epoch that remounts the slide so every
animation starts over.

```ts
// deck/engine/state.ts
import type { SlideDef } from "../types";

export type DeckState = { index: number; steps: number[]; epochs: number[] };
export type DeckAction =
  | { type: "next" } | { type: "prev" } | { type: "nextSlide" } | { type: "prevSlide" }
  | { type: "goto"; index: number; step?: number } | { type: "replay" };

const clamp = (v: number, a: number, b: number) => Math.min(b, Math.max(a, v));

export function initDeck(slides: readonly SlideDef[]): DeckState {
  return { index: 0, steps: slides.map(() => 0), epochs: slides.map(() => 0) };
}

export function deckReducer(slides: readonly SlideDef[]) {
  const last = slides.length - 1;
  const total = (i: number) => Math.max(1, slides[i].steps.length);
  return (s: DeckState, a: DeckAction): DeckState => {
    // a hot reload can change the slide list under a live state: pad it
    if (s.steps.length !== slides.length)
      s = { ...s, steps: slides.map((_, k) => s.steps[k] ?? 0), epochs: slides.map((_, k) => s.epochs[k] ?? 0) };
    const i = s.index;
    const setStep = (n: number) => { const steps = s.steps.slice(); steps[i] = clamp(n, 0, total(i) - 1); return { ...s, steps }; };
    switch (a.type) {
      case "next": // within the slide first; after its last step, the same press moves on
        if (s.steps[i] < total(i) - 1) return setStep(s.steps[i] + 1);
        return i < last ? { ...s, index: i + 1 } : s;
      case "prev":
        if (s.steps[i] > 0) return setStep(s.steps[i] - 1);
        return i > 0 ? { ...s, index: i - 1 } : s;
      case "nextSlide": return i < last ? { ...s, index: i + 1 } : s;
      case "prevSlide": return i > 0 ? { ...s, index: i - 1 } : s;
      case "goto": {
        const index = clamp(a.index, 0, last);
        if (a.step === undefined) return { ...s, index };
        const steps = s.steps.slice(); steps[index] = clamp(a.step, 0, total(index) - 1);
        return { ...s, index, steps };
      }
      case "replay": {
        const steps = s.steps.slice(); const epochs = s.epochs.slice();
        steps[i] = 0; epochs[i] += 1;
        return { ...s, steps, epochs };
      }
    }
  };
}

/** Deck <-> presenter window, same browser. */
export const CHANNEL = "deck";
export type DeckMessage =
  | { type: "hello" }
  | { type: "state"; index: number; step: number; epoch: number }
  | { type: "cmd"; cmd: "next" | "prev" | "nextSlide" | "prevSlide" | "replay" }
  | { type: "goto"; index: number };
```

## Stage

Slides are authored in pixels on 1920×1080 and the whole stage is scaled with one CSS
transform. Anything that reads the pointer must divide by the scale.

```tsx
// deck/engine/Stage.tsx
"use client";
import { createContext, useContext, useLayoutEffect, useRef, useState, type ReactNode } from "react";

export const STAGE_W = 1920;
export const STAGE_H = 1080;
const ScaleContext = createContext(1);
/** CSS pixels per authored pixel. */
export const useStageScale = () => useContext(ScaleContext);

export function Stage({ children, dir = "rtl" }: { children: ReactNode; dir?: "rtl" | "ltr" }) {
  const host = useRef<HTMLDivElement>(null);
  const [scale, setScale] = useState(0);
  useLayoutEffect(() => {
    const el = host.current;
    if (!el) return;
    const measure = () => setScale(el.clientWidth / STAGE_W);
    measure();
    const ro = new ResizeObserver(measure);
    ro.observe(el);
    return () => ro.disconnect();
  }, []);
  return (
    <ScaleContext.Provider value={scale || 1}>
      <div ref={host} dir="ltr" className="relative aspect-video w-full overflow-hidden">
        <div
          dir={dir}
          className="absolute left-0 top-0 origin-top-left"
          style={{ width: STAGE_W, height: STAGE_H, transform: `scale(${scale || 0.0001})`, visibility: scale ? "visible" : "hidden" }}
        >
          {children}
        </div>
      </div>
    </ScaleContext.Provider>
  );
}
```

## Reveals

`Show` keeps its children mounted and only changes opacity and transform, so the layout
never jumps when something appears, and going back simply reverses it. This is what keeps
"nothing already visible moves" true.

```tsx
// deck/kit/Show.tsx
"use client";
import type { CSSProperties, ReactNode } from "react";
import { EASE } from "../theme";

type From = "up" | "down" | "start" | "end" | "scale" | "pop" | "fade";
const OFF: Record<From, string> = {
  up: "translateY(28px)", down: "translateY(-28px)",
  start: "translateX(40px)", end: "translateX(-40px)", // RTL: start is the right side; swap for LTR
  scale: "scale(.9)", pop: "scale(.6)", fade: "none",
};

export function Show({ on, from = "up", delay = 0, dur = 600, className = "", style, children, as: Tag = "div" }: {
  on: boolean; from?: From; delay?: number; dur?: number; className?: string; style?: CSSProperties; children?: ReactNode;
  as?: "div" | "span" | "li" | "p";
}) {
  return (
    <Tag
      className={className}
      aria-hidden={on ? undefined : true}
      style={{
        opacity: on ? 1 : 0,
        transform: on ? "none" : OFF[from],
        transition: `opacity ${dur * 0.8}ms ease ${on ? delay : 0}ms, transform ${dur}ms ${from === "pop" ? "cubic-bezier(.3,1.5,.5,1)" : EASE} ${on ? delay : 0}ms`,
        pointerEvents: on ? undefined : "none",
        ...style,
      }}
    >
      {children}
    </Tag>
  );
}
```

Timed beats: several movements after one click, on a timer. Before the owner step there
are no beats, after it all of them, and re-entering the step plays them again (what a
presenter expects from "back").

```ts
// deck/kit/beats.ts
"use client";
import { useEffect, useState } from "react";

export const prefersReducedMotion = () =>
  typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

/** marks: ms from the moment `owner` became the current step. Returns how many beats have fired. */
export function useBeats(step: number, owner: number, marks: readonly number[]) {
  const [n, setN] = useState(0);
  const key = marks.join(",");
  useEffect(() => {
    if (step !== owner) return;
    if (prefersReducedMotion()) { setN(marks.length); return; }
    setN(0);
    const timers = marks.map((ms, i) => window.setTimeout(() => setN(i + 1), ms));
    return () => timers.forEach(clearTimeout);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [step, owner, key]);
  if (step < owner) return 0;
  if (step > owner) return marks.length;
  return n;
}
```

Typing text: reveal Arabic by growing a substring (`text.slice(0, n)`), never by putting
letters in separate spans, so the letters stay joined while typing.

## The player

```tsx
// deck/engine/Deck.tsx (core; add the toolbar, overview and dev HUD described below)
"use client";
import { useEffect, useReducer, useRef, useState } from "react";
import { AnimatePresence, motion } from "motion/react";
import { Stage } from "./Stage";
import { CHANNEL, deckReducer, initDeck, type DeckMessage } from "./state";
import { C } from "../theme";
import type { SlideDef } from "../types";

const pad = (n: number) => String(n).padStart(2, "0");
// RTL deck: left/down go forward. Clickers send PageDown/PageUp. For an LTR deck swap the arrows.
const NEXT = ["ArrowLeft", "ArrowDown", " ", "Enter", "PageDown"];
const PREV = ["ArrowRight", "ArrowUp", "PageUp", "Backspace"];

export function Deck({ slides }: { slides: readonly SlideDef[] }) {
  const [state, dispatch] = useReducer(deckReducer(slides), slides, initDeck);
  const [ready, setReady] = useState(false);
  const [dev, setDev] = useState(false);
  const channel = useRef<BroadcastChannel | null>(null);
  const stateRef = useRef(state);
  const digits = useRef("");
  const slide = slides[state.index];
  const step = state.steps[state.index] ?? 0;

  // the slide in the URL (#07) on load and on hash change
  useEffect(() => {
    const fromHash = () => {
      const i = slides.findIndex((s) => s.no === parseInt(location.hash.slice(1), 10));
      dispatch({ type: "goto", index: i >= 0 ? i : 0 });
    };
    fromHash();
    setReady(true);
    addEventListener("hashchange", fromHash);
    return () => removeEventListener("hashchange", fromHash);
  }, [slides]);
  useEffect(() => {
    if (ready) history.replaceState(null, "", `#${pad(slide.no)}`);
  }, [ready, slide.no]);

  // presenter window: follows the deck and can drive it
  useEffect(() => {
    stateRef.current = state;
  }, [state]);
  useEffect(() => {
    if (typeof BroadcastChannel === "undefined") return;
    const ch = new BroadcastChannel(CHANNEL);
    channel.current = ch;
    ch.onmessage = (e: MessageEvent<DeckMessage>) => {
      const m = e.data;
      if (m.type === "cmd") dispatch({ type: m.cmd });
      else if (m.type === "goto") dispatch({ type: "goto", index: m.index });
      else if (m.type === "hello") {
        const s = stateRef.current;
        ch.postMessage({ type: "state", index: s.index, step: s.steps[s.index], epoch: s.epochs[s.index] } satisfies DeckMessage);
      }
    };
    return () => ch.close();
  }, []);
  useEffect(() => {
    channel.current?.postMessage({ type: "state", index: state.index, step, epoch: state.epochs[state.index] } satisfies DeckMessage);
  }, [state.index, step, state.epochs]);

  // keys
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      if (t && (t.isContentEditable || ["INPUT", "TEXTAREA", "SELECT"].includes(t.tagName))) return;
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      if (/^[0-9]$/.test(e.key)) { digits.current = (digits.current + e.key).slice(-2); return; }
      if (e.key === "Enter" && digits.current) {          // type a number, then Enter: go to that slide
        e.preventDefault();
        const i = slides.findIndex((s) => s.no === parseInt(digits.current, 10));
        digits.current = "";
        if (i >= 0) dispatch({ type: "goto", index: i });
        return;
      }
      digits.current = "";
      if (NEXT.includes(e.key)) { e.preventDefault(); dispatch({ type: e.shiftKey ? "nextSlide" : "next" }); }
      else if (PREV.includes(e.key)) { e.preventDefault(); dispatch({ type: e.shiftKey ? "prevSlide" : "prev" }); }
      else if (e.key === "Home") dispatch({ type: "goto", index: 0 });
      else if (e.key === "End") dispatch({ type: "goto", index: slides.length - 1 });
      else if (e.key.toLowerCase() === "r") dispatch({ type: "replay" });
      else if (e.key.toLowerCase() === "d") setDev((v) => !v);
      else if (e.key.toLowerCase() === "f") document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen?.();
    };
    addEventListener("keydown", onKey);
    return () => removeEventListener("keydown", onKey);
  }, [slides]);

  if (!ready) return <div className="fixed inset-0" style={{ background: C.bg }} />;
  const Comp = slide.Component;
  return (
    <div className="fixed inset-0 flex select-none items-center justify-center overflow-hidden" style={{ background: "#000" }}>
      <div
        className="relative w-[min(100vw,calc(100vh*16/9))]"
        onClick={(e) => {
          // a click on a control or a hidden link inside the slide must not advance the deck
          if ((e.target as HTMLElement).closest("button, a, input, textarea, select, [data-interactive]")) return;
          dispatch({ type: e.shiftKey ? "prev" : "next" });
        }}
        onContextMenu={(e) => { e.preventDefault(); dispatch({ type: "prev" }); }}
      >
        <Stage>
          <div className="absolute inset-0" style={{ background: C.bg }} />
          <AnimatePresence initial={false}>
            <motion.div
              key={`${slide.id}-${state.epochs[state.index]}`}
              className="absolute inset-0"
              initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}
              transition={{ duration: 0.4, ease: "easeOut" }}
            >
              <Comp step={step} dev={dev} />
            </motion.div>
          </AnimatePresence>
        </Stage>
      </div>
    </div>
  );
}
```

## A slide

```tsx
// deck/slides/Checkpoints.tsx
"use client";
import { CHECKS } from "../content/copy";
import { C } from "../theme";
import { Show } from "../kit/Show";
import { useBeats } from "../kit/beats";
import { SlideTitle } from "../kit/ui";
import { stepper, type SlideProps, type StepDef } from "../types";

export const steps: StepDef[] = [
  { key: "points", label: "the six checkpoints on one line" },
  { key: "summary", label: "the takeaway" },
];

export default function Checkpoints({ step }: SlideProps) {
  const s = stepper(steps, step);
  // all six points belong to one idea: one click, six beats
  const n = useBeats(step, s.idx("points"), CHECKS.points.map((_, i) => 200 + i * 380));
  return (
    <div className="absolute inset-0">
      <SlideTitle>{CHECKS.title}</SlideTitle>
      <ol className="absolute inset-x-[150px] top-[300px] flex list-none">
        {CHECKS.points.map((p, i) => (
          <Show as="li" key={p} on={n > i} className="flex-1 text-center text-[30px] font-bold" style={{ color: C.text }}>
            {p}
          </Show>
        ))}
      </ol>
      <Show on={s.at("summary")} from="pop" className="absolute inset-x-[260px] top-[650px] text-center text-[42px] font-black" style={{ color: C.accent }}>
        {CHECKS.result}
      </Show>
    </div>
  );
}
```

The shared heading: one component and one position for every slide's title (top, centred,
same size), so titles never jump between slides. Questions can start centred and large on
arrival and move to the title position on the first click.

## The registry

```ts
// deck/registry.ts — one line per slide, keep this exact shape (the references PDF script reads `no:` and `title:` with a regex)
import type { SlideDef } from "./types";
import Cover, { steps as cover } from "./slides/Cover";
import Question, { steps as question } from "./slides/Question";

export const SLIDES: SlideDef[] = [
  { id: "cover", no: 1, title: "الغلاف", steps: cover, status: "ready", Component: Cover },
  { id: "question", no: 2, title: "السؤال الافتتاحي", steps: question, status: "ready", Component: Question },
];
```

`app/deck/page.tsx` renders `<Deck key={SLIDES.length} slides={SLIDES} />` from a client
component (the key resets the state when slides are added during development).

## Content and media files

- `content/copy.ts`: every word on screen, grouped per slide, `as const`. Slides never
  hard-code text. The user's approved wording lives here; change it only with approval.
- `content/references.ts`: tools, sources and links per slide (shape in
  `references/references-pdf.md`). Slides may show a reference's mark and name; never its URL.
- `media/media.ts`: one entry per image or video slot: `{ id, src?: string, poster?, note }`.
  While `src` is undefined the slide shows its stand-in and the development view labels it
  `PLACEHOLDER · <slot id>`. Replacing a stand-in is then a one-line change.

## Controls

| Input | Action |
|---|---|
| click, Space, ← (RTL), ↓, Enter, PageDown | next click; after the last click, next slide |
| right-click, Shift+click, → (RTL), ↑, PageUp | back |
| Shift + arrows | a whole slide |
| Home / End | first / last slide |
| digits, then Enter | go to that slide |
| R | replay the slide |
| F | full screen |
| D | development view |
| O | overview of all slides |

The presenter's toolbar sits at the bottom, on the side `THEME.toolbar` names (the user's
pick: right, left or centre). Place it with physical CSS so the deck's direction can't
flip it, and unfold it toward the middle of the screen:

```tsx
// deck/engine/Deck.tsx: where the toolbar is placed
const TOOLBAR_POS = {
  right: "right-6",
  left: "left-6",
  center: "left-1/2 -translate-x-1/2",
}[THEME.toolbar];
// <div className={`fixed bottom-6 z-50 ${TOOLBAR_POS}`} dir={THEME.dir}> … </div>
```

It appears when the mouse moves and fades
after about 2.6 s of rest, together with the cursor. At rest it shows only previous, the
slide's number and title, and next; while the pointer is on it, it unfolds the step dots
and the tools (replay, presenter window, overview, development view, full screen). Hover
is fine here because only the presenter uses it. Toolbar buttons call
`onMouseDown={e => e.preventDefault()}` so they never take focus and Space keeps driving
the deck.

## Development view

`D` toggles it, and it is remembered in `localStorage` (wrapped in try/catch). It shows a
HUD with the slide number, the step `n / total` with the step's label, and the slide's
status, and it makes `PlaceholderTag`s visible on every stand-in. The audience never sees
any of it.

## Heavy media

- 3D (three.js): load it with `next/dynamic` and `ssr: false`, render only while its slide
  is shown, and dispose the renderer, geometries and textures on unmount.
- Video: re-encode a copy for the web (H.264 MP4, a few MB) with ffmpeg; never modify the
  user's original. Autoplay muted where the browser needs it, loop when it illustrates, and
  mute every video in the presenter window so only the audience screen carries sound.
- Images: the official file at its real aspect ratio, `object-fit: contain`. Rounded
  corners and `object-cover` crop posters and logos.
- Logos: the official file from the maker's own site or repo, unmodified, with its source
  noted in `references.ts` or a comment. When the brand's terms forbid using a mark, show
  the name on a neutral tile.

## Renumbering

Inserting or removing a slide changes the numbers after it. In the same change:
- `registry.ts`: the `no` of every slide after it (ids are topic names, so they stay)
- `FLOW.md`: the order and numbers
- `content/references.ts`: the `slide` field of affected references
- any code that mentions a slide number (a character's per-slide pose, a comment)
- counts in `README.md` / `CLAUDE.md`
- a `DECISIONS.md` entry, then rebuild the references PDF

## Static export

Only when the user asks to publish the slides (for example on GitHub Pages):

- `next.config.ts`: `output: "export"`, `basePath: "/<repo>"`, `trailingSlash: true`,
  `images: { unoptimized: true }`, `env: { NEXT_PUBLIC_BASE_PATH: basePath }`.
- Next adds the base path to its own bundles and links, not to plain strings, so route every
  `public/` path through a helper: `export const asset = (p: string) => \`${process.env.NEXT_PUBLIC_BASE_PATH ?? ""}${p}\``.
  This includes `<img src>`, `<video src>` and CSS `url()`.
- Slides are addressed by hash (`#07`), so deep links and refresh work on a static host.
- Decide with the user what the public copy leaves out (presenter window, development view,
  the cover gallery, private notes). Keep the private project and the public copy in separate
  repositories, and never push the private one to the public remote.
- Check the export by serving `out/` under the base path and stepping through every slide;
  add touch swipe if people will open it on phones.
