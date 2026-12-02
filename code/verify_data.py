"""Validate the NYC 311 Tableau-ready aggregate data against expected values.

Run from repository root: python code/verify_data.py
No third-party Python dependencies.
"""
from pathlib import Path
from collections import defaultdict
import csv
import io
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "NYC311_Tableau_Ready.csv"
WORKBOOK_PATH = ROOT / "workbook" / "NYC311_Tableau_Dashboard.twbx"

with DATA_PATH.open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 30
assert len({(r["Borough"], r["Complaint Type"]) for r in rows}) == 30
assert all(int(r["Requests"]) >= 0 for r in rows)

by_borough = defaultdict(int)
by_type = defaultdict(int)
borough_rate = defaultdict(set)
missing_medians = []
for r in rows:
    by_borough[r["Borough"]] += int(r["Requests"])
    by_type[r["Complaint Type"]] += int(r["Requests"])
    borough_rate[r["Borough"]].add(r["Open Percent"])
    if not r["Median Response Hours"]:
        missing_medians.append((r["Borough"], r["Complaint Type"]))
    else:
        assert float(r["Median Response Hours"]) >= 0

assert len(by_borough) == 5
assert sum(by_borough.values()) == 58_202
assert sum(by_type.values()) == 58_202
assert by_type["All other complaints"] == 31_133
assert all(len(rates) == 1 for rates in borough_rate.values())
assert sum(round(by_borough[k] * float(next(iter(v))) / 100) for k,v in borough_rate.items()) == 11_634
assert len(missing_medians) == 5
assert all(category == "All other complaints" for _, category in missing_medians)

if WORKBOOK_PATH.exists():
    with zipfile.ZipFile(WORKBOOK_PATH) as z:
        embedded = z.read("Data/NYC311_Tableau_Ready.csv")
    embedded_rows = list(csv.DictReader(io.StringIO(embedded.decode("utf-8-sig"))))
    assert embedded_rows == rows, "Embedded Tableau CSV differs from submitted dataset"
    print("PASS: Embedded Tableau source matches standalone CSV")
else:
    print("NOTE: Tableau workbook not yet uploaded; CSV checks still pass")

print(f"PASS: {len(rows)} aggregate groups; {sum(by_borough.values()):,} represented requests")
print("Archived open records: 11,634")
print("Five intentionally blank residual-category subgroup medians retained")
for borough, n in sorted(by_borough.items(), key=lambda x: -x[1]):
    print(f"{borough}: {n:,}")
