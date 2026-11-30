"""Would #94's RunKey (4774695) find each fed run's raw sha256? It looks a PSM table's File Name up among the raw
inputs' names without extension, from each listed search's 04_search/provenance.json.

Reads the v108 record's replay run names (the PSM tables' File Names) and each search's provenance, as the verb does.

Usage: python -I rec_rawkey.py <record.json>
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
rec = json.load(open(sys.argv[1], encoding="utf-8"))
steps = {s["step"]: s for s in rec["steps"]}
psms = {(x["version"], x["accession"]): Path(x["psms"]) for x in steps["searches"]["listed"]}
RAW = {".raw", ".mzml", ".mgf", ".d"}

hit = miss = hit_after_calib = 0
no_prov = 0
examples = []
suffix = Counter()
for s in steps["replay"]["searches"]:
    p = psms[(s["version"], s["accession"])]
    prov = p.parents[2] / "provenance.json"
    if not prov.exists():
        no_prov += len(s.get("run_reports", []))
        continue
    d = json.load(open(prov, encoding="utf-8"))
    stems = {}
    for i in d.get("inputs", []):
        path, sha = i.get("path"), i.get("sha256")
        if path and sha and Path(path.replace("\\", "/")).suffix.lower() in RAW:
            stems[Path(path.replace("\\", "/")).stem] = sha
    for r in s.get("run_reports", []):
        name = r["run"]
        if name in stems:
            hit += 1
        else:
            miss += 1
            if name.endswith("-calib") and name[: -len("-calib")] in stems:
                hit_after_calib += 1
            if len(examples) < 5:
                examples.append((s["version"], s["accession"], name, sorted(stems)[:2]))
        suffix["-calib" if name.endswith("-calib") else "other"] += 1
print("fed runs in the record:", hit + miss + no_prov, " by suffix:", dict(suffix))
print("File Name found among the raw stems (sha256 key):", hit)
print("File Name NOT found (falls back to the name):", miss, " of which found once '-calib' is cut:", hit_after_calib)
print("runs in searches with no provenance:", no_prov)
for e in examples:
    print("  ", e)
