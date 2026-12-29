"""Capacity regression: parked referrals remain visible, not active work."""
from __future__ import annotations
import unittest
from desk_protocol import check

def task(i, status="propose", standing=False):
    return {"id": f"fixture-{i}", "owner": "operator", "specialty": "code",
            "status": status, "standing_refer": standing}

class CapacityTests(unittest.TestCase):
    def test_explicit_parked_referrals_do_not_fill_active_queue(self):
        rows = [task(i) for i in range(34)] + [task(i+34, "refer", True) for i in range(11)]
        report = check({"open_tasks": rows})
        self.assertTrue(report["ok"], report)
        self.assertEqual((report["open_tasks"], report["active_open_tasks"], report["parked_standing_referrals"]), (45,34,11))

    def test_active_overload_is_still_a_violation(self):
        report = check({"open_tasks": [task(i) for i in range(41)] + [task(41, "refer", True)]})
        self.assertFalse(report["ok"])
        self.assertIn("anti_vapour: active_open_tasks>40 (capacity flood)", report["violations"])

    def test_flag_only_applies_to_explicit_parked_refer(self):
        rows = [task(i) for i in range(39)] + [task(40,"refer","true"),task(41,"propose",True)]
        self.assertFalse(check({"open_tasks": rows})["ok"])

    def test_parked_tasks_still_obey_other_laws(self):
        row = task(1,"refer",True)
        row["owner"] = "sca-fixture"
        self.assertFalse(check({"open_tasks":[row]})["ok"])

if __name__ == "__main__":
    unittest.main()
