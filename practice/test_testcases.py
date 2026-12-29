"""Tests for testcases.py. Run with: python -m unittest -v"""
import unittest

from testcases import Defect, Suite, TestCase


def case(cid="TC1", req="REQ-1", result="not_run"):
    c = TestCase(cid, req, ["open app"], "shows home")
    c.result = result
    return c


class TestSuite(unittest.TestCase):
    def test_traceability(self):
        s = Suite()
        s.add_case(case("TC1", "REQ-1"))
        s.add_case(case("TC2", "REQ-1"))
        s.add_case(case("TC3", "REQ-2"))
        self.assertEqual(s.traceability()["REQ-1"], ["TC1", "TC2"])
        self.assertEqual(s.coverage(), 100.0)

    def test_duplicate_case_rejected(self):
        s = Suite()
        s.add_case(case("TC1"))
        with self.assertRaises(ValueError):
            s.add_case(case("TC1"))

    def test_bad_severity_rejected(self):
        with self.assertRaises(ValueError):
            Defect("D1", "huge", "TC1")

    def test_not_ready_while_untested(self):
        s = Suite()
        s.add_case(case())
        self.assertFalse(s.release_ready())

    def test_ready_when_all_pass_and_no_blockers(self):
        s = Suite()
        s.add_case(case("TC1", result="passed"))
        s.add_case(case("TC2", "REQ-2", result="passed"))
        s.add_defect(Defect("D1", "minor", "TC1"))
        self.assertTrue(s.release_ready())

    def test_blocker_stops_release(self):
        s = Suite()
        s.add_case(case("TC1", result="passed"))
        s.add_defect(Defect("D1", "blocker", "TC1"))
        self.assertFalse(s.release_ready())
        self.assertEqual(len(s.open_blockers()), 1)


if __name__ == "__main__":
    unittest.main()
