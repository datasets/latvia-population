"""Download table IRS010 (population and vital statistics since 1920) from Latvia's Official Statistics Portal into archive/.
    python3 scripts/fetch.py        (standard library only)

Writes population.json, the whole table in JSON-stat 2 format as the portal returns it, notes included, and
sources.json (URL, query, bytes, sha256, date).
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://data.stat.gov.lv/api/v1/en/OSP_PUB/START/POP/IR/IRS/IRS010"
QUERY = {"query": [{"code": c, "selection": {"filter": "all", "values": ["*"]}} for c in ("INDICATOR", "ContentsCode", "TIME")],
         "response": {"format": "json-stat2"}}

req = urllib.request.Request(URL, data=json.dumps(QUERY).encode(), headers={"User-Agent": UA, "Content-Type": "application/json"})
for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            data = r.read()
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(10 * attempt)
d = json.loads(data)
if d.get("class") != "dataset" or d.get("extension", {}).get("px", {}).get("tableid") != "IRS010":
    raise SystemExit(f"fetch: not the table expected: {d.get('label')}")
ARCHIVE.mkdir(exist_ok=True)
(ARCHIVE / "population.json").write_bytes(data)
(ARCHIVE / "sources.json").write_text(json.dumps({"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": [
    {"name": "population.json", "url": URL, "query": QUERY, "table": "IRS010. " + d["label"], "updated": d["updated"], "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}]}, indent=2) + "\n")
print(f"population.json: {len(data)} bytes, last changed by the portal {d['updated']}")
