import tempfile
import unittest
from pathlib import Path

from verify_pages import resolve_repo_file, validate_paths, validate_retry_delays, validate_site_url


class PagesVerifierConfigTests(unittest.TestCase):
    def test_accepts_https_site_root_with_subpath(self):
        self.assertEqual(validate_site_url("https://example.test/site/"), "https://example.test/site/")

    def test_rejects_site_credentials_queries_and_fragments(self):
        for value in (
            "https://user:pass@example.test/",
            "https://example.test/?preview=1",
            "https://example.test/#draft",
            "https://example.test/%2fprivate/",
            "https://example.test/a/%2e%2e/private/",
            "ftp://example.test/",
            "https:///missing-host",
        ):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_site_url(value)

    def test_accepts_nested_relative_paths(self):
        self.assertEqual(validate_paths(["index.html", "assets/app.css"], "FILES"),
                         ["index.html", "assets/app.css"])

    def test_rejects_path_escape_and_url_inputs(self):
        for value in (
            "../secret.txt", "folder/../../secret.txt", "/etc/passwd",
            "https://evil.test/file", "//evil.test/file", "index.html?draft=1",
            "index.html#section", "%2e%2e/secret.txt", "assets%2fsecret.txt",
            "folder/./file.txt", "assets\\secret.txt",
        ):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_paths([value], "FILES")

    def test_rejects_duplicate_paths(self):
        with self.assertRaises(ValueError):
            validate_paths(["index.html", "index.html"], "FILES")

    def test_symlinks_cannot_escape_checkout(self):
        with tempfile.TemporaryDirectory() as temp_root, tempfile.TemporaryDirectory() as outside:
            root = Path(temp_root)
            secret = Path(outside) / "secret.txt"
            secret.write_text("private", encoding="utf-8")
            (root / "escape.txt").symlink_to(secret)
            with self.assertRaises(ValueError):
                resolve_repo_file("escape.txt", root)

    def test_retry_delays_are_bounded_and_finite(self):
        self.assertEqual(validate_retry_delays("[10, 20]"), [10, 20])
        for value in ("[true]", "[-1]", "[121]", "[NaN]", "[1,2,3]", "not-json"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_retry_delays(value)


if __name__ == "__main__":
    unittest.main()
