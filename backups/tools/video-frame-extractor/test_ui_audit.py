#!/usr/bin/env python3
"""Dependency-free tests for the UI audit helper functions."""
import json
import unittest
from unittest.mock import MagicMock, patch

import ui_audit


class UiAuditTests(unittest.TestCase):
    def test_playbook_commit_is_checked_against_ai_default_branch(self):
        response = MagicMock()
        response.__enter__.return_value = response
        response.read.return_value = json.dumps({"status": "ahead"}).encode("utf-8")
        commit = "a" * 40
        with patch.object(ui_audit, "urlopen", return_value=response) as request:
            self.assertTrue(ui_audit.verify_playbook_commit("toptstudio/Agent-Playbook", commit))
        url = request.call_args.args[0].full_url
        self.assertEqual(
            url,
            f"https://api.github.com/repos/toptstudio/Agent-Playbook/compare/{commit}...AI",
        )

    def test_default_playbook_repository_is_current(self):
        with patch("sys.argv", ["ui_audit.py", "--base-url", "http://127.0.0.1:8765"]):
            args = ui_audit.parse_args()
        self.assertEqual(args.playbook_repo, "toptstudio/Agent-Playbook")

    def test_safe_url_removes_query_and_fragment(self):
        self.assertEqual(ui_audit.safe_url("https://example.test/p?secret=x#section"),
                         "https://example.test/p")

    def test_black_on_white_contrast(self):
        self.assertAlmostEqual(ui_audit.contrast_ratio("rgb(0,0,0)", "rgb(255,255,255)"), 21, places=2)

    def test_white_on_black_contrast(self):
        self.assertAlmostEqual(ui_audit.contrast_ratio("rgb(255,255,255)", "rgb(0,0,0)"), 21, places=2)

    def test_low_normal_text_contrast_is_reported(self):
        rows=[{"selector":"p","foreground":"rgb(150,150,150)",
               "background":"rgb(255,255,255)","font_size":"16px","font_weight":"400"}]
        findings = ui_audit.contrast_findings(rows, "/", 390, "light")
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["confidence"], "unverified")
        self.assertEqual(findings[0]["disposition"], "manual_review")

    def test_large_text_uses_lower_threshold(self):
        rows=[{"selector":"h1","foreground":"rgb(100,100,100)",
               "background":"rgb(255,255,255)","font_size":"28px","font_weight":"700"}]
        self.assertEqual(ui_audit.contrast_findings(rows,"/",1440,"light"),[])

    def test_black_text_over_translucent_white_overlay(self):
        self.assertAlmostEqual(
            ui_audit.contrast_ratio("rgb(0,0,0)", "rgb(0,0,0)", "rgba(255,255,255,0.5)"),
            5.32,
            places=1,
        )

    def test_signal_requires_matching_run_and_success_flags(self):
        signal={"schema_version":2,"run_id":"r1","pass":2,"status":"success",
            "playbook_reviewed":True,"playbook_fetched_back":True,
            "repository_change_gate_completed":True,"target_context_reviewed":True,
            "target_worktree_ready":True,"playbook_commit":"a"*40,
            "target_commit":None,"summary":"UI repaired."}
        ui_audit.validate_signal_shape(signal,"r1",2)
        self.assertNotIn("playbook_updated",signal)
        with self.assertRaises(ValueError):
            ui_audit.validate_signal_shape(signal,"r2",2)
        with self.assertRaises(ValueError):
            ui_audit.validate_signal_shape(dict(signal,playbook_fetched_back=False),"r1",2)
        with self.assertRaises(ValueError):
            ui_audit.validate_signal_shape(dict(signal,schema_version=1),"r1",2)

    def test_only_high_confidence_deterministic_findings_are_actionable(self):
        report = {"findings": [
            ui_audit.finding("error", "duplicate_ids", "/", 390, "light"),
            ui_audit.finding("error", "theme_palette_not_distinct", "/", 390, "both"),
            ui_audit.finding("warning", "interactive_overlap_candidate", "/", 390, "light"),
            ui_audit.finding("warning", "text_contrast", "/", 390, "light"),
            ui_audit.finding("warning", "text_spacing_override_horizontal_overflow", "/", 390, "light"),
            ui_audit.finding("error", "interactive_control_clipped", "/", 390, "light"),
            ui_audit.finding("error", "browser_audit_exception", "/", 390, "light"),
            ui_audit.finding("warning", "third_party_http_error", "/", 390, "light"),
            ui_audit.finding("warning", "duplicate_ids", "/", 390, "light"),
        ]}
        actionable = ui_audit.actionable_findings(report)
        self.assertEqual(
            [item["category"] for item in actionable],
            ["duplicate_ids", "theme_palette_not_distinct"],
        )
        self.assertEqual(actionable[0]["confidence"], "high")
        self.assertEqual(actionable[0]["disposition"], "eligible_for_scoped_repair")

    def test_actionable_finding_keys_use_identity_not_total_count(self):
        baseline = {"findings": [
            ui_audit.finding("error", "duplicate_ids", "/", 390, "light", ids=["a", "b"]),
            ui_audit.finding("error", "broken_in_page_anchors", "/", 390, "light", anchors=["missing"]),
        ]}
        after = {"findings": [
            ui_audit.finding("error", "duplicate_ids", "/", 390, "light", ids=["a", "b"]),
            ui_audit.finding("error", "route_http_error", "/privacy.html", 390, "light", status=500),
        ]}
        resolved = ui_audit.resolved_actionable_findings(baseline, after)
        self.assertEqual([item["category"] for item in resolved], ["broken_in_page_anchors"])
        self.assertEqual(len(ui_audit.actionable_findings(baseline)), len(ui_audit.actionable_findings(after)))
        self.assertEqual(len(ui_audit.actionable_finding_keys(after) - ui_audit.actionable_finding_keys(baseline)), 1)

    def test_unverified_findings_are_marked_for_manual_review(self):
        item = ui_audit.finding("warning", "interactive_overlap_candidate", "/", 390, "light")
        self.assertEqual(item["confidence"], "unverified")
        self.assertEqual(item["disposition"], "manual_review")

    def test_theme_palette_allows_shared_brand_colours(self):
        dark={"--page":"#101010","--surface":"#202020","--ink":"#ffffff","--accent":"#08f"}
        light={"--page":"#ffffff","--surface":"#f5f5f5","--ink":"#111111","--accent":"#08f"}
        self.assertFalse(ui_audit.theme_palette_is_identical(dark,light,("--page","--surface","--ink")))

    def test_identical_core_theme_palette_is_detected(self):
        palette={"--page":"#fff","--surface":"#fff","--ink":"#111"}
        self.assertTrue(ui_audit.theme_palette_is_identical(palette,palette,("--page","--surface","--ink")))

    def test_text_spacing_override_passes_without_loss(self):
        self.assertEqual(ui_audit.text_spacing_findings(
            {"horizontal_overflow": False, "clipped_text": []}, "/", 390, "light"
        ), [])

    def test_text_spacing_override_reports_horizontal_overflow(self):
        findings = ui_audit.text_spacing_findings(
            {"horizontal_overflow": True, "page_width": 410, "clipped_text": []},
            "/", 390, "light"
        )
        self.assertEqual(findings[0]["category"], "text_spacing_override_horizontal_overflow")
        self.assertEqual(findings[0]["severity"], "warning")

    def test_text_spacing_override_reports_clipped_text(self):
        findings = ui_audit.text_spacing_findings(
            {"horizontal_overflow": False, "clipped_text": ["h1.hero-title"]},
            "/", 390, "dark"
        )
        self.assertEqual(findings[0]["category"], "text_spacing_override_clipped_text")

    def test_both_theme_modes_are_required(self):
        ui_audit.validate_required_themes(["light", "dark"])
        ui_audit.validate_required_themes(["dark", "light", "dark"])
        with self.assertRaises(ValueError):
            ui_audit.validate_required_themes(["light"])
        with self.assertRaises(ValueError):
            ui_audit.validate_required_themes(["dark"])
        with self.assertRaises(ValueError):
            ui_audit.validate_required_themes([])

    def test_theme_contract_contains_required_tokens(self):
        self.assertIn("--page",ui_audit.GUIDE_TOKENS)
        self.assertIn("--bg",ui_audit.APP_TOKENS)


if __name__=="__main__":
    unittest.main()
