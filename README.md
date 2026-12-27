# Topt Studio Agent Playbook

A shared, versioned operating system for AI-assisted work across Topt Studio repositories. It is designed to reduce lost context, unsafe edits, repeated discovery and inconsistent deployment reporting when work moves between ChatGPT, Codex, GitHub Copilot, Claude, Gemini and separate sessions.

**Durable repository files are the source of truth.** Chat history and model memory are supporting context only.

## Start here

1. Read [CHATGPT.md](CHATGPT.md) when working through ChatGPT, or [AGENTS.md](AGENTS.md) for Codex/agentic coding sessions.
2. Read the target project's root [AI-CONTEXT.md](templates/AI-CONTEXT.md) (or its local equivalent) and local AGENTS.md.
3. For any different target repository, complete the mandatory central repository change gate in docs/mandatory-repository-change-gate.md.
4. Save a dated preflight, audit and execution plan here and commit it before editing the target repository.
5. Read the relevant research and engineering guidance, then fetch the target's latest branch and files.
6. Make focused changes, run relevant checks, commit and fetch the saved files back.
7. Return here and commit verified outcomes in the same operation record.
8. Promote only verified, reusable lessons into this central playbook.

## Core files

- **CHATGPT.md** — operating instructions tailored for ChatGPT with GitHub access.
- **AGENTS.md** — shared rules for Codex and other agents that read AGENTS.md.
- **AI-CONTEXT.md** — current context map for this central repository.
- **CLAUDE.md / GEMINI.md / .github/copilot-instructions.md** — short adapters for those agent environments.
- **docs/agent-context-and-learning.md** — context lifecycle, durable notes and improvement promotion.
- **docs/chatgpt-codex-compatibility.md** — what each assistant can and cannot load automatically.
- **docs/other-repository-editing.md** — safe procedure for editing a different GitHub repository.
- **docs/mandatory-repository-change-gate.md** — required central preflight/save gate for every other repository task.
- **docs/research-based-ui-engineering.md** — research-backed UI, UX, HTML, CSS, JavaScript and accessibility playbook.
- **docs/automated-ui-audit-and-repair.md** — complete dark/light theme, Playwright screenshot matrix, AI-agent wait/signal contract and bounded repair loop.
- **docs/workflow-run-monitoring-and-cleanup.md** — failure-log triage and safe, deployment-gated cleanup of superseded cancellations.
- **docs/github-command-patterns.md** — current-state reads, SHA-aware writes, commits and fetch-back.
- **docs/deployment-and-live-verification.md** — deployment and live-site freshness checks.
- **docs/ui-and-code-standards.md** — behavior-preserving UI and code standards.
- **docs/improvement-log.md** — validated cross-project lessons with evidence.
- **templates/** — project context, local instructions, session handoff, decisions, work logs, central operation records and UI-agent signal contract.
- **scripts/verify_pages.py** — exact-byte Pages verifier for compatible static sites.

## The standard project context layout

Each adopting repository should have:
- `AI-CONTEXT.md` at the root: concise, verified project map and current branch/deployment facts.
- `AGENTS.md` at the root: local rules plus a pointer to the central playbook.
- `docs/ai/DECISIONS.md`: durable decisions and rationale.
- `docs/ai/WORK-LOG.md`: concise record of meaningful completed tasks and evidence.
- `docs/ai/SESSION-HANDOFF.md`: temporary state only when work is unfinished or crosses sessions.

Copy the templates and fill them with verified project-specific facts. Never copy secrets or another project's implementation details.

## How central guidance reaches an agent

A central repository does **not** automatically load itself into every ChatGPT conversation, Codex workspace, Copilot session or other agent. The target project must include a local instruction pointer or synchronized copy, and the agent must actually fetch/read the central documents. See [docs/chatgpt-codex-compatibility.md](docs/chatgpt-codex-compatibility.md).

## Validation

Run:
- `python scripts/validate_playbook.py`
- `python -m py_compile scripts/validate_playbook.py scripts/verify_pages.py`

The Playbook Validation GitHub Actions workflow runs these checks on pushes and pull requests.

## Safety and scope

Before changing any other Topt Studio repository, save the task's preflight and execution plan here first; then return here to record verified outcomes. This playbook guides authorized development; it does not grant repository permissions. Before editing another repository, verify access, exact owner/repository/branch and user-authorized scope. Never force-push, overwrite concurrent work, expose credentials or claim an unobserved deployment succeeded.
