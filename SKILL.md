---
name: unslop-uiux
description: >-
  Unified anti-slop UI/UX, AI-agent interface, motion, programmatic video showcase,
  and website audit skill. Combines landing page design & Figma tokens (ai-design-skills),
  AI agent UI components (affectui), Motion, Lottie Web, Anime.js, Remotion programmatic
  video, React 3D UI video showcases (ui-video-showcase), and squirrelscan website audits
  (audit-website, accessibility, performance, SEO, broken links, launch checklist). Use
  whenever designing, building, polishing, animating, filming/showcasing, or auditing
  web UI, landing pages, Figma files, AI agent interfaces, or product demo videos.
  Also use for reference website cloning, rebuilding, motion analysis and independent implementation in an existing project.
---

# unslop-UIUX

A unified, progressive-disclosure skill pack that combines **8 open-source UI/UX, motion, video, and website QA sources** into one workflow. Load only the module or reference you need for the current step so context stays lean and sharp.

## Module & Reference Router

| Task / Phase | Load This File | Source |
|---|---|---|
| **Design-to-Code (strict 1:1 slicing from Figma / Penpot / Framer / Sketch)** | [design-to-code](./modules/design-to-code/SKILL.md) | Curated by `yassardaffa1427-ai` |
| **Code-to-Design (read codebase first → design + optional micro-animations)** | [code-to-design](./modules/code-to-design/SKILL.md) | Curated by `yassardaffa1427-ai` |
| **Motion Reverse Engineering (reference website → measured motion → original implementation)** | [motion-reverse-engineering](./modules/motion-reverse-engineering/SKILL.md) | Curated by `yassardaffa1427-ai` with ChatGPT (OpenAI) |
| **Soft polished UI, clean SaaS grids, KPI/funnel cards & mobile onboarding** | [soft-polished-ui](./modules/soft-polished-ui/SKILL.md) | Curated by `yassardaffa1427-ai` |
| **Landing pages, marketing sites, copy & strict visual tokens** | [landing-page-design](./modules/landing-page-design/SKILL.md) | `elayadesign/ai-design-skills` |
| **Figma design systems, variables, auto layout & components** | [figma-designer](./modules/figma-designer/SKILL.md) | `elayadesign/ai-design-skills` |
| **AI agent UI (runs, tool calls, traces, handoffs, approvals)** | [affectui](./modules/affectui/SKILL.md) | `flohoeller/affectui` |
| **Icons (Coolicons 24×24, 2px stroke, 5 variants, Round/Regular/Sharp)** | [icon-system](./modules/icon-system/SKILL.md) | Inspired by `krystonschwarze/coolicons` (MIT) |
| **Figma Motion Timeline, keyframes, easing + Motion, Lottie Web & Anime.js** | [figma-motion](./modules/figma-motion/SKILL.md) | Unified (`motiondivision/motion`, `airbnb/lottie-web`, `juliangarnier/anime` + Figma Motion rules) |
| **Cinematic 1080p MP4 showcase of a React section (3D tilt, DoF)** | [ui-video-showcase](./modules/ui-video-showcase/SKILL.md) | `firmanjp/ui-video-showcase` |
| **Programmatic videos, compositions, captions, maps & Remotion** | [remotion-best-practices](./modules/remotion-best-practices/SKILL.md) | `remotion-dev/skills` |
| **Full website audit & iterative fix loop (380+ rules)** | [audit-website](./modules/audit-website/audit-website/SKILL.md) | `squirrelscan/skills` |
| **Accessibility audit (WCAG, contrast, keyboard, ARIA)** | [accessibility-audit](./modules/audit-website/accessibility-audit/SKILL.md) | `squirrelscan/skills` |
| **Performance audit (Core Web Vitals, LCP/CLS/INP)** | [performance-audit](./modules/audit-website/performance-audit/SKILL.md) | `squirrelscan/skills` |
| **SEO & structured data audit** | [seo-audit](./modules/audit-website/seo-audit/SKILL.md) / [structured-data-audit](./modules/audit-website/structured-data-audit/SKILL.md) | `squirrelscan/skills` |
| **Broken links, security headers, agent UX & launch checklist** | [broken-link-checker](./modules/audit-website/broken-link-checker/SKILL.md) / [security-headers](./modules/audit-website/security-headers/SKILL.md) / [agent-experience-audit](./modules/audit-website/agent-experience-audit/SKILL.md) / [launch-checklist](./modules/audit-website/launch-checklist/SKILL.md) | `squirrelscan/skills` |
| **Squirrelscan CLI/MCP setup & troubleshooting** | [squirrelscan](./modules/audit-website/squirrelscan/SKILL.md) | `squirrelscan/skills` |

## End-to-End Unslop Workflow

When a user asks to build, redesign, polish, showcase, or audit a product UI, follow this sequence (skip steps not relevant to the request):

