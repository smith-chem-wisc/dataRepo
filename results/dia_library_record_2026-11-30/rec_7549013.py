"""Check #94's 7549013 build record against our 188/190 review: the stamp, the later searches, the raw-sha256 keying,
the unfed runs named, the models as fields and the replay's counts defined.

Usage: python -I rec_7549013.py <record.json>
"""
import json
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
rec = json.load(open(sys.argv[1], encoding="utf-8"))
steps = {s["step"]: s for s in rec["steps"]}
lib, built = rec["library"], rec["built_by"]
print("schema:", rec["schema"], "| stamp:", built.get("pxreprise"), "| mzlib:", built.get("mzlib"))
print("library:", lib["sha256"][:12], "entries", lib["entries"], "decoys", lib["decoys"], "without_irt", lib["without_irt"], "without_accession", lib["without_accession"])

s = steps["searches"]
listed = s["listed"]
later = [x["version"] for x in listed if x.get("read") == "a later search"]
ours = [1, 2, 3, 4, 5] + list(range(7, 32)) + list(range(33, 39)) + [40, 41, 42, 43, 66, 72]
print("searches step keys:", sorted(k for k in s if k not in ("listed", "skipped")))
print("listed", len(listed), "skipped", len(s.get("skipped", [])), "| later searches", len(later), "== our 42:", sorted(later) == ours,
      "| step later_searches:", s.get("later_searches"))
print("a later entry:", json.dumps(next(x for x in listed if x.get("read") == "a later search"))[:400])
print("an own entry:", json.dumps(next(x for x in listed if x.get("read") != "a later search"))[:400])
print("entry key sets:", Counter(tuple(sorted(x)) for x in listed).most_common(3))
print("provenance_raw_sha256s:", s.get("provenance_raw_sha256s") if not isinstance(s.get("provenance_raw_sha256s"), (list, dict)) else type(s.get("provenance_raw_sha256s")).__name__)

sw = steps["swap"]
print("swap models:", {k: sw.get(k) for k in ("irt_model", "irt_server", "long_peptide_model", "long_peptide_server")})
rp = steps["replay"]
print("replay keys:", sorted(k for k in rp if k != "searches"))
print("replay counts defined:", sorted(rp.get("counts", {}))[:30])
print("options:", json.dumps(rp.get("options"))[:300], "| options_source:", rp.get("options_source"))
keyed = Counter()
for x in rp["searches"]:
    k = x.get("runs_keyed_on")
    if isinstance(k, dict):
        for a, b in k.items():
            keyed[a] += b
    else:
        keyed[str(k)] += 1
print("runs_keyed_on totals:", dict(keyed))
fed = sum(x["runs"] for x in rp["searches"])
unfed = [r for x in rp["searches"] for r in x.get("already_fed", [])]
print("fed runs", fed, "| unfed runs named", len(unfed), "e.g.", unfed[:2])
by = Counter()
for x in rp["searches"]:
    for r in x.get("already_fed", []):
        by[(x["accession"], r.get("fed_by_version"))] += 1
v32 = [x for x in rp["searches"] if x["accession"] == "PXD011740"]
print("PXD011740's entries:", [(x["version"], x["runs"], len(x.get("already_fed", [])), {r.get("fed_by_version") for r in x.get("already_fed", [])}) for x in v32])
print("contaminant_library:", {k: v for k, v in steps["contaminant_library"].items() if k != "rule"})
print("decoys:", steps["decoys"].get("made"))
