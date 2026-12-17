"""Tests for personal scoring configurations: validation, readiness, and a grader that reads them.

The reference configuration must reproduce the original v6.2 grader (the tests in
test_graders.py run unchanged against it). These tests check the other direction: a
configuration with different factors, weights and rules changes what the grader enforces.
Run: python3 -m unittest discover -s evals/tests
"""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "evals" / "graders"))
sys.path.insert(0, str(ROOT / "jobs-agent" / "bin"))
import scoring_config as sc  # noqa: E402
import sheet  # noqa: E402

REF = json.loads(sc.REFERENCE.read_text())


def custom(**over):
    """A fictional salesperson's approved configuration: eight factors, Mandate renamed."""
    d = copy.deepcopy(REF)
    d.update({
        "config_id": "sales-test", "revision": 2, "status": "approved", "approved_on": "2031-01-10",
        "frozen_until": {"date": "2031-06-30", "tagged_outcomes": None},
        "identity": {"status": "set", "current_function": "Sales", "current_level": "Senior",
                     "target_function": "Sales", "target_level": "Lead", "declared_transitions": []},
        "factors": [
            {"id": "forecast_honesty", "label": "Honest forecasts", "weight": 20, "load_bearing": True},
            {"id": "admin_tax", "label": "Approval burden", "weight": 15, "load_bearing": True, "warning_at_or_below": 5},
            {"id": "political_safety", "label": "Can report a weak pipeline", "weight": 15, "load_bearing": True},
            {"id": "mandate", "label": "Territory and pricing authority", "weight": 15, "load_bearing": False},
            {"id": "sustainability", "label": "Sustainable targets", "weight": 10, "load_bearing": False},
            {"id": "learning_loops", "label": "Win/loss learning", "weight": 10, "load_bearing": False},
            {"id": "culture", "label": "Commercial integrity", "weight": 5, "load_bearing": False},
            {"id": "growth", "label": "Larger accounts", "weight": 10, "load_bearing": False},
        ],
        "combined_failure_rules": [{"id": "growth-and-manager",
                                    "all_of": [{"factor": "growth", "at_or_below": 4}, {"factor": "mandate", "at_or_below": 4}],
                                    "effect": "presumptive_pass"}],
    })
    for g in d["gates"]:
        g["status"] = "set"
    d["gates"][0].update(amount=5000, currency="EUR")
    d["gates"][1]["rule"] = "Remote within Finland"
    d["gates"][3]["status"] = "none"
    d.update(over)
    return d


def cfg(**over):
    return sc.parse(custom(**over))


def make(c, scores, verdict="Viable", ref=True, load_line=None, ev="D", extra=""):
    w = c.weights
    rows = "\n".join(f"| {n} | {c.labels[n]} | {w[n]:g}% | {scores[n]} | {ev} | M | evidence |" for n in w)
    total = round(sum(scores[n] * w[n] for n in w) / 100, 2)
    if load_line is None:
        load_line = "**Load-bearing check:** none. No warnings."
    head = f"**Configuration:** `{c.ref}`\n" if ref else ""
    return f"""# Opportunity Scoring Sheet — v6.2
{head}{extra}
## Gates

| | Pass | Unresolved | Fail | Note |
|---|---|---|---|---|
| Pay floor | ☒ | | | |
| Geography | ☒ | | | |
| Real | ☒ | | | |
| No dealbreakers | ☒ | | | |

## Factors

| # | Factor | W | Score | Ev | Conf | Evidence |
|---|---|---|---|---|---|---|
{rows}

**Weighted total: {total}**

{load_line}

## Asymmetry overlay: 1

## Candidate fit: Medium

**Channel:** None.

**Combined reading:** {verdict} × Medium → **low-cost pursuit, pursue, pass**.

## Real alternative

Keep the current job.

## Verdict

☒ **{verdict}**

## Rationalisation check

- Verdict before the sheet? No.
"""


def rules(text, c):
    return {f.rule for f in sheet.grade(text, False, c)[1] if f.severity in ("error", "warn")}


GOOD = {1: 7, 2: 7, 3: 7, 4: 7, 5: 7, 6: 7, 7: 7, 8: 7}


