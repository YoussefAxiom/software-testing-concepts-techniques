#!/usr/bin/env python3
"""Cross-check the executed test cases against the execution log.

test-cases.csv says what was expected and observed. execution-log.md says the same
in prose. This program checks that the two agree: every case in the CSV has a section
in the log, every verdict matches, and no case claims an observation it never made.

Exit 0 when consistent, 1 when not.
"""

import csv
import re
import sys

VERDICTS = {"pass", "fail", "blocked", "observation"}
REQUIRED = ["id", "title", "technique", "feature", "steps", "expected_result",
            "observed_result", "verdict"]

SECTION = re.compile(r"^##\s+(TC-\d+)\b", re.MULTILINE)
VERDICT_LINE = re.compile(r"^\*\*Verdict:\*\*\s*(.+)$", re.MULTILINE)


def load_cases(path):
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames or [], list(reader)


def parse_log(path):
    """Map case id -> verdict as written in the execution log."""
    text = open(path, encoding="utf-8").read()
    starts = [(match.group(1), match.start()) for match in SECTION.finditer(text)]
    found = {}
    for index, (case_id, position) in enumerate(starts):
        end = starts[index + 1][1] if index + 1 < len(starts) else len(text)
        block = text[position:end]
        verdict = VERDICT_LINE.search(block)
        if verdict:
            found[case_id] = verdict.group(1).split(",")[0].strip().lower()
    return found


def check(cases, header, log_verdicts):
    problems = []
    for name in REQUIRED:
        if name not in header:
            problems.append(f"missing column: {name}")
    if problems:
        return problems

    seen = set()
    for case in cases:
        case_id = (case.get("id") or "").strip()
        if not case_id:
            problems.append("a row has no id")
            continue
        if case_id in seen:
            problems.append(f"duplicate id {case_id}")
        seen.add(case_id)

        verdict = (case.get("verdict") or "").strip().lower()
        if verdict not in VERDICTS:
            problems.append(f"{case_id}: unknown verdict {verdict!r}")
        observed = (case.get("observed_result") or "").strip()
        if verdict in {"pass", "fail", "observation"} and not observed:
            problems.append(f"{case_id}: verdict {verdict} but no observed result")
        if not (case.get("expected_result") or "").strip():
            problems.append(f"{case_id}: no expected result, so nothing could be judged")

        in_log = log_verdicts.get(case_id)
        if in_log is None:
            problems.append(f"{case_id}: no section in the execution log")
        elif in_log != verdict:
            problems.append(f"{case_id}: csv says {verdict}, log says {in_log}")

    for case_id in sorted(set(log_verdicts) - seen):
        problems.append(f"{case_id}: in the execution log but not in the csv")

    return problems


def summarise(cases):
    counts = {"pass": 0, "fail": 0, "blocked": 0, "observation": 0}
    for case in cases:
        verdict = (case.get("verdict") or "").strip().lower()
        if verdict in counts:
            counts[verdict] += 1
    counts["total"] = len(cases)
    executed = counts["pass"] + counts["fail"] + counts["observation"]
    counts["executed"] = executed
    counts["pass_rate"] = round(counts["pass"] / executed, 4) if executed else None
    return counts


def main(argv):
    csv_path = argv[1] if len(argv) > 1 else "test-cases.csv"
    log_path = argv[2] if len(argv) > 2 else "execution-log.md"
    header, cases = load_cases(csv_path)
    log_verdicts = parse_log(log_path)
    problems = check(cases, header, log_verdicts)

    summary = summarise(cases)
    print(f"{csv_path}: {summary['total']} cases; {log_path}: {len(log_verdicts)} sections")
    print(f"executed {summary['executed']}, passed {summary['pass']}, "
          f"failed {summary['fail']}, observations {summary['observation']}, "
          f"blocked {summary['blocked']}, pass rate {summary['pass_rate']}")

    if problems:
        print(f"\n{len(problems)} problem(s):")
        for problem in problems:
            print("  -", problem)
        return 1
    print("\nconsistent: the csv and the log agree case by case")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
