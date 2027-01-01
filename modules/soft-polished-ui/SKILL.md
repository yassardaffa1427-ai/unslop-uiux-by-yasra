---
name: soft-polished-ui
description: >-
  Soft Polished UI & Clean SaaS design system derived from curated web, dashboard,
  analytics, and mobile product references. Covers off-white layered surfaces, pastel
  radial-glow card stages, 3+2 bento grids, mini-UI vignettes, pill-first navigation,
  tabular KPI progress/funnel cards with barcode sparklines, stacked folder cards,
  editorial serif/sans pairings, and playful mobile onboarding. Use whenever designing
  or refining SaaS landing pages, feature sections, analytics dashboards, KPI widgets,
  process steps, onboarding flows, or modern playful-clean mobile apps.
---

# Soft Polished UI

A clean, modern, high-craft UI system built on **airy off-white canvases**, **crisp pure-white rounded cards**, **pastel visual stages**, **pill-first controls**, and **high-contrast near-black anchor CTAs**.

> Instead of dark neon gradients or heavy drop shadows, hierarchy comes from **surface elevation, subtle pastel tints, tight typographic contrast, and miniature UI storytelling inside each card.**

---

## Automatic dependencies

When this style is used in Figma, read [figma-designer](../figma-designer/SKILL.md) first. For all icon-bearing UI, read [icon-system](../icon-system/SKILL.md). Apply the [root completion gate](../../SKILL.md#automatic-module-routing-mandatory) to the affected artifact: audit actual Auto Layout, gaps and token bindings, inspect components and meaningful states, verify icon swaps, and fix/re-audit before completion. Follow the approved existing project direction instead of silently replacing brand, layouts or components.

## 1. Visual DNA (Core Principles)

1. **Light, Airy Canvas + Crisp White Cards:** Never put pure white `#FFFFFF` on pure white. Always place white cards on a cool off-white canvas (`#F5F5F7`–`#F7F8FA`) or a very soft pastel-tinted wash.
2. **Two-Zone Bento Card Anatomy:** Most feature cards split cleanly into:
   - **Top / Visual Stage (~55–65% height):** Soft pastel radial glow or subtle grid/dot mesh housing a **tactile mini-UI vignette** (floating pill, cropped phone, tilted card, SVG node graph, or cutout collage).
   - **Bottom / Copy Zone (~35–45% height):** Pure white background, short bold title (2–5 words), and 1–2 lines of muted gray supporting text.
3. **One Dark Anchor, Controlled Color:** Use near-black (`#0E0E10`–`#18181B`) for primary pill CTAs, docks, and headlines. Let color live inside **visual stages, active chips, status deltas, and single focal icons** — never wash whole pages in saturated gradients.
4. **Pill-First Interactive Controls:** Navigation bars, eyebrows, search inputs, filter dropdowns, view toggles, tags, progress badges, and action buttons consistently use full pill radii (`9999px`).
5. **Tactile Storytelling Over Stock Illustrations:** Prefer cropped UI previews, tilted floating cards, cursor badges, folder stacks, connected avatar constellations, and small expressive icons/mascots over generic flat vector people.

---

## 2. Color & Surface Tokens

### Neutrals (Foundations)

| Token | Value | Usage |
|---|---|---|
| `--surface-canvas` | `#F5F5F7` | Main page / section background |
| `--surface-card` | `#FFFFFF` | Primary cards, navbars, modals, floating pills |
| `--surface-well` | `#F4F4F6` | Nested visual wells inside white cards (e.g., onboarding top panel) |
| `--border-subtle` | `rgba(17, 24, 39, 0.06)` | 1px card hairlines, nested KPI sub-cards, divider rules |
| `--text-primary` | `#0E0E10` | Headlines, hero metrics, primary CTA fills |
| `--text-secondary` | `#6B7280` | Body copy, card descriptions, axis labels |
| `--text-muted` | `#9CA3AF` | Micro-labels, timestamps, placeholders, inactive ticks |

### Pastel Visual Stages (Card Backgrounds)

Keep stage tints airy and desaturated (`8%–18%` opacity radial or soft linear wash fading into white at the bottom edge):

- **Peach / Warm Coral:** `#FFF1EB` → `#FFE4D6` (accent `#F95738`)
- **Sky / Soft Blue:** `#EEF5FF` → `#DCEBFF` (accent `#2563EB`)
- **Mint / Fresh Green:** `#ECFDF3` → `#D5F5E3` (accent `#16A34A`)
- **Lavender / Soft Pink:** `#F5F0FF` → `#FCE7F3` (accent `#7C3AED` / `#EC4899`)
- **Butter Yellow (Playful accents/folders):** `#FDE047` / `#FEF08A` (paired with bold cutout items)

### Semantic Metrics

- **Positive delta:** text `#16A34A`, soft pill bg `#ECFDF3` (`↑ 13.7%`, `+4,5%`)
- **Negative delta:** text `#DC2626`, soft pill bg `#FEF2F2` (`↓ 3,5%`)
- **Info / Primary data bar:** cyan-to-royal-blue gradient (`#38BDF8` → `#2563EB`) or soft stepped blue funnel stops (`#2563EB` → `#93C5FD` → `#F3F4F6`)

### Shadows (Whisper-Soft Only)

```css
/* Primary bento card — rely on contrast against canvas + whisper shadow */
--shadow-card: 0 1px 2px rgba(15, 23, 42, 0.04), 0 8px 24px -12px rgba(15, 23, 42, 0.06);

/* Floating mini-UI chip / tilted card inside a visual stage */
--shadow-float: 0 6px 18px -6px rgba(15, 23, 42, 0.12), 0 1px 3px rgba(15, 23, 42, 0.06);

/* Elevated pill navbar or dock */
--shadow-pill: 0 4px 16px -4px rgba(15, 23, 42, 0.08);
```

---

## 3. Typography Rules

Choose **one** of two headline personalities per project (never mix randomly):

1. **Modern Geometric Sans (Product / Dashboard / Mobile):**
   - Font stack: `Inter`, `Plus Jakarta Sans`, or `Geist`.
   - Headlines: weight `600–700`, tight tracking (`-0.03em` to `-0.04em`), line-height `1.08–1.15`.
2. **Editorial Serif + Clean Sans (Premium SaaS / Marketing):**
   - Pair a crisp sans-serif body (`Inter` / `Geist`) with a high-contrast display serif (`Instrument Serif`, `Playfair Display`, or `Newsreader`) for the hero/section heading, mixing upright and *italic* phrases for rhythm:
     `Unstoppable Flow, *From Start to Finish*`.

### Micro-Typography & Hierarchy Tricks

- **Bold-in-Muted Body Emphasis:** Set descriptive copy in `#6B7280` and highlight 1–3 key words in `#0E0E10` semibold (`Dive into a **world of knowledge** tailored to your goals.`).
- **Selective Gradient Word Highlight (Playful/Companion Apps):** Keep the first line solid `#0E0E10` and apply a soft pastel gradient (`#2563EB` → `#A855F7` → `#F472B6`) only to the 2–3 focal words on the second line.
- **Tabular Numerals Everywhere:** Always apply `font-variant-numeric: tabular-nums` to KPIs, prices, currency, counts, percentages, and table values.
- **Uppercase Micro-Labels:** `10px–11px`, weight `500–600`, tracking `+0.08em`, color `#9CA3AF` (e.g., `INTEGRATIONS`, `COLLABORATION`, `EXECUTION`).
- **Handwritten Margin Notes (Process Grids Only):** Optional casual annotation font (`Caveat` / `Reenie Beanie`) with a tiny curved SVG arrow placed outside step cards for human warmth.

---

## 4. Shape, Radius & Spacing System

Use concentric border radii (`outer radius = inner radius + padding`):

| Element | Radius | Padding / Sizing |
|---|---|---|
| Outer Bento / Dashboard Card | `24px–28px` | `20px–24px` (or `0` for flush visual stage + `20px–24px` copy zone) |
| Nested Sub-Card / Visual Well | `16px–20px` | `16px` |
| Mini-UI Floating Card / Tile | `12px–14px` | `10px–14px` |
| Icon Badge / Square Button | `10px–12px` | `32px–40px` square |
| Buttons, Chips, Eyebrows, Search, Nav | `9999px` (pill) | height `36px–44px`, px `16px–22px` |
| Grid Gaps | — | `16px–24px` between bento cards; `8px–12px` between nested sub-cards (always multiples of `4 / 6 / 8`) |
| Section Breathing Room | — | `64px–96px` vertical padding |

### Auto Layout & Gap Audit (`4 / 6 / 8` Rhythm)
- **Zero unnecessary `ABSOLUTE`:** Cards, navbars, headers, sidebars, KPI rows, and dashboard grids in Figma must use **nested Auto Layout (`layoutPositioning: 'AUTO'`)**, never raw `x`/`y` absolute positioning. Reserve `ABSOLUTE` strictly for true overlays (corner badges, close buttons, decorative glows/peeking mockups inside clipped visual stages).
- **Gap & padding audit:** Snap every `itemSpacing` and padding to **`0, 4, 6, 8, 12, 16, 20, 24, 32, 40, 48, 64`** (`6` only for tight micro-gaps like icon+badge/label). Never leave awkward values like `5, 7, 9, 10, 11, 13, 14, 15, 17, 19`.
- Run the Auto Layout & Gap Audit script in [figma-designer](../figma-designer/SKILL.md#auto-layout--gap-audit-zero-absolute-rule) after generating any Figma frame.

---

## 5. Signature Component Patterns

### A. 3 + 2 Bento Feature Grid
- **Desktop:** Top row = `3 equal columns` (`grid-cols-3`); Bottom row = `2 columns` (either `2fr + 1fr` asymmetric for a wide product preview + compact integration hub, or `1fr + 1fr` balanced).
- **Tablet / Mobile:** Collapse gracefully to `2 cols` → `1 col`.
- **Optional Header Chrome:** Small uppercase micro-label left + subtle 3-bar accent indicator top-right (`INTEGRATIONS` + `|||`).

### B. Floating Pill Navbar
- Centered white pill container (`rounded-full`, `border-subtle`, `shadow-pill`) holding 3–5 concise nav links, with an inner subtle pill highlight (`#F4F4F6`) for the active route.
- Left: minimal brand mark. Right: solid dark pill CTA (`Get Started`).

### C. Dual Pill CTA Group
- Primary: solid near-black pill (`View Features`).
- Secondary: white pill with subtle border and a **nested circular black arrow badge** (`Start for free  [→]`).

### D. Notched / Tabbed Step Cards (Process Flow)
- Outer white card (`24px–28px` radius) with `Step N` micro-label top-left.
- Upper area holds a tilted artifact (call preview, sticky notes, app icon marks).
- Lower area uses a **pastel folder-tab overlay** with a raised top-left shoulder holding the colored step title, hairline horizontal rule, and 2-line description.

### E. Stacked Folder Cards (Collections / Bags / Projects)
- Vibrant solid colored folder shell (`yellow`, `blue`, `pink`) with a curved top tab notch.
- Inside: 2–3 overlapping white rounded item rows (increasing width/depth toward the front) with cutout photographic stickers or product thumbnails peeking above the folder rim.
- Front white summary panel displays title, short description, item counter left (`8 of 12 items`), and bold tabular total right (`$1.873`).

### F. KPI Progress Card (Tick-Scale Bar)
- Header: label + info icon `(i)` left, overflow `...` right.
- Hero metric row: large bold tabular number (`374`) + inline colored delta (`+4,5%`) + muted comparison line (`from last month`).
- Progress visualization: horizontal gradient fill bar (`cyan → blue`) capped with an **embedded white percentage pill** (`67%`) and a thin vertical thumb marker pin; remaining space displays **discrete rounded vertical tick marks** leading up to a taller `100%` endpoint tick.
- Footer: full-width clickable rounded pill summarizing status with a trailing chevron (`>`).

### G. Analytics Funnel Card (Nested Mini-KPIs + Barcode Sparklines)
- Top KPI number + soft semantic pill badge (`↑ 13.7%`) + comparison caption.
- **Segmented horizontal bar** with rounded ends and `4px` gaps separating funnel stages (`solid blue` → `soft blue` → `pale gray`), plus compact square-dot legend beneath.
- Bottom row: 3 equal bordered mini-KPI sub-cards (`Click Rate`, `Contacted`, `Open Rate`), each with:
  - Label left, circular `↗` action button right.
  - Bold tabular figure + tiny directional triangle (`▲` green / `▼` red).
  - Compact delta + unit label.
  - Right-aligned **vertical barcode sparkline** (9–11 rounded gray pills; highlight 1–2 focal bars in accent color).

### H. Bottom Curved-Notch Dock (App Shell)
- Dark rounded bottom bar (`#0E0E10`) with a smooth upward semicircular cradle in the center hosting a large circular white `+` FAB, flanked by crisp circular white icon buttons.

### I. Playful-Clean Mobile Onboarding & Companion Modal
- Pure white screens with generous whitespace.
- Top `50–55%`: soft neutral rounded well (`#F4F4F6`, `24px` radius) with minimal expressive assets (dot-grid + scattered icons, tilted app stickers, `#Tag` / `@Person` pill cloud, clean folders).
- Body copy optionally anchors keywords with small inline icons/emojis.
- Bottom row: **morphing dot-to-pill progress indicator** left + solid dark pill (`Next →`) right; final step uses dual pills (`Secondary` outlined + `Primary` solid).
- Companion modal/bottom-sheet: crisp white rounded sheet over dimmed backdrop, expressive pastel mascot selection row, muted left pill (`Don't show today`) + bright primary pill (`Confirm`).

---

## 6. Anti-Slop Guardrails (Do / Don't)

### Do
- Keep **consistent padding and concentric radii** across every nested layer.
- Use **real, legible micro-UI vignettes** inside bento card stages (dates, pill states, icon nodes, real-looking numbers).
- Keep card titles **short (2–5 words)** and descriptions **concise (max 2 lines)** so bento rows align visually.
- Use **`tabular-nums`** on all numbers and align currencies/deltas cleanly.
- Run an **Auto Layout & `4 / 6 / 8` Gap Audit** on every generated Figma frame (no unnecessary `ABSOLUTE` on cards, navbars, headers, or dashboards).
- Maintain WCAG AA contrast (`>= 4.5:1`) for all body and label text (even muted gray on pastel stages).
- Support `prefers-reduced-motion` and keep hover/press transitions subtle (`150–250ms`, slight lift `-2px` or scale `0.98`).

### Don't
- Don't mix heavy black drop shadows (`0 20px 50px rgba(0,0,0,0.3)`) with this light tactile aesthetic.
- Don't wrap every single element in thick `2px` colored borders.
- Don't dump saturated full-bleed rainbow gradients on cards or page backgrounds.
- Don't leave inconsistent text heights that break card bottom alignment — keep copy tight and use flex/grid height control.
- Don't use fake gibberish text or typos in mock UI vignettes.
- Don't over-decorate: leave at least **30–40% breathing whitespace** inside every card and section.

---

## 7. Quick Starter Tokens (CSS / Tailwind v4)

```css
:root {
  --surface-canvas: #f5f5f7;
  --surface-card: #ffffff;
  --surface-well: #f4f4f6;
  --border-subtle: rgba(17, 24, 39, 0.06);

  --text-primary: #0e0e10;
  --text-secondary: #6b7280;
  --text-muted: #9ca3af;

  --stage-peach: radial-gradient(circle at 50% 35%, #ffe4d6 0%, #fff4ee 55%, #ffffff 100%);
  --stage-blue: radial-gradient(circle at 50% 35%, #dcebff 0%, #f0f6ff 55%, #ffffff 100%);
  --stage-mint: radial-gradient(circle at 50% 35%, #d5f5e3 0%, #effcf5 55%, #ffffff 100%);
  --stage-lavender: radial-gradient(circle at 50% 35%, #f5e1ff 0%, #faf0ff 55%, #ffffff 100%);

  --radius-card: 24px;
  --radius-well: 18px;
  --radius-mini: 12px;
  --radius-pill: 9999px;

  --shadow-card: 0 1px 2px rgba(15, 23, 42, 0.04), 0 8px 24px -12px rgba(15, 23, 42, 0.06);
  --shadow-float: 0 6px 18px -6px rgba(15, 23, 42, 0.12), 0 1px 3px rgba(15, 23, 42, 0.06);
}
```

---

## 8. Example Outputs

Real Figma dashboards built with the **Soft Polished UI** rules:

- **Weather Widgets + Total Project KPI + Engagement Funnel:**
  ![Weather KPI and Engagement Funnel](../../assets/soft-polished-ui/weather-kpi-funnel.jpg)
- **Email Performance Analytics (Honeycomb Chart, Delivery Heatmap & Journey Metrics):**
  ![Email Analytics Dashboard](../../assets/soft-polished-ui/email-analytics-dashboard.jpg)
- **Learning Platform Dashboard (Courses Rate, Top Learners & Radial Trends):**
  ![Learning Platform Dashboard](../../assets/soft-polished-ui/learning-platform-dashboard.jpg)