class ReferenceTests(unittest.TestCase):
    def test_reference_matches_original_constants(self):
        r = sc.reference()
        self.assertEqual(r.weights, sheet.WEIGHTS)
        self.assertEqual([i + 1 for i, f in enumerate(r.factors) if f.load_bearing], [1, 2, 3, 4])
        self.assertTrue(all(f.warning_at_or_below == 4 for f in r.factors))
        self.assertEqual((r.presumptive_pass_min_count, r.presumptive_pass_at_or_below), (2, 3))
        self.assertEqual((r.position(r.upgrade_factor), r.upgrade_min), (5, 7))
        self.assertEqual(r.status, "template")
        self.assertFalse(r.can_score_real_roles)

    def test_fingerprint_ignores_comments_but_not_rules(self):
        a = custom()
        b = copy.deepcopy(a)
        b["_comment"] = "changed"
        self.assertEqual(sc.parse(a).fingerprint, sc.parse(b).fingerprint)
        b["factors"][0]["weight"], b["factors"][1]["weight"] = 19, 16
        self.assertNotEqual(sc.parse(a).fingerprint, sc.parse(b).fingerprint)


class ValidationTests(unittest.TestCase):
    def bad(self, d):
        with self.assertRaises(sc.ConfigError):
            sc.parse(d)

    def test_weights_must_sum_to_100(self):
        d = custom()
        d["factors"][0]["weight"] = 21
        self.bad(d)

    def test_duplicate_factor_id(self):
        d = custom()
        d["factors"][1]["id"] = d["factors"][0]["id"]
        self.bad(d)

    def test_upgrade_factor_must_exist(self):
        d = custom()
        d["factors"] = [f for f in d["factors"] if f["id"] != "mandate"]
        d["factors"][0]["weight"] += 15
        d["combined_failure_rules"] = []
        self.bad(d)  # a removed factor leaves no dangling reference

    def test_combined_rule_names_real_factors(self):
        self.bad(custom(combined_failure_rules=[{"id": "x", "all_of": [{"factor": "nope", "at_or_below": 3},
                                                                        {"factor": "growth", "at_or_below": 3}]}]))

    def test_combined_rule_needs_two_conditions(self):
        self.bad(custom(combined_failure_rules=[{"id": "x", "all_of": [{"factor": "growth", "at_or_below": 3}]}]))

    def test_unknown_status(self):
        self.bad(custom(status="final"))


class ReadinessTests(unittest.TestCase):
    def test_approved_and_complete_can_score(self):
        self.assertEqual(cfg().problems, [])
        self.assertTrue(cfg().can_score_real_roles)

    def test_incomplete_approval(self):
        for overrides in ({"gates": []}, {"gates": None}, {"identity": {"status": "set"}},
                          {"approved_on": "soon"}, {"frozen_until": {"tagged_outcomes": -1}}):
            self.assertFalse(cfg(**overrides).can_score_real_roles)
        self.assertFalse(cfg(gates=custom()["gates"][1:]).can_score_real_roles)
        for index, field in ((0, "amount"), (0, "currency"), (1, "rule")):
            d = custom()
            d["gates"][index][field] = None
            self.assertFalse(sc.parse(d).can_score_real_roles)
        d = custom()
        d["gates"][3]["status"] = "set"
        self.assertFalse(sc.parse(d).can_score_real_roles)

    def test_unknown_gate_blocks_approval(self):
        d = custom()
        d["gates"][0]["status"] = "unknown"
        c = sc.parse(d)
        self.assertFalse(c.can_score_real_roles)
        self.assertTrue(any("pay_floor" in p for p in c.problems))

    def test_unknown_identity_blocks_approval(self):
        d = custom()
        d["identity"]["status"] = "unknown"
        self.assertFalse(sc.parse(d).can_score_real_roles)

    def test_approval_needs_a_freeze(self):
        self.assertFalse(cfg(frozen_until={"date": None, "tagged_outcomes": None}).can_score_real_roles)

    def test_draft_cannot_score_real_roles(self):
        self.assertFalse(cfg(status="draft").can_score_real_roles)

    def test_transition_must_be_dated(self):
        d = custom()
        d["identity"]["declared_transitions"] = [{"from": "Sales", "to": "Product management"}]
        self.assertFalse(sc.parse(d).can_score_real_roles)


