---
name: icon-system
description: >-
  Polished icon design, selection, and Figma component system modeled on Coolicons
  (24x24 grid, 2px stroke, 5 variants: Line, Duocolor, Duotone, Fill, Bulk, and 3
  corner profiles: Sharp, Regular, Round). Defaults to Round (4px corner radius)
  with Line for controls, Fill for active states, and Bulk/Duotone for KPI badges
  and soft-polished-ui cards. Use whenever selecting, creating, swapping, styling,
  or auditing icons in Figma or code (React/Vue/SVG/shadcn).
---

# Icon System (`coolicons`-inspired)

> Reference system: [krystonschwarze/coolicons](https://github.com/krystonschwarze/coolicons) (MIT License, 2,300+ icons).
>
> Designed to keep every icon in Figma and code optically balanced, crisp on whole pixels, and stylistically unified with **`soft-polished-ui`** and **`figma-designer`**.

---

## 1. Core Geometry & Defaults

| Property | Standard | Rule |
|---|---|---|
| **Base Grid** | `24 × 24 px` | Keep anchor points and strokes aligned to whole pixels (`1x` & `2x` crispness). |
| **Default Stroke** | `2 px` | Consistent across `Line`, `Duocolor`, and `Duotone`. Never mix `1.25px`, `1.5px`, and `2px` in the same view. |
| **Corner Profile** | **`Round` (`4px`)** default | Matches `soft-polished-ui` cards and pill controls. Use `Regular` (`2px`) for neutral enterprise UI, `Sharp` (`0px`) only for editorial/technical aesthetics. |
| **Stroke Caps & Joins** | `ROUND` / `ROUND` | Required on the `Round` profile for the polished, friendly look. |
| **Icon Sizes** | `16`, `20`, `24`, `32`, `40` px | Multiples of `4` only. Never leave odd sizes like `17px`, `19px`, or `23px`. |
| **Touch Target** | `44 × 44 px` minimum | On mobile/interactive icon buttons, wrap a `20–24px` icon in a `40–44px` Auto Layout hit area. |

---

## 2. Five-Variant Matrix (1 Icon → 5 Roles)

Use one unified icon family per product and swap variants intentionally by UI role:

| Variant | Visual Style | Default UI Role |
|---|---|---|
| **Line** | Single-stroke outline (`2px`) | **Default:** navbars, toolbars, inputs, table actions, *inactive* tabs |
| **Duocolor** | Two-color stroke layers (primary + accent) | Feature highlights, onboarding callouts, section headers |
| **Duotone** | `2px` outline + subtle translucent secondary fill | Empty states, transaction lists, secondary info cards |
| **Fill** | Solid silhouette with crisp negative-space cutouts | **Active / Selected states:** active bottom-nav tab, bookmark, favorite, checked status |
| **Bulk** | Soft solid base + translucent accent layer | **KPI badges, category chips, `soft-polished-ui` bento cards & dashboard rows** |

> **Default Pairing Rule for `soft-polished-ui`:**
> `Corner: Round` + **`Line`** (resting controls) / **`Fill`** (active state) / **`Bulk`** or **`Duotone`** (metric badges & category icons).

---

## 3. Figma Component Rules

1. **Component Set Variant Properties:** Organize icons with explicit variant axes:
   - `Style`: `Line | Duocolor | Duotone | Fill | Bulk`
   - `Corner`: `Round | Regular | Sharp`
2. **Preserve Overrides on Swap:** Keep internal vector layer names consistent (`primary`, `secondary`) across all 5 variants so color tokens survive instant component swapping.
3. **Bind Semantic Color Tokens:** Bind fills/strokes to `Color System` tokens (`Icon/Default`, `Icon/Secondary`, `Icon/Subtle`, `Icon/Inverted`, `Icon/Info`, `Icon/Success`, `Icon/Warning`, `Icon/Error`) — never raw hardcoded hex values.
4. **Auto Layout Safe Wrapping:** Keep icons at `layoutPositioning: 'AUTO'` inside buttons, nav items, chips, and list rows with `4px` or `6px` gap to adjacent text (see [figma-designer](../figma-designer/SKILL.md#auto-layout--gap-audit-zero-absolute-rule)).
5. **No Mixing Styles in One Row:** Never mix `Round` with `Sharp`, or `Line` with `Bulk`, inside the same navigation bar, toolbar, or card action group.

---

## 4. Code Integration (`coolicons`)

```bash
# React
npm install @coolicons/react

# Vue
npm install @coolicons/vue

# Raw SVG assets
npm install @coolicons/svg
```

- Always pass semantic `className` colors (`currentColor`) so icons follow light/dark theme tokens automatically.
- Mark purely decorative icons `aria-hidden="true"`.
- Provide `aria-label` (or visually hidden text) on every icon-only button.

---

## 5. Figma Icon Audit Checklist (Optional `use_figma` Pass)

Before shipping any Figma screen or component library:

```js
const ALLOWED_SIZES = new Set([12, 16, 20, 24, 32, 40, 48]);
const issues = [];

for (const node of figma.currentPage.findAll(n => n.type === 'INSTANCE' && /icon/i.test(n.name))) {
  const w = Math.round(node.width);
  const h = Math.round(node.height);
  if (w !== h) {
    issues.push({ type: 'NON_SQUARE_ICON', name: node.name, id: node.id, size: `${w}x${h}` });
  } else if (!ALLOWED_SIZES.has(w)) {
    issues.push({ type: 'OFF_SCALE_ICON_SIZE', name: node.name, id: node.id, size: w });
  }
}
return { issueCount: issues.length, issues };
```

- [ ] Same corner profile (`Round` by default) across the entire screen
- [ ] Consistent `2px` stroke weight on line-based variants
- [ ] All icons square and sized to multiples of `4` (`16 / 20 / 24 / 32 / 40`)
- [ ] Color bound to `Icon/*` semantic tokens (no raw hex)
- [ ] Icon-only buttons meet `44 × 44` touch target on mobile and carry accessible labels in code
