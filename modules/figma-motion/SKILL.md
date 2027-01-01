---
name: figma-motion
description: >-
  Unified motion & animation skill combining Figma Motion Timeline authoring
  (manual keyframes, timeline duration, animation styles, easing, TextStagger,
  Smart Animate specs) with code-based animation references: Motion (React/JS/Vue),
  Lottie Web (Bodymovin JSON), and Anime.js (timelines, staggers, SVG/Canvas/WebGL).
  Use whenever the user asks to animate a Figma frame/component, build a motion
  timeline in Figma, spec keyframes/easing, or implement web UI animations.
  Never jump straight to MP4/GIF export when the user wants Figma motion timeline work.
---

# Figma Motion & Unified Animation

This single module unifies **Figma Motion Timeline rules** with all animation engine references in `unslop-UIUX` ([Motion](./references/motion.md), [Lottie Web](./references/lottie-web.md), [Anime.js](./references/anime.md)).

> **CRITICAL RULE — Timeline First, Not MP4/GIF First:**
> When the user asks to animate a design **in Figma**, **DO NOT** immediately export an MP4/GIF or switch to Remotion/`ui-video-showcase`.
> Build the **motion timeline directly on the Figma nodes** (keyframes, timeline duration, animation styles, easing). Only export video (`export_video` or Remotion) when the user explicitly asks for an MP4/GIF export, or strictly for low-res diagnostic frame verification after the timeline exists.

---

## 1. Choose the Right Target

| User Intent | Action | Reference |
|---|---|---|
| **Animate inside a Figma file** (with Figma MCP / `use_figma`) | Author native Figma Motion Timeline keyframes, `animationStyles`, and `timelines` on descendant nodes | Section 2 below |
| **Design Figma motion without MCP access** (e.g., plain chat / GPT Plus) | Do **not** fake an MP4/GIF. Output a copy-ready **Figma Motion Timeline Spec Table** + Smart Animate frame breakdown | Section 3 below |
| **Simple UI micro-interactions in code** (hover, press, focus, fade/slide, toggle) | **Native code first** — CSS `transition` / `@keyframes`, WAAPI (`element.animate()`), native platform APIs | No extra dependency |
| **Complex React / Next.js / Vue / Vanilla UI animations** (springs, `layoutId` FLIP, scroll-linked) | Use Motion (`motion/react`, `motion`, `motion-v`) | [references/motion.md](./references/motion.md) |
| **Play After Effects / Bodymovin JSON vector animations** | Use Lottie Web | [references/lottie-web.md](./references/lottie-web.md) |
| **Orchestrated JS timelines, staggers, SVG/Canvas/WebGL** | Use Anime.js (`createTimeline`, `stagger`, `createScope`) | [references/anime.md](./references/anime.md) |
| **Export a cinematic 1080p MP4 showcase of a React section** | Hand off to `ui-video-showcase` (only when MP4 requested) | [../ui-video-showcase/SKILL.md](../ui-video-showcase/SKILL.md) |
| **Build a programmatic video composition (Remotion)** | Hand off to `remotion-best-practices` (only when video requested) | [../remotion-best-practices/SKILL.md](../remotion-best-practices/SKILL.md) |

---

## 2. Figma Motion Timeline Rules (When Figma MCP Is Connected)

Always load `figma-use` alongside `figma-use-motion` before calling `use_figma` for motion work.

### Exposed Motion API Surface
- `node.manualKeyframeTracks` / `node.applyManualKeyframeTrack(field, track)` / `node.removeManualKeyframeTrack(field)` — add, replace, or remove manual keyframe tracks (transforms, opacity, fills, strokes, effects).
- `node.animationStyles` / `node.applyAnimationStyle(styleId, presetData?)` / `node.removeAnimationStyle(id)` — apply or remove animation styles.
- `node.timelines` / `node.setTimelineDuration(id, durationSeconds)` — read/write the containing top-level frame timeline duration (**in seconds**).
- `figma.motion.figmaAnimationStyles()` — discover built-in animation styles (including `TextStagger` for character/word/line reveals).
- Local custom animation styles: `figma.getLocalCustomAnimationStylesAsync`, `figma.createCustomAnimationStyle`.

