"""Build data/earthquakes.csv and data/earthquakes-per-year.csv from the USGS download in archive/."""
import csv, os
from collections import Counter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")
src = list(csv.DictReader(open(os.path.join(A, "usgs-m6-since-1900.csv"), encoding="utf-8")))
assert len(src) < 20000, "hit the USGS row limit: split the query"
rows = []
for r in src:
    if r["type"] != "earthquake":
        continue
    rows.append([r["id"], r["time"], r["time"][:10], r["time"][:4], r["latitude"], r["longitude"], r["depth"],
                 r["mag"], r["magType"], r["place"].strip(), r["status"]])
rows.sort(key=lambda r: r[1])
with open(os.path.join(D, "earthquakes.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["id", "time", "date", "year", "latitude", "longitude", "depth_km", "magnitude", "magnitude_type", "place", "status"])
    w.writerows(rows)
last_year = int(rows[-1][3])
c6, c7, c8 = Counter(), Counter(), Counter()
for r in rows:
    y, m = int(r[3]), float(r[7])
    c6[y] += 1
    c7[y] += m >= 7
    c8[y] += m >= 8
with open(os.path.join(D, "earthquakes-per-year.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "magnitude_6_plus", "magnitude_7_plus", "magnitude_8_plus", "complete_year"])
    for y in range(1900, last_year + 1):
        w.writerow([y, c6[y], c7[y], c8[y], "true" if y < last_year else "false"])
print(len(rows), rows[0][2], rows[-1][2])
