import unittest

from diagnostics import safe_text, safe_url, sanitize_log_line


class DiagnosticsTests(unittest.TestCase):
    def test_url_redacts_userinfo_query_and_fragment(self):
        self.assertEqual(
            safe_url("https://alice:pass@example.test/path?email=user@example.test#private"),
            "https://example.test/path",
        )

    def test_authorization_bearer_is_fully_redacted(self):
        value = safe_text("Authorization: Bearer ghp_abcdefghijklmnopqrstuvwxyz123456")
        self.assertEqual(value, "Authorization: [redacted]")

    def test_secret_assignments_are_redacted(self):
        value = safe_text('token="private-value" password=hunter2 api_key=abc123')
        self.assertNotIn("private-value", value)
        self.assertNotIn("hunter2", value)
        self.assertNotIn("abc123", value)

    def test_github_tokens_and_jwts_are_redacted(self):
        github = "ghp_" + "a" * 32
        jwt = "eyJ" + "a" * 20 + "." + "b" * 20 + "." + "c" * 20
        value = safe_text(f"credentials {github} {jwt}")
        self.assertNotIn(github, value)
        self.assertNotIn(jwt, value)

    def test_log_wrapper_bounds_and_sanitizes(self):
        value = sanitize_log_line("GET https://user:pass@example.test/a?q=1 TOKEN=private " + "x" * 300)
        self.assertNotIn("user:pass", value)
        self.assertNotIn("q=1", value)
        self.assertNotIn("private", value)
        self.assertLessEqual(len(value), 220)

    def test_non_sensitive_diagnostic_text_is_preserved(self):
        self.assertEqual(safe_text("HTTP 404 at /asset.svg"), "HTTP 404 at /asset.svg")


if __name__ == "__main__":
    unittest.main()
