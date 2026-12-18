"""Build data/earthquakes.csv and data/earthquakes-per-year.csv from the USGS download in archive/."""
import csv, os
from decimal import Decimal, ROUND_HALF_UP
from collections import Counter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")
src = list(csv.DictReader(open(os.path.join(A, "usgs-m6-since-1900.csv"), encoding="utf-8")))
assert len(src) < 20000, "hit the USGS row limit: split the query"
def one_decimal(m):
    """Magnitudes before 1973 (mostly ISC-GEM) carry two decimals, later ones one: round all to one
    so that thresholds treat old and new events alike (6.97 counts as 7.0, as a modern 7.0 does)."""
    return float(Decimal(m).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


rows = []
for r in src:
    if r["type"] != "earthquake" or one_decimal(r["mag"]) < 6:
        continue
    rows.append([r["id"], r["time"], r["time"][:10], r["time"][:4], r["latitude"], r["longitude"], r["depth"],
                 r["mag"], f"{one_decimal(r['mag']):.1f}", r["magType"], r["place"].strip(), r["status"]])
rows.sort(key=lambda r: r[1])
with open(os.path.join(D, "earthquakes.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["id", "time", "date", "year", "latitude", "longitude", "depth_km", "magnitude", "magnitude_rounded", "magnitude_type", "place", "status"])
    w.writerows(rows)
last_year = int(rows[-1][3])
c6, c7, c8 = Counter(), Counter(), Counter()
for r in rows:
    y, m = int(r[3]), float(r[8])
    c6[y] += 1
    c7[y] += m >= 7
    c8[y] += m >= 8
with open(os.path.join(D, "earthquakes-per-year.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "magnitude_6_plus", "magnitude_7_plus", "magnitude_8_plus", "complete_year"])
    for y in range(1900, last_year + 1):
        w.writerow([y, c6[y], c7[y], c8[y], "true" if y < last_year else "false"])
print(len(rows), rows[0][2], rows[-1][2])
