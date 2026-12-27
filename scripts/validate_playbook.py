#!/usr/bin/env python3
"""Check required playbook files, local Markdown links and immutable action refs."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md", "AGENTS.md", "CHATGPT.md", "AI-CONTEXT.md",
    "backups/README.md", "backups/CONTEXT-BACKUP-MANIFEST.template.yml",
    "projects/README.md",
    "docs/first-session-onboarding-and-repository-adoption.md",
    "CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md",
    ".github/workflows/verify-pages-live.yml",
    ".github/workflows/playbook-validation.yml",
    ".github/workflows/reusable-vf-ui-audit.yml",
    ".github/workflows/reusable-vf-workflow-monitor.yml",
    "docs/agent-autonomy-and-self-improvement.md",
    "docs/agent-context-and-learning.md",
    "docs/command-understanding-and-clarification.md",
    "docs/command-execution-and-verification.md",
    "docs/mandatory-repository-change-gate.md",
    "docs/github-command-patterns.md",
    "docs/ui-and-code-standards.md",
    "docs/design-research-and-knowledge.md",
    "docs/design-knowledge-base.md",
    "docs/automated-ui-audit-and-repair.md",
    "docs/workflow-run-monitoring-and-cleanup.md",
    "docs/deployment-and-live-verification.md",
    "docs/improvement-log.md",
    "backups/projects/video-frame-extractor/AGENTS.md",
    "backups/projects/video-frame-extractor/AI-CONTEXT.md",
    "backups/tools/video-frame-extractor/README.md",
    "backups/tools/video-frame-extractor/requirements.txt",
    "backups/tools/video-frame-extractor/diagnostics.py",
    "backups/tools/video-frame-extractor/ui_audit.py",
    "backups/tools/video-frame-extractor/workflow_monitor.py",
    "backups/tools/video-frame-extractor/test_diagnostics.py",
    "backups/tools/video-frame-extractor/test_ui_audit.py",
    "backups/tools/video-frame-extractor/test_workflow_monitor.py",
    "scripts/validate_playbook.py", "scripts/test_validate_playbook.py",
    "scripts/verify_pages.py", "scripts/test_verify_pages.py",
    "templates/AI-CONTEXT.md", "templates/AGENTS.md",
    "templates/SESSION-HANDOFF.md", "templates/DECISIONS.md",
    "templates/REPOSITORY-OPERATION-RECORD.md",
    "templates/UI-AUDIT-AGENT-SIGNAL.md",
)
RETIRED = (
    "docs/chatgpt-codex-compatibility.md",
    "docs/other-repository-editing.md",
    "docs/repository-adoption.md",
    "docs/research-based-ui-engineering.md",
    "docs/operations/vf-public-pages-repair.md",
    "templates/improvement-log-entry.md",
    "templates/project-adoption-checklist.md",
    "templates/WORK-LOG.md",
    "projects/video-frame-extractor/AGENTS.md",
    "projects/video-frame-extractor/AI-CONTEXT.md",
    "tools/video-frame-extractor/README.md",
    "tools/video-frame-extractor/diagnostics.py",
    "tools/video-frame-extractor/requirements.txt",
    "tools/video-frame-extractor/test_diagnostics.py",
    "tools/video-frame-extractor/test_ui_audit.py",
    "tools/video-frame-extractor/test_workflow_monitor.py",
    "tools/video-frame-extractor/ui_audit.py",
    "tools/video-frame-extractor/workflow_monitor.py",
)
WORKFLOWS = (
    ".github/workflows/verify-pages-live.yml",
    ".github/workflows/playbook-validation.yml",
    ".github/workflows/reusable-vf-ui-audit.yml",
    ".github/workflows/reusable-vf-workflow-monitor.yml",
)
LINK_START = re.compile(r"!?\[[^\]]*\]\(")
FENCE_START = re.compile(r"^\s{0,3}(\x60{3,}|~{3,})")
ACTION_LINE = re.compile(r"^\s*uses:\s*([^\s#]+)")
COMMIT_SHA = re.compile(r"\b[0-9a-f]{40}\b", re.IGNORECASE)
ACTIONS_RUN_ID = re.compile(r"\b[0-9]{10,}\b")
LEGACY_CENTRAL_REPO_PATH = re.compile(
    r"toptstudio/ToptStudio-Agent-Playbook(?:/|\b)",
    re.IGNORECASE,
)
LEGACY_CENTRAL_BRANCH_URL = re.compile(
    r"https://github\.com/toptstudio/Agent-Playbook/(?:blob|tree)/main(?:/|\b)",
    re.IGNORECASE,
)
CENTRAL_REPO_CHECKOUT = re.compile(
    r"repository:\s*toptstudio/Agent-Playbook\s*\n\s*ref:\s*([^\s#]+)",
    re.IGNORECASE,
)


def check_readme_title(markdown: str) -> list[str]:
    """Protect the public product name from accidental rebranding."""
    first = next((line.strip() for line in markdown.splitlines() if line.strip()), "")
    if first != "# Agent Playbook":
        return ["README.md must use the product title '# Agent Playbook'."]
    return []


def check_frontend_minification_policy(markdown: str) -> list[str]:
    """Require the shared automatic production minification contract."""
    heading = "## Automatic production asset minification"
    if heading not in markdown:
        return ["UI/code standards must define automatic production asset minification."]
    section = markdown.split(heading, 1)[1].split("\n## ", 1)[0].lower()
    required = (
        "automatically", "production", "html", "css", "javascript",
        "terser", "cssnano", "html-minifier-terser", "readable",
        "source maps", "minification verification",
    )
    missing = [term for term in required if term not in section]
    if missing:
        return ["Automatic minification policy is incomplete; missing: " + ", ".join(missing) + "."]
    return []


def check_central_repo_urls(markdown: str, source: str) -> list[str]:
    """Reject stale central repository names and default-branch links."""
    errors = []
    if LEGACY_CENTRAL_REPO_PATH.search(markdown):
        errors.append(f"Stale central repository name in {source}; use toptstudio/Agent-Playbook.")
    if LEGACY_CENTRAL_BRANCH_URL.search(markdown):
        errors.append(f"Stale central branch URL in {source}; use the AI branch.")
    return errors


def check_central_checkout_refs(content: str, source: str) -> list[str]:
    """Ensure reusable workflows fetch the current central repository/default branch."""
    errors = []
    if LEGACY_CENTRAL_REPO_PATH.search(content):
        errors.append(f"Stale central repository name in {source}; use toptstudio/Agent-Playbook.")
    for match in CENTRAL_REPO_CHECKOUT.finditer(content):
        if match.group(1) != "AI":
            errors.append(f"Central checkout in {source} must use the AI default branch, not {match.group(1)}.")
    if source == ".github/workflows/playbook-validation.yml" and re.search(
        r"branches:\s*\[main\]", content
    ):
        errors.append("Playbook validation workflow must run on the AI default branch.")
    return errors


def check_central_audit_handshake(runner: str, signal_template: str) -> list[str]:
    """Keep the UI repair handshake aligned with the current central repo and branch."""
    errors = []
    if LEGACY_CENTRAL_REPO_PATH.search(runner):
        errors.append("UI audit runner still names the retired central repository.")
    if 'default="toptstudio/Agent-Playbook"' not in runner:
        errors.append("UI audit runner must default to toptstudio/Agent-Playbook.")
    if "compare/{}...AI" not in runner:
        errors.append("UI audit runner must verify commits against the AI default branch.")
    stale_main = re.compile(
        r"\b(?:central|playbook)\b.{0,100}\bmain\b|"
        r"\bmain\b.{0,100}\b(?:central|playbook)\b",
        re.IGNORECASE,
    )
    if stale_main.search(runner):
        errors.append("UI audit runner contains a stale central-main reference.")
    if stale_main.search(signal_template):
        errors.append("UI audit signal template contains a stale central-main reference.")
    if "central `AI`" not in signal_template or "current `AI` branch" not in signal_template:
        errors.append("UI audit signal template must identify the central AI default branch.")
    return errors


def _inline_link_targets(line: str):
    """Yield inline Markdown destinations, including balanced URL parentheses."""
    line = re.sub(chr(96) + r"+.*?" + chr(96) + r"+", "", line)
    for match in LINK_START.finditer(line):
        index = match.end()
        if index < len(line) and line[index] == "<":
            end = line.find(">", index + 1)
            if end != -1:
                yield line[index + 1:end]
            continue
        start = index
        depth = 0
        escaped = False
        while index < len(line):
            char = line[index]
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == "(":
                depth += 1
            elif char == ")":
                if depth == 0:
                    break
                depth -= 1
            elif char.isspace() and depth == 0:
                break
            index += 1
        target = line[start:index].strip()
        if target:
            yield target


def local_targets(markdown: str):
    fence_char = None
    fence_length = 0
    for line in markdown.splitlines():
        fence = FENCE_START.match(line)
        if fence:
            marker = fence.group(1)
            char = marker[0]
            if fence_char is None:
                fence_char, fence_length = char, len(marker)
            elif char == fence_char and len(marker) >= fence_length:
                fence_char, fence_length = None, 0
            continue
        if fence_char is not None:
            continue
        for raw in _inline_link_targets(line):
            target = raw.strip()
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or target.startswith("#"):
                continue
            path = unquote(parsed.path)
            if path:
                yield path


def check_action_pins(path: Path) -> list[str]:
    errors = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        match = ACTION_LINE.match(line)
        if not match:
            continue
        action = match.group(1)
        if action.startswith("./"):
            continue
        revision = action.rsplit("@", 1)[-1] if "@" in action else ""
        if not re.fullmatch(r"[0-9a-f]{40}", revision, re.IGNORECASE):
            errors.append(f"{path.relative_to(ROOT)}:{number}: external action must use a full 40-character commit SHA")
    return errors


def main() -> int:
    errors: list[str] = []
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            errors.append(f"Missing required file: {rel}")
    for rel in RETIRED:
        if (ROOT / rel).exists():
            errors.append(f"Retired or temporary file remains: {rel}")

    readme_path = ROOT / "README.md"
    if readme_path.is_file():
        errors.extend(check_readme_title(readme_path.read_text(encoding="utf-8")))

    ui_standards_path = ROOT / "docs/ui-and-code-standards.md"
    if ui_standards_path.is_file():
        errors.extend(check_frontend_minification_policy(
            ui_standards_path.read_text(encoding="utf-8")
        ))

    for rel in WORKFLOWS:
        path = ROOT / rel
        if path.is_file():
            errors.extend(check_action_pins(path))
            errors.extend(check_central_checkout_refs(path.read_text(encoding="utf-8"), rel))

    runner_path = ROOT / "backups/tools/video-frame-extractor/ui_audit.py"
    signal_path = ROOT / "templates/UI-AUDIT-AGENT-SIGNAL.md"
    if runner_path.is_file() and signal_path.is_file():
        errors.extend(check_central_audit_handshake(
            runner_path.read_text(encoding="utf-8"),
            signal_path.read_text(encoding="utf-8"),
        ))
    for doc in ROOT.rglob("*.md"):
        if ".git" in doc.parts:
            continue
        source = doc.relative_to(ROOT).as_posix()
        try:
            content = doc.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"Not UTF-8 Markdown: {source}")
            continue
        errors.extend(check_central_repo_urls(content, source))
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
    print(f"OK: {len(REQUIRED)} required files exist, retired files are absent, local Markdown links resolve, central URLs are current and workflow actions are SHA-pinned.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
