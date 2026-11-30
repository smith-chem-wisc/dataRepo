"""For each replay search with runs already fed: did an earlier version of the SAME deposit feed them?

Usage: python -I rec_fed.py <record.json>
"""
import json
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
rec = json.load(open(sys.argv[1], encoding="utf-8"))
rp = next(s for s in rec["steps"] if s["step"] == "replay")["searches"]
seen = Counter()
fed_runs_by_acc = Counter()
rows = []
for s in rp:
    earlier_same = seen[s["accession"]]
    if s["runs_already_fed"]:
        rows.append((s["version"], s["accession"], s["runs"], s["runs_already_fed"], earlier_same, fed_runs_by_acc[s["accession"]]))
    seen[s["accession"]] += 1
    fed_runs_by_acc[s["accession"]] += s["runs"]
print("version accession fed already_fed earlier_versions_of_same_deposit runs_that_deposit_fed_before")
for r in rows:
    print("  ", r)
bad = [r for r in rows if r[4] == 0]
print("searches with runs 'already fed' and NO earlier version of the same deposit:", len(bad), " runs:", sum(r[3] for r in bad))
short = [r for r in rows if r[4] > 0 and r[5] < r[3]]
print("searches whose deposit fed fewer runs before than are now 'already fed':", len(short), short[:10])
print("distinct accessions in replay:", len(seen), " versions per accession >1:", {a: n for a, n in seen.items() if n > 1})
