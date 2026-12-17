import json
import unittest

from drills.practice import failures, latest


class Drills(unittest.TestCase):
    def test_boundaries(self):
        stream = (
            json.dumps({"service": "api", "status": n}) for n in (499, 500, 599, 600)
        )
        self.assertEqual(failures(stream), ({"api": 2}, 1))

    def test_bad_data(self):
        self.assertEqual(
            failures(["bad", "null", "[]", "{}", '{"service":" ","status":503}']),
            ({}, 5),
        )

    def test_empty(self):
        self.assertEqual(failures([]), ({}, 0))
        self.assertEqual(latest([]), [])

    def test_recovered_and_tied(self):
        self.assertEqual(
            latest(
                [
                    (1, "a", 1, "failed"),
                    (2, "a", 2, "success"),
                    (3, "b", 1, "success"),
                    (4, "b", 1, "failed"),
                ]
            ),
            ["b"],
        )
