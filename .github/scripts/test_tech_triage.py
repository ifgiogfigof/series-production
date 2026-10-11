#!/usr/bin/env python3
"""Unit tests for the no-API technical incident triage report."""

import unittest

from tech_triage import CATEGORIES, build_report, redact


class TechTriageTests(unittest.TestCase):
    def test_all_categories_have_checklists(self):
        self.assertGreaterEqual(len(CATEGORIES), 14)
        for category, details in CATEGORIES.items():
            with self.subTest(category=category):
                self.assertTrue(details["label"])
                self.assertGreaterEqual(len(details["checks"]), 3)

    def test_report_contains_actionable_checklist_and_limits(self):
        report = build_report(
            "flow-generation", "P1", "Генерація не стартує", "Серіал A / сцена 2", "Google Flow"
        )
        self.assertIn("Контрольний список діагностики", report)
        self.assertIn("Підтверджена причина: не встановлена", report)
        self.assertIn("не підключається до Google Flow", report)
        self.assertIn("Генерація не стартує", report)
        self.assertIn("P1", report)

    def test_obvious_secrets_are_redacted(self):
        text = "api_key=abc123 token:xyz987 Bearer abcd.efgh"
        cleaned = redact(text)
        self.assertNotIn("abc123", cleaned)
        self.assertNotIn("xyz987", cleaned)
        self.assertNotIn("abcd.efgh", cleaned)
        self.assertIn("[REDACTED]", cleaned)

    def test_urls_are_redacted(self):
        cleaned = redact("Issue at https://example.com/path?sig=private123")
        self.assertNotIn("private123", cleaned)
        self.assertIn("https://[REDACTED]", cleaned)

    def test_invalid_category_rejected(self):
        with self.assertRaises(ValueError):
            build_report("made-up", "P2", "symptom", "", "")

    def test_invalid_priority_rejected(self):
        with self.assertRaises(ValueError):
            build_report("other", "urgent", "symptom", "", "")


if __name__ == "__main__":
    unittest.main()
