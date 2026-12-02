# Lightweight authoring-effort log (optional unless evaluating methodology)

Maintain `events.jsonl` for meaningful actions; include observable evidence when possible. A log is **not** a transcription of private reasoning or a line-by-line source diff.

```json
{"id":"e001","phase":"modeling","action":"create_component","target":"upper_ring","scope":"local","outcome":"success","evidence":"commands/e001.txt","note":"Created first ring profile"}
{"id":"e002","phase":"validation","action":"visual_compare","target":"silhouette","scope":"global","outcome":"failed","evidence":"renders/front.png","note":"Outer width does not match reference"}
{"id":"e003","phase":"repair","action":"modify_parameter","target":"upper_ring.radius","scope":"local","outcome":"success","evidence":"diffs/e003.patch","note":"Adjusted radius and rerendered"}
```

Valid phases: `setup`, `engine_development`, `reference_analysis`, `modeling`, `validation`, `repair`, `export`, `evaluation`.

Keep infrastructure/tool failures distinct from wrong asset parameters and interpretation mistakes. Distinguish local changes to description, affected geometry, and actual recompilation scope. Commands, clicks, lines of code, API calls and new algorithms are *not* equivalent units. Report categories, errors, correction loops, dependencies, significant regressions and reuse separately. Do not fabricate token usage, active AI time, or invisible tool actions. If instrumentation captures only subprocesses, label that coverage. Retrospective self-report is not independent telemetry.

When comparing methods, hold the brief, tools available to each author, acceptance criteria, atlas policy and review views constant where possible. Record the sample count and any mismatch in tool maturity or observation coverage. Narrow checks in prior trials missed unsupported parts, local bevel stretch and loss of ornament. Use matched local views and a known-good and known-bad example to check whether each metric can reveal the relevant defect. Limit conclusions to the trials observed.
