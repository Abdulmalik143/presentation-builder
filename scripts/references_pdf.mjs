#!/usr/bin/env node
/**
 * Builds the audience references PDF in the deck's identity: a cover, then one page of clickable
 * cards per slide that has references (long lists continue on a second page).
 *
 * Reads, from the deck project (Next.js deck):
 *   deck/theme.ts               THEME (colours, font, radius)          no runtime imports
 *   deck/content/references.ts  REFERENCES, REFERENCES_DOC             no runtime imports
 *   deck/registry.ts            slide titles, from lines like `no: 7, title: "…"`
 * or (plain HTML deck): deck/theme.json, deck/references.json ({ doc, items }), and the
 *   data-no / data-title of each <section class="slide"> in index.html
 * Writes (default <project>/exports/references/):
 *   references.html, references.pdf, preview/page-NN.png, assets/ (fonts and logos it used)
 *
 * Usage: node references_pdf.mjs --project <deck-root> [--out <dir>] [--no-pdf] [--no-preview]
 * Needs: the project's own `typescript` package (Next.js deck only), and Chrome / Chromium / Edge for the PDF
 * (set CHROME_PATH if it is somewhere unusual).
 */
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { createRequire } from "node:module";
import { spawnSync } from "node:child_process";

// ---------- arguments ----------
const argv = process.argv.slice(2);
const flag = (name) => argv.includes(`--${name}`);
const opt = (name) => {
  const i = argv.indexOf(`--${name}`);
  return i >= 0 ? argv[i + 1] : undefined;
};
const fail = (msg) => {
  console.error(`references_pdf: ${msg}`);
  process.exit(1);
};

const ROOT = path.resolve(opt("project") ?? process.cwd());
const OUT = path.resolve(ROOT, opt("out") ?? "exports/references");
if (!fs.existsSync(ROOT)) fail(`no folder ${ROOT} (pass --project <deck-root>)`);
const has = (rel) => fs.existsSync(path.join(ROOT, rel));

// ---------- load the deck's data files ----------
let ts;
function typescript() {
  if (ts) return ts;
  try {
    ts = createRequire(path.join(ROOT, "noop.js"))("typescript");
  } catch {
    fail("the project has no `typescript` package (npm i -D typescript)");
  }
  return ts;
}
const readJson = (rel) => {
  try {
    return JSON.parse(fs.readFileSync(path.join(ROOT, rel), "utf8"));
  } catch (e) {
    fail(`cannot read ${rel}: ${e.message}`);
  }
};

function load(rel) {
  const file = path.join(ROOT, rel);
  if (!fs.existsSync(file)) fail(`missing ${rel}`);
  const js = typescript().transpileModule(fs.readFileSync(file, "utf8"), {
    compilerOptions: { module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2020 },
  }).outputText;
  const mod = { exports: {} };
  const req = (p) => {
    throw new Error(`${rel} imports "${p}" at runtime. Keep it data-only (type imports are fine).`);
  };
  try {
    new Function("require", "module", "exports", js)(req, mod, mod.exports);
  } catch (e) {
    fail(e.message);
  }
  return mod.exports;
}

// Next.js deck: deck/theme.ts, deck/content/references.ts, deck/registry.ts
// plain HTML deck: deck/theme.json, deck/references.json, index.html
let THEME, REFS, DOC, TITLES;
if (has("deck/theme.ts")) THEME = load("deck/theme.ts").THEME;
else if (has("deck/theme.json")) THEME = readJson("deck/theme.json");
else fail("no deck/theme.ts or deck/theme.json");
if (!THEME?.colors) fail("the theme must have a `colors` object (see references/engine.md)");

if (has("deck/content/references.ts")) {
  const m = load("deck/content/references.ts");
  REFS = m.REFERENCES ?? [];
  DOC = m.REFERENCES_DOC ?? {};
} else if (has("deck/references.json")) {
  const j = readJson("deck/references.json");
  REFS = j.items ?? [];
  DOC = j.doc ?? {};
} else fail("no deck/content/references.ts or deck/references.json");
if (!Array.isArray(REFS)) fail("the references must be an array");

