"""Build data/latvia-population.csv from table IRS010 of Latvia's Official Statistics Portal in archive/.
    python3 scripts/build.py        (standard library only)

One row per year since 1920: population at the start of the year (or on census day), births, deaths, marriages,
divorces, deaths under the age of one, natural change, net migration, and the rates the statistical office publishes.

Stops if indicators, labels, notes on dates or missing-value signs change, a year is missing, a figure since 1946 is
blank, or the figures stop adding up (births minus deaths, natural change plus migration, one year's population to the next).
"""
import csv, itertools, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIRST, NEWEST = 1920, 2026
COLUMNS = {"POP_SY": ("Population at the beginning of the year", "population"), "LBIRTH": ("Live births", "births"), "DEATH": ("Deaths", "deaths"),
           "NATGROW": ("Natural population change", "natural_change"), "MIGR_NET": ("Net migration", "net_migration"),
           "GROW": ("Population change - total", "population_change"), "MARRIAGE": ("Marriages", "marriages"), "DIVORCES": ("Divorces", "divorces"),
           "DEATH_Y_LE1": ("Deaths under 1 year", "infant_deaths")}
RATES = {"LBIRTH": "births_per_1000", "DEATH": "deaths_per_1000", "NATGROW": "natural_change_per_1000", "MIGR_NET": "net_migration_per_1000",
         "GROW": "population_change_per_1000", "MARRIAGE": "marriages_per_1000", "DIVORCES": "divorces_per_1000", "DEATH_Y_LE1": "infant_deaths_per_1000_births"}
NUMBER, RATE = "IRS010", "IRS0101"
CENSUS = {1920: "1920-06-14", 1925: "1925-02-10", 1930: "1930-02-11", 1935: "1935-02-12", 1959: "1959-01-15", 1970: "1970-01-15"}  # from the table's note
OLD_BORDERS = "Population is probably for Latvia's borders at the time, slightly larger than today's"
WAR = "Deaths evidently leave out most people killed in the war"
NOTES = {1920: OLD_BORDERS, 1925: OLD_BORDERS, 1930: OLD_BORDERS,
         1935: "Population is for Latvia's present territory, smaller than in 1935, so it is probably not comparable with 1920-1930",
         1941: WAR, 1942: WAR, 1943: WAR, 1944: "No figures for this year", 1945: "No figure for deaths", 2022: "Counting method changed from 2023: population_change is not the difference from the next year's population",
         2023: "New counting method from this year"}
METHOD_CHANGE = {2022: 12231}  # next year's population minus this year's, beyond population_change


def stop(msg):
    raise SystemExit(f"build: {msg}")


d = json.loads((ROOT / "archive" / "population.json").read_text(encoding="utf-8"))
if d["id"] != ["INDICATOR", "ContentsCode", "TIME"]:
    stop(f"dimensions changed: {d['id']}")
cat = {k: d["dimension"][k]["category"] for k in d["id"]}
if cat["INDICATOR"]["label"] != {k: v[0] for k, v in COLUMNS.items()} or cat["ContentsCode"]["label"] != {NUMBER: "Number", RATE: "Number of 1000 inhabitants"}:
    stop(f"indicators changed: {cat['INDICATOR']['label']} {cat['ContentsCode']['label']}")
note = " ".join(cat["INDICATOR"].get("note", {}).get("POP_SY", []))
dates = {int(y): f"{b[6:]}-{b[3:5]}-{b[:2]}" for y, b in re.findall(r"Year: (\d{4}) - Population Census data on (\d\d\.\d\d\.\d{4})", note)}
if dates != CENSUS or "1935. (according to present territory of Latvia)" not in note:
    stop(f"the note on census dates changed: {note}")
codes = [sorted(cat[k]["index"], key=cat[k]["index"].get) for k in d["id"]]
years = [int(t) for t in codes[2]]
if years != list(range(FIRST, years[-1] + 1)) or years[-1] < NEWEST:
    stop(f"years missing: {years[0]} to {years[-1]}")
keys = list(itertools.product(*codes))
if len(keys) != len(d["value"]):
    stop(f"{len(d['value'])} values for {len(keys)} cells")
v = {}
for i, ((ind, m, t), x) in enumerate(zip(keys, d["value"])):
    mark = d.get("status", {}).get(str(i))
    if (x is None) != (mark in ("…", "X")) or (mark and x is not None):
        stop(f"unexpected blank or sign at {ind} {m} {t}: {x} {mark}")
    v[ind, m, int(t)] = x
last = years[-1]
n = lambda ind, y: v[ind, NUMBER, y]
for y in years:
    if n("LBIRTH", y) is not None and n("DEATH", y) is not None and n("LBIRTH", y) - n("DEATH", y) != n("NATGROW", y):
        stop(f"births minus deaths is not the natural change in {y}")
    if y < 1946:
        continue
    if n("POP_SY", y) is None or (y < last and any(n(i, y) is None for i in COLUMNS)):
        stop(f"blank figure in {y}")
    if y < last:
        if n("NATGROW", y) + n("MIGR_NET", y) != n("GROW", y):
            stop(f"natural change and migration don't add up in {y}")
        if n("POP_SY", y + 1) - n("POP_SY", y) - n("GROW", y) != METHOD_CHANGE.get(y, 0):
            stop(f"population in {y + 1} is not that of {y} plus the change")

header = ["year", "population", "population_date"] + [c for _, c in list(COLUMNS.values())[1:]] + list(RATES.values()) + ["note"]
rows = [[y, n("POP_SY", y), CENSUS.get(y, f"{y}-01-01") if n("POP_SY", y) is not None else ""] + [n(i, y) for i in list(COLUMNS)[1:]]
        + [v[i, RATE, y] for i in RATES] + [NOTES.get(y, "")] for y in years]
(ROOT / "data").mkdir(exist_ok=True)
with open(ROOT / "data" / "latvia-population.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(header)
    w.writerows([["" if x is None else x for x in r] for r in rows])
print(f"data/latvia-population.csv: {len(rows)} rows, {years[0]}-{last}; {n('POP_SY', last)} people at the start of {last}")
