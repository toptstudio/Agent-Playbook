# VF Development Tools

These are development/verification tools, not website runtime assets. Keep them in the central Agent Playbook.

## Responsive UI audit

Install from the central playbook root:

    python -m pip install -r tools/video-frame-extractor/requirements.txt
    python -m playwright install chromium

In a VF checkout, start the static site:

    python -m http.server 8765

Run from the central playbook checkout:

    python tools/video-frame-extractor/ui_audit.py --base-url http://127.0.0.1:8765 --paths / /privacy.html /app.html --widths 320 360 390 768 1024 1440 --themes light dark --stage after

Audit outputs are temporary screenshots/reports. Do not commit them or capture private user media/form values. Optional AI repair requires an explicitly configured external runner and a fresh matching success signal; process exit alone is not success.

## Workflow monitor

The monitor classifies sanitized failure excerpts and considers only older completed cancelled runs. It preserves failed, successful, queued, pending and active runs. Cleanup requires successful current-HEAD UI audit and Pages deployment, no active monitored workflow, trusted repository/branch/workflow checks and a maximum of three deletions.

Dry-run using an authorized read token:

    GITHUB_TOKEN=... GITHUB_REPOSITORY=toptstudio/Video-Frame-Extractor python tools/video-frame-extractor/workflow_monitor.py --branch vf

The reusable workflow alone invokes --apply with minimum Actions: write permission. Do not use --apply ad hoc.

Unit tests:

    cd tools/video-frame-extractor
    python -m unittest -v test_ui_audit.py test_workflow_monitor.py
