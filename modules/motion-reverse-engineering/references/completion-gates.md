# Completion gates

Apply before implementation and publication. Document scope, numbered motion spec, target identity and real evidence. Never substitute a self-report for a test.

| Gate | Pass condition |
|---|---|
| target | Exact reference and target source identity, route, viewport, theme, zoom and input established. Analysis-only need not have a destination. |
| evidence | Every selected effect has trigger, start/end, properties, timing/curve, evidence classification, interrupt/exit and known unknowns. Isolate background events. |
| spec | Each effect has an ID, measured/estimated/chosen values and destination mapping if implemented. |
| independent | Readable independently authored target source; no reference bundles, HTML mirrors, or iframes; authorized target reuse identified and new work documented. |
| quality | Relevant build/typecheck passed; modular state and controls, cleanup, keyboard/touch, reduced motion, responsive and performance/overflow checked. List untested items. |
| parity | Compare actual reference and target at equivalent theme, viewport, zoom and state. Repeat/reverse interactions, verify loaded assets, timings and end states; record observed differences. |
| publication | Deploy precisely the verified target source/version and artifact. Test public URL against the local state and assets. |

## Handoff record

Use statuses passed, failed, blocked, not_run, not_applicable. A passed gate needs concrete evidence (file/symbol, command/result, trace, browser observation). Other statuses require a reason. Always include all seven gate keys. Analysis-only requires the first three gates to pass; set the remaining four to not_applicable. Implementation and publication require a real destination mapping: if the target source is unavailable, the spec gate is blocked even when historical reference measurements are available. Publication not requested is not applicable.

```json
{
  "mode": "implementation",
  "target_identity": "repo/branch/commit or exact local path",
  "source_strategy": "independent",
  "gates": {
    "target": {"status":"passed","evidence":["Target package manifest and entrypoint inspected"]},
    "evidence": {"status":"passed","evidence":["M01 CSS trace and hover test"]},
    "spec": {"status":"passed","evidence":["M01 mapped to tooltip component"]},
    "independent": {"status":"passed","evidence":["New readable Tooltip.js and CSS"]},
    "quality": {"status":"blocked","reason":"Mobile and reduced-motion tests unavailable"},
    "parity": {"status":"not_run","reason":"Comparable reference browser unavailable"},
    "publication": {"status":"not_applicable","reason":"Local implementation requested"}
  }
}
```

Modes: analysis, implementation, publication. Source strategy: independent, authorized_target_reuse, none (analysis only), or mirror (historical evidence only, implementation fails). For authorized target reuse add reuse_reason. For passed publication add deployment with source_identity, local_artifact_sha256, deployed_artifact_sha256 and url. Hash a deterministic sorted artifact file manifest. Verify the same artifact via provider release metadata or independently obtained deployed manifest; never invent a hash. If byte parity cannot be verified, mark publication blocked and explain the available evidence.

Run `python scripts/check_handoff.py report.json`. Exit 0: all applicable gates declared passed; independently inspect evidence. Exit 1: valid but incomplete. Exit 2: invalid record. This checks reporting structure, not actual empirical truth.

Keep historical snapshots separate from independent samples. Do not generate video, GIF or recordings unless explicitly requested.
