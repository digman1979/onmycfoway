import os
from datetime import date, timedelta
from pathlib import Path

import unittest

from scripts.generate_plan import build_plan, allocate_domain_sequence, main


class TestGeneratePlan(unittest.TestCase):
    def test_allocate_domains_even(self):
        domains = [f"领域{i}" for i in range(1, 6)]
        seq = allocate_domain_sequence(6, domains)
        # With 6 weeks, expected chunk sizes: [2,1,1,1,1]
        self.assertEqual(len(seq), 6)
        self.assertEqual(seq.count("领域1"), 2)
        for i in range(2, 6):
            self.assertEqual(seq.count(f"领域{i}"), 1)

    def test_build_plan_contains_review_last_6_weeks(self):
        start = date(2025, 1, 1)
        exam = start + timedelta(weeks=12)
        content = build_plan(exam_date=exam, weekly_hours=10, start_date=start)
        # 12 weeks total, last 6 should be review
        self.assertIn("周目标：全真模拟与系统复习", content)
        # Ensure weekly headings are present
        self.assertIn("## 第1周（2025-01-01", content)
        self.assertIn("## 第12周", content)
        # Check that checklists exist
        self.assertIn("- [ ]", content)

    def test_cli_writes_file(self):
        start = date(2025, 2, 1)
        exam = start + timedelta(weeks=8)
        out = Path("plan_test.md")
        try:
            if out.exists():
                out.unlink()
            argv = [
                "--exam-date",
                exam.isoformat(),
                "--weekly-hours",
                "8",
                "--start-date",
                start.isoformat(),
                "--output",
                str(out),
            ]
            main(argv)
            self.assertTrue(out.exists())
            content = out.read_text(encoding="utf-8")
            self.assertIn("考试倒计时学习计划", content)
            self.assertIn("预留最后 6 周用于全真模拟与复习", content)
        finally:
            if out.exists():
                out.unlink()


if __name__ == "__main__":
    unittest.main()
