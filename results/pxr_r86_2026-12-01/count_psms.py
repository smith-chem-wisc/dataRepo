"""PXR-R86 on the served store: which modified PSMs place sites before and after (b) (smith #95, ingest path cs-1.6.0).

Before: a PSM places sites when its plain q_value <= 0.01 (decoys never).
After:  when it passes its search's own rule (Identifications.PassesRule):
  q_value_and_notch  q <= t AND (notch IS NULL OR notch <= t)
  pep_q_value        0 <= pep_q <= t

Read-only over the bundles F:/aging_data/repo/catalogs/latest.json's catalog serves. Counts PSMs and distinct modified
peptidoforms (ProForma with a '['). A site is lost only when every PSM supporting it fails, and sites are placed per
protein, so the peptidoform count bounds the site change; it is not the site count.

usage: python -I count_psms.py > count_psms.out
"""
import json
import sys

import duckdb

sys.stdout.reconfigure(encoding="utf-8")
T = 0.01
latest = json.load(open(r"F:/aging_data/repo/catalogs/latest.json", encoding="utf-8"))
catalog = duckdb.connect(rf"F:/aging_data/repo/catalogs/{latest['catalog']}", read_only=True)
bundles = catalog.sql(
    "SELECT b.dataset_id, b.bundle_id, b.path, d.confidence_rule FROM catalog_bundles b JOIN datasets d USING (dataset_id) "
    "ORDER BY 1").fetchall()
sites = dict(catalog.sql("SELECT dataset_id, count(*) FROM ptm_sites GROUP BY 1").fetchall())
print(f"catalog {latest['catalog_id']}: {len(bundles)} bundles")

RULES = {
    "q_value_and_notch": f"(q_value <= {T} AND (q_value_notch IS NULL OR q_value_notch <= {T}))",
    "pep_q_value": f"(pep_q_value >= 0 AND pep_q_value <= {T})",
}
OLD = f"(q_value <= {T})"
totals = {}
print("dataset\tbundle\trule\tsites_now\tpsms_old\tpsms_new\tpsms_gained\tpsms_lost\tpf_old\tpf_new\tpf_gained\tpf_lost")
for dataset, bundle, path, rule in bundles:
    new = RULES[rule]
    row = duckdb.sql(f"""
        WITH p AS (
            SELECT peptidoform, coalesce({OLD}, false) AS o, coalesce({new}, false) AS n
            FROM '{path}/psms.parquet'
            WHERE target_decoy <> 'decoy' AND peptidoform LIKE '%[%'),
        f AS (SELECT peptidoform, bool_or(o) AS o, bool_or(n) AS n FROM p GROUP BY 1)
        SELECT (SELECT count(*) FILTER (o) FROM p), (SELECT count(*) FILTER (n) FROM p),
               (SELECT count(*) FILTER (n AND NOT o) FROM p), (SELECT count(*) FILTER (o AND NOT n) FROM p),
               count(*) FILTER (o), count(*) FILTER (n), count(*) FILTER (n AND NOT o), count(*) FILTER (o AND NOT n)
        FROM f""").fetchone()
    print("\t".join(str(x) for x in (dataset, bundle, rule, sites.get(dataset, 0), *row)))
    t = totals.setdefault(rule, [0] * 10)
    for i, x in enumerate((1, sites.get(dataset, 0), *row)):
        t[i] += x
for rule, t in totals.items():
    print(f"# {rule}: {t[0]} deposits, {t[1]} sites now; modified PSMs {t[2]} -> {t[3]} (+{t[4]} -{t[5]}); "
          f"modified peptidoforms with a placing PSM {t[6]} -> {t[7]} (+{t[8]} -{t[9]})")
