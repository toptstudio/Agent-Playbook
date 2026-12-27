# Video Frame Extractor — Project Rules

## Product constraints

- Video processing and frame extraction stay in the browser. Do not add an upload endpoint or analytics service without explicit authorization.
- Preserve locale loading, RTL behavior and the vtf-locale preference.
- Preserve the vtf-theme preference, guide/privacy/app navigation, metadata, service-worker scope/cache and existing output/download formats unless the task explicitly changes them.
- Base privacy statements on actual storage, service-worker, advertising and hosting behavior. Local processing does not mean the whole site is offline or request-free.

## Frontend verification

Follow the central UI/code standards and audit protocol. The audit and workflow tools live in tools/video-frame-extractor/; reusable workflows live in .github/workflows/reusable-vf-*.yml. Inspect screenshots and investigate heuristic warnings before calling them defects.

## Workflow monitor

The monitor is restricted to VF's own vf branch and allowlisted audit/Pages workflows. Preserve failed, successful, queued, pending and active runs. It may remove at most three superseded completed cancellations per pass, only after current-HEAD audit and deployment gates pass and no monitored workflow is active. It is deterministic automation, not an AI coding agent.

Read current target source and latest user scope before every edit. Shared operating rules are in the central AGENTS.md.
