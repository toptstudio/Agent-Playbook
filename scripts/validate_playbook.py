#!/usr/bin/env python3
"""Validate core playbook files and local Markdown links; reject retired duplicates."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md", "AGENTS.md", "CHATGPT.md", "AI-CONTEXT.md",
    "CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md",
    ".github/workflows/verify-pages-live.yml",
    ".github/workflows/playbook-validation.yml",
    ".github/workflows/reusable-vf-ui-audit.yml",
    ".github/workflows/reusable-vf-workflow-monitor.yml",
    "docs/agent-autonomy-and-self-improvement.md",
    "docs/design-research-and-knowledge.md",
    "docs/design-knowledge-base.md",
    "docs/agent-context-and-learning.md",
    "docs/mandatory-repository-change-gate.md",
    "docs/github-command-patterns.md",
    "docs/ui-and-code-standards.md",
    "docs/automated-ui-audit-and-repair.md",
    "docs/workflow-run-monitoring-and-cleanup.md",
    "docs/deployment-and-live-verification.md",
    "docs/improvement-log.md",
    "projects/video-frame-extractor/AGENTS.md",
    "projects/video-frame-extractor/AI-CONTEXT.md",
    "tools/video-frame-extractor/README.md",
    "tools/video-frame-extractor/requirements.txt",
    "tools/video-frame-extractor/ui_audit.py",
    "tools/video-frame-extractor/workflow_monitor.py",
    "tools/video-frame-extractor/test_ui_audit.py",
    "tools/video-frame-extractor/test_workflow_monitor.py",
    "templates/AI-CONTEXT.md", "templates/AGENTS.md",
    "templates/SESSION-HANDOFF.md", "templates/DECISIONS.md",
    "templates/REPOSITORY-OPERATION-RECORD.md",
    "templates/UI-AUDIT-AGENT-SIGNAL.md",
    "scripts/validate_playbook.py", "scripts/verify_pages.py",
)
RETIRED = (
    "docs/chatgpt-codex-compatibility.md",
    "docs/other-repository-editing.md",
    "docs/repository-adoption.md",
    "docs/research-based-ui-engineering.md",
    "templates/improvement-log-entry.md",
    "templates/project-adoption-checklist.md",
    "templates/WORK-LOG.md",
)
LINK = re.compile(r"!??\[[^\]]*\]\(([^)]+)\)")
FENCE = chr(96) * 3
COMMIT_SHA = re.compile(r"\b[0-9a-f]{40}\b", re.IGNORECASE)
ACTIONS_RUN_ID = re.compile(r"\b[0-9]{10,}\b")


def local_targets(markdown: str):
    in_fence = False
    for line in markdown.splitlines():
        if line.lstrip().startswith(FENCE) or line.lstrip().startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for raw in LINK.findall(line):
            target = raw.strip().split()[0].strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or target.startswith("#"):
                continue
            path = unquote(parsed.path)
            if path:
                yield path


def main() -> int:
    errors: list[str] = []
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            errors.append(f"Missing required file: {rel}")
    for rel in RETIRED:
        if (ROOT / rel).exists():
            errors.append(f"Retired duplicate file remains: {rel}")

    for doc in ROOT.rglob("*.md"):
        if ".git" in doc.parts:
            continue
        source = doc.relative_to(ROOT).as_posix()
        try:
            content = doc.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"Not UTF-8 Markdown: {source}")
            continue
        if COMMIT_SHA.search(content) or ACTIONS_RUN_ID.search(content):
            errors.append(f"Transient commit/run identifiers must not be stored in Markdown: {source}")
        for target in local_targets(content):
            resolved = (doc.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"Broken local link in {source}: {target}")

    if errors:
        print("Playbook validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"OK: {len(REQUIRED)} core files exist, retired duplicates are absent and local Markdown links resolve.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