if (has("deck/registry.ts")) {
  const registry = fs.readFileSync(path.join(ROOT, "deck/registry.ts"), "utf8");
  TITLES = Object.fromEntries([...registry.matchAll(/no:\s*(\d+)\s*,\s*title:\s*(["'`])(.*?)\2/g)].map((m) => [Number(m[1]), m[3]]));
} else if (has("index.html")) {
  const attr = (tag, name) => tag.match(new RegExp(`\\b${name}\\s*=\\s*"([^"]*)"`))?.[1];
  const decode = (s) => s?.replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
  const tags = [...fs.readFileSync(path.join(ROOT, "index.html"), "utf8").matchAll(/<section\b[^>]*\bclass="[^"]*\bslide\b[^"]*"[^>]*>/g)].map((m) => m[0]);
  TITLES = Object.fromEntries(tags.map((t, i) => [Number(attr(t, "data-no") ?? i + 1), decode(attr(t, "data-title")) ?? ""]));
} else TITLES = {};

// public paths ("/deck/logos/x.svg") live under public/ in a Next.js deck; plain HTML paths are from the root
const PUBLIC = has("deck/registry.ts") || has("deck/theme.ts") ? "public" : "";

// ---------- identity ----------
const c = {
  bg: "#0b0d10", surface: "#14181d", surface2: "#1c2128", text: "#f2f4f6", muted: "#9aa4ae",
  line: "rgba(255,255,255,.12)", accent: "#ff7a00", accent2: "#7cc4ff", ...THEME.colors,
};
const dir = DOC.dir ?? THEME.dir ?? "rtl";
const lang = DOC.lang ?? THEME.lang ?? (dir === "rtl" ? "ar" : "en");
const ar = lang.startsWith("ar");
const radius = THEME.radius ?? 22;
const family = THEME.font?.family ?? "system-ui";

fs.mkdirSync(path.join(OUT, "assets"), { recursive: true });
const copyAsset = (src) => {
  const from = path.isAbsolute(src) ? src : path.join(ROOT, src);
  if (!fs.existsSync(from)) {
    console.warn(`references_pdf: missing file ${src}, skipped`);
    return null;
  }
  const name = path.basename(from);
  fs.copyFileSync(from, path.join(OUT, "assets", name));
  return `assets/${name}`;
};
const publicAsset = (p) => (p ? copyAsset(path.join(PUBLIC, p.replace(/^\//, ""))) : null);

let fontCss = "";
if (THEME.font?.files?.length) {
  for (const f of THEME.font.files) {
    const url = copyAsset(f.src);
    if (url) fontCss += `@font-face { font-family: "${family}"; src: url("${url}"); font-weight: ${f.weight ?? 400}; font-style: ${f.style ?? "normal"}; }\n`;
  }
}
const fontLink = THEME.font?.css ? `<link rel="stylesheet" href="${THEME.font.css}">` : "";

// ---------- content ----------
const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const pad = (n) => String(n).padStart(2, "0");
const host = (u) => String(u).replace(/^https?:\/\/(www\.)?/, "").replace(/\/$/, "");
const KIND = {
  ...(ar
    ? { official: "رسمي", community: "مجتمعي", video: "فيديو", article: "مقال", tool: "أداة", course: "دورة" }
    : { official: "Official", community: "Community", video: "Video", article: "Article", tool: "Tool", course: "Course" }),
  ...(DOC.kindLabels ?? {}),
};
const T = {
  slide: ar ? "مراجع السلايد" : "References for slide",
  more: ar ? "(تابع)" : "(continued)",
  general: ar ? "مراجع عامة" : "General references",
  cover: ar ? "المراجع والروابط" : "References and links",
  coverNote: ar ? "كل الأدوات والمصادر اللي ذكرناها، مرتبة حسب السلايد. اضغط على أي بطاقة وتفتح." : "Every tool and source from the talk, by slide. Tap a card to open it.",
  deck: ar ? "العرض كامل" : "The full deck",
};

function card(r) {
  const logo = publicAsset(r.logo);
  const mark = logo ? `<img src="${esc(logo)}" alt="">` : `<span class="letter">${esc((r.name ?? "?").trim()[0] ?? "?")}</span>`;
  const tile = r.tile ? ` style="background:${esc(r.tile)}"` : "";
  const kind = r.kind && KIND[r.kind] ? `<span class="kind">${esc(KIND[r.kind])}</span>` : "";
  return `<a class="card" href="${esc(r.url)}">
    <span class="tile"${tile}>${mark}</span>
    <span class="body">
      <span class="name"><bdi>${esc(r.name)}</bdi>${kind}</span>
      ${r.what ? `<span class="what">${esc(r.what)}</span>` : ""}
      ${r.note ? `<span class="note">${esc(r.note)}</span>` : ""}
      <span class="url" dir="ltr">${esc(host(r.url))}</span>
    </span>
  </a>`;
}

const PER_PAGE = 9;
const groups = new Map();
for (const r of REFS) {
  if (!r?.url || !r?.name) fail(`every reference needs a name and a url (got ${JSON.stringify(r)})`);
  const key = Number.isFinite(r.slide) ? r.slide : Infinity;
  if (!groups.has(key)) groups.set(key, []);
  groups.get(key).push(r);
}
const footer = esc(DOC.footer ?? [DOC.title, DOC.presenter].filter(Boolean).join(" · "));

const pages = [];
const coverLogo = publicAsset(DOC.logo);
pages.push(`<section class="page cover">
  ${coverLogo ? `<img class="logo" src="${esc(coverLogo)}" alt="">` : ""}
  <span class="eyebrow">${esc(DOC.eyebrow ?? T.cover)}</span>
  <h1 class="ctitle">${esc(DOC.title ?? TITLES[1] ?? "")}</h1>
  <p class="csub">${esc(DOC.subtitle ?? T.coverNote)}</p>
  ${DOC.deckUrl ? `<a class="deck" href="${esc(DOC.deckUrl)}"><span>${esc(T.deck)}</span><span class="url" dir="ltr">${esc(host(DOC.deckUrl))}</span></a>` : ""}
  <footer>${esc(DOC.presenter ?? "")}</footer>
</section>`);

for (const key of [...groups.keys()].sort((a, b) => a - b)) {
  const list = groups.get(key);
  for (let i = 0; i < list.length; i += PER_PAGE) {
    const chunk = list.slice(i, i + PER_PAGE);
    const cols = chunk.length <= 4 ? 2 : 3;
    const eyebrow = key === Infinity ? T.general : `${T.slide} ${pad(key)}`;
    const title = key === Infinity ? "" : TITLES[key] ?? "";
    pages.push(`<section class="page links" data-slide="${key === Infinity ? "general" : key}">
    <header><span class="eyebrow">${esc(eyebrow)}${i ? ` ${esc(T.more)}` : ""}</span>${title ? `<h1>${esc(title)}</h1>` : ""}</header>
    <div class="grid c${cols}">${chunk.map(card).join("")}</div>
    <footer>${footer}</footer>
  </section>`);
  }
}

const css = `${fontCss}
@page { size: 1920px 1080px; margin: 0; }
* { box-sizing: border-box; margin: 0; }
html, body { background: ${c.bg}; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: "${family}", system-ui, sans-serif; color: ${c.text}; }
a { color: inherit; text-decoration: none; }
.page { width: 1920px; height: 1080px; position: relative; overflow: hidden; break-after: page; display: flex; flex-direction: column;
  background: radial-gradient(1200px 640px at ${dir === "rtl" ? "88%" : "12%"} -12%, ${c.accent2}1f, transparent 60%),
              radial-gradient(1000px 560px at ${dir === "rtl" ? "0%" : "100%"} 112%, ${c.accent}1a, transparent 60%), ${c.bg}; }
.links { padding: 96px 120px 76px; }
header { margin-bottom: 48px; }
.eyebrow { font-size: 26px; font-weight: 700; color: ${c.accent}; }
h1 { font-size: 64px; font-weight: 900; line-height: 1.2; margin-top: 10px; color: ${c.text}; }
.grid { display: grid; gap: 28px; align-content: start; }
.c2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.c3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.card { display: flex; gap: 26px; align-items: flex-start; padding: 28px 30px; border-radius: ${radius}px; background: ${c.surface}; border: 1.5px solid ${c.line}; }
.tile { flex: none; width: 84px; height: 84px; border-radius: ${Math.round(radius * 0.8)}px; background: ${c.surface2}; display: grid; place-items: center; overflow: hidden; }
.tile img { width: 62%; height: 62%; object-fit: contain; }
.letter { font-size: 40px; font-weight: 900; color: ${c.accent2}; }
.body { display: flex; flex-direction: column; gap: 8px; min-width: 0; flex: 1; }
.name { font-size: 32px; font-weight: 700; display: flex; align-items: center; gap: 14px; flex-wrap: wrap; line-height: 1.25; }
.kind { font-size: 18px; font-weight: 700; padding: 4px 12px; border-radius: 999px; border: 1.5px solid currentColor; color: ${c.accent2}; }
.what { font-size: 24px; color: ${c.muted}; line-height: 1.45; }
.note { font-size: 20px; color: ${c.accent}; line-height: 1.4; }
.url { font: 500 21px/1.3 ui-monospace, "SF Mono", Menlo, monospace; color: ${c.accent2}; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; margin-top: 4px; text-align: ${dir === "rtl" ? "right" : "left"}; }
footer { margin-top: auto; font-size: 20px; color: ${c.muted}; opacity: .7; }
.cover { padding: 140px 160px 80px; }
.cover .logo { height: 72px; align-self: flex-start; margin-bottom: 110px; object-fit: contain; }
.ctitle { font-size: 104px; line-height: 1.15; margin: 16px 0 28px; }
.csub { font-size: 38px; color: ${c.accent2}; font-weight: 500; max-width: 1400px; line-height: 1.4; }
.deck { margin-top: 56px; align-self: flex-start; display: flex; gap: 26px; align-items: baseline; padding: 24px 36px; border-radius: ${radius}px; border: 2px solid ${c.accent}; font-size: 34px; font-weight: 700; }
.deck .url { font-size: 28px; }
`;

const head = `<!doctype html>
<html lang="${lang}" dir="${dir}">
<head>
<meta charset="utf-8">
<title>${esc(DOC.title ?? T.cover)}</title>
${fontLink}
<style>${css}</style>
</head>`;
fs.writeFileSync(path.join(OUT, "references.html"), `${head}\n<body>\n${pages.join("\n")}\n</body>\n</html>\n`);
console.log(`references_pdf: ${pages.length} pages (${REFS.length} references) → ${path.join(OUT, "references.html")}`);

// ---------- print ----------
if (flag("no-pdf") && flag("no-preview")) process.exit(0);

function findChrome() {
  const candidates = [
    process.env.CHROME_PATH,
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
  ].filter(Boolean);
  for (const p of candidates) if (fs.existsSync(p)) return p;
  for (const name of ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge"]) {
    const r = spawnSync("which", [name], { encoding: "utf8" });
    if (r.status === 0 && r.stdout.trim()) return r.stdout.trim();
  }
  return null;
}
const chrome = findChrome();
if (!chrome) fail("no Chrome, Chromium or Edge found (set CHROME_PATH). The HTML is written; open it and print to PDF by hand.");

const profile = fs.mkdtempSync(path.join(os.tmpdir(), "refs-pdf-"));
const run = (args) => {
  const r = spawnSync(chrome, ["--headless=new", "--disable-gpu", `--user-data-dir=${profile}`, ...args], { encoding: "utf8", timeout: 120000 });
  if (r.status !== 0) console.warn(`references_pdf: Chrome exited with ${r.status}: ${(r.stderr || "").split("\n").slice(-3).join(" ")}`);
};
const fileUrl = (p) => `file://${p.split(path.sep).map(encodeURIComponent).join("/")}`;

try {
  if (!flag("no-pdf")) {
    const pdf = path.join(OUT, "references.pdf");
    run(["--no-pdf-header-footer", "--virtual-time-budget=8000", `--print-to-pdf=${pdf}`, fileUrl(path.join(OUT, "references.html"))]);
    if (fs.existsSync(pdf)) console.log(`references_pdf: ${pdf} (${(fs.statSync(pdf).size / 1024).toFixed(0)} KB)`);
    else fail("Chrome did not write the PDF");
  }
  if (!flag("no-preview")) {
    const dirPrev = path.join(OUT, "preview");
    fs.rmSync(dirPrev, { recursive: true, force: true });
    fs.mkdirSync(dirPrev, { recursive: true });
    pages.forEach((p, i) => {
      const tmp = path.join(OUT, `_page-${pad(i)}.html`);
      fs.writeFileSync(tmp, `${head}\n<body>${p}</body></html>`);
      run(["--hide-scrollbars", "--window-size=1920,1080", "--virtual-time-budget=4000", `--screenshot=${path.join(dirPrev, `page-${pad(i)}.png`)}`, fileUrl(tmp)]);
      fs.rmSync(tmp, { force: true });
    });
    console.log(`references_pdf: previews in ${dirPrev}`);
  }
} finally {
  fs.rmSync(profile, { recursive: true, force: true });
}
