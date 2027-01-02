# Workflow UIUX by Yasra

A collection of UI/UX skills that guides AI agents through design, implementation, and review.

Build interfaces from scratch or improve existing designs without losing their visual identity. Each workflow defines how agents handle Auto Layout, responsive layouts, component reuse, spacing, and design validation.

## Workflow

| Design from scratch | Design refactoring |
| --- | --- |
| Brief → foundations → components → screens | Source analysis → component mapping → bottom-up Auto Layout → visual audit |

Use consistent 4/6/8 spacing, reuse existing components, and test layouts at different viewport widths. When refactoring, preserve the approved design and existing tokens.

## What it does

| Area | Modules |
| --- | --- |
| UI & design systems | [Figma Designer](./modules/figma-designer/SKILL.md), [Soft Polished UI](./modules/soft-polished-ui/SKILL.md), [Landing Pages](./modules/landing-page-design/SKILL.md), [Icon System](./modules/icon-system/SKILL.md) |
| AI interfaces | [AffectUI](./modules/affectui/SKILL.md) |
| Design engineering | [Code to Design](./modules/code-to-design/SKILL.md), [Design to Code](./modules/design-to-code/SKILL.md) |
| Motion & video | [Motion Reverse Engineering](./modules/motion-reverse-engineering/SKILL.md), [Figma Motion](./modules/figma-motion/SKILL.md), [UI Video Showcase](./modules/ui-video-showcase/SKILL.md), [Remotion](./modules/remotion-best-practices/SKILL.md) |
| Quality assurance | [Website Audit](./modules/audit-website/audit-website/SKILL.md) |

## Preview

![Soft Polished UI dashboard](./assets/soft-polished-ui/email-analytics-dashboard.jpg)

<details>
<summary>More design examples</summary>

![Budgea mobile UI](./assets/budgea-figma-example.jpg)
![Weather and KPI widgets](./assets/soft-polished-ui/weather-kpi-funnel.jpg)
![Learning dashboard](./assets/soft-polished-ui/learning-platform-dashboard.jpg)

</details>

## Installation

Clone into your agent's skills directory. The existing skill identifier is retained for compatibility.

```bash
git clone https://github.com/yassardaffa1427-ai/workflow-uiux.git ~/.agents/skills/unslop-uiux
```

For project-local installation, use `.agents/skills/unslop-uiux`; for Claude Code, use `~/.claude/skills/unslop-uiux`. Other agents may require their own skill configuration.

Example prompts:

- Create a responsive finance dashboard in Figma.
- Refactor this existing UI with Auto Layout while preserving its appearance.
- Analyze a reference interaction and implement it independently.

## Validation

Read [SKILL.md](./SKILL.md) for routing and completion rules. Inspect the output, fix issues, and repeat the audit. Results depend on the agent and its available tools.

```bash
python scripts/validate_skill.py
```

## Credits & license

Maintained by [Yassar Daffa](https://github.com/yassardaffa1427-ai). See [Contributors](./CONTRIBUTORS.md), [Changelog](./CHANGELOG.md), [NOTICE](./NOTICE.md) and [upstream sources and licenses](./references/sources-and-licenses.md).

[Unlicense](./LICENSE) applies only to eligible original material; upstream content retains its respective licenses. Remotion material follows the [Remotion License](./modules/remotion-best-practices/LICENSE.md), not MIT or Unlicense. Redistribution permission for included Remotion material has not been confirmed; verify permission or exclude it before redistribution.
