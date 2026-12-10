# The plain HTML engine

For a deck the user wants without a build step: one page with every slide, one CSS file,
one JS file. It keeps everything that matters in the Next.js engine (the scaled
1920×1080 stage, one piece of information per click, per-slide memory, the slide number
in the URL, replay, the development view, the presenter window), with plain markup.

Serve the folder over http, never open it as `file://`: the browser blocks `fetch` and
the presenter channel on `file://`.

```bash
python3 -m http.server 8000     # then http://localhost:8000/#01 and /presenter.html
```

## Layout of the files

```
index.html            every slide, as <section class="slide"> inside #stage
presenter.html        the presenter window
deck/deck.css         tokens (CSS variables), stage, reveals, shared parts
deck/deck.js          the engine
deck/theme.json       identity tokens: the same shape as THEME in engine.md (the references PDF reads it),
                      including "toolbar": "right" | "left" | "center" (the user's pick, SKILL.md Phase 4)
deck/references.json  { "doc": { … }, "items": [ … ] }: the same fields as references-pdf.md
assets/               fonts, logos, images, videos
covers/               the identity gallery (index.html + one <id>.html per direction)
```

## How a slide declares its clicks

- Everything without `data-step` shows when the slide arrives.
- `data-step="N"` shows from click N on (1 is the first click). The slide's click count
  is the highest `data-step`.
- `data-delay="400"` delays an element after its click: several elements with the same
  step and growing delays are timed beats (one click, several movements).
- `data-from="up|start|end|pop|fade"` picks the entrance (`start` is the right side in RTL).
- `data-steps="arrival|first point|takeaway"` on the section names each stage for the
  presenter window (one label per stage, arrival first).
- `<video data-play-step="1">` plays from that click on and pauses when the slide is left.

```html
<section class="slide" data-no="4" data-title="ليش لازم نتأكد" data-steps="السؤال|ثلاث نقاط|الخلاصة">
  <h1 class="title">ليش لازم نرجع ونتأكد؟</h1>
  <ul class="points">
    <li data-step="1">لأن الوكيل يفترض</li>
    <li data-step="1" data-delay="400">لأن السياق يضيع</li>
    <li data-step="1" data-delay="800">لأن قرارك أنت</li>
  </ul>
  <p class="takeaway" data-step="2" data-from="pop">اسأل قبل ما ينفّذ</p>
</section>
```

## index.html

```html
<!doctype html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>عنوان العرض</title>
  <link rel="stylesheet" href="deck/deck.css">
</head>
<body>
  <main id="stage">
    <section class="slide" data-no="1" data-title="الغلاف"><!-- the picked cover --></section>
    <section class="slide" data-no="2" data-title="…" data-steps="…|…"><!-- … --></section>
  </main>
  <div id="hud" aria-hidden="true"></div>
  <script src="deck/deck.js" defer></script>
</body>
</html>
```

## deck/deck.css (core)

```css
:root {
  --bg: #0b0d10; --surface: #14181d; --surface2: #1c2128; --text: #f2f4f6; --muted: #9aa4ae;
  --line: rgba(255, 255, 255, .12); --accent: #ff7a00; --accent2: #7cc4ff;
  --radius: 24px; --ease: cubic-bezier(.2, .8, .2, 1); --font: system-ui, sans-serif;
}
/* @font-face rules for the deck's font go here (files in assets/fonts/) */
* { box-sizing: border-box; }
html, body { margin: 0; height: 100%; overflow: hidden; background: #000; user-select: none; }
#stage {
  position: absolute; left: 50%; top: 50%; width: 1920px; height: 1080px; overflow: hidden;
  transform-origin: center; background: var(--bg); color: var(--text); font-family: var(--font);
}
.slide { position: absolute; inset: 0; opacity: 0; visibility: hidden; transition: opacity .4s ease, visibility 0s linear .4s; }
.slide.current { opacity: 1; visibility: visible; transition: opacity .4s ease; }

/* reveals: hidden until their click, never removed from the layout, so nothing visible moves */
[data-step] { opacity: 0; transform: translateY(28px); transition: opacity .48s ease, transform .6s var(--ease); }
[data-from="start"] { transform: translateX(40px); }   /* RTL: start is the right side */
[data-from="end"] { transform: translateX(-40px); }
[data-from="pop"] { transform: scale(.6); transition-timing-function: ease, cubic-bezier(.3, 1.5, .5, 1); }
[data-from="fade"] { transform: none; }
[data-step].on { opacity: 1; transform: none; }

/* the shared heading: same place and size on every slide */
.title { position: absolute; inset-inline: 110px; top: 64px; margin: 0; text-align: center; font-size: 74px; font-weight: 900; line-height: 1.12; }

/* development view (D) */
.placeholder-tag, #hud { display: none; }
body.dev .placeholder-tag {
  display: inline-block; position: absolute; top: 14px; left: 14px; z-index: 70; padding: 6px 12px; border-radius: 8px;
  background: repeating-linear-gradient(135deg, #ffd60a 0 10px, #ffbf00 10px 20px); color: #1a1400; font: 700 18px ui-monospace, monospace;
}
body.dev #hud {
  display: block; position: fixed; top: 16px; left: 16px; z-index: 90; padding: 10px 14px; border-radius: 14px;
  background: rgba(0, 0, 0, .8); color: #e8eef6; font: 600 14px ui-monospace, monospace;
}
@media (prefers-reduced-motion: reduce) { .slide, [data-step] { transition: none !important; } }
```

