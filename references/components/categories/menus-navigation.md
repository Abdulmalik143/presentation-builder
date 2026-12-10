# Menus and navigation: navbars, mega menus, docks, tabs, drawers, full-screen menus

Verified 2026-11-22. This is a map, not proof: confirm each pick live (`references/components.md` step 4).
License classes are in `../licensing.md`; source cards are in `../sources.md`.

## The rule for this category
Menus are behaviour first, decoration second: focus, Escape, `aria-expanded`, focus
return, focus trap for full-screen menus. Prefer an **accessible primitive for the
behaviour** (shadcn/ui on Radix or Base UI, Radix itself, or the project's existing kit)
and take only the **visuals and motion** from an effect library. Many flashy menus ship
without proper keyboard handling: read the code before recommending one.

## Where to start
1. **React Bits** for the animated look: Pill Nav, Card Nav, Staggered Menu, Gooey Nav,
   Flowing Menu, Dock, Bubble Menu.
2. **shadcn/ui** for accessible structure: Navigation Menu, Sheet, Drawer. It has
   documented RTL support (`"rtl": true` in components.json, or
   `npx shadcn@latest migrate rtl`).
3. **Compare:** Animate UI animated Radix/Base UI primitives (class C), Motion Primitives
   / Magic UI / Aceternity / Cult docks, Kokonut Split Nav, Animata Fluid Tabs.
4. **Tailwind-only or static:** HyperUI headers and side menu (RTL-checked), daisyUI
   navbar and menu (`:dir(rtl)` rules built in), Flowbite navbar and mega menu (RTL
   documented), Preline mega menu (class C).
5. **Motion examples (free):** shared-layout tab underline, hide header on scroll.

## Pick by situation
| Situation | Prefer | Why |
|---|---|---|
| Arabic RTL site menu | shadcn/ui Navigation Menu or Sheet with RTL on; HyperUI or daisyUI for static | Documented RTL, logical properties |
| Tab or segment underline that glides | Motion shared layout example, Animata Fluid Tabs, React Bits Pill Nav | Small, clear motion |
| Full-screen creative menu | React Bits Staggered Menu, Flowing Menu; Codrops Gooey Sticky Menu | Showpiece. Add a focus trap and Escape; Staggered Menu has **no reduced-motion handling** |
| macOS-style dock | React Bits Dock, Magic UI Dock, Motion Primitives Dock, Aceternity Floating Dock | Pick the one on the installed engine |
| Header reacts to scroll | Motion scroll hide header; CSS scroll-driven "cover to fixed header" | Native CSS version needs no JS |
| Mobile drawer | shadcn/ui Drawer or Sheet; coss ui Drawer | Swipe, snap points, focus management |

## Examples (direct links)
| Component | Source (class) | Link | Deps | Notes |
|---|---|---|---|---|
| Pill Nav | React Bits (C) | https://reactbits.dev/components/pill-nav | none | Physical left/right in places; review for RTL |
| Card Nav | React Bits (C) | https://reactbits.dev/components/card-nav | `@hugeicons/*` | Swap icons to the project's set |
| Staggered Menu | React Bits (C) | https://reactbits.dev/components/staggered-menu | `gsap` | No reduced-motion handling found |
| Gooey Nav | React Bits (C) | https://reactbits.dev/components/gooey-nav | none | Particle "goo" between items |
| Flowing Menu | React Bits (C) | https://reactbits.dev/components/flowing-menu | `@hugeicons/*` | Marquee per row: mirror the direction in RTL |
| Dock | React Bits (C) | https://reactbits.dev/components/dock | `react-dom` | Magnification dock |
| Navigation Menu | shadcn/ui (B) | https://ui.shadcn.com/docs/components/radix/navigation-menu | `radix-ui` | Accessible base; RTL docs at https://ui.shadcn.com/docs/rtl |
| Sheet | shadcn/ui (B) | https://ui.shadcn.com/docs/components/radix/sheet | `radix-ui` | Side panel; opens from `start` and `end` in RTL |
| Drawer | shadcn/ui (B) | https://ui.shadcn.com/docs/components/radix/drawer | `vaul` (Radix variant) | Bottom drawer |
| Navigation Menu (animated) | Animate UI (C) | https://animate-ui.com/docs/primitives/radix-ui/navigation-menu | `radix-ui`, `@animate-ui/react` | Motion on top of Radix; React 19 |
| Dock | Magic UI (B) | https://magicui.design/docs/components/dock | `motion` | |
| Floating Dock | Aceternity UI (C) | https://ui.aceternity.com/components/floating-dock | `motion`, `@tabler/icons-react` | Swap the icon set |
| Dock | Motion Primitives (B) | https://motion-primitives.com/docs/dock | `motion` | |
| MacOS Dock | Cult UI (B) | https://www.cult-ui.com/docs/components/dock | `motion` | Assumes LTR |
| Direction Aware Tabs | Cult UI (B) | https://www.cult-ui.com/docs/components/direction-aware-tabs | `motion`, `react-use-measure` | Direction logic is LTR: flip it for RTL |
| Split Nav (`morphic-navbar`) | Kokonut UI (B) | https://kokonutui.com/docs/navigation/morphic-navbar | `motion` | Has reduced-motion code |
| Fluid Tabs | Animata (B) | https://animata.design/docs/tabs/fluid-tabs | `motion`, `lucide-react` | |
| Shared layout (tab underline) | Motion (A, free) | https://motion.dev/examples/react-shared-layout-animation | `motion` | `layoutId`; direction-neutral |
| Hide header on scroll | Motion (A, free) | https://motion.dev/examples/react-scroll-hide-header | `motion` | |
| Header | HyperUI (B) | https://hyperui.dev/components/marketing/headers/ | Tailwind v4 | Static, RTL-checked |
| Side Menu | HyperUI (B) | https://hyperui.dev/components/application/side-menu/ | Tailwind v4 | |
| Navbar | daisyUI (A) | https://daisyui.com/components/navbar/ | daisyUI plugin | CSS only |
| Mega Menu | Flowbite (A lib / docs code CC BY 3.0) | https://flowbite.com/docs/components/mega-menu/ | Flowbite JS | Docs snippets need attribution; RTL docs at https://flowbite.com/docs/customize/rtl/ |
| Mega Menu | Preline (C) | https://preline.co/docs/mega-menu.html | Preline JS | Fair Use addendum |
| Gooey Sticky Menu | Codrops (B, GSAP inside) | https://tympanus.net/Demos/GooeyStickyMenu/ | GSAP | Vanilla showpiece; replace the images |
| Cover card to fixed header | scroll-driven-animations.style (B) | https://scroll-driven-animations.style/demos/cover-to-fixed-header/css/ | none | Native CSS |
| Hamburger toggles | Uiverse (B per element) | https://uiverse.io/vinodjangid07/tame-eagle-29 | none | Make it a real `<button aria-expanded>` |

## Reference only (don't copy)
- Motion+ `react-mega-menu`, `react-smooth-tabs`, `react-radial-menu`: paid.
- Skiper UI Text roll navigation (`skiper58`) and its Apple or Vercel navbars:
  closed source, recreated from brands.
- Flowbite and Preline Pro blocks: paid.

## Checks specific to menus
- Trigger is a `<button>` with `aria-expanded` and `aria-controls`. Escape closes.
  Focus moves into an opened overlay menu and returns to the trigger. Full-screen
  menus trap focus and lock body scroll.
- RTL: menus open from the inline-end side, submenu arrows flip, and docks and tabs
  measure from the start edge. Marquees and "direction-aware" effects need their
  direction reversed.
- Reduced motion: keep instant open and close (or a short fade). Drop staggered slides
  and bouncy springs.
- Mobile: tap targets of at least 44 px. Hover-to-open mega menus also need click or
  tap.