1. **Context & Strategy (Anti-Slop Foundation)**
   - **When slicing an existing design (Figma / Penpot / Framer / Sketch / screenshot → code):** load [design-to-code](./modules/design-to-code/SKILL.md) FIRST for strict 1:1 fidelity and **zero unrequested additions**.
   - **When working from an existing project/codebase (code → design):** load [code-to-design](./modules/code-to-design/SKILL.md) FIRST to inspect routes, components, props, tokens, real data shapes, and edge states (`Loading`, `Empty`, `Error`, `Populated`) before designing — and optionally attach native interactive micro-animations when requested.
   - For web pages/landing pages: load [landing-page-design](./modules/landing-page-design/SKILL.md) before writing copy, choosing sections, typography, spacing, radius, colors, or icons.
   - For the signature **Soft Polished UI & Clean SaaS** aesthetic (pastel radial visual stages, 3+2 bento grids, pill-first controls, KPI/funnel cards, mobile onboarding): load [soft-polished-ui](./modules/soft-polished-ui/SKILL.md).
   - For consistent, polished icons (`24×24` grid, `2px` stroke, 5 variants: `Line`, `Duocolor`, `Duotone`, `Fill`, `Bulk`, default `Round`): load [icon-system](./modules/icon-system/SKILL.md).
   - For Figma work: load [figma-designer](./modules/figma-designer/SKILL.md).
2. **AI Agent UI & Specialized Components**
   - If the UI surfaces agent runs, tool calls, traces, approvals, context, or AI chat: load [affectui](./modules/affectui/SKILL.md) and its [checklist](./modules/affectui/checklist.md) and [theming](./modules/affectui/theming.md).
3. **Motion & Micro-Interactions (`figma-motion`)**
   - **For website cloning, rebuilding or adapting micro-interactions from a reference website, codebase, or recording:** first load [motion-reverse-engineering](./modules/motion-reverse-engineering/SKILL.md). Follow evidence → motion spec → independently authored target code → verification. Never substitute captured HTML, production bundles or mirrored sites. Enforce the seven [completion gates](./modules/motion-reverse-engineering/references/completion-gates.md), verify exact local source before publishing, and do not generate video or GIF unless explicitly requested.
   - Load [figma-motion](./modules/figma-motion/SKILL.md) for **all** animation work.
   - **When animating inside Figma:** author **Figma Motion Timeline** keyframes, `animationStyles`, `TextStagger`, and `timelines` on descendant nodes FIRST — **do NOT jump straight to MP4/GIF export.** If Figma MCP is unavailable, output a copy-ready Motion Timeline Spec Table instead of silently exporting video.
   - **When implementing animations in web code**, pick the reference inside `modules/figma-motion/references/`:
     - React UI states, drawers, tabs, layout FLIP, scroll-linked motion → [motion.md](./modules/figma-motion/references/motion.md)
     - After Effects / Bodymovin JSON illustrations & icons → [lottie-web.md](./modules/figma-motion/references/lottie-web.md)
     - Lightweight JS timelines, staggers, SVG/Canvas/WebGL → [anime.md](./modules/figma-motion/references/anime.md)
   - Always animate compositor properties (`transform`, `opacity`, `clip-path`), respect `prefers-reduced-motion`, and clean up instances/scopes on unmount.
4. **Product Video & Showcase (When Requested)**
   - Film an existing React section in 3D with camera tour & MP4 export → [ui-video-showcase](./modules/ui-video-showcase/SKILL.md)
   - Build a programmatic video composition (captions, maps, scenes, audio) → [remotion-best-practices](./modules/remotion-best-practices/SKILL.md)
5. **Website Audit & QA Fix Loop**
   - Run the website audit loop with [audit-website](./modules/audit-website/audit-website/SKILL.md) (or focused audits in `modules/audit-website/`).
   - Map findings to source code, fix in batches, and re-audit until targets pass. Before running a billed cloud audit, inform the user of credit cost and offer `--offline` / `--no-publish`.

## Non-Negotiable Anti-Slop Guardrails

- **One clear hierarchy per view:** avoid generic rainbow gradients, cluttered card grids, and template SaaS clichés.
- **Purposeful motion:** every animation explains state change, spatial relationship, or focus — never bounce everything on load.
- **Real accessibility:** semantic HTML, focus states, keyboard support, sufficient contrast, and `prefers-reduced-motion`.
- **Measure & verify:** run typecheck/build and audit live behavior with `audit-website` before declaring UI work done.
- **Figma Auto Layout & `4 / 6 / 8` Gap Audit:** when generating Figma UI (cards, navbars, headers, dashboards), never leave structural children on `ABSOLUTE` positioning — use nested Auto Layout, restrict `ABSOLUTE` to true overlays/decorations, and audit every gap/padding to clean multiples of `4 / 6 / 8` (`0, 4, 6, 8, 12, 16, 20, 24, 32, 40, 48, 64`). See [figma-designer](./modules/figma-designer/SKILL.md#auto-layout--gap-audit-zero-absolute-rule).
- **Respect attribution:** see [sources-and-licenses.md](./references/sources-and-licenses.md) for all upstream credits and licenses.

## Validation

Run the included validator after editing skills or links:

```bash
python scripts/validate_skill.py
```