## deck/deck.js

```js
// The plain HTML deck engine. Serve over http (python3 -m http.server), not file://.
(() => {
  const W = 1920, H = 1080;
  const rtl = document.documentElement.dir === "rtl";
  const NEXT = [rtl ? "ArrowLeft" : "ArrowRight", "ArrowDown", " ", "Enter", "PageDown"]; // clickers send PageDown/PageUp
  const PREV = [rtl ? "ArrowRight" : "ArrowLeft", "ArrowUp", "PageUp", "Backspace"];
  const preview = new URLSearchParams(location.search).get("preview"); // "current" | "next" | null
  const stage = document.getElementById("stage");
  const hud = document.getElementById("hud");
  const slides = [...stage.querySelectorAll(":scope > .slide")];
  slides.forEach((s, i) => (s.dataset.no ||= String(i + 1)));
  const pad = (n) => String(n).padStart(2, "0");
  const total = (s) => 1 + Math.max(0, ...[...s.querySelectorAll("[data-step]")].map((e) => +e.dataset.step || 0));
  const labels = (s) => (s.dataset.steps || "").split("|").filter(Boolean);
  const state = { index: 0, steps: slides.map(() => 0) };
  const ch = "BroadcastChannel" in window ? new BroadcastChannel("deck") : null;

  // identity: theme.json → CSS variables (one source for the deck and the references PDF)
  fetch("deck/theme.json")
    .then((r) => (r.ok ? r.json() : null))
    .then((t) => {
      if (!t) return;
      const root = document.documentElement.style;
      for (const [k, v] of Object.entries(t.colors || {})) root.setProperty(`--${k}`, v);
      if (t.radius) root.setProperty("--radius", `${t.radius}px`);
      if (t.font?.family) root.setProperty("--font", `"${t.font.family}", system-ui, sans-serif`);
    })
    .catch(() => {});

  // the stage keeps 1920×1080 and scales to fit the window
  const fit = () => (stage.style.transform = `translate(-50%, -50%) scale(${Math.min(innerWidth / W, innerHeight / H)})`);
  addEventListener("resize", fit);
  fit();

  const info = (i) => slides[i] && { no: +slides[i].dataset.no, title: slides[i].dataset.title || "", total: total(slides[i]), labels: labels(slides[i]) };
  const post = () => ch?.postMessage({ type: "state", index: state.index, step: state.steps[state.index], cur: info(state.index), next: info(state.index + 1) });

  function render() {
    slides.forEach((s, i) => {
      const cur = i === state.index;
      s.classList.toggle("current", cur);
      s.querySelectorAll("[data-step]").forEach((el) => {
        const on = (+el.dataset.step || 0) <= state.steps[i];
        el.classList.toggle("on", on);
        el.style.transitionDelay = on && cur ? `${el.dataset.delay || 0}ms` : "0ms";
      });
      s.querySelectorAll("video").forEach((v) => {
        if (preview) v.muted = true; // only the audience screen carries sound
        cur && +(v.dataset.playStep || 0) <= state.steps[i] ? v.play().catch(() => {}) : v.pause();
      });
    });
    const s = slides[state.index];
    const step = state.steps[state.index];
    if (hud) hud.textContent = `S${pad(s.dataset.no)} · ${step + 1}/${total(s)} · ${labels(s)[step] || ""}`;
    if (!preview) {
      history.replaceState(null, "", `#${pad(s.dataset.no)}`);
      post();
    }
  }

  function goto(i, step) {
    state.index = Math.max(0, Math.min(slides.length - 1, i));
    if (step != null) state.steps[state.index] = Math.max(0, Math.min(total(slides[state.index]) - 1, step));
    render();
  }

  function act(a) {
    const i = state.index, last = slides.length - 1, t = total(slides[i]);
    if (a === "next") { if (state.steps[i] < t - 1) state.steps[i]++; else if (i < last) state.index++; }
    else if (a === "prev") { if (state.steps[i] > 0) state.steps[i]--; else if (i > 0) state.index--; }
    else if (a === "nextSlide") state.index = Math.min(last, i + 1);
    else if (a === "prevSlide") state.index = Math.max(0, i - 1);
    else if (a === "replay") {
      state.steps[i] = 0;
      render();
      slides[i].getAnimations({ subtree: true }).filter((an) => an instanceof CSSAnimation).forEach((an) => { an.cancel(); an.play(); });
      return;
    }
    render();
  }

  if (preview) {
    // inside the presenter window: follow the deck, take no input
    document.body.classList.add("preview");
    ch?.addEventListener("message", (e) => {
      if (e.data?.type !== "state") return;
      preview === "next" ? goto(e.data.index + 1, 0) : goto(e.data.index, e.data.step);
    });
    ch?.postMessage({ type: "hello" });
    render();
    return;
  }

  const fromHash = () => {
    const k = slides.findIndex((s) => +s.dataset.no === parseInt(location.hash.slice(1), 10));
    goto(k >= 0 ? k : 0);
  };
  addEventListener("hashchange", fromHash);
  fromHash();

  ch?.addEventListener("message", (e) => {
    const m = e.data;
    if (m?.type === "hello") post();
    else if (m?.type === "cmd") act(m.cmd);
    else if (m?.type === "goto") goto(m.index);
  });

  let digits = "";
  addEventListener("keydown", (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey || e.target.closest?.("input, textarea, select, [contenteditable]")) return;
    const k = e.key;
    if (/^[0-9]$/.test(k)) { digits = (digits + k).slice(-2); return; }
    if (k === "Enter" && digits) {           // type a number, then Enter: go to that slide
      e.preventDefault();
      const i = slides.findIndex((s) => +s.dataset.no === +digits);
      digits = "";
      if (i >= 0) goto(i);
      return;
    }
    digits = "";
    if (NEXT.includes(k)) { e.preventDefault(); act(e.shiftKey ? "nextSlide" : "next"); }
    else if (PREV.includes(k)) { e.preventDefault(); act(e.shiftKey ? "prevSlide" : "prev"); }
    else if (k === "Home") goto(0);
    else if (k === "End") goto(slides.length - 1);
    else if (k.toLowerCase() === "r") act("replay");
    else if (k.toLowerCase() === "d") document.body.classList.toggle("dev");
    else if (k.toLowerCase() === "f") document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen?.();
  });
  addEventListener("click", (e) => {
    if (e.target.closest("a, button, input, textarea, select, [data-interactive]")) return; // a hidden link must not advance
    act(e.shiftKey ? "prev" : "next");
  });
  addEventListener("contextmenu", (e) => { e.preventDefault(); act("prev"); });
})();
```

Elements that arrive with the slide (no `data-step`) appear with the slide's fade. To give
the arrival its own motion (a title that draws, a cover intro), use a CSS animation on a
class inside `.slide.current`; replay restarts it.

## presenter.html

The same spec as `presenter-window.md`: the current slide large, the next slide beside it
with its title in very large type. The previews are the deck itself in iframes
(`?preview=current` and `?preview=next`), which follow the deck on their own and stay
silent.

```html
<!doctype html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <title>نافذة المقدّم</title>
  <link rel="stylesheet" href="deck/deck.css">
  <style>
    html, body { overflow: auto; background: var(--bg); color: var(--text); font-family: var(--font); }
    main { padding: 32px; }
    header { display: flex; justify-content: space-between; align-items: center; gap: 24px; margin-bottom: 24px; }
    header h1 { margin: 0; font-size: 30px; font-weight: 900; }
    #no { color: var(--accent); }
    button { font: 700 16px var(--font); padding: 12px 20px; border-radius: 999px; border: 1px solid var(--line); background: transparent; color: var(--text); cursor: pointer; }
    button.primary { background: var(--accent); color: var(--bg); border-color: var(--accent); }
    .cols { display: grid; grid-template-columns: minmax(0, 1.35fr) minmax(0, 1fr); gap: 32px; align-items: start; }
    .frame { width: 100%; aspect-ratio: 16 / 9; border: 1px solid var(--line); border-radius: 12px; overflow: hidden; pointer-events: none; }
    .frame iframe { width: 100%; height: 100%; border: 0; }
    .meta { display: flex; justify-content: space-between; color: var(--muted); font-weight: 700; margin-bottom: 12px; }
    #next-no { margin: 0; color: var(--accent2); font-size: 22px; font-weight: 700; }
    #next-title { margin: 0 0 20px; font-size: 64px; font-weight: 900; line-height: 1.1; }
    ol { list-style: none; padding: 0; margin: 20px 0 0; display: grid; gap: 6px; }
    li { padding: 8px 12px; border-radius: 12px; color: var(--muted); }
    li.now { background: color-mix(in srgb, var(--accent) 14%, transparent); color: var(--text); }
  </style>
