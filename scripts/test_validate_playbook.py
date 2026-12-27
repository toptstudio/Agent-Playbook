"""Regression tests for central repository URL validation."""
import unittest

from validate_playbook import check_central_repo_urls


class CentralRepositoryUrlTests(unittest.TestCase):
    def test_rejects_pre_rename_canonical_url(self):
        markdown = (
            "Read the shared rules at "
            "https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/AGENTS.md"
        )
        errors = check_central_repo_urls(markdown, "example.md")
        self.assertEqual(len(errors), 1)
        self.assertIn("toptstudio/Agent-Playbook", errors[0])

    def test_accepts_current_canonical_url(self):
        markdown = "https://github.com/toptstudio/Agent-Playbook/blob/main/AGENTS.md"
        self.assertEqual(check_central_repo_urls(markdown, "example.md"), [])

    def test_ignores_unrelated_repository_urls(self):
        markdown = "https://github.com/toptstudio/Video-Frame-Extractor"
        self.assertEqual(check_central_repo_urls(markdown, "example.md"), [])


if __name__ == "__main__":
    unittest.main()
