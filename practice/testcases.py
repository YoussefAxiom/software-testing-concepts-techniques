"""MaharaTech: Introduction to Software Testing Concepts & Techniques.

A tiny test-management core: test cases with expected results, a severity and
priority model, a traceability matrix from requirements to tests, and a
release-readiness check that refuses to pass while a blocking defect is open.
"""
from dataclasses import dataclass, field

SEVERITIES = ("blocker", "critical", "major", "minor")
PRIORITIES = ("high", "medium", "low")


@dataclass
class TestCase:
    case_id: str
    requirement: str
    steps: list
    expected: str
    result: str = "not_run"

    def run(self, passed: bool) -> None:
        self.result = "passed" if passed else "failed"


@dataclass
class Defect:
    defect_id: str
    severity: str
    case_id: str

    def __post_init__(self):
        if self.severity not in SEVERITIES:
            raise ValueError(f"unknown severity {self.severity}")


@dataclass
class Suite:
    cases: list = field(default_factory=list)
    defects: list = field(default_factory=list)

    def add_case(self, case: TestCase) -> None:
        if any(c.case_id == case.case_id for c in self.cases):
            raise ValueError(f"duplicate case id {case.case_id}")
        self.cases.append(case)

    def add_defect(self, defect: Defect) -> None:
        self.defects.append(defect)

    def traceability(self) -> dict:
        matrix = {}
        for case in self.cases:
            matrix.setdefault(case.requirement, []).append(case.case_id)
        return matrix

    def coverage(self) -> float:
        """Share of requirements that have at least one test case."""
        if not self.cases:
            return 0.0
        requirements = {c.requirement for c in self.cases}
        covered = {r for r, ids in self.traceability().items() if ids}
        return round(100 * len(covered) / len(requirements), 2)

    def open_blockers(self) -> list:
        return [d for d in self.defects if d.severity in ("blocker", "critical")]

    def release_ready(self) -> bool:
        all_run = all(c.result != "not_run" for c in self.cases)
        no_failures = all(c.result != "failed" for c in self.cases)
        return bool(self.cases) and all_run and no_failures and not self.open_blockers()
