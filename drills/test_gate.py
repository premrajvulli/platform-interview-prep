import unittest
from dataclasses import replace

from drills.gate import EXAMPLE, review


class GateTests(unittest.TestCase):
    def test_complete(self):
        self.assertEqual(review(EXAMPLE), "ELIGIBLE")

    def test_bad_evidence(self):
        for case in [
            {"scanned_digest": "demo-B"},
            {"trusted_builder": False},
            {"scan_complete": False},
            {"credential_detected": True},
            {"critical": 1},
            {"critical": -1},
            {"critical": True},
        ]:
            with self.subTest(case=case):
                self.assertTrue(review(replace(EXAMPLE, **case)).startswith("HOLD"))
