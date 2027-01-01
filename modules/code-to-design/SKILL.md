---
name: code-to-design
description: >-
  Code-context-first workflow that inspects an existing codebase (routes, components,
  props, state, API/data shapes, design tokens, copy, and user flows) before designing
  or redesigning UI in Figma or code. Optionally integrates purposeful interactive
  micro-animations (paired with figma-motion: Figma Motion Timeline, Smart Animate,
  Motion, Lottie Web, or Anime.js) when needed or requested by the user. Use whenever
  asked to design from an existing project, redesign a repo's UI, translate code into
  Figma screens, or polish real product interfaces with interactive micro-interactions.
---

# Code-to-Design (Read Codebase First → Design)

Never design blind on top of an existing product. **Understand the real codebase context first**, map what the product actually does and what data it holds, and *only then* translate that into crisp UI design (Figma or code) — optionally adding **interactive micro-animations** when the user wants them.

---

## Step 1 — Audit Codebase Context (Mandatory Before Designing)

Before choosing layouts, creating Figma frames, or rewriting components, inspect the repository for these 6 layers:

1. **Product Structure & Routes:**
   - Check routing (`app/`, `pages/`, `routes/`, router config) to list every real screen, modal, drawer, and navigation item.
2. **Existing Design System & Tokens:**
   - Read `tailwind.config.*`, CSS variables (`globals.css` / `tokens.css`), theme files, font imports, and existing component primitives (`components/ui/*`).
   - Reuse existing brand colors, typography, and spacing tokens unless the user explicitly asks for a rebrand.
3. **Component & Prop Contracts:**
   - Inspect key components and their TypeScript interfaces/props so designed cards, tables, forms, and headers match real fields — never invent unsupported buttons or fake metrics.
4. **Data Shapes & Edge States:**
   - Check API responses, schemas, mocks, and stores for real labels, lengths (short vs long names, big numbers, currency), and **all 4 UI states**:
     - `Loading` (skeleton / shimmer)
     - `Empty` (actionable empty state)
     - `Error` (clear recovery path)
     - `Populated / Ideal` (real-looking data)
5. **User Flows & Interactive States:**
   - Map real triggers: submit, filter, search, sort, tab switch, toggle, inline edit, approve/reject, drag/reorder, pagination.
6. **Copy, Language & Constraints:**
   - Match the repo's actual language (e.g., Indonesian/English), i18n keys, role permissions, mobile/desktop priority, and accessibility patterns.

> **Output a brief Context Snapshot** (5–10 bullet lines: screens found, key data fields, existing tokens, gaps/pain points) before jumping into visual design.

---

## Step 2 — Map Code Context to Design

Bridge the real codebase into the right `unslop-UIUX` module:

- **Visual System & Aesthetic:**
  - Polished clean SaaS / bento / dashboard / mobile onboarding → [soft-polished-ui](../soft-polished-ui/SKILL.md)
  - High-converting landing page / marketing section → [landing-page-design](../landing-page-design/SKILL.md)
  - AI agent runs, tool calls, traces, approvals → [affectui](../affectui/SKILL.md)
- **Icons:** [icon-system](../icon-system/SKILL.md) (`24×24`, `2px` stroke, `Round` default, 5 variants)
- **Figma Execution:** [figma-designer](../figma-designer/SKILL.md) — real variables, text styles, components, **nested Auto Layout (Zero-Absolute)**, and **`4 / 6 / 8` gap audit**.

### Design Fidelity Rules
- Design **every real state** uncovered in Step 1 (`Loading`, `Empty`, `Error`, `Populated`), not just a happy-path mockup.
- Use **realistic content lengths** derived from actual data shapes (no generic `"Lorem ipsum"` or `"John Doe"` everywhere).
- Preserve functional parity: every primary action in the code must remain discoverable and accessible in the design.

---

## Step 3 — Interactive Micro-Animations (When Requested / Needed)

