"""Focused unit tests for the deterministic, offline flight decision evaluator."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("evaluate_itineraries", Path(__file__).with_name("evaluate_itineraries.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class EvaluateTests(unittest.TestCase):
    def base(self):
        return {
            "weights": {"schedule": 4, "cost": 6, "reliability": 2},
            "hard_requirements": ["travel_documents", "safety", "airport", "fare_checkout"],
            "candidates": [{
                "id": "a",
                "hard_checks": {"travel_documents": "pass", "safety": "pass", "airport": "pass", "fare_checkout": "pass"},
                "price": {"amount": 100, "status": "checkout_verified"},
                "scores": {"schedule": 7, "cost": 9, "reliability": 8}
            }]
        }

    def test_complete_candidate_can_win(self):
        report = mod.evaluate_plan(self.base())
        self.assertTrue(report["ranking_ready"])
        self.assertEqual(report["winner_id"], "a")
        self.assertAlmostEqual(report["candidates"][0]["score_0_to_10"], (4*7+6*9+2*8)/12, places=4)

    def test_missing_score_is_not_zero_or_neutral(self):
        plan = self.base()
        plan["candidates"][0]["scores"]["reliability"] = None
        result = mod.evaluate_plan(plan)["candidates"][0]
        self.assertIsNone(result["score_0_to_10"])
        self.assertEqual(result["missing_score_criteria"], ["reliability"])
        self.assertAlmostEqual(result["score_interval_0_to_10"][0], (4*7+6*9)/12, places=3)
        self.assertFalse(mod.evaluate_plan(plan)["ranking_ready"])

    def test_failed_safety_check_rejects(self):
        plan = self.base()
        plan["candidates"][0]["hard_checks"]["safety"] = "fail"
        result = mod.evaluate_plan(plan)
        self.assertEqual(result["candidates"][0]["eligibility"], "rejected")
        self.assertIsNone(result["winner_id"])

    def test_pending_document_check_blocks_selection(self):
        plan = self.base()
        plan["candidates"][0]["hard_checks"]["travel_documents"] = "pending"
        self.assertFalse(mod.evaluate_plan(plan)["ranking_ready"])

    def test_estimated_fare_cannot_pass_checkout_gate(self):
        plan = self.base()
        plan["candidates"][0]["price"]["status"] = "derived"
        with self.assertRaises(mod.EvaluationError):
            mod.evaluate_plan(plan)

    def test_passed_checkout_requires_an_observed_amount(self):
        for fields in (
            {},
            {"price": None},
            {"price": {"status": "checkout_verified"}},
            {"price": {"status": "checkout_verified", "amount": None}},
        ):
            with self.subTest(fields=fields):
                plan = self.base()
                candidate = plan["candidates"][0]
                del candidate["price"]
                candidate.update(fields)
                with self.assertRaisesRegex(mod.EvaluationError, "fare_checkout"):
                    mod.evaluate_plan(plan)

    def test_pending_checkout_without_price_is_provisional(self):
        plan = self.base()
        candidate = plan["candidates"][0]
        candidate["hard_checks"]["fare_checkout"] = "pending"
        del candidate["price"]
        report = mod.evaluate_plan(plan)
        self.assertEqual(report["candidates"][0]["pending_checks"], ["fare_checkout"])
        self.assertIsNone(report["winner_id"])

    def test_no_price_required_for_plans_without_fare_checkout(self):
        plan = self.base()
        plan["hard_requirements"].remove("fare_checkout")
        candidate = plan["candidates"][0]
        del candidate["hard_checks"]["fare_checkout"]
        del candidate["price"]
        self.assertEqual(mod.evaluate_plan(plan)["winner_id"], "a")

    def test_missing_required_check_errors(self):
        plan = self.base()
        del plan["candidates"][0]["hard_checks"]["airport"]
        with self.assertRaises(mod.EvaluationError):
            mod.evaluate_plan(plan)

    def test_negative_weight_errors(self):
        plan = self.base()
        plan["weights"]["cost"] = -1
        with self.assertRaises(mod.EvaluationError):
            mod.evaluate_plan(plan)

    def test_out_of_range_score_errors(self):
        plan = self.base()
        plan["candidates"][0]["scores"]["cost"] = 15
        with self.assertRaisesRegex(mod.EvaluationError, r"scores\.cost must be in \[0, 10\]"):
            mod.evaluate_plan(plan)

    def test_score_without_weight_errors(self):
        plan = self.base()
        plan["candidates"][0]["scores"]["comfort"] = 7
        with self.assertRaisesRegex(mod.EvaluationError, "criteria not in weights: comfort"):
            mod.evaluate_plan(plan)


if __name__ == "__main__":
    unittest.main()
