"""Tests for scripts/csv_dedupe.py. Run: python3 -m unittest discover tests"""
import csv
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "csv_dedupe.py"


def run(csv_text, *extra):
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "leads.csv"
        src.write_text(csv_text, encoding="utf-8")
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), str(src), *extra],
            capture_output=True, text=True)
        rows = list(csv.DictReader(io.StringIO(proc.stdout))) if proc.stdout else []
        return proc, rows


class AuditTests(unittest.TestCase):
    def test_report_preserves_removed_rows_and_order(self):
        data = 'email,name\nA@x.example,One\na@x.example,"Two, Jr"\nb@x.example,Three\n'
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "removed.csv"
            proc, rows = run(data, "--by", "domain", "--report", str(report))
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertEqual([row["name"] for row in rows], ["One"])
            with report.open(newline="", encoding="utf-8") as handle:
                self.assertEqual([row["name"] for row in csv.DictReader(handle)],
                                 ["Two, Jr", "Three"])

    def test_preview_and_report_collision_do_not_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "result.csv"
            proc, _ = run("email\n", "--report", str(path), "--dry-run")
            self.assertEqual(proc.returncode, 0)
            self.assertFalse(path.exists())
            proc, _ = run("email\n", "--report", str(path), "--out", str(path))
            self.assertEqual(proc.returncode, 2)
            self.assertFalse(path.exists())

    def test_validation_is_opt_in_and_does_not_print_addresses(self):
        data = "email,name\nvalid@x.example,A\nbad@@x.example,B\n,C\n"
        plain, kept = run(data)
        proc, rows = run(data, "--validate-email")
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(rows, kept)
        self.assertNotIn("check email", plain.stderr)
        self.assertNotIn("@", proc.stderr)
        self.assertNotIn("record 1", proc.stderr)
        self.assertIn("record 2", proc.stderr)
        self.assertIn("record 3", proc.stderr)


class DedupeByEmail(unittest.TestCase):
    def test_case_insensitive_duplicate_removed(self):
        proc, rows = run("email,name\na@x.example,A\nA@x.example,A2\nb@y.example,B\n")
        self.assertEqual(proc.returncode, 0)
        self.assertEqual([r["name"] for r in rows], ["A", "B"])
        self.assertIn("duplicates=1", proc.stderr)

    def test_blank_email_rows_are_kept(self):
        proc, rows = run("email,name\n,NoMail1\n,NoMail2\n")
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(len(rows), 2)
        self.assertIn("duplicates=0", proc.stderr)

    def test_missing_email_column_errors(self):
        proc, _ = run("name\nAlice\n")
        self.assertEqual(proc.returncode, 1)
        self.assertIn("not found", proc.stderr)

    def test_custom_email_column(self):
        proc, rows = run("contact_email\na@x.example\na@x.example\n",
                         "--email-column", "contact_email")
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(len(rows), 1)

    def test_dry_run_writes_no_csv(self):
        proc, rows = run("email\na@x.example\na@x.example\n", "--dry-run")
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(proc.stdout, "")
        self.assertIn("total=2 kept=1 duplicates=1", proc.stderr)


class DedupeByDomain(unittest.TestCase):
    def test_one_row_per_domain(self):
        proc, rows = run(
            "email\nalice@acme.example\nbob@acme.example\ncarol@globex.example\n",
            "--by", "domain")
        self.assertEqual(proc.returncode, 0)
        self.assertEqual([r["email"] for r in rows],
                         ["alice@acme.example", "carol@globex.example"])

    def test_malformed_email_kept_in_domain_mode(self):
        proc, rows = run("email\nnot-an-email\nalso-not\n", "--by", "domain")
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(len(rows), 2)


if __name__ == "__main__":
    unittest.main()
