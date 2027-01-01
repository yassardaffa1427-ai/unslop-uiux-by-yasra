---
name: design-to-code
description: >-
  Strict 1:1 design-to-code slicing workflow for Figma and Figma alternatives
  (Penpot, Framer, Sketch, Lunacy, or exported design specs/screenshots). Forces
  reading the exact design context first (frames, auto-layout, spacing, radius,
  typography, color tokens, icons, assets, copy, and states) and strictly forbids
  adding unrequested elements, extra sections, fake badges, random gradients, or
  unsolicited animations. Use whenever slicing, porting, or implementing UI from
  a Figma link, Penpot/Framer/Sketch file, or design screenshot.
---

# Design-to-Code (Strict 1:1 Slicing Fidelity)

Implement **exactly what exists in the design file** — nothing invented, nothing padded, nothing "improved" without permission.

> **Golden Rule — Fidelity Over Creativity:**
> Your job during slicing is **faithful translation**, not redesign. Every section, label, icon, color, radius, shadow, gap, and state in code must trace back to the source design.

---

## Step 1 — Read the Exact Design Context First

Before writing any HTML/CSS/React/Vue/mobile code, extract every available property from the source tool:

| Source Tool | How to Extract Exact Context |
|---|---|
| **Figma** | Read node metadata, layout/Auto Layout, variables/tokens, text styles, component props, exported icons/images, and a reference screenshot (via Figma MCP `get_design_context` / `get_screenshot` or Dev Mode specs). |
| **Figma Alternatives** (Penpot, Framer, Sketch, Lunacy) | Inspect exported CSS/SVG/JSON tokens, flex/grid spacing, frame hierarchy, font specs, and rendered reference images. |
| **Screenshot / Static Spec Only** | Measure relative proportions, grid columns, alignment, text hierarchy, colors, radii, borders, and shadows carefully. List any unreadable/ambiguous detail *explicitly* instead of guessing silently. |

### Required Design Extraction Snapshot
Capture these facts before coding:
- **Frame size & breakpoints:** desktop / tablet / mobile widths, max-width container, horizontal padding.
- **Layout structure:** flex vs grid, direction, alignment, wrap behavior, `gap`, padding per container.
- **Typography:** exact font family, size, weight, line-height, letter-spacing, casing, and verbatim copy.
- **Colors & surfaces:** fills, borders (width & opacity), shadows, surface hierarchy (reuse existing project tokens when equivalent).
- **Shape & icons:** corner radius per element (outer vs nested), exact icon family/style/size (no swapping styles randomly).
- **Assets:** export real SVGs/images/illustrations rather than substituting emojis or generic placeholders when real assets exist.
- **States:** only implement states shown or explicitly requested (`default`, `hover`, `active`, `disabled`, `loading`, `empty`, `error`).

---

## Step 2 — Zero Unrequested Additions (Hard Ban List)

During slicing, **DO NOT** add any of the following unless it is literally in the design file OR explicitly requested by the user:

- ❌ Extra hero eyebrows, pills, promo banners, or floating badges
- ❌ Extra decorative gradients, glow blobs, glassmorphism, or background meshes
- ❌ Extra shadows, thick borders, or hover bounces not present in the design
- ❌ Extra sections, footers, newsletter boxes, or "helpful" placeholder widgets
- ❌ Rewritten, expanded, or "marketing-ized" copy — copy text **verbatim**
- ❌ Unrequested dark mode toggles, search bars, notification bells, or extra nav links
- ❌ Unrequested third-party libraries (prefer **native CSS / HTML / SVG / project primitives**)

If you spot a real UX/a11y issue (e.g., low contrast, missing focus ring, missing `aria-label`, overflow on mobile):
1. **Flag it briefly** in a short note after implementing the exact design,
2. **Apply only non-visual semantic/a11y essentials** (`<button>`, `alt`, `aria-label`, `focus-visible`) so the visual output stays faithful.

---

## Step 3 — Native, Clean Slicing Rules

1. **Map Auto Layout → Flex / Grid 1:1:**
   - Horizontal Auto Layout → `display: flex; flex-direction: row`
   - Vertical Auto Layout → `display: flex; flex-direction: column`
   - `SPACE_BETWEEN` → `justify-content: space-between`
   - Fill container → `flex: 1` / `width: 100%` (avoid hardcoded magic pixel widths!)
   - Hug contents → natural sizing (`width: fit-content` or auto)
   - Never recreate structured cards/navbars/headers with `position: absolute`.
2. **Preserve Exact Spacing & Radii:**
   - Match the design's exact padding, `gap`, and concentric border radii.
   - Reuse matching repo variables/Tailwind tokens rather than sprinkling duplicate hex codes.
3. **Typography Fidelity:**
   - Load the exact font family (or note the closest fallback if unavailable in the repo).
   - Use `font-variant-numeric: tabular-nums` whenever the design shows aligned KPIs, prices, or tables.
4. **Native Micro-Interactions (Only When Present/Requested):**
   - If the design specifies states or motion, implement them with **native code first** (CSS `transition`, `@keyframes`, WAAPI) — see [figma-motion](../figma-motion/SKILL.md).
5. **Respect Project Architecture:**
   - Place components in the repo's existing directory structure and follow existing conventions (inspect via [code-to-design](../code-to-design/SKILL.md) if adding into an existing app).

---

## Step 4 — Visual Parity Verification Checklist

Before claiming the slice is done, compare your rendered output side-by-side against the source design:

- [ ] **Layout & proportions match** (columns, alignment, max-width, vertical rhythm).
- [ ] **Spacing & gaps match** (padding inside cards, gaps between items, section margins).
- [ ] **Typography matches** (font family, size, weight, line-height, tracking, verbatim text).
- [ ] **Colors, borders, radii & shadows match** with no unrequested gradients or glows.
- [ ] **Zero unrequested elements** added (no extra badges, buttons, copy, or sections).
- [ ] **No unnecessary `position: absolute`** on structural elements.
- [ ] **Icons & images match** (real exports, consistent size/stroke, proper aspect ratio).
- [ ] **Semantic HTML & accessibility basics** in place without altering the intended visual design.
- [ ] **Clean native code** — no extra animation/UI libraries installed unless genuinely required.
