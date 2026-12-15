"""The finding parser rejects malformed findings."""

import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "templates/scripts/validate-findings.py"
SPEC = importlib.util.spec_from_file_location("copilot_findings", MODULE)
findings = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(findings)

VALID = """## Backend
#### BE-H1 Query has unbounded cost
- **Severity:** high
- **Time horizon:** Before launch
- **Evidence type:** [evidence]
- **Files:** src/query.py:42
- **What's happening:** Rows grow without limit.
- **Why it matters:** Latency rises.
- **Recommendation:** Bound the result.
- **Regression risk:** Existing pagination must retain order.
- **Expected impact:** Stable latency.
- **Effort estimate:** M
"""


class FindingsTest(unittest.TestCase):
    def test_valid_report_and_invalid_id(self):
        self.assertEqual([], findings.validate_text(VALID))
        self.assertTrue(findings.validate_text(VALID.replace("BE-H1", "be-h1")))

    def test_missing_required_field_and_file_line(self):
        report = VALID.replace("- **Recommendation:** Bound the result.\n", "")
        report = report.replace("src/query.py:42", "src/query.py")
        errors = findings.validate_text(report)
        self.assertTrue(any("Recommendation" in reason for _, reason in errors))
        self.assertTrue(any("file:line" in reason for _, reason in errors))

    def test_code_fences_cannot_hide_a_finding_or_supply_a_field(self):
        hidden = findings.validate_text(VALID + "```markdown\n" + VALID + "```\n")
        self.assertTrue(any("outside fences" in reason for _, reason in hidden))
        fenced = VALID.replace("- **Effort estimate:** M\n", "```\n- **Effort estimate:** M\n```\n")
        self.assertTrue(any("Effort estimate" in reason for _, reason in findings.validate_text(fenced)))

    def run_cli(self, *arguments):
        return subprocess.run([sys.executable, str(MODULE), *arguments], capture_output=True, text=True)

    def test_cli_blocks_bad_report_and_recovers(self):
        with tempfile.TemporaryDirectory() as directory:
            report = Path(directory) / "report.md"
            self.assertNotEqual(0, self.run_cli(str(report)).returncode)
            report.write_text(VALID.replace("src/query.py:42", "src/query.py"))
            refused = self.run_cli(str(report))
            self.assertEqual(1, refused.returncode)
            self.assertIn("BE-H1", refused.stdout + refused.stderr)
            self.assertIn("file:line", refused.stdout + refused.stderr)
            report.write_text(VALID)
            accepted = self.run_cli(str(report))
            self.assertEqual(0, accepted.returncode, accepted.stdout + accepted.stderr)
            # Dispositions belong to the v2 dispatch record, which also accepts owner-approved S3 and S4 issues.
            self.assertEqual(2, self.run_cli(str(report), "--dispositions", str(report)).returncode)

    def test_self_test_passes(self):
        self.assertEqual(0, self.run_cli("--self-test").returncode)


if __name__ == "__main__":
    unittest.main()
