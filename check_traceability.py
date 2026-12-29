#!/usr/bin/env python3
"""Check that every requirement has a test case and every case belongs to a requirement.

A traceability matrix is only worth having if it is complete in both directions: a
requirement with no case is untested, and a case with no requirement is work nobody asked
for. This reads requirements.csv and traceability.csv, compares them against the case ids
that actually exist in test-cases.csv, and exits non-zero on any gap.

    python3 check_traceability.py
"""

import csv
import sys
from collections import defaultdict


def rows(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def case_ids(path="test-cases.csv"):
    return [row["id"].strip() for row in rows(path)]


def links(path="traceability.csv"):
    mapping = defaultdict(list)
    for row in rows(path):
        mapping[row["requirement_id"].strip()].append(row["case_id"].strip())
    return mapping


def check(requirements, mapping, cases):
    problems = []
    known_cases = set(cases)
    known_requirements = {row["id"].strip() for row in requirements}

    for requirement in known_requirements:
        if not mapping.get(requirement):
            problems.append(f"{requirement}: no test case covers it")
    for requirement, case_list in mapping.items():
        if requirement not in known_requirements:
            problems.append(f"{requirement}: linked to cases but not in requirements.csv")
        for case in case_list:
            if case not in known_cases:
                problems.append(f"{requirement}: points at {case}, which is not a case in test-cases.csv")

    covered = {case for case_list in mapping.values() for case in case_list}
    for case in cases:
        if case not in covered:
            problems.append(f"{case}: no requirement claims this case")
    return problems


def matrix(requirements, mapping):
    width = max(len(row["id"]) for row in requirements)
    lines = []
    for row in requirements:
        requirement = row["id"].strip()
        cases = ", ".join(mapping.get(requirement, [])) or "-"
        lines.append(f"{requirement.ljust(width)}  {cases}  {row['requirement'].strip()}")
    return "\n".join(lines)


def main(argv=None):
    requirements = rows("requirements.csv")
    mapping = links()
    cases = case_ids()
    problems = check(requirements, mapping, cases)

    print(f"{len(requirements)} requirements, {len(cases)} cases, "
          f"{sum(len(v) for v in mapping.values())} links\n")
    print(matrix(requirements, mapping))

    if problems:
        print(f"\n{len(problems)} problem(s):")
        for problem in problems:
            print("  -", problem)
        return 1
    print("\nevery requirement is covered and every case belongs to a requirement")
    return 0


if __name__ == "__main__":
    sys.exit(main())
