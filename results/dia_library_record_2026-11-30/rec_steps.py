"""Print each step of a PXReprise DIA library build record: scalars in full, lists by length and first two items.

Usage: python -I rec_steps.py <record.json>
"""
import json
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
rec = json.load(open(sys.argv[1], encoding="utf-8"))
for s in rec["steps"]:
    print(f"=== step {s['step']}")
    for k, v in s.items():
        if isinstance(v, list):
            print(f"  {k}: list of {len(v)}")
            for x in v[:2]:
                print("    ", json.dumps(x)[:700])
            if v and isinstance(v[0], dict):
                kc = Counter(tuple(sorted(x)) for x in v)
                if len(kc) > 1:
                    print("     key sets:", kc.most_common(4))
        elif isinstance(v, dict):
            print(f"  {k}: " + json.dumps(v)[:900])
        else:
            print(f"  {k} = {json.dumps(v)}")

# Paths: how many absolute paths, which drives
paths = []


def walk(v):
    if isinstance(v, dict):
        for x in v.values():
            walk(x)
    elif isinstance(v, list):
        for x in v:
            walk(x)
    elif isinstance(v, str) and (":\\" in v or v.startswith("/")):
        paths.append(v)


walk(rec)
print("=== absolute paths:", len(paths), Counter(p[:12] for p in paths).most_common(6))
