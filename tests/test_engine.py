"""Unit tests for Science Fiction neurosymbolic engine."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from science_fiction.engine import (
    analyze_backdoor,
    audit_novelty,
    benjamini_hochberg,
    check_dimensions,
    compute_required_n_per_arm,
    default_benchmark_dag,
    design_experiment,
    explore_gaps,
    holm_bonferroni,
    preregister_plan,
    run_experiment,
    run_full_demo,
    synthesize_hypothesis,
)


class TestEngine(unittest.TestCase):
    def test_dimensional_check(self) -> None:
        ok = check_dimensions("mg/L", "kg/m^3")
        self.assertTrue(ok.consistent)
        bad = check_dimensions("mg/L", "s")
        self.assertFalse(bad.consistent)

    def test_explore_and_synthesize(self) -> None:
        gaps = explore_gaps("chrono_espresso_paradox")
        self.assertGreaterEqual(len(gaps), 2)
        hyp = synthesize_hypothesis("espresso_shots", "alertness", "bug_free_commits")
        self.assertTrue(hyp.hypothesis_id.startswith("HYP-"))
        self.assertIn("H0:", hyp.null_hypothesis)
        nov = audit_novelty(hyp)
        self.assertFalse(nov.alarm_triggered)

    def test_pearl_backdoor_and_collider_exclusion(self) -> None:
        dag = default_benchmark_dag()
        adj = analyze_backdoor(dag)
        self.assertTrue(adj.identifiable)
        self.assertIn(("deadline_pressure", "sleep_debt"), adj.minimal_adjustment_sets)
        self.assertIn("late_night_slack_pings", adj.forbidden_colliders)
        for mset in adj.minimal_adjustment_sets:
            self.assertNotIn("late_night_slack_pings", mset)

    def test_power_and_multiple_testing(self) -> None:
        n = compute_required_n_per_arm(mde=0.25, alpha=0.05, power=0.80)
        self.assertGreater(n, 200)
        holm = holm_bonferroni([0.001, 0.04, 0.20])
        bh = benjamini_hochberg([0.001, 0.04, 0.20])
        self.assertEqual(len(holm), 3)
        self.assertLessEqual(bh[1], holm[1])

    def test_chrono_espresso_paradox_vanishes_under_control(self) -> None:
        bundle = run_full_demo(seed=2026)
        res = bundle.result
        self.assertIsNotNone(res)
        assert res is not None
        # Raw correlation is strongly positive & significant
        self.assertGreater(res.raw_beta, 0.5)
        self.assertLess(res.raw_p_value, 0.001)
        # Adjusted effect vanishes under back-door control
        self.assertLess(abs(res.adjusted_beta), 0.15)
        self.assertGreater(res.adjusted_p_value, 0.05)
        self.assertIn("NOT proof", res.null_integrity_note)
        # Collider trap re-introduces bias
        self.assertIsNotNone(res.collider_trap_beta)
        assert res.collider_trap_beta is not None
        self.assertLess(res.collider_trap_beta, -0.3)

    def test_deterministic_preregistration_hash(self) -> None:
        dag = default_benchmark_dag()
        hyp = synthesize_hypothesis("espresso_shots", "alertness", "bug_free_commits")
        des = design_experiment(hyp, dag)
        p1 = preregister_plan(des, seed=42)
        r1 = run_experiment(p1)
        r2 = run_experiment(p1)
        self.assertEqual(r1.adjusted_beta, r2.adjusted_beta)
        self.assertEqual(r1.run_id, r2.run_id)


if __name__ == "__main__":
    unittest.main()
