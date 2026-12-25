"""Compares your CSV with the finished copy, incident by incident.

Run it with:  uv run compare.py

It tells you what's different. Working out why is your job.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
YOURS = HERE / "incidents.csv"
FINISHED = HERE / "data" / "finished" / "incidents_2026-10_to_2026-11.csv"
KEY = "case_number"


def load(path):
    if not path.exists():
        sys.exit(f"I can't find {path.name}. Run your scraper first.")
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        return reader.fieldnames or [], rows


def show(title, rows):
    print(f"\n{title}: {len(rows)}")
    for row in rows:
        print("  ", row[KEY], "|", row["reported"], "|", row["type"], "|", row["location"])


def main():
    paths = [Path(name) for name in sys.argv[1:3]]
    yours_path = paths[0] if paths else YOURS
    columns, yours = load(yours_path)
    fields, finished = load(paths[1] if len(paths) > 1 else FINISHED)

    missing = [field for field in fields if field not in columns]
    if missing:
        sys.exit(f"{yours_path.name} is missing these columns: {', '.join(missing)}")

    print(f"Your copy:     {len(yours)} rows")
    print(f"Finished copy: {len(finished)} rows, saved Dec. 25, 2026")

    repeats = [case for case, count in Counter(row[KEY] for row in yours).items() if count > 1]
    if repeats:
        print(f"\nCase numbers that appear more than once in yours: {len(repeats)}")
        for case in repeats[:10]:
            print("  ", case)

    mine = {row[KEY]: row for row in yours}
    theirs = {row[KEY]: row for row in finished}
    show("Only in yours", [row for case, row in mine.items() if case not in theirs])
    show("Only in the finished copy", [row for case, row in theirs.items() if case not in mine])

    changes = [
        (case, field, theirs[case][field], mine[case][field])
        for case in theirs
        if case in mine
        for field in fields
        if theirs[case][field] != mine[case][field]
    ]
    print(f"\nValues that differ: {len(changes)}")
    for case, field, before, after in changes:
        print(f"   {case} | {field}: finished copy says {before!r}, yours says {after!r}")

    if not repeats and not changes and mine.keys() == theirs.keys():
        print("\nThe two copies match.")


if __name__ == "__main__":
    main()
