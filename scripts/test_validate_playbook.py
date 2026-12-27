"""Regression tests for central repository and default-branch validation."""
import unittest

from validate_playbook import (
    check_central_audit_handshake,
    check_central_checkout_refs,
    check_central_repo_urls,
    check_frontend_minification_policy,
    check_readme_title,
)


class CentralRepositoryReferenceTests(unittest.TestCase):
    def test_accepts_automatic_production_minification_policy(self):
        policy = """
## Automatic production asset minification

Agents must automatically minify production HTML, CSS and JavaScript.
Use Terser, cssnano and html-minifier-terser. Keep readable source files,
preserve source maps, and run minification verification.
"""
        self.assertEqual(check_frontend_minification_policy(policy), [])

    def test_rejects_missing_automatic_minification_policy(self):
        errors = check_frontend_minification_policy("# UI Standards\\n")
        self.assertEqual(len(errors), 1)
        self.assertIn("automatic production asset minification", errors[0])

    def test_rejects_incomplete_minifier_toolchain(self):
        policy = """
## Automatic production asset minification

Automatically minify production HTML, CSS and JavaScript.
Keep readable source files, source maps and minification verification.
"""
        errors = check_frontend_minification_policy(policy)
        self.assertEqual(len(errors), 1)
        self.assertIn("terser", errors[0])
        self.assertIn("cssnano", errors[0])
        self.assertIn("html-minifier-terser", errors[0])

    def test_accepts_agent_playbook_product_title(self):
        self.assertEqual(check_readme_title("# Agent Playbook\n\nShared agent core."), [])

    def test_rejects_legacy_branch_to_ai_product_title(self):
        errors = check_readme_title("# BRANCH TO AI\n\nShared agent core.")
        self.assertEqual(len(errors), 1)
        self.assertIn("# Agent Playbook", errors[0])

    def test_accepts_current_audit_handshake_refs(self):
        runner = (
            'parser.add_argument("--playbook-repo", default="toptstudio/Agent-Playbook")\n'
            'url = ".../compare/{}...AI"\n'
            'def main() -> int:\\n    return 0'
        )
        signal = "central `AI` default branch; reachable from the current `AI` branch"
        self.assertEqual(check_central_audit_handshake(runner, signal), [])

    def test_rejects_stale_audit_handshake_refs(self):
        runner = (
            'parser.add_argument("--playbook-repo", default="toptstudio/ToptStudio-Agent-Playbook")\n'
            'url = ".../compare/{}...main"\n'
            'raise ValueError("Central playbook commit is not verifiable on main.")'
        )
        signal = "commit fetched from central `main` and reachable from the current `main` branch"
        errors = check_central_audit_handshake(runner, signal)
        self.assertEqual(len(errors), 6)

    def test_rejects_pre_rename_repository_path(self):
        markdown = "https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/AGENTS.md"
        errors = check_central_repo_urls(markdown, "example.md")
        self.assertEqual(len(errors), 1)
        self.assertIn("toptstudio/Agent-Playbook", errors[0])

    def test_rejects_old_main_branch_url(self):
        markdown = "https://github.com/toptstudio/Agent-Playbook/blob/main/AGENTS.md"
        errors = check_central_repo_urls(markdown, "example.md")
        self.assertEqual(len(errors), 1)
        self.assertIn("AI branch", errors[0])

    def test_accepts_current_canonical_url(self):
        markdown = "https://github.com/toptstudio/Agent-Playbook/blob/AI/AGENTS.md"
        self.assertEqual(check_central_repo_urls(markdown, "example.md"), [])

    def test_ignores_unrelated_repository_urls(self):
        markdown = "https://github.com/toptstudio/Video-Frame-Extractor"
        self.assertEqual(check_central_repo_urls(markdown, "example.md"), [])

    def test_rejects_stale_central_checkout(self):
        workflow = (
            "repository: toptstudio/Agent-Playbook\n"
            "ref: main\n"
        )
        errors = check_central_checkout_refs(workflow, ".github/workflows/example.yml")
        self.assertEqual(len(errors), 1)
        self.assertIn("AI default branch", errors[0])

    def test_accepts_current_central_checkout(self):
        workflow = (
            "repository: toptstudio/Agent-Playbook\n"
            "ref: AI\n"
        )
        self.assertEqual(check_central_checkout_refs(workflow, ".github/workflows/example.yml"), [])

    def test_rejects_legacy_central_checkout_repository(self):
        workflow = (
            "repository: toptstudio/ToptStudio-Agent-Playbook\n"
            "ref: main\n"
        )
        errors = check_central_checkout_refs(workflow, ".github/workflows/example.yml")
        self.assertTrue(any("Stale central repository name" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