class CustomGradingTests(unittest.TestCase):
    def test_clean_custom_sheet(self):
        c = cfg()
        self.assertEqual(rules(make(c, GOOD), c), set())

    def test_reference_weights_are_wrong_for_custom_config(self):
        c = cfg()
        t = make(sc.reference(), {n: 7 for n in range(1, 10)}, ref=False)
        self.assertIn("F1-unknown-factor", rules(t, c))
        self.assertIn("F1-weight", rules(t, c))

    def test_per_factor_threshold(self):
        c = cfg()
        t = make(c, {**GOOD, 2: 5})  # admin_tax warns at 5, the global default is 4
        self.assertIn("F4-warning-not-fired", rules(t, c))
        t = make(c, {**GOOD, 1: 5})  # forecast_honesty uses the default 4
        self.assertNotIn("F4-warning-not-fired", rules(t, c))

    def test_non_load_bearing_low_score_is_not_a_warning(self):
        c = cfg()
        self.assertNotIn("F4-warning-not-fired", rules(make(c, {**GOOD, 5: 2}), c))  # sustainability here

    def test_combined_failure_rule(self):
        c = cfg()
        t = make(c, {**GOOD, 4: 4, 8: 3})  # mandate 4 and growth 3
        self.assertIn("F5-combined-presumptive-pass", rules(t, c))
        self.assertNotIn("F5-combined-presumptive-pass", rules(make(c, {**GOOD, 4: 4}), c))

    def test_upgrade_reads_the_renamed_mandate_factor(self):
        c = cfg()
        t = make(c, {**GOOD, 4: 6}, verdict="Strong via asymmetry upgrade")
        found = [f for f in sheet.grade(t, False, c)[1] if f.rule == "V1-upgrade-without-mandate"]
        self.assertTrue(found)
        self.assertIn("Territory and pricing authority 6", found[0].message)

    def test_sheet_must_name_this_configuration(self):
        c = cfg()
        self.assertIn("S1-no-config", rules(make(c, GOOD, ref=False), c))
        other = cfg(revision=3)
        self.assertIn("S1-config-mismatch", rules(make(other, GOOD), c))

    def test_draft_configuration_must_be_marked(self):
        c = cfg(status="draft")
        self.assertIn("S2-draft-not-marked", rules(make(c, GOOD), c))
        self.assertNotIn("S2-draft-not-marked", rules(make(c, GOOD, extra="☒ Draft configuration — test scoring only, not a decision\n"), c))

    def test_template_cannot_score(self):
        c = cfg(status="template", config_id="mine")
        self.assertIn("S2-config-not-scoring", rules(make(c, GOOD), c))


class AssessmentLookupTests(unittest.TestCase):
    def test_archived_revision_is_used_for_old_sheets(self):
        with tempfile.TemporaryDirectory() as tmp:
            old_archive, sc.ARCHIVE = sc.ARCHIVE, Path(tmp)
            try:
                old = custom(revision=1, status="superseded")
                (Path(tmp) / "sales-test@1.json").write_text(json.dumps(old))
                self.assertEqual(sc.for_assessment("sales-test@1#abc").revision, 1)
                self.assertEqual(sc.for_assessment(None).config_id, sc.active().config_id)
            finally:
                sc.ARCHIVE = old_archive

    def test_archive_preserves_approved_fingerprint(self):
        text = make(cfg(), GOOD)
        self.assertNotIn("S1-config-mismatch", rules(text, cfg(status="superseded")))
        self.assertIn("S1-config-mismatch", rules(text, cfg(status="superseded", revision=3)))

    def test_superseded_configuration_still_grades_its_own_sheets(self):
        c = cfg(status="superseded")
        self.assertNotIn("S2-config-not-scoring", rules(make(c, GOOD), c))


if __name__ == "__main__":
    unittest.main()