For reference cloning, rebuilding or motion transfer, load [motion-reverse-engineering](../motion-reverse-engineering/SKILL.md) before selecting animation values. Map measured behavior to real target states and independently author the code. Enforce its completion gates and exact target identity; never copy production bundles or silently generate video/GIF.

When the user asks for motion, polish, or interactive feel — **pair the micro-animation strictly with real UI states discovered in Step 1** and hand off implementation details to [figma-motion](../figma-motion/SKILL.md):

| Real Code State / Trigger | Recommended Micro-Animation | Timing & Feel |
|---|---|---|
| **Hover / Press (cards, buttons, chips)** | Subtle lift (`y: -2px`) or press compress (`scale: 0.98`) + color/border shift | `120–180ms`, `EASE_OUT` |
| **Tab / Filter / Segmented Switch** | Shared active pill slide (`layoutId` in Motion or Smart Animate in Figma) | `200–280ms`, snappy spring |
| **Toggle / Checkbox / Bookmark** | Crisp thumb slide + icon state swap (`Line` → `Fill`) | `150–220ms`, `EASE_OUT` |
| **Async Action (`Idle → Loading → Done`)** | Button label morph / subtle spinner → checkmark confirmation | `180–300ms`, `EASE_OUT` |
| **Drawer / Modal / Sheet** | Soft fade backdrop + gentle slide/scale settle (`0.96 → 1.0`) | `220–340ms`, `EASE_IN_AND_OUT` |
| **KPI / Progress Bar Reveal** | Scale/fill sweep on mount (`transform-origin: left`) + optional number tick | `500–800ms`, `EASE_OUT` |
| **List / Card Entrance (Staggered)** | Subtle fade + `y: 12px → 0` with tight stagger (`40–60ms` per item) | `300–450ms`, `EASE_OUT` |

### Micro-Animation Guardrails
- **Native Code First (Zero Unnecessary Dependencies):** For standard interactive micro-animations (`hover`, `press`, `focus-visible`, fade/slide, toggle, spinner, progress sweep), **always use the project's native code stack first** — native CSS `transition` / `@keyframes`, Tailwind utilities, Web Animations API (`element.animate()`), and native SVG/DOM/platform APIs (e.g., SwiftUI `withAnimation` or CSS `@starting-style`). Only install/use external libraries (`motion`, `lottie-web`, `animejs`) when the user explicitly asks or when the interaction genuinely needs shared `layoutId` FLIP, complex spring physics, multi-track timelines, or After Effects JSON playback.
- **Figma vs. Code rule:** Inside Figma, author **Figma Motion Timeline** keyframes/styles or Smart Animate pairs — do **not** jump straight to MP4/GIF export (see [figma-motion](../figma-motion/SKILL.md)).
- **Optional external engine references (only when native code is not enough):**
  - Complex React / Vue / JS state transitions & shared `layoutId` → [motion.md](../figma-motion/references/motion.md)
  - Designer-exported JSON icons/badges → [lottie-web.md](../figma-motion/references/lottie-web.md)
  - Multi-track timelines, staggers, SVG/counters → [anime.md](../figma-motion/references/anime.md)
- **Restraint:** Only animate meaningful state changes and user feedback. Keep `prefers-reduced-motion` respected everywhere.

---

## Step 4 — Pre-Handoff Checklist

- [ ] Read routes, tokens, components, props, and data shapes before designing.
- [ ] Summarized a short **Context Snapshot** grounded in actual files.
- [ ] Covered real UI states (`Loading`, `Empty`, `Error`, `Populated`) and realistic text lengths.
- [ ] Preserved all core interactive actions from the codebase.
- [ ] If micro-animations were requested: mapped each animation to a real state/trigger using `figma-motion` rules and respected `prefers-reduced-motion`.
- [ ] If designing in Figma: ran the **Auto Layout & `4 / 6 / 8` Gap Audit** from `figma-designer`.
