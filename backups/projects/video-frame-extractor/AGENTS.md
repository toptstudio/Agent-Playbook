# Video Frame Extractor — Project Constraints

This is project-specific reference material for the exact repository toptstudio/Video-Frame-Extractor. Do not treat it as generic user memory or apply/import it for another project without explicit user direction and verified repository identity/authorization. See the central context governance procedure.

## Product invariants

- Video decoding, frame extraction and downloads remain browser-side. Do not add media uploads, a processing backend or analytics without explicit authorization.
- Preserve locales, RTL support and the vtf-locale preference.
- Preserve vtf-theme, guide/privacy/app navigation, metadata, service-worker scope/cache, output formats and download behavior unless explicitly changed.
- Base privacy statements on observed browser storage, service-worker, advertising, hosting and third-party behavior.

## Operations

The workflow monitor is restricted to this repository's vf branch and allowlisted audit/Pages workflows. Preserve failed, successful, queued, pending and active runs; cancellation deletion is gated by current-HEAD audit and deployment success, no active workflows and a maximum of three per pass. It is deterministic automation, not an AI coding agent.

Follow central AGENTS.md and relevant procedures. Fetch current source and latest user scope before every edit.
