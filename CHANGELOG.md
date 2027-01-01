# Changelog

All notable changes to `unslop-UIUX` are documented here.

## [Unreleased]

### Improved
- Mandatory automatic module routing from short product prompts, including dependency loading when individual modules are invoked.
- Evidence-based completion gate for Auto Layout, gap and token binding, component state coverage, icon instance swaps, accessibility and prototype preservation; fix and re-audit before reporting completion.
- Align Figma spacing and icon-system requirements, and document scoped exceptions and blocked checks.

## [v1.6.0] - 2027-01-01

### Improved
- Motion Reverse Engineering v1.1: independent implementation, seven evidence-based completion gates, source and deployment identity checks, handoff validator, and stricter accessibility/performance verification.
- Route clone/rebuild requests through the motion evidence workflow. Maintain native-first animation and do not generate recordings, MP4 or GIF unless explicitly requested.
- Mark the historical UI Stacks snapshot as analysis evidence only, not independent implementation or local/deployment parity.

## [v1.5.0] - 2027-01-01

### Added
- **Motion Reverse Engineering** module for reference-to-project interaction transfer, with source/runtime inspection, evidence-backed motion specs, target-native implementation and desktop/mobile verification.
- Motion routing in the master skill and Code-to-Design module.
- Contributor documentation crediting ChatGPT (OpenAI) for the AI-assisted module contribution.

## [v1.4.0] - 2027-01-01

### Added
- **`modules/design-to-code/SKILL.md`** — strict **1:1 Design-to-Code slicing** workflow for Figma and Figma alternatives (Penpot, Framer, Sketch, Lunacy, or exported specs/screenshots):
  - Extracts exact layout, Auto Layout, spacing, radii, typography, colors, icons, assets, verbatim copy, and states before coding.
  - **Zero Unrequested Additions** hard ban list (prevents AI from adding extra badges, sections, gradients, glows, rewritten copy, or unsolicited animations/libraries).
  - Clean native Auto Layout → Flex/Grid mapping and visual parity verification checklist.
- Updated root `SKILL.md` router/workflow and `README.md`.

## [v1.3.1] - 2027-01-01

### Added
- **Native Code First rule** in `modules/code-to-design/SKILL.md` and `modules/figma-motion/SKILL.md` — prioritize native CSS transitions/`@keyframes`, Web Animations API (WAAPI), and platform-native APIs before adding external animation libraries (`motion`, `lottie-web`, `animejs`).

## [v1.3.0] - 2027-01-01

### Added
- **`modules/code-to-design/SKILL.md`** — mandatory **Read Codebase First → Design** workflow:
  - Inspects routes, design tokens, components/props, real data shapes & edge states (`Loading`, `Empty`, `Error`, `Populated`), user flows, and copy/i18n before designing.
  - Integrates optional **interactive micro-animations** mapped directly to real code states (hover/press, tabs/filters, toggles, async actions, drawers/modals, KPI bars, staggered entrances) paired with `modules/figma-motion/`.
- Updated root `SKILL.md` router/workflow and `README.md`.

## [v1.2.2] - 2026-12-31

### Added
- **`modules/icon-system/SKILL.md`** — Coolicons-inspired icon system rules (`24×24` grid, `2px` stroke, 5 variants: `Line`, `Duocolor`, `Duotone`, `Fill`, `Bulk`, 3 corner profiles defaulting to `Round` `4px`, Figma component & override rules, code integration, and `use_figma` icon size audit script).
- Updated root `SKILL.md`, `README.md`, and `references/sources-and-licenses.md`.

## [v1.2.1] - 2026-12-31

### Added
- **Auto Layout & `4 / 6 / 8` Gap Audit rule** in `modules/figma-designer/SKILL.md` (with copy-ready `use_figma` audit script), `modules/soft-polished-ui/SKILL.md`, and root `SKILL.md` guardrails.
  - Bans unnecessary `ABSOLUTE` positioning on structural Figma elements (cards, navbars, headers, sidebars, dashboard grids) and defines explicit overlay exceptions.
  - Enforces clean `4 / 6 / 8` spacing/gap rhythm (`0, 4, 6, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96`).

## [v1.2.0] - 2026-12-30

### Added
- **`modules/figma-motion/SKILL.md`** — unified animation skill combining:
  - New **Figma Motion Timeline rules** (manual keyframes, `animationStyles`, `TextStagger`, `timelines` in seconds, public transform fields & easing enums, anti-premature-MP4 rule, runtime gating, and no-MCP Timeline Spec fallback).
  - Consolidated references moved under `modules/figma-motion/references/`: `motion.md`, `lottie-web.md`, and `anime.md`.

### Changed
- Updated root `SKILL.md` router, `README.md`, and `references/sources-and-licenses.md` to route all animation work through `modules/figma-motion/`.

## [v1.1.0] - 2026-12-30

### Added
- **`modules/soft-polished-ui/SKILL.md`** — curated **Soft Polished UI** style rulebook extracted from 11 real-world SaaS, bento grid, analytics KPI/funnel, process card, stacked folder, and mobile onboarding references (renamed from `soft-bento-ui`).
- Added 3 Figma dashboard example outputs under `assets/soft-polished-ui/` (`weather-kpi-funnel.jpg`, `email-analytics-dashboard.jpg`, `learning-platform-dashboard.jpg`) and linked them in `README.md` and `modules/soft-polished-ui/SKILL.md`.
- Wired `soft-polished-ui` into the root `SKILL.md` router and `README.md`.
- Added Budgea Figma UI example screenshot (`assets/budgea-figma-example.jpg`) to `README.md`.

## [v1.0.0] - 2026-12-29

### Added
- **Unified `unslop-uiux` master skill (`SKILL.md`)** with progressive-disclosure routing across design, AI-agent UI, motion, video showcase, and website QA audits.
- **`modules/affectui/`** — imported from [flohoeller/affectui](https://github.com/flohoeller/affectui) (`SKILL.md`, `INSTRUCTIONS.md`, `checklist.md`, `theming.md`, examples, `references/catalog.md`, `LICENSE`).
- **`modules/remotion-best-practices/`** — imported from [remotion-dev/skills](https://github.com/remotion-dev/skills) (complete router and reference guides).
- **`modules/landing-page-design/` & `modules/figma-designer/`** — imported from [elayadesign/ai-design-skills](https://github.com/elayadesign/ai-design-skills).
- **`modules/ui-video-showcase/`** — imported from [firmanjp/ui-video-showcase](https://github.com/firmanjp/ui-video-showcase) (`SKILL.md`, `references/`, `scripts/`, `templates/`, `LICENSE`). Heavy demo GIFs omitted to keep repo lean.
- **`modules/audit-website/`** — imported from [squirrelscan/skills](https://github.com/squirrelscan/skills) (`audit-website`, `accessibility-audit`, `performance-audit`, `seo-audit`, `broken-link-checker`, `launch-checklist`, `structured-data-audit`, `agent-experience-audit`, `security-headers`, `squirrelscan`, `LICENSE`).
- **`references/motion.md`** — curated guide for [motiondivision/motion](https://github.com/motiondivision/motion).
- **`references/lottie-web.md`** — curated guide for [airbnb/lottie-web](https://github.com/airbnb/lottie-web).
- **`references/anime.md`** — curated guide for [juliangarnier/anime](https://github.com/juliangarnier/anime).
- **`references/sources-and-licenses.md`** — full attribution table and repository size optimization notes.
- **`scripts/validate_skill.py`** — automated check for YAML frontmatter and relative markdown links.
- **`README.md`** — Indonesian/English documentation and installation guide.
