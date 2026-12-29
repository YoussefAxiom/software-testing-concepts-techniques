import os
import tempfile
import unittest

import check_run

CSV_HEADER = "id,title,technique,feature,steps,test_data,expected_result,observed_result,verdict\n"
PASS_ROW = ('TC-01,Home page,Smoke,Home,Open /,,Page loads,Navigation and 34 tiles,Pass\n'
            'TC-02,Cart empty,State transition,Cart,Open /view_cart,,Says empty,'
            '"Cart is empty!",Pass\n')
LOG = """# Execution log

## TC-01 Home page

**Expected:** page loads
**Observed:** 34 tiles
**Verdict:** Pass

## TC-02 Cart empty

**Observed:** says empty
**Verdict:** Pass, see observations.md
"""


def temp(text, suffix):
    handle = tempfile.NamedTemporaryFile("w", suffix=suffix, delete=False, encoding="utf-8")
    handle.write(text)
    handle.close()
    return handle.name


class CheckRunTest(unittest.TestCase):
    def setUp(self):
        self.paths = []

    def tearDown(self):
        for path in self.paths:
            os.unlink(path)

    def build(self, csv_text, log_text=LOG):
        csv_path = temp(csv_text, ".csv")
        log_path = temp(log_text, ".md")
        self.paths += [csv_path, log_path]
        header, cases = check_run.load_cases(csv_path)
        return header, cases, check_run.parse_log(log_path)

    def test_consistent_files_pass(self):
        header, cases, log = self.build(CSV_HEADER + PASS_ROW)
        self.assertEqual(check_run.check(cases, header, log), [])

    def test_verdict_suffix_in_the_log_is_ignored(self):
        header, cases, log = self.build(CSV_HEADER + PASS_ROW)
        self.assertEqual(log["TC-02"], "pass")

    def test_missing_log_section_is_reported(self):
        header, cases, log = self.build(CSV_HEADER + PASS_ROW, "# Execution log\n\nnothing here\n")
        problems = check_run.check(cases, header, log)
        self.assertTrue(any("no section in the execution log" in p for p in problems), problems)

    def test_verdict_mismatch_is_reported(self):
        log = LOG.replace("**Verdict:** Pass\n\n## TC-02", "**Verdict:** Fail\n\n## TC-02")
        header, cases, log_verdicts = self.build(CSV_HEADER + PASS_ROW, log)
        problems = check_run.check(cases, header, log_verdicts)
        self.assertTrue(any("csv says pass, log says fail" in p for p in problems), problems)

    def test_case_in_log_only_is_reported(self):
        header, cases, log = self.build(CSV_HEADER + PASS_ROW.replace("TC-02", "TC-03"), LOG)
        problems = check_run.check(cases, header, log)
        self.assertTrue(any("in the execution log but not in the csv" in p for p in problems), problems)

    def test_pass_without_observation_is_reported(self):
        bad = ('TC-01,Home,Smoke,Home,Open /,,Page loads,,Pass\n'
               'TC-02,Cart,State transition,Cart,Open,,Empty,x,Pass\n')
        header, cases, log = self.build(CSV_HEADER + bad)
        problems = check_run.check(cases, header, log)
        self.assertTrue(any("verdict pass but no observed result" in p for p in problems), problems)

    def test_blocked_case_needs_no_observation(self):
        rows = ('TC-01,Home,Smoke,Home,Open /,,Page loads,x,Pass\n'
                'TC-02,Signup,Smoke,Signup,Open /login,,Account created,Not run,Blocked\n')
        log = LOG.replace("TC-02 Cart empty", "TC-02 Signup").replace(
            "**Observed:** says empty\n**Verdict:** Pass, see observations.md", "**Verdict:** Blocked")
        header, cases, log_verdicts = self.build(CSV_HEADER + rows, log)
        self.assertEqual(check_run.check(cases, header, log_verdicts), [])

    def test_summary_counts_and_pass_rate(self):
        rows = ('TC-01,Home,Smoke,Home,Open,,Page loads,x,Pass\n'
                'TC-02,Cart,Smoke,Cart,Open,,Empty,x,Pass\n'
                'TC-03,Search,Smoke,Search,Open,,Zero,x,Observation\n'
                'TC-04,Signup,Smoke,Signup,Open,,Account,Not run,Blocked\n')
        header, cases, _ = self.build(CSV_HEADER + rows)
        summary = check_run.summarise(cases)
        self.assertEqual(summary["total"], 4)
        self.assertEqual(summary["executed"], 3)
        self.assertEqual(summary["pass"], 2)
        self.assertEqual(summary["observation"], 1)
        self.assertEqual(summary["pass_rate"], 0.6667)


if __name__ == "__main__":
    unittest.main()
