# Video Frame Extractor — Central Agent Tools

These scripts are development and verification utilities. They are not website runtime assets and must stay in the central Agent Playbook, outside the VF website repository.

## Responsive UI audit

Install the Playwright dependency and browser:

```bash
python -m pip install -r tools/video-frame-extractor/requirements.txt
python -m playwright install chromium
```

Run a static server from the root of a VF checkout:

```bash
python -m http.server 8765
```

Run the audit from a central-playbook checkout:

```bash
python tools/video-frame-extractor/ui_audit.py \
  --base-url http://127.0.0.1:8765 \
  --paths / /privacy.html /app.html \
  --widths 320 360 390 768 1024 1440 \
  --themes light dark \
  --stage after \
  --output-dir artifacts/ui-audit
```

Run the helper tests:

```bash
cd tools/video-frame-extractor
python -m unittest -v test_ui_audit.py
```

The optional bounded repair mode requires a separately configured coding-agent launcher or wait/signal provider. Process exit alone is not success; the runner requires a fresh run/pass-matched signal and a fetched-back central playbook commit before post-repair checks.

Screenshots/reports are generated technical artifacts. Keep them outside source control and never capture private media or personal form data.

## Workflow monitor

The monitor classifies sanitized failure excerpts and safely considers only older completed cancelled runs. It preserves failed, successful, queued, pending and active runs. Cleanup requires both successful current-HEAD UI audit and Pages deployment, no active monitored run, trusted repository/branch/workflow checks, and a hard cap of three deletions.

Dry-run (requires a token with read access):

```bash
GITHUB_TOKEN=... GITHUB_REPOSITORY=toptstudio/Video-Frame-Extractor \
  python tools/video-frame-extractor/workflow_monitor.py --branch vf
```

The central reusable monitor workflow invokes `--apply` only with minimum `Actions: write` permission. Do not add `--apply` to ad-hoc local commands or weaken the release gates.

```bash
cd tools/video-frame-extractor
python -m unittest -v test_workflow_monitor.py
```

## GitHub Actions

The VF website repository keeps only thin caller workflows. The implementations are centralized here:
- `.github/workflows/reusable-vf-ui-audit.yml`
- `.github/workflows/reusable-vf-workflow-monitor.yml`

The privileged monitor checks out trusted code from this central repository and never checks out or executes the triggering branch's source.
