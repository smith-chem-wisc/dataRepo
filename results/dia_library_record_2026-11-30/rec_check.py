"""Check a PXReprise DIA library build record: counts reconcile, and runs left unfed by File Name.

Usage: python -I rec_check.py <record.json>
"""
import json
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")
rec = json.load(open(sys.argv[1], encoding="utf-8"))
st = {s["step"]: s for s in rec["steps"]}
lib = rec["library"]
rp = st["replay"]["searches"]

print("library entries = chain + contaminant:", lib["entries"], st["targets"]["chain_entries"] + st["targets"]["contaminant_entries"])
print("contaminant spectra = added + in chain:", st["contaminant_library"]["spectra"],
      st["targets"]["contaminant_entries"] + st["targets"]["contaminant_in_chain"])
filled = sum(s.get("filled", 0) for s in rp)
print("swap without_irt - library without_irt:", st["swap"]["without_irt"] - lib["without_irt"], " replay filled sum:", filled)
a = st["accessions"]
print("accessions: with + without_before =", a["with_accession"] + a["without_before_databases"],
      " filled + still =", a["filled_from_databases"] + a["still_without"], " library without:", lib["without_accession"])
print("searches listed:", len(st["searches"]["listed"]), " replay searches:", len(rp))
print("replay totals: runs", sum(s["runs"] for s in rp), " already fed", sum(s["runs_already_fed"] for s in rp),
      " calibrated", sum(s.get("calibrated_runs", 0) for s in rp))

print("== the 40 searches that fed nothing: their 'skipped' field")
for s in [s for s in rp if "skipped" in s][:3]:
    print("  ", json.dumps(s)[:600])
print("   key sets inside 'skipped':", Counter(type(s["skipped"]).__name__ for s in rp if "skipped" in s))

# Which search fed each run name first; then, for each run left unfed, was the first feeder the same deposit?
fed_by = {}
for s in rp:
    for r in s.get("run_reports", []):
        fed_by.setdefault(r["run"], (s["version"], s["accession"]))
print("== run names fed:", len(fed_by))
same, other = Counter(), defaultdict(list)
for s in rp:
    sk = s.get("skipped")
    names = []
    if isinstance(sk, list):
        names = [x if isinstance(x, str) else x.get("run") for x in sk]
    elif isinstance(sk, dict):
        names = list(sk.get("runs", []))
    for n in names:
        f = fed_by.get(n)
        if f is None:
            other[(s["version"], s["accession"])].append((n, None))
        elif f[1] == s["accession"]:
            same[s["accession"]] += 1
        else:
            other[(s["version"], s["accession"])].append((n, f))
print("   unfed runs first fed by the same deposit:", sum(same.values()), "in", len(same), "deposits")
print("   unfed runs first fed by ANOTHER deposit (or not listed):", sum(len(v) for v in other.values()))
for k, v in list(other.items())[:15]:
    print("    ", k, v[:4])

# Run names that recur across deposits among the fed runs' reports
names_by_acc = defaultdict(set)
for s in rp:
    for r in s.get("run_reports", []):
        names_by_acc[r["run"]].add(s["accession"])
print("   run names reported by more than one deposit:", sum(1 for v in names_by_acc.values() if len(v) > 1))
