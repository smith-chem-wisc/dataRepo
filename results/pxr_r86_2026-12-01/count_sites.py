"""PXR-R86: how ptm_sites changes on a re-ingest at cs-1.6.0, from deposits whose store holds both an older bundle and a
1.1.0 bundle of the SAME search (every source but the SDRF, the design and the declarations identical by sha256). Read-only."""
import json
import os
import sys
import duckdb

sys.stdout.reconfigure(encoding="utf-8")
STORE = "F:/aging_data/repo/store"
con = duckdb.connect()


def bundles(dataset):
    out = []
    d = os.path.join(STORE, dataset)
    for b in os.listdir(d):
        p = os.path.join(d, b, "bundle.json")
        if os.path.isfile(p):
            doc = json.load(open(p, encoding="utf-8"))
            out.append((doc.get("written_utc", ""), b, doc))
    return sorted(out)


def key(doc):
    """The search's own files, by role and sha256."""
    keep = {}
    for s in doc["sources"]:
        r = s.get("role", "")
        if r.startswith(("psms", "peptides", "protein_group", "protein_database", "results_txt", "all_peptides")) or r in ("quantified_peaks", "peptide_quant"):
            keep[r] = s.get("sha256")
    return keep


total = {}
for dataset in sorted(os.listdir(STORE)):
    if dataset.startswith("_") or not os.path.isdir(os.path.join(STORE, dataset)):
        continue
    bs = bundles(dataset)
    new = [b for b in bs if b[2].get("schema_version") == "0.0.18"]
    old = [b for b in bs if b[2].get("schema_version") == "0.0.17"]
    if not new or not old:
        continue
    n, o = new[-1], old[-1]
    same = key(n[2]) == key(o[2])
    f = lambda b, t: os.path.join(STORE, dataset, b[1], t + ".parquet").replace("\\", "/")
    rule = con.sql(f"select confidence_rule from read_parquet('{f(n, 'datasets')}')").fetchone()[0]
    paths = o[2].get("ingester", {}).get("ingest_path"), n[2].get("ingester", {}).get("ingest_path")
    if not same:
        a, b = key(o[2]), key(n[2])
        print(dataset, "NOT the same search", rule, paths, [k for k in set(a) | set(b) if a.get(k) != b.get(k)][:6])
        continue
    row = con.sql(f"""
      with o as (select distinct ptm_site_id, target_decoy from read_parquet('{f(o, 'ptm_sites')}')),
           n as (select distinct ptm_site_id, target_decoy from read_parquet('{f(n, 'ptm_sites')}'))
      select (select count(*) from o), (select count(*) from n),
             (select count(*) from o anti join n using (ptm_site_id)), (select count(*) from n anti join o using (ptm_site_id)),
             (select count(*) from o where target_decoy = 'target'), (select count(*) from o anti join n using (ptm_site_id) where target_decoy = 'target')
    """).fetchone()
    print(dataset, o[1], n[1], rule, paths, "old", row[0], "new", row[1], "lost", row[2], "gained", row[3], f"lost {row[2] / max(row[0], 1):.2%}",
          "targets", row[4], "lost", row[5])
    t = total.setdefault(rule, [0, 0, 0, 0])
    for i in range(4):
        t[i] += row[i]
print({k: (v, f"lost {v[2] / v[0]:.2%} gained {v[3] / v[0]:.2%}") for k, v in total.items()})