### Mandatory Authoring Rules
1. **Runtime gating — bail fast:** If a motion API throws `"<name>" is not a supported API`, stop immediately and inform the user that Figma Motion APIs are not enabled in this session. Do not retry blindly.
2. **Never animate the top-level frame itself:** Keyframe/animate **descendant** nodes inside the top-level frame (which owns the timeline).
3. **Public transform field names only:** Use `TRANSLATION_X`, `TRANSLATION_Y`, `ROTATION`, `SCALE_X`, `SCALE_Y`, `SCALE_XY` — never internal `MOTION_*` scenegraph names.
4. **Public easing enums only:** Use `{ type: 'EASE_OUT', easingFunctionCubicBezier?: …, easingFunctionSpring?: … }`. For ease-in-out use **`EASE_IN_AND_OUT`** (or `EASE_IN_AND_OUT_BACK`) — never `EASE_IN_OUT` or `OUT_CUBIC`.
5. **Timeline duration is in seconds:** Extend duration via `setTimelineDuration(id, seconds)` when needed; never shorten an existing timeline unless the user explicitly asks.
6. **Text reveals use `TextStagger`:** Discover `TextStagger` via `figma.motion.figmaAnimationStyles()` first. Preserve editable text, formatting, and wrapping. Remember its `duration` is the **total stagger span**, not per-character duration.
7. **3D motion requires separate gating:** For 3D tilt/flip/perspective (`TRANSFORM_3D_ROTATION_X` / `_Y`), verify 3D transform API availability and build the static scene first.
8. **Resting-state rule & verification:** `get_screenshot` shows only the resting state. To verify motion visually *after* building the timeline, run `export_video` on the **top-level frame** at low size/fps (`WIDTH: 320`–`768`, `fps: 5`–`10`, `quality: "low"`), sample key frames, batch fixes in one pass, and stop once verified.

### Recommended Anti-Slop Timing Presets
| Motion Type | Duration | Stagger | Easing |
|---|---|---|---|
| Micro-feedback (press, toggle, pill switch) | `0.15s–0.22s` | — | `EASE_OUT` / snappy spring |
| Card / widget entrance | `0.35s–0.50s` | `0.05s–0.08s` | `EASE_OUT` (cubic `[0.22, 1, 0.36, 1]`) |
| Modal / sheet / drawer | `0.28s–0.40s` | — | `EASE_IN_AND_OUT` |
| Data bar / KPI counter reveal | `0.60s–0.90s` | `0.04s–0.06s` | `EASE_OUT` |
| Subtle ambient accent | `1.80s–3.00s` | — | `EASE_IN_AND_OUT` (gentle, low amplitude) |

---

## 3. Fallback Spec Rule (When AI Has NO Figma MCP Access)

If you are running in an environment that **cannot** execute `use_figma` (for example, standard GPT Plus chat without a connected Figma MCP server):
1. **Explicitly tell the user** that direct editing of the Figma Motion Timeline requires a connected Figma MCP tool.
2. **Do NOT silently substitute an MP4 or GIF export.**
3. Output a clean **Figma Motion Timeline Spec Table** covering every animated layer so the user (or an MCP-connected agent) can apply it immediately:

| Layer | Property | Start (s) | End (s) | From → To | Easing | Notes |
|---|---|---|---|---|---|---|
| `Hero / Title` | `TRANSLATION_Y` + `OPACITY` | `0.00` | `0.45` | `+16px, 0%` → `0px, 100%` | `EASE_OUT` | Or `TextStagger` by word |
| `Card / KPI-1` | `TRANSLATION_Y` + `OPACITY` | `0.12` | `0.52` | `+20px, 0%` → `0px, 100%` | `EASE_OUT` | `0.06s` stagger per card |
| `Progress / Bar` | `SCALE_X` | `0.30` | `1.00` | `0.0` → `1.0` | `EASE_OUT` | Origin left |

Also note the **prototype / Smart Animate alternative** (identical layer names across `Frame A` → `Frame B`, trigger `On Tap` / `After Delay`, transition `Smart Animate`).

---

## 4. Consolidated Web Animation Engine References

All three web animation library guides live inside this module for progressive disclosure:

- **[Motion (`motiondivision/motion`)](./references/motion.md)** — React (`motion/react`), Vanilla JS (`motion`), Vue (`motion-v`), springs, `AnimatePresence`, `layoutId`, scroll-linked progress, `<MotionConfig reducedMotion="user">`.
- **[Lottie Web (`airbnb/lottie-web`)](./references/lottie-web.md)** — Bodymovin/After Effects JSON playback, SVG vs Canvas vs HTML renderers, React wrapper with cleanup & `prefers-reduced-motion`, `lottie_light.min.js`.
- **[Anime.js (`juliangarnier/anime`)](./references/anime.md)** — Modern ESM API (`animate`, `createTimeline`, `stagger`, `createScope`), SVG/Canvas/WebGL, counter animations, React cleanup.

## 5. Non-Negotiable Motion Guardrails

1. **Native code first:** prefer native CSS transitions/keyframes, Web Animations API (WAAPI), and platform-native APIs before adding external animation libraries.
2. **Purposeful choreography:** every animation clarifies state change, hierarchy, or feedback — never bounce everything on load.
2. **Compositor properties first:** prefer transform (`x`, `y`, `scale`, `rotate`), `opacity`, and `clip-path`.
3. **Accessibility:** always account for `prefers-reduced-motion` (resting/settled state with no infinite loops).
4. **Clean up on unmount:** always call `anim.destroy()` (Lottie) or `scope.revert()` (Anime.js).
5. **Pre-flight check before claiming done:** verify exact field names, public easing enums, timeline duration in seconds, and resting vs animated state.
