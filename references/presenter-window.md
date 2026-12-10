# The presenter window

Open it on the laptop screen while the deck runs on the projector, in the same browser
(the two talk over `BroadcastChannel`). It answers two questions at a glance: "what is
the audience seeing?" and "what comes next?".

## Layout (owner's spec)

```
┌──────────────────────────────────────────────────────────────────────┐
│ 07  عندك موظف جديد!                 [رجوع] [إعادة السلايد] [التالي] │
├─────────────────────────────────────┬────────────────────────────────┤
│ السلايد الحالي        2 / 3         │  08                            │
│ ┌─────────────────────────────────┐ │  Skills: علّم وكيلك            │  ← the next slide's title, very large
│ │                                 │ │  ┌──────────────────────────┐  │
│ │   current slide, at the step    │ │  │ next slide, at step 0    │  │
│ │   the audience sees             │ │  │                          │  │
│ └─────────────────────────────────┘ │  └──────────────────────────┘  │
│ • step labels, current one lit      │                                │
└─────────────────────────────────────┴────────────────────────────────┘
```

- **Current slide** (the larger column; on the right in RTL): the real slide component at
  the audience's step, with `n / total` and the list of step labels, the current one lit.
- **Next slide** (the other column): its number and **its title in very large type**
  (around 56–72 px at a laptop width) above a smaller preview of it at step 0. On the last
  slide, show "نهاية العرض" in its place.
- **Controls:** previous, replay, next, as large buttons; the same keys as the deck.
- No speaker notes in this window unless the user asks for them.
- Before the deck is open, show one line: "افتح العرض على /deck في نفس المتصفح".

## Rules for the previews

- They render the same slide components on the same `Stage`, so what the presenter sees
  is exactly what the room sees, scaled down.
- They are view only: `inert`, `aria-hidden`, `pointer-events: none`.
- They are silent: mute every `video` and `audio` inside them, including ones that start
  later (listen to `loadstart` and `play` in the capture phase), so only the audience screen
  carries sound.
- The current preview is keyed by slide id and the replay epoch, so pressing replay on
  either window restarts both.
- Heavy slides (WebGL, video) still work in the preview; if one slows the laptop down, show
  that slide's poster image in the preview instead and say so to the user.

## Code

```tsx
// app/deck/presenter/page.tsx renders <PresenterWindow /> (a client component)
"use client";
import { useEffect, useRef, useState } from "react";
import { SLIDES } from "@/deck/registry";
import { CHANNEL, type DeckMessage } from "@/deck/engine/state";
import { Stage } from "@/deck/engine/Stage";
import { C } from "@/deck/theme";
import type { SlideDef } from "@/deck/types";

const pad = (n: number) => String(n).padStart(2, "0");

function Preview({ slide, step, epoch = 0 }: { slide: SlideDef; step: number; epoch?: number }) {
  const root = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const el = root.current;
    if (!el) return;
    const mute = (e: Event) => { if (e.target instanceof HTMLMediaElement) e.target.muted = true; };
    el.addEventListener("loadstart", mute, true);
    el.addEventListener("play", mute, true);
    el.querySelectorAll<HTMLMediaElement>("video, audio").forEach((m) => (m.muted = true));
    return () => { el.removeEventListener("loadstart", mute, true); el.removeEventListener("play", mute, true); };
  }, []);
  const Comp = slide.Component;
  return (
    <div ref={root} inert aria-hidden className="pointer-events-none overflow-hidden rounded-xl border border-white/10">
      <Stage>
        <div className="absolute inset-0" style={{ background: C.bg }} />
        <div key={`${slide.id}-${epoch}`} className="absolute inset-0"><Comp step={step} dev={false} /></div>
      </Stage>
    </div>
  );
}

export function PresenterWindow() {
  const [s, setS] = useState<{ index: number; step: number; epoch: number } | null>(null);
  const ch = useRef<BroadcastChannel | null>(null);
  useEffect(() => {
    const c = new BroadcastChannel(CHANNEL);
    ch.current = c;
    c.onmessage = (e: MessageEvent<DeckMessage>) => {
      if (e.data.type === "state") setS({ index: e.data.index, step: e.data.step, epoch: e.data.epoch });
    };
    c.postMessage({ type: "hello" } satisfies DeckMessage);
    return () => c.close();
  }, []);
  const send = (cmd: "next" | "prev" | "replay") => ch.current?.postMessage({ type: "cmd", cmd } satisfies DeckMessage);
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (["ArrowLeft", "ArrowDown", " ", "PageDown"].includes(e.key)) { e.preventDefault(); send("next"); }
      else if (["ArrowRight", "ArrowUp", "PageUp"].includes(e.key)) { e.preventDefault(); send("prev"); }
      else if (e.key.toLowerCase() === "r") send("replay");
    };
    addEventListener("keydown", onKey);
    return () => removeEventListener("keydown", onKey);
  }, []);

  if (!s) return <main className="grid min-h-screen place-items-center text-[20px]" style={{ background: C.bg, color: C.muted }}>افتح العرض على /deck في نفس المتصفح</main>;
  const slide = SLIDES[s.index];
  const next = SLIDES[s.index + 1];
  return (
    <main dir="rtl" className="min-h-screen p-8" style={{ background: C.bg, color: C.text }}>
      <header className="mb-6 flex items-center justify-between gap-6">
        <h1 className="m-0 text-[30px] font-black"><span style={{ color: C.accent }}>{pad(slide.no)}</span> {slide.title}</h1>
        <div className="flex gap-2">
          <button onClick={() => send("prev")} className="rounded-full border border-white/15 px-5 py-3 text-[16px] font-bold">رجوع</button>
          <button onClick={() => send("replay")} className="rounded-full border border-white/15 px-5 py-3 text-[16px] font-bold">إعادة السلايد</button>
          <button onClick={() => send("next")} className="rounded-full px-5 py-3 text-[16px] font-bold" style={{ background: C.accent, color: C.bg }}>التالي</button>
        </div>
      </header>
      <div className="grid grid-cols-[minmax(0,1.35fr)_minmax(0,1fr)] items-start gap-8">
        <section className="min-w-0">
          <p className="mb-3 flex justify-between text-[16px] font-bold" style={{ color: C.muted }}>
            <span>السلايد الحالي</span>
            <bdi dir="ltr">{`${s.step + 1} / ${Math.max(1, slide.steps.length)}`}</bdi>
          </p>
          <Preview slide={slide} step={s.step} epoch={s.epoch} />
          <ol className="mt-5 flex flex-col gap-1.5">
            {slide.steps.map((st, i) => (
              <li key={st.key} className="rounded-xl px-3 py-2 text-[15px]" style={{ background: i === s.step ? `${C.accent}22` : "transparent", color: i === s.step ? C.text : C.muted }}>
                {st.label}
              </li>
            ))}
          </ol>
        </section>
        <section className="min-w-0">
          {next ? (
            <>
              <p className="m-0 text-[22px] font-bold tabular-nums" style={{ color: C.accent2 }}>{pad(next.no)}</p>
              <h2 className="m-0 mb-5 text-[64px] font-black leading-[1.1]">{next.title}</h2>
              <Preview key={next.id} slide={next} step={0} />
            </>
          ) : (
            <h2 className="m-0 text-[64px] font-black" style={{ color: C.muted }}>نهاية العرض</h2>
          )}
        </section>
      </div>
    </main>
  );
}
```

Check it with the deck open in one window and this page in another: press next in each
and confirm both follow, that replay restarts both, and that no sound comes from the
presenter window.