</head>
<body>
  <main>
    <header>
      <h1><span id="no">--</span> <span id="title">افتح العرض في نفس المتصفح</span></h1>
      <div><button data-cmd="prev">رجوع</button> <button data-cmd="replay">إعادة السلايد</button> <button class="primary" data-cmd="next">التالي</button></div>
    </header>
    <div class="cols">
      <section>
        <div class="meta"><span>السلايد الحالي</span><bdi dir="ltr" id="count"></bdi></div>
        <div class="frame"><iframe src="index.html?preview=current" tabindex="-1" title="السلايد الحالي"></iframe></div>
        <ol id="labels"></ol>
      </section>
      <section id="next">
        <p id="next-no"></p>
        <h2 id="next-title"></h2>
        <div class="frame"><iframe src="index.html?preview=next" tabindex="-1" title="السلايد التالي"></iframe></div>
      </section>
    </div>
  </main>
  <script>
    // the same identity as the deck
    fetch("deck/theme.json").then((r) => (r.ok ? r.json() : null)).then((t) => {
      if (!t) return;
      for (const [k, v] of Object.entries(t.colors || {})) document.documentElement.style.setProperty(`--${k}`, v);
      if (t.font?.family) document.documentElement.style.setProperty("--font", `"${t.font.family}", system-ui, sans-serif`);
    }).catch(() => {});
    const ch = new BroadcastChannel("deck");
    const $ = (id) => document.getElementById(id);
    const pad = (n) => String(n).padStart(2, "0");
    const send = (cmd) => ch.postMessage({ type: "cmd", cmd });
    ch.onmessage = (e) => {
      const m = e.data;
      if (m?.type !== "state") return;
      $("no").textContent = pad(m.cur.no);
      $("title").textContent = m.cur.title;
      $("count").textContent = `${m.step + 1} / ${m.cur.total}`;
      $("labels").replaceChildren(...m.cur.labels.map((l, i) => Object.assign(document.createElement("li"), { textContent: l, className: i === m.step ? "now" : "" })));
      $("next-no").textContent = m.next ? pad(m.next.no) : "";
      $("next-title").textContent = m.next ? m.next.title : "نهاية العرض";
      document.querySelector("#next .frame").style.display = m.next ? "" : "none";
    };
    document.querySelectorAll("button[data-cmd]").forEach((b) => (b.onclick = () => send(b.dataset.cmd)));
    addEventListener("keydown", (e) => {
      if (["ArrowLeft", "ArrowDown", " ", "PageDown"].includes(e.key)) { e.preventDefault(); send("next"); }
      else if (["ArrowRight", "ArrowUp", "PageUp"].includes(e.key)) { e.preventDefault(); send("prev"); }
      else if (e.key.toLowerCase() === "r") send("replay");
    });
    ch.postMessage({ type: "hello" });
  </script>
</body>
</html>
```

## References and theme data

- `deck/theme.json`: `{ "name", "lang", "dir", "colors": { bg, surface, surface2, text, muted, line, accent, accent2 }, "font": { "family", "files": [{ "src": "assets/fonts/…woff2", "weight": 400 }] or "css": "<Google Fonts URL>" }, "radius" }`.
- `deck/references.json`: `{ "doc": { title, presenter, logo, deckUrl, … }, "items": [ { id, slide, name, url, kind, what, note, logo, tile } ] }`.
  Logo paths are relative to the project root (`assets/logos/x.svg`).
- The references PDF script reads these two files and the slide titles from `index.html`
  (`data-no` and `data-title` on each `.slide`):
  `node <skill-dir>/scripts/references_pdf.mjs --project <deck-root>`.

## Publishing

The folder is already a static site: upload it as is (GitHub Pages, Netlify, any host). All
paths are relative, so it works under a sub-path. Decide with the user whether
`presenter.html` and `covers/` go with it.
