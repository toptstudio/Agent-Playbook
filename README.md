# Topt Studio Agent Playbook

A shared engineering handbook for AI coding agents and maintainers working across Topt Studio repositories.

This repository is intended to be the **single source of truth** for repeatable engineering practices: safe GitHub edits, UI and accessibility standards, reusable code patterns, deployment verification, and a dated improvement history.

## What belongs here

- `AGENTS.md` — the primary operating instructions for AI coding agents.
- `docs/github-command-patterns.md` — safe, repeatable GitHub read/write patterns, including SHA-aware edits and multi-file commits.
- `docs/ui-and-code-standards.md` — visual, responsive, accessibility, and code-maintenance rules.
- `docs/deployment-and-live-verification.md` — Pages deployment and stale-cache verification policy.
- `docs/repository-adoption.md` — how each project opts into this playbook.
- `docs/improvement-log.md` — reusable improvements learned from real Topt Studio work.
- `.github/workflows/verify-pages-live.yml` and `scripts/verify_pages.py` — a reusable post-deployment live-site verifier.
- `templates/` — checklists and log-entry templates for repeatable work.

## Suggested GitHub repository

Create a public repository named **`ToptStudio-Agent-Playbook`** under the `toptstudio` account, with `main` as its default branch. Once it exists, upload the contents of this bundle to its root.

> The connected GitHub actions available in this session can read and modify existing repositories, branches, trees, blobs and commits, but do not expose the create-new-repository operation. The bundle is prepared; the remote repository itself has not been created by this session.

## How other repositories use it

Each project should add a short root `AGENTS.md` that tells agents to read the central playbook, then add a small caller workflow for the reusable Pages verification workflow when that project publishes a static site. See `docs/repository-adoption.md`.

The central playbook is guidance and reusable tooling, not an instruction to copy the same UI or implementation into every project. Agents must inspect each project and preserve its framework, purpose, architecture and existing design language.

## Change policy

Every new pattern learned from a successful project change should be added to the appropriate document and recorded in `docs/improvement-log.md` with a date, affected repository, evidence/commit, and any limitations. Do not record secrets, tokens, personal data, or unverified claims.
