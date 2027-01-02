# Sources, Attribution & Licenses

`unslop-uiux` combines curated agent skills and concise engineering references from nine upstream GitHub repositories. The root [Unlicense](../LICENSE) applies only to original material that its authors are entitled to dedicate to the public domain. All upstream copyrights and license conditions remain in effect. See [Third-party notices](../NOTICE.md).

| # | Repository | License | Included / Adapted As | Role in `unslop-uiux` |
|---|---|---|---|---|
| 1 | [flohoeller/affectui](https://github.com/flohoeller/affectui) | [MIT](../modules/affectui/LICENSE) | `modules/affectui/` (copy of `skills/affectui/` + `LICENSE`) | AI agent UI components, runs, tool calls, traces, approvals, theming, checklist, and catalog |
| 2 | [remotion-dev/skills](https://github.com/remotion-dev/skills) | [Remotion License](../modules/remotion-best-practices/LICENSE.md) | `modules/remotion-best-practices/` (router + full Remotion skill references) | Programmatic video creation, React markup, captions, maps, interactivity, rendering |
| 3 | [motiondivision/motion](https://github.com/motiondivision/motion) | [MIT](../licenses/motion-MIT.md) | `modules/figma-motion/references/motion.md` | Curated reference for Motion (`motion/react`, `motion`, `motion-v`) UI animations & springs |
| 4 | [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | [MIT](../licenses/lottie-web-MIT.md) | `modules/figma-motion/references/lottie-web.md` | Curated reference for Bodymovin/Lottie JSON playback, renderers, reduced motion, cleanup |
| 5 | [juliangarnier/anime](https://github.com/juliangarnier/anime) | [MIT](../licenses/anime-MIT.md) | `modules/figma-motion/references/anime.md` | Curated reference for Anime.js timelines, staggers, SVG/Canvas/WebGL, React `createScope` |
| 6 | [elayadesign/ai-design-skills](https://github.com/elayadesign/ai-design-skills) | [MIT](../modules/landing-page-design/LICENSE) / [MIT](../modules/figma-designer/LICENSE) | `modules/landing-page-design/`, `modules/figma-designer/` | Conversion-focused landing page system, anti-slop visual tokens, Figma design workflow |
| 7 | [firmanjp/ui-video-showcase](https://github.com/firmanjp/ui-video-showcase) | [MIT](../modules/ui-video-showcase/LICENSE) | `modules/ui-video-showcase/` (`SKILL.md`, `references/`, `scripts/`, `templates/`, `LICENSE`) | Turn real React sections into 1080p cinematic product videos with 3D tilt, DoF, and MP4 export |
| 8 | [squirrelscan/skills](https://github.com/squirrelscan/skills) | [MIT](../modules/audit-website/LICENSE) | `modules/audit-website/` (`audit-website`, `accessibility-audit`, `performance-audit`, `seo-audit`, `broken-link-checker`, `launch-checklist`, `structured-data-audit`, `agent-experience-audit`, `security-headers`, `squirrelscan`, `LICENSE`) | Website QA audit loop (360–380+ rules), a11y, performance, SEO, links, security headers, launch checklist |
| 9 | [krystonschwarze/coolicons](https://github.com/krystonschwarze/coolicons) | [MIT](../licenses/coolicons-MIT.md) | `modules/icon-system/SKILL.md` | Curated icon system rules (24×24 grid, 2px stroke, 5 variants, Round/Regular/Sharp corners, Figma audit) |

## License boundaries

- MIT notices must accompany copies or substantial portions of the associated material.
- The Remotion skill repository publishes a separate [Remotion License](https://github.com/remotion-dev/skills/blob/main/LICENSE.md). The local copy records the upstream terms, but does not establish permission to redistribute the vendored material. Review eligibility and confirm redistribution permission before redistributing it; exclude the material if permission is not established.
- The Motion, Lottie Web, Anime.js and Coolicons entries describe curated references; their notices are retained for attribution, not as a claim that the entire upstream runtime or asset set is bundled.
- Notices were checked against upstream license files on 2027-01-02; historical source revisions and asset-specific terms have not been comprehensively verified.

## Notes on Repo Size Optimization

The upstream repositories `motiondivision/motion` (~1.67 GB), `airbnb/lottie-web` (~358 MB), and `juliangarnier/anime` (~186 MB) are full runtime/monorepo source trees rather than lightweight agent skill packages. To keep `unslop-uiux-by-yasra` fast to clone and context-efficient for AI agents, those three are distilled into focused reference guides under `references/` instead of vendoring gigabytes of library source code.

Similarly, demo GIFs/media from `firmanjp/ui-video-showcase` were omitted while preserving the full functional skill (`SKILL.md`, `references/`, `scripts/`, `templates/`).
