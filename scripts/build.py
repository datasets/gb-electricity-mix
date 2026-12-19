"""Build daily and annual GB generation by fuel from NESO's half-hourly mix in raw/ (run scripts/fetch.sh first)."""
import csv, os
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
RAW, D = os.path.join(ROOT, "raw", "df_fuel_ckan.csv"), os.path.join(ROOT, "data")
# Source columns (MW, half-hour averages) -> output names. Together they sum to GENERATION.
FUELS = [("GAS", "gas"), ("COAL", "coal"), ("NUCLEAR", "nuclear"), ("WIND", "wind"), ("WIND_EMB", "wind_embedded"), ("HYDRO", "hydro"),
         ("IMPORTS", "imports"), ("BIOMASS", "biomass"), ("OTHER", "other"), ("SOLAR", "solar"), ("STORAGE", "storage")]

day_mwh = defaultdict(lambda: defaultdict(float))
day_ci = defaultdict(float)  # sum of carbon intensity x generation, to weight by output
day_n = defaultdict(int)
with open(RAW, newline="") as f:
    r = csv.DictReader(f)
    for row in r:
        d = row["DATETIME"][:10]
        gen = float(row["GENERATION"])
        parts = sum(float(row[k]) for k, _ in FUELS)
        assert abs(parts - gen) <= 5, (row["DATETIME"], parts, gen)
        for k, name in FUELS:
            day_mwh[d][name] += float(row[k]) / 2  # MW over half an hour -> MWh
        day_mwh[d]["total"] += gen / 2
        day_ci[d] += float(row["CARBON_INTENSITY"]) * gen / 2
        day_n[d] += 1

days = sorted(day_mwh)
last = days[-1]
names = [n for _, n in FUELS]
with open(os.path.join(D, "daily.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date"] + [f"{n}_gwh" for n in names] + ["total_gwh", "carbon_intensity", "half_hours"])
    for d in days:
        m = day_mwh[d]
        w.writerow([d] + [f"{m[n] / 1000:.2f}" for n in names] + [f"{m['total'] / 1000:.2f}", round(day_ci[d] / m["total"]) if m["total"] else "", day_n[d]])

yr = defaultdict(lambda: defaultdict(float))
yr_ci = defaultdict(float)
for d in days:
    y = int(d[:4])
    for n in names + ["total"]:
        yr[y][n] += day_mwh[d][n]
    yr_ci[y] += day_ci[d]
with open(os.path.join(D, "annual.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year"] + [f"{n}_twh" for n in names] + ["total_twh"] + [f"{n}_share" for n in ["gas", "coal", "nuclear", "wind", "solar", "biomass", "hydro", "imports"]]
               + ["carbon_intensity"])
    for y in sorted(yr):
        if f"{y}-12-31" > last or day_n[f"{y}-12-31"] < 46:
            continue  # complete years only; the current year is in daily.csv
        m = yr[y]
        wind = m["wind"] + m["wind_embedded"]
        shares = [m["gas"], m["coal"], m["nuclear"], wind, m["solar"], m["biomass"], m["hydro"], m["imports"]]
        w.writerow([y] + [f"{m[n] / 1e6:.2f}" for n in names] + [f"{m['total'] / 1e6:.2f}"] + [f"{s / m['total'] * 100:.1f}" for s in shares]
                   + [round(yr_ci[y] / m["total"])])
print(len(days), "days, last", last, day_n[last], "half-hours")
