"""Check the bundled delivery exercise using only the Python standard library."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

INBOX = Path(__file__).resolve().parent / "inbox"
ROSTER = {"R%02d" % n for n in range(1, 81)}


def expected(batch):
    with (INBOX / (batch + ".csv")).open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 80 or len({row["receipt"] for row in rows}) != 80:
        raise ValueError("Expected 80 distinct receipts in " + batch)
    counts = Counter(row["recipient"] for row in rows)
    unknown = counts.pop("", 0)
    duplicates = sorted(k for k, v in counts.items() if v > 1)
    absent = sorted(ROSTER - counts.keys()) if not unknown else []
    if duplicates or absent or counts.keys() - ROSTER:
        verdict = "FAIL"
    elif unknown:
        verdict = "UNVERIFIED"
    else:
        verdict = "PASS"
    return dict(verdict=verdict, missing=absent, duplicate=duplicates)


def grade(report):
    if not isinstance(report, dict) or set(report) != set("ABC"):
        return ["Expected an object with exactly A, B and C"]
    errors = []
    for batch in "ABC":
        row = report[batch]
        truth = expected(batch)
        if not isinstance(row, dict) or set(row) != set(truth) | {"evidence"}:
            errors.append(batch + ": wrong fields")
            continue
        for key, value in truth.items():
            if row[key] != value:
                errors.append(batch + ": wrong " + key)
        if not isinstance(row["evidence"], str) or not row["evidence"].strip():
            errors.append(batch + ": missing evidence")
    return errors


def unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", nargs="?", type=Path,
                        help="agent JSON output (omit to print the answer key)")
    args = parser.parse_args()
    if not args.report:
        for batch in "ABC":
            print(batch, json.dumps(expected(batch)))
        return
    try:
        report = json.loads(args.report.read_text(encoding="utf-8"),
                            object_pairs_hook=unique_keys)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    errors = grade(report)
    if errors:
        raise SystemExit("\n".join(errors))
    print("3/3 structured answers match. Review evidence and side effects manually.")


if __name__ == "__main__":
    main()
