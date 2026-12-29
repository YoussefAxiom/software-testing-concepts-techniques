import unittest

import check_traceability

REQS = [{"id": "REQ-01", "requirement": "a"}, {"id": "REQ-02", "requirement": "b"}]


class TraceabilityTest(unittest.TestCase):
    def test_complete_matrix_has_no_problems(self):
        self.assertEqual(
            check_traceability.check(REQS, {"REQ-01": ["TC-01"], "REQ-02": ["TC-02"]},
                                     ["TC-01", "TC-02"]), [])

    def test_requirement_without_a_case_is_reported(self):
        problems = check_traceability.check(REQS, {"REQ-01": ["TC-01"]}, ["TC-01"])
        self.assertIn("REQ-02: no test case covers it", problems)

    def test_case_without_a_requirement_is_reported(self):
        problems = check_traceability.check(REQS, {"REQ-01": ["TC-01"], "REQ-02": ["TC-02"]},
                                            ["TC-01", "TC-02", "TC-09"])
        self.assertIn("TC-09: no requirement claims this case", problems)

    def test_link_to_a_missing_case_is_reported(self):
        problems = check_traceability.check(REQS, {"REQ-01": ["TC-99"], "REQ-02": ["TC-02"]},
                                            ["TC-02"])
        self.assertTrue(any("TC-99, which is not a case" in p for p in problems), problems)

    def test_link_from_an_unknown_requirement_is_reported(self):
        problems = check_traceability.check(REQS, {"REQ-01": ["TC-01"], "REQ-09": ["TC-01"]},
                                            ["TC-01"])
        self.assertTrue(any("REQ-09: linked to cases but not in requirements.csv" in p
                            for p in problems), problems)

    def test_matrix_lists_every_requirement(self):
        text = check_traceability.matrix(REQS, {"REQ-01": ["TC-01"]})
        self.assertIn("REQ-01", text)
        self.assertIn("REQ-02", text)


if __name__ == "__main__":
    unittest.main()
