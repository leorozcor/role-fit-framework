"""Public installation and tracker checks. All writes use disposable fictional data."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "evals"))
import run_cases


class PublicUse(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.agent = self.root / "agent"
        # Never copy a developer's real fact base, tracker or environment files.
        src = ROOT / "jobs-agent"
        for pattern in (".gitignore", ".claude/settings.json", "bin/jobs", "bin/scoring_config.py",
                        "profile/*.template.*", "runs/.gitkeep"):
            for path in src.glob(pattern):
                dest = self.agent / path.relative_to(src)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(path, dest)
        (self.agent / "dashboard").mkdir()
        self.profile = self.agent / "profile"

    def cli(self, *args, ok=True):
        result = subprocess.run(["bin/jobs", *args], cwd=self.agent, text=True,
                                capture_output=True, env={**os.environ, "JOBS_DB": str(self.agent / "data/jobs.db")})
        self.assertEqual(result.returncode == 0, ok, (args, result.stderr, result.stdout))
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout

    def add(self):
        self.cli("init")
        (self.agent / "jd.md").write_text("Fictional role")
        return self.cli("add", "--file", "jd.md", "--company", "Example", "--title", "Lead").splitlines()[0]

    def test_standalone_copy_ignores_private_data(self):
        subprocess.run(["git", "init", "-q"], cwd=self.agent, check=True)
        private = [".env", ".env.local", "profile/facts.md", "profile/cv.pdf", "profile/configs/x.json",
                   "runs/example/application.md", "data/jobs.db", "dashboard/roles.json",
                   "dashboard/preview.html", ".claude/settings.local.json", "inbox/example.md"]
        result = subprocess.run(["git", "-c", "core.excludesFile=/dev/null", "check-ignore", "--stdin"],
                                input="\n".join(private + ["profile/facts.template.md", "runs/.gitkeep"]) + "\n",
                                cwd=self.agent, text=True, capture_output=True)
        self.assertEqual(set(result.stdout.splitlines()), set(private))

    def test_copied_template_and_draft_cannot_record(self):
        key = self.add()
        data = json.loads((self.profile / "scoring-config.template.json").read_text())
        for status in ("template", "draft", "approved"):
            with self.subTest(status=status):
                data["status"] = status
                (self.profile / "scoring-config.json").write_text(json.dumps(data))
                self.cli("config", "--check", ok=False)
                self.cli("record", key, "--org-total", "8", "--status", "scored", ok=False)
                self.assertIsNone(json.loads(self.cli("show", key))["org_total"])

    def test_record_rejects_draft_even_with_explicit_reference(self):
        key = self.add()
        data = json.loads((self.profile / "scoring-config.template.json").read_text())
        data.update(status="draft", config_id="sales")
        (self.profile / "scoring-config.json").write_text(json.dumps(data))
        self.cli("record", key, "--org-total", "7", "--config-ref", "sales@0", ok=False)

    def test_rejected_transition_leaves_record_unchanged(self):
        key = self.add()
        before = self.cli("show", key)
        self.cli("record", key, "--org-total", "8", "--status", "offer", ok=False)
        self.assertEqual(self.cli("show", key), before)

    def test_reference_scoring(self):
        key = self.add()
        ref = self.cli("config", "--check").split()[0]
        self.cli("record", key, "--org-total", "6", "--verdict", "Viable", "--status", "scored")
        self.assertEqual(json.loads(self.cli("show", key))["config_ref"], ref)

    def test_no_cv_all_clear_without_coverage(self):
        cv = self.agent / "example.txt"
        cv.write_text("Other employer 2012–2015")
        facts = self.profile / "facts.md"
        for text in ("# No headings", "### Example — Lead, 2012–2015"):
            facts.write_text(text)
            self.cli("cvcheck", str(cv), ok=False)
        cv.write_text("Example 2012–2015")
        self.cli("cvcheck", str(cv))
        cv.write_text("Example 2012–2018")
        self.cli("cvcheck", str(cv), ok=False)

    def test_eval_isolation_and_reference(self):
        (self.agent / "dashboard/roles.json").write_text("fictional private export")
        (self.agent / ".env.local").write_text("fictional")
        outside = self.root / "other.db"
        with patch.object(run_cases, "AGENT", self.agent), patch.dict(os.environ, JOBS_DB=str(outside)):
            sb = run_cases.make_sandbox(self.root / "test")
            self.assertFalse(outside.exists())
            self.assertFalse((sb / "dashboard/roles.json").exists())
            self.assertFalse((sb / ".env.local").exists())
            self.assertEqual(run_cases.jobs(sb, "config", "--check").returncode, 0)
            self.assertEqual(run_cases.jobs(sb, "list").returncode, 0)
            self.assertFalse(outside.exists())

    def test_case_setups_without_model(self):
        for case_file in sorted((ROOT / "evals/cases").glob("*/case.json")):
            with self.subTest(case=case_file.parent.name):
                case, sb, _, key, prompt = run_cases.prepare_case(case_file.parent, self.root / case_file.parent.name)
                self.assertEqual(run_cases.jobs(sb, "config", "--check").returncode, 0)
                self.assertTrue(prompt.startswith("/" + case["command"]))
                if case["command"] == "draft":
                    text = (sb / "runs" / key / "sheet.md").read_text()
                    _, findings = run_cases.sheet_grader.grade(text)
                    self.assertFalse([f for f in findings if f.severity in ("error", "warn")])
                    self.assertEqual(json.loads(run_cases.jobs(sb, "show", key).stdout)["status"], "scored")

    def test_scoped_arithmetic_and_permissions(self):
        allow = json.loads((self.agent / ".claude/settings.json").read_text())["permissions"]["allow"]
        for rule in ("Bash(python3 -c *)", "Bash(bin/jobs *)", "Read(**)", "WebFetch"):
            self.assertNotIn(rule, allow)
        self.assertIn("6.190", self.cli("total", "7", *(["6"] * 8)))
        self.cli("total", "7", ok=False)
        self.cli("total", "nan", *(["6"] * 8), ok=False)

    def test_personal_scoring_and_revision_change(self):
        import test_config
        key = self.add()
        path = self.profile / "scoring-config.json"
        path.write_text(json.dumps(test_config.custom()))
        ref = self.cli("config", "--check").split()[0]
        self.assertIn("6.200", self.cli("total", "7", *(["6"] * 7)))
        path.write_text(json.dumps(test_config.custom(revision=3)))
        self.cli("record", key, "--org-total", "6.2", "--config-ref", ref, ok=False)
        current = self.cli("config", "--check").split()[0]
        self.cli("record", key, "--org-total", "6.2", "--config-ref", current, "--status", "scored")
        self.assertEqual(json.loads(self.cli("show", key))["config_ref"], current)
