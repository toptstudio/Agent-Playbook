# UI audit agent signal contract

The AI coding agent writes one JSON file to the run-specific signal path supplied by the orchestrator (environment variable `UI_AUDIT_AGENT_SIGNAL`). Do not add the signal file to Git.

Example:

```json
{
  "schema_version": 1,
  "run_id": "the exact run ID supplied by the orchestrator",
  "pass": 1,
  "status": "success",
  "playbook_updated": true,
  "playbook_fetched_back": true,
  "playbook_commit": "full 40-character central default-branch commit SHA fetched back after writing",
  "target_context_updated": true,
  "target_worktree_ready": true,
  "target_commit": null,
  "summary": "Added complete light/dark tokens and repaired the reported mobile overlap."
}
```

Requirements:
- `run_id` and `pass` must exactly match the active run/pass.
- `status` must be `success`; failure or partial work is not a success signal.
- `playbook_updated`, `playbook_fetched_back`, `target_context_updated` and `target_worktree_ready` must all be Boolean `true`.
- `playbook_commit` must be a full 40-character Git SHA for the central playbook commit, fetched back from central `main`; the Python orchestrator also checks that this commit is reachable from the current `main` branch before accepting the signal.
- `target_commit` is either null for a ready local worktree or a full 40-character target commit SHA.
- `summary` is a brief technical result only. Do not include raw user text, personal data, secrets or arbitrary prompts.
- Write the complete JSON atomically (temporary file followed by rename) so the orchestrator never reads a partial signal.
- Do not reuse a signal from another run or pass. The orchestrator should delete/ignore pre-existing signal files before a new pass.
