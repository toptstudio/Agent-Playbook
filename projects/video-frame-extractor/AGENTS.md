# Video Frame Extractor — Project Agent Rules

This project context is maintained centrally in this directory. The VF repository's root `AGENTS.md` is only an auto-discovery pointer; do not recreate a full local copy.

## Before editing

- Re-fetch `toptstudio/Video-Frame-Extractor`, the exact requested branch, current HEAD and relevant files.
- Read this directory's `AI-CONTEXT.md`, the project README and current source.
- Follow the central playbook `AGENTS.md`, the mandatory repository change gate and only the relevant engineering/deployment guide.
- Do not assume this context snapshot is current; source and latest user scope win.

## Product invariants

- Video processing and frame extraction remain in the browser. Do not add an upload endpoint or new analytics service without explicit authorization.
- Preserve the 57 language modules, dynamic locale loading, RTL support and `vtf-locale` preference.
- Preserve the `vtf-theme` preference, guide/privacy/app navigation, page metadata, service-worker scope/cache behavior and existing output/download formats unless the task explicitly changes them.
- Derive privacy statements from the actual code, storage, service-worker, advertising and hosting behavior.
- Do not claim the whole site is offline or makes no requests simply because video extraction is local.

## UI and browser verification

For frontend changes, follow the central UI/code standards and audit protocol. The shared central tools are under `tools/video-frame-extractor/`; use the central reusable UI audit workflow for the configured three routes, six widths and both themes. Inspect screenshots and confirm heuristic warnings visually. Do not claim visual or live verification without observed browser captures and public responses.

## Workflow monitor safety

The central monitor may inspect only the VF branch and its allowlisted audit/Pages workflows. Preserve failed, successful, queued, pending and active runs. Cleanup may delete at most three older completed cancelled runs in a pass, and only after the current HEAD has successful audit and Pages runs with no monitored work active. Never describe the monitor as an autonomous AI repair agent; it does not contain an LLM.

## Privacy and reporting

Never write raw user messages/prompts, secrets, tokens, personal data or private URLs into context, commits, task files, logs, screenshots or reports. Record only sanitized technical scope and verified evidence. Report commit, tests, deployment and live verification separately.
