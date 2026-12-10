# Content and click flow

How to turn content into slides and clicks, and how to write `FLOW.md`.

## What a click is for

A click is the presenter saying "now this". Each click adds one piece of information the
presenter is about to talk about. Step 0 is what the audience sees when the slide
arrives. The number of clicks follows from what the presenter will say, not from how
much fits on the slide.

Good reasons for a click:
- the next point the presenter will talk about
- the answer after a question
- the other side of a comparison
- the next stage of a process
- the conclusion or takeaway after the evidence

Bad reasons for a click:
- revealing decoration (a background, a frame, an icon on its own)
- splitting one sentence into pieces
- making the slide look busier or more "animated"

When several movements belong to one idea (a row of logos arriving, a line drawing
itself, a list of four short items read as one), they play together after one click,
one after another on a timer (timed beats in `references/engine.md`).

## Common slide patterns

| Pattern | Arrival (step 0) | Clicks |
|---|---|---|
| Question to the room | the question alone, large, in the centre | 1: the question moves up to the title position and the answer or points arrive |
| Comparison | the title and both column names (and their examples) | 1: the first side's explanation (right side first in RTL) · 2: the other side · 3: the conclusion |
| List of points | the title | one point per click, or all points in one click with timed beats when they form one idea |
| Process or workflow | the title and an empty rail | one stage per click; the rail fills as stages arrive |
| Tool or reference | the title | one card per click: the official mark, the name, one line |
| Reveal | the build-up (a silhouette, a hidden word, a blurred image) | 1: the reveal |
| Media | the title and the frame | 1: the video plays (loops; sound only on the audience screen) |
| Cover / section opener | the full composition | none, or one click for the subtitle |

A slide with more than about six clicks is two slides. A slide whose clicks tell two
stories is two slides.

## What doesn't go on the screen

- prices, plans, availability, caveats, version numbers: said aloud, or in the references PDF
- setup steps and commands: said aloud, or in the references PDF
- sources and credits: in the references PDF (and in a code comment)
- URLs: nowhere on screen (see the principles in SKILL.md)
- anything the presenter will say in full: the slide carries the keyword, the voice
  carries the sentence

## Writing the words that go on screen

- Use the user's words and dialect. Don't correct their style into formal language.
- A title of a few words. A sub-title only when the title alone is ambiguous.
- Body lines short enough to read in one glance from the back; about four lines of body
  text on screen at once is a lot.
- Product and concept names stay in their original language and script.
- A quote or the character's line in the user's exact words.

When the user writes the content themselves, put your suggestions in a separate list
("اقتراحات على الصياغة") and let them choose.

## FLOW.md

One section per slide. Keep it the approved plan: when a slide changes, update its
section and add the decision to `DECISIONS.md`.

```markdown
## 07 · عندك موظف جديد!
**Idea:** the agent is a new hire who needs to learn how you work.
**Arrival:** a dark silhouette in the centre, no title.
**Clicks:**
1. The silhouette turns into the character (reveal).
2. The character waves and says «أنا مالك، موظفكم الجديد».
**Media:** character sprites (have them).
**References:** none.
**Status:** approved 2026-11-22
```

Show the whole flow to the user as a table before Phase 3:

| # | Slide | Idea | Arrival | Clicks |
|---|---|---|---|---|
| 01 | الغلاف | … | the cover | none |
| 02 | السؤال الافتتاحي | … | the question alone | 1 |
| 03 | Chatbot vs Agent | … | the two names and their examples | 3 |

Wait for approval, and record it in `DECISIONS.md`.

## When the user changes the flow later

- Adding or removing a click: update the slide's `steps` and its `FLOW.md` section in the
  same change.
- Inserting or removing a slide: follow "Renumbering" in `references/engine.md`.
- Splitting a slide: both halves get their own section; the decision says which content
  went where.
