# Presentation Builder

**[العربية](#العربية) · [English](#english)**

---

<div dir="rtl">

## العربية

مهارة (Skill) لـ Claude Code تبني عرضًا تقديميًا حيًّا بالكود، يعمل في المتصفح على مسرح 1920×1080 وجاهز للعربية واتجاه RTL. يكون العرض HTML عاديًا أو Next.js + React + Tailwind + Motion. كل نقرة تُظهر معلومة جديدة واحدة على الشاشة.

### ماذا تقدّم

- **نقرة = معلومة واحدة:** المقدّم يتحكم، والعرض لا يتقدّم وحده، والرجوع يعيد الحالة السابقة بالضبط.
- **هوية بصرية تختارها أنت:** معرض أغلفة حيّة تختار منه، بدل قالب جاهز.
- **نافذة للمقدّم:** فيها السلايد الحالي والتالي، ومتزامنة مع شاشة القاعة.
- **ملف PDF للمراجع:** بنفس هوية العرض، يُوزَّع على الحضور، فلا تظهر روابط على الشرائح.
- **سجل قرارات (`DECISIONS.md`):** يحفظ كل قرار في التصميم والمحتوى بين الجلسات.

### مراحل العمل

1. استلام المتطلبات
2. المحتوى وتسلسل النقرات (`FLOW.md`)
3. الهوية البصرية من أغلفة حيّة
4. محرّك العرض
5. السلايدات على دفعات
6. الفحص
7. تعديلات صاحب العرض
8. التسليم: العرض ونافذة المقدّم وملف المراجع

### التثبيت

```bash
git clone https://github.com/Abdulmalik143/presentation-builder.git ~/.claude/skills/presentation-builder
```

بعدها افتح جلسة جديدة في Claude Code واطلب مثلًا: «سوّ لي عرض تقديمي لورشة».

### محتوى المستودع

| المسار | الوصف |
|---|---|
| `SKILL.md` | تعليمات المهارة الأساسية |
| `references/` | مراجع تفصيلية: المحرّك، تسلسل النقرات، الهوية، العربية وRTL، نافذة المقدّم، الفحص، المكوّنات |
| `scripts/` | سكربتات مساعدة: كشف الـ stack، فحص الروابط، توليد ملف المراجع PDF |
| `assets/` | قوالب ملفات المشروع: `FLOW.md` و`DECISIONS.md` و`progress.md` و`CLAUDE.md` |

</div>

---

## English

A Claude Code skill that builds a live presentation in code. It runs in the browser on a 1920×1080 stage and is ready for Arabic and RTL. The deck is plain HTML or Next.js + React + Tailwind + Motion, and every click reveals exactly one new piece of information.

### What it gives you

- **One click, one idea:** the presenter drives, the deck never advances on its own, and going back restores the previous state exactly.
- **An identity you pick:** a gallery of live cover options instead of a stock template.
- **Presenter window:** shows the current and next slide, synced with the hall screen.
- **References PDF:** in the deck's own identity, handed to the audience, so no links appear on slides.
- **Decisions log (`DECISIONS.md`):** keeps every design and content decision across sessions.

### Workflow

1. Intake
2. Content and click flow (`FLOW.md`)
3. Visual identity from live covers
4. The deck engine
5. Slides, in batches
6. Verification
7. Owner's corrections
8. Deliverables: deck, presenter window, references PDF

### Install

```bash
git clone https://github.com/Abdulmalik143/presentation-builder.git ~/.claude/skills/presentation-builder
```

Then start a new Claude Code session and ask, for example: "build me a deck for my workshop talk".

### Repository layout

| Path | What it is |
|---|---|
| `SKILL.md` | The skill's main instructions |
| `references/` | Detailed references: engine, click flow, identity, Arabic/RTL, presenter window, verification, components |
| `scripts/` | Helper scripts: stack detection, link checks, references PDF generation |
| `assets/` | Project file templates: `FLOW.md`, `DECISIONS.md`, `progress.md`, `CLAUDE.md` |
