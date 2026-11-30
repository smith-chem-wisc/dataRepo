"""For each listed search in a DIA library build record: was the AllPSMs it names written AFTER the chain version it
is listed for? If so, that version cannot have been built from it.

Usage: python -I rec_dates.py <record.json> <chain folder> <chain key>
"""
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
rec = json.load(open(sys.argv[1], encoding="utf-8"))
chain, key = Path(sys.argv[2]), sys.argv[3]
listed = next(s for s in rec["steps"] if s["step"] == "searches")["listed"]


def utc(t):
    return datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%MZ")


late = []
missing_version = []
for x in listed:
    v = x["version"]
    cands = [chain / f"{key}.v{v:03d}.msp", chain / f"{key}.v{v:03d}.msp.gz"]
    vf = next((c for c in cands if c.exists()), None)
    pf = Path(x["psms"])
    if vf is None:
        missing_version.append(v)
        continue
    # the search's own record of when it finished, if any
    prov = pf.parents[2] / "provenance.json"
    finished = None
    if prov.exists():
        d = json.load(open(prov, encoding="utf-8"))
        finished = d.get("finished_utc") or d.get("finished") or (d.get("run") or {}).get("finished_utc")
    vt, pt = os.path.getmtime(vf), os.path.getmtime(pf)
    if pt > vt + 60:
        late.append((v, x["accession"], "version " + utc(vt), "psms " + utc(pt), "search finished " + str(finished)))
print("listed:", len(listed), " versions with no .msp file found:", missing_version)
print("versions listed with an AllPSMs written after the version itself:", len(late))
for r in late:
    print("  ", r)
