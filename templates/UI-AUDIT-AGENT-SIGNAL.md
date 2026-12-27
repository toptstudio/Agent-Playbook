# UI audit agent signal contract

The configured coding agent writes one JSON file to the run-specific path supplied through `UI_AUDIT_AGENT_SIGNAL`. Do not add the signal file to Git.

Example:

```json
{
  "schema_version": 2,
  "run_id": "the exact run ID supplied by the orchestrator",
  "pass": 1,
  "status": "success",
  "playbook_reviewed": true,
  "playbook_fetched_back": true,
  "repository_change_gate_completed": true,
  "target_context_reviewed": true,
  "target_worktree_ready": true,
  "playbook_commit": "full 40-character commit SHA fetched back from the central AI branch",
  "target_commit": null,
  "summary": "Reviewed shared and target context; repaired the confirmed theme defect and passed regression checks."
}
```

Requirements:
- `run_id` and `pass` must exactly match the active run/pass.
- `status` must be `success`; failure or partial work is not a success signal.
- `playbook_reviewed`, `playbook_fetched_back`, `repository_change_gate_completed`, `target_context_reviewed` and `target_worktree_ready` must all be Boolean `true`.
- Review the shared playbook on every repair task, but update it only when a reusable, non-sensitive lesson passes the promotion gate in `docs/agent-context-and-learning.md`. An unchanged playbook is valid; do not create a redundant commit just to satisfy this signal.
- Review target context on every repair task, but update it only when verified, durable project facts or constraints changed.
- `playbook_commit` must be the full 40-character SHA of the current central `AI` default branch fetched back after any optional update. The orchestrator verifies that this commit is reachable from the current `AI` branch.
- Complete and close the external-repository preflight gate before writing the signal.
- `target_commit` is either null for a ready local worktree or a full 40-character target commit SHA.
- `summary` is a brief technical result only. Do not include raw user text, personal data, secrets or arbitrary prompts.
- Write the complete JSON atomically (temporary file followed by rename) so the orchestrator never reads a partial signal.
- Do not reuse a signal from another run or pass. The orchestrator deletes/ignores pre-existing signal files before a new pass.
