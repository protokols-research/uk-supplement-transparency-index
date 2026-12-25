"""Check the published counts or summarise a completed private worksheet."""
import csv
import sys
from pathlib import Path
from collections import Counter

FIELDS = ["Laboratory", "Ingredients", "Sourcing", "Manufacturing", "Certification", "Pricing"]
LABELS = ["Confirmed", "Partial", "Unconfirmed"]


def check(rows):
    if [r["criterion"] for r in rows] != FIELDS:
        raise ValueError("Expected one row per criterion in worksheet order")
    for row in rows:
        counts = [int(row[label.lower()]) for label in LABELS]
        if min(counts) < 0 or sum(counts) != int(row["listings"]) or int(row["listings"]) != 100:
            raise ValueError("Invalid first edition totals")
        if row["date"] != "2026-12-09":
            raise ValueError("Unexpected audit date")


def summarise(rows):
    seen = set()
    counts = {field: Counter() for field in FIELDS}
    for i, row in enumerate(rows, 2):
        key = (row.get("listing_id") or "").strip()
        if not key or key in seen or set(row) != {"listing_id", *FIELDS}:
            raise ValueError(f"Check identifier or columns on line {i}")
        seen.add(key)
        for field in FIELDS:
            if row[field] not in LABELS:
                raise ValueError(f"Check {field} on line {i}")
            counts[field][row[field]] += 1
    if not seen:
        raise ValueError("Add at least one completed listing")
    return [[field, *(c[label] for label in LABELS), len(seen)] for field, c in counts.items()]


if __name__ == "__main__":
    if len(sys.argv) == 1:
        with Path(__file__).with_name("disclosures.csv").open(newline="") as f:
            check(list(csv.DictReader(f)))
        print("Six criteria checked across 100 listings.")
    else:
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as f:
            table = summarise(csv.DictReader(f))
        writer = csv.writer(sys.stdout)
        writer.writerow(["criterion", *LABELS, "listings"])
        writer.writerows(table)
