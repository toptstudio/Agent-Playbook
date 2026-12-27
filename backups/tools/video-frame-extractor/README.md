# Central VF Development Tools

These archived development/verification tools are not website runtime assets. They are preserved under backups/tools/video-frame-extractor/; the existing reusable workflows continue to invoke them.

## Responsive browser audit

From the central playbook root, install:
    python -m pip install -r backups/tools/video-frame-extractor/requirements.txt
    python -m playwright install chromium

In a VF checkout, start the static site:
    python -m http.server 8765

Run from the central playbook root:
    python backups/tools/video-frame-extractor/ui_audit.py --base-url http://127.0.0.1:8765 --paths / /privacy.html /app.html --widths 320 360 390 768 1024 1440 --themes light dark --stage after

The audit records browser diagnostics, responsive geometry, theme tokens, contrast candidates, WCAG text-spacing override resilience and screenshots. Inspect screenshots for visual findings; geometry and automated contrast checks are candidates, not proof of a defect or full accessibility.

## Workflow monitor

Run a dry-run only with authorized access:
    GITHUB_TOKEN=... GITHUB_REPOSITORY=toptstudio/Video-Frame-Extractor python backups/tools/video-frame-extractor/workflow_monitor.py --branch vf

Only the reusable workflow invokes --apply with minimum Actions: write permission. The monitor preserves failed/successful/active runs and can delete only strictly superseded completed cancellations under the central cleanup gate.

## Tests

    python -m unittest discover -s backups/tools/video-frame-extractor -p 'test_*.py' -v

Shared diagnostics redaction is in diagnostics.py. Tests cover credentials, URLs, browser-audit helpers, themes and cleanup eligibility. Never commit audit reports, screenshots, raw logs or personal values.
