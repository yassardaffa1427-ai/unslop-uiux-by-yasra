---
name: isometric-3d-icon
description: >-
  High-detail stylized isometric 3D icon and miniature diorama system for general
  UI/UX web assets (travel, SaaS, fintech, e-commerce, nature, logistics, tech, etc.)
  and Spline 3D scene authoring. Locks a strict orthographic isometric camera angle
  (X: -35.264°, Y: 45°, Z: 0°), cutaway plinth base, soft matte-clay materials paired
  with glossy translucent water, 3-tier detail density, soft studio lighting, and
  copy-ready prompts + Spline/web export rules. Use whenever generating, prompting,
  reviewing, or building 3D isometric icons, miniature scenes, or Spline 3D web assets.
---

# Isometric 3D Icon & Diorama System

A style-locked, **general-purpose** skill for creating cohesive, high-detail **3D isometric icons and miniature dioramas** for UI/UX websites — usable both for **image generation prompts** and **live 3D authoring in Spline**.

> **Golden Rule — Angle Lock First:**
> Every asset in a collection **must share the exact same orthographic isometric camera angle**. Never mix perspective shots, top-down angles, or random Y rotations across cards/sections on the same website.

---

## 1. Locked Isometric Camera Standard (Non-Negotiable)

| Parameter | Locked Value (True Isometric) | Notes |
|---|---|---|
| **Projection** | **`Orthographic`** (0% perspective / no vanishing point) | Mandatory so parallel edges stay strictly parallel across all assets. |
| **Camera Rotation X (Pitch)** | **`-35.264°`** *(exact `arctan(1/√2)`)* | Use `-30°` *only* if matching a dimetric 2:1 grid — pick one per project and never mix. |
| **Camera Rotation Y (Yaw)** | **`45°`** *(front-right diamond view)* | Keeps the front corner pointing straight toward the viewer. |
| **Camera Rotation Z (Roll)** | **`0°`** | Strictly level horizon. |
| **Framing & Margin** | `15%–20%` breathing margin around the silhouette | Prevent protruding trees, clouds, or roofs from clipping at the edges. |

---

## 2. Visual DNA (Stylized High-Detail Miniature)

### A. Cutaway Plinth / Diorama Base
Ground every icon/scene on a clean, solid miniature base slab:
- **Square / Rounded-Square Tile (default):** thick slab with rounded bevels (`radius: 6%–10%` of base width).
- **Organic Oval / Island Base (optional):** smooth curved rim for parks, gardens, or floating islands.
- **Layered Side Strata:** show subtle material cross-sections along the base rim (stone border, warm soil/sand layers, rock cliff, or **translucent turquoise water slice**).

### B. Three-Tier Detail Density (General Scope)
Works for *any* domain — travel landmarks, nature, SaaS analytics hubs, fintech vaults, logistics warehouses, cafés, smart homes, AI/server islands:

| Tier | Proportion | Role | Examples (General) |
|---|---|---|---|
| **Macro** | 1 focal hero | Unmistakable silhouette at thumbnail size (`64–96px`) | Temple, canyon arch, tower, store, cloud server, vault, office cube |
| **Meso** | 2–5 supporting forms | Structure & flow around the hero | Curved paths, bridges, layered trees, terraces, docks, solar panels, desks |
| **Micro** | Scattered accents | Handcrafted miniature richness without clutter | Stepping stones, flowers, pebbles, mini clouds, ripples, lanterns, tiny people/boats |

### C. Material & Shader Palette
- **Primary Surfaces (Soft Matte Clay):** smooth chamfered geometry, subtle rounded edges, no razor-sharp corners.
  - `Roughness`: `0.65–0.85` · `Metalness`: `0.0`
  - Soft warm neutrals, dusty greens, terracotta, sandstone, muted wood, cream plaster.
- **Accent Water / Glass (Controlled Gloss):**
  - `Roughness`: `0.10–0.22` · slight transparency / Fresnel rim
  - Shallow turquoise (`#7EE8E1`) fading to deeper teal (`#2A8C94`) with subtle white ripple lines.
- **Soft Foliage / Clouds / Snow:** slightly rounded clustered primitives (layered cones, soft spheres, rounded voxel clusters for stylized tech/cherry themes) with gentle subsurface warmth.

### D. Studio Lighting & Atmosphere
- **Key Light (Warm Soft Sun):** directional light from **upper-left** (`elevation 45°–55°`, subtle warm tint `#FFF6E6`), casting **soft diffused shadows** toward the bottom-right.
- **Fill / Ambient (Cool Pastel Bounce):** low-contrast hemisphere/environment fill so shadowed planes stay clean and luminous — **never crushed pure black**.
- **Contact AO:** soft ambient occlusion in crevices, beneath trees/buildings, and under the plinth slab to anchor the diorama on its surface.
- **Background:** clean **solid pastel tone** harmonizing with the scene *or* **transparent PNG/alpha** for direct placement over UI cards and hero sections.

---

## 3. Spline 3D Authoring Guide

Use this exact setup when building or generating isometric 3D icons in **Spline**:

### Camera Setup
1. Select **Camera** → switch Projection from `Perspective` to **`Orthographic`**.
2. Set Rotation to:
   - **`X`: `-35.264`**
   - **`Y`: `45`**
   - **`Z`: `0`**
3. Adjust **Zoom** so the entire plinth + tallest hero element sits centered with `15%–20%` margin.
4. Lock the camera layer (`🔒`) so accidental orbits never break angle consistency across exported assets.

### Clean Scene Hierarchy
```text
Scene_Root
├── Lighting_Rig
│   ├── Key_Directional_Warm
│   ├── Fill_Ambient_Cool
│   └── Contact_Shadow_Plane (optional, matte receive-only)
└── Diorama_Asset
    ├── Base_Plinth            # Rounded square or oval layered slab
    ├── Hero_Subject           # Macro focal landmark / main icon object
    ├── Props_Meso             # Trees, bridges, paths, secondary blocks
    └── Details_Micro          # Pebbles, flowers, clouds, ripples, signage
```

### Material Layering in Spline
- **Clay / Terrain / Walls:** `Color` (slightly desaturated) + `Lighting` (Lambert/Phong, high roughness) + subtle `Noise` bump (low strength) or soft `Depth` gradient for richness.
- **Water:** `Color` gradient (shallow turquoise → deep teal) + `Fresnel` (soft white edge) + low-roughness specular highlight + gentle opacity.
- **Soft Bevels:** add small `Corner` / `Bevel` values to all extruded cubes, slabs, and architectural roofs so key light catches soft highlights.

### Subtle Web-Ready Motion (Spline States)
Keep interactive motion restrained so it complements **`figma-motion`** and **`soft-polished-ui`**:
- **Idle:** gentle vertical bob on clouds/boats (`±2–4px`, `2.5s–4s`, `Ease In Out`).
- **Hover:** subtle plinth lift (`Y +6px`) or tiny tilt (`±2°`, `0.25s`, spring/ease-out).
- **Avoid:** continuous spinning cameras that break the locked isometric angle.

### Export & Web Performance Specs
- **Static UI Assets (Hero / Cards / Feature Grid):** Export `PNG` with **Transparent Background** at `1024×1024` or `2048×2048` (`2x`), then compress to `WebP`/`AVIF` for fast LCP.
- **Interactive Embeds (`<spline-viewer>` / `@splinetool/react-spline`):**
  - Keep geometry clean (reuse instanced primitives for trees, stones, tiles).
  - Limit dynamic shadows to 1 key directional light.
  - Lazy-load embeds below the fold and provide a static isometric PNG fallback for low-power devices / `prefers-reduced-motion`.

---

## 4. Angle-Locked Prompt Template (For Image Generation)

Replace `[SUBJECT]`, `[PROPS]`, `[MICRO_DETAILS]`, `[PALETTE]`, and `[BG]` — **keep the camera, lighting, and material clauses locked verbatim** so every asset matches the exact same family:

```text
High-detail stylized isometric 3D diorama icon of [SUBJECT],
strictly orthographic isometric projection, fixed camera angle 45 degrees yaw and 35.264 degrees pitch down, zero perspective distortion,
sitting cleanly on a thick rounded-square cutaway plinth base with layered terrain/material edges,
featuring [PROPS] and handcrafted micro details including [MICRO_DETAILS],
soft matte clay materials with smooth beveled rounded edges (no harsh sharp corners), subtle glossy translucent turquoise water/glass accents if applicable,
warm soft diffused studio key light from upper-left casting gentle shadows to bottom-right, cool ambient fill, soft ambient occlusion, crisp tactile miniature craftsmanship,
centered with generous breathing margin, [PALETTE] harmonious pastel color palette,
clean [BG: solid pastel / pure transparent white] background, no text, no watermark, no floating clutter.
```

---

## 5. Anti-Slop Consistency Checklist

Before approving any isometric 3D asset for a website:

- [ ] **Exact same camera angle** (`Orthographic`, `X: -35.264°`, `Y: 45°`, `Z: 0°`) across every asset in the set.
- [ ] **Plinth/base style matches** across siblings (consistent slab thickness, bevel softness, and edge treatment).
- [ ] **Light comes from upper-left**, shadows fall softly to bottom-right on all icons.
- [ ] **Readable silhouette at `64–96px`**, lush detail visible at hero size (`400–800px`).
- [ ] **Consistent material finish** (matte clay + selective glossy water/glass; no random hyper-realistic textures mixed with plastic primitives).
- [ ] **Clean edges / transparent or matching pastel background** with `15%–20%` margin.
- [ ] **Optimized for web:** compressed WebP/AVIF for static renders, instanced meshes + lazy loading for live Spline embeds.

---

## 6. Style References

Visual benchmarks for this system:

| Alpine Forest | Bali Island | Zen Garden |
|---|---|---|
| ![Alpine Forest](../../assets/isometric-3d-icon/ref-alpine-forest.jpg) | ![Bali Island](../../assets/isometric-3d-icon/ref-bali-island.jpg) | ![Zen Garden](../../assets/isometric-3d-icon/ref-zen-garden.jpg) |

| Canyon Dam | Great Wall | Torii & Sakura |
|---|---|---|
| ![Canyon Dam](../../assets/isometric-3d-icon/ref-canyon-dam.png) | ![Great Wall](../../assets/isometric-3d-icon/ref-great-wall.jpg) | ![Torii Sakura](../../assets/isometric-3d-icon/ref-torii-sakura.jpg) |
