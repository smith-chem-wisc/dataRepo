"""Second read of the PXD050610 DIA trial folder: accessions, coverage, results.txt, QC, SDRF, design, differential header.

Usage: python -I dia_dry2.py <run folder> <sdrf> <CatalogDifferential.cs>
"""
import csv
import json
import re
import sys
from pathlib import Path

import duckdb

sys.stdout.reconfigure(encoding="utf-8")
run, sdrf, catdiff = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
task = run / "04_search" / "mm" / "Task1DiaLibrarySearchTask"
con = duckdb.connect()


def tsv(path, skip):
    p = str(path).replace("\\", "/")
    return f"read_csv('{p}', delim='\\t', header=true, skip={skip}, all_varchar=true, quote='', escape='')"


def q(sql):
    return con.execute(sql).fetchall()


con.execute(f"CREATE VIEW pre AS SELECT * FROM {tsv(task / 'AllDiaPrecursors.tsv', 1)}")
con.execute(f"CREATE VIEW pep AS SELECT * FROM {tsv(task / 'AllDiaPeptides.tsv', 1)}")
con.execute(f"CREATE VIEW pg AS SELECT * FROM {tsv(task / 'AllDiaProteinGroups.tsv', 0)}")

print("-- group accessions (split on |) absent from precursors' accessions (split on |):",
      q("WITH g AS (SELECT DISTINCT unnest(string_split(\"Protein Accession\", '|')) a FROM pg),"
        " r AS (SELECT DISTINCT unnest(string_split(\"Protein Accession\", '|')) a FROM pre)"
        " SELECT count(*), list(a)[1:5] FROM g WHERE a NOT IN (SELECT a FROM r)"))
print("-- precursor accessions (split) absent from groups (split): ",
      q("WITH g AS (SELECT DISTINCT unnest(string_split(\"Protein Accession\", '|')) a FROM pg),"
        " r AS (SELECT DISTINCT unnest(string_split(\"Protein Accession\", '|')) a FROM pre WHERE coalesce(\"Protein Accession\",'')<>'')"
        " SELECT count(*), list(a)[1:5] FROM r WHERE a NOT IN (SELECT a FROM g)"))
print("-- precursor accession cells: max parts, sorted?",
      q("SELECT max(len(string_split(\"Protein Accession\", '|'))),"
        " count(*) FILTER (WHERE \"Protein Accession\" LIKE '%|%' AND list_sort(string_split(\"Protein Accession\", '|')) <> string_split(\"Protein Accession\", '|'))"
        " FROM pre"))
print("-- group accession cells not sorted:",
      q("SELECT count(*) FROM pg WHERE \"Protein Accession\" LIKE '%|%' AND list_sort(string_split(\"Protein Accession\", '|')) <> string_split(\"Protein Accession\", '|')"))
print("-- group '|' columns: cells whose part count differs from the accession's (Gene, Organism, Full Name, Mass, Coverage Fraction)",
      q("SELECT " + ", ".join(
          f"count(*) FILTER (WHERE \"Protein Accession\" LIKE '%|%' AND len(string_split(coalesce(\"{c}\", ''), '|')) <> len(string_split(\"Protein Accession\", '|')))"
          for c in ["Gene", "Organism", "Protein Full Name", "Protein Unmodified Mass", "Sequence Coverage Fraction"]) + " FROM pg"))
print("-- Fragment Sequence Coverage cells with an upper-case letter:",
      q("SELECT count(*) FROM pg WHERE regexp_matches(\"Fragment Sequence Coverage\", '[A-Z]')"))
print("-- Sequence Coverage cells with an upper-case letter:",
      q("SELECT count(*) FROM pg WHERE regexp_matches(\"Sequence Coverage\", '[A-Z]')"))
print("-- Number of PSMs vs precursor rows per group (equal / differ), first 3 differences",
      q("WITH r AS (SELECT \"Protein Accession\" a, count(*) n, count(DISTINCT (\"Full Sequence\",\"Precursor Charge\")) d,"
        " count(DISTINCT \"Full Sequence\") f FROM pre GROUP BY 1)"
        " SELECT count(*) FILTER (WHERE CAST(pg.\"Number of PSMs\" AS INT) = r.n), count(*) FILTER (WHERE CAST(pg.\"Number of PSMs\" AS INT) = r.d),"
        " count(*) FILTER (WHERE CAST(pg.\"Number of PSMs\" AS INT) = r.f), count(*), list((pg.\"Number of PSMs\", r.n, r.d, r.f))[1:3]"
        " FROM pg JOIN r ON r.a = pg.\"Protein Accession\""))
print("-- contaminant precursors whose accession is not a contaminant group's, and C peptides:",
      q("SELECT count(DISTINCT \"Protein Accession\") FROM pre WHERE \"Decoy/Contaminant/Target\"='C'"))
print("-- organism values:", q("SELECT \"Organism\", count(*) FROM pg GROUP BY 1 ORDER BY 2 DESC"))

print("== results.txt headline lines")
for line in (task / "results.txt").read_text(encoding="utf-8").splitlines():
    if re.search(r"precursor|peptide|protein|target|decoy|contamin|1%|0\.01|FDR|q-?value|PEP", line, re.I) and len(line) < 220:
        print("  ", line)

print("== QC report")
qc = json.load(open(run / "02b_qc" / "qc_report.json", encoding="utf-8"))
print("   keys:", list(qc)[:20])
for k, v in qc.items():
    if isinstance(v, list):
        print("  ", k, "list of", len(v), "first:", json.dumps(v[0])[:500] if v else None)
    elif isinstance(v, dict):
        print("  ", k, "dict keys:", list(v)[:12])
    else:
        print("  ", k, "=", str(v)[:200])

print("== SDRF")
with open(sdrf, encoding="utf-8", newline="") as fh:
    rows = list(csv.reader(fh, delimiter="\t"))
hdr = rows[0]
print("   columns:", len(hdr), "rows:", len(rows) - 1)
dcol = [i for i, h in enumerate(hdr) if h.lower().startswith("comment[data file")]
print("   data file column(s):", [hdr[i] for i in dcol])
names = sorted({r[dcol[0]] for r in rows[1:]}) if dcol else []
fetch = sorted(p.name for p in (run / "02_fetch" / "spectra").iterdir())
print("   data files == raws:", names == fetch, len(names))
for i, h in enumerate(hdr):
    vals = sorted({r[i] for r in rows[1:]})
    if len(vals) <= 4:
        print(f"   {h}: {vals}")
    else:
        print(f"   {h}: {len(vals)} values, e.g. {vals[:2]}")
meta = run / "02_fetch" / "metadata" / "PXD050610_community_annotated.sdrf.tsv"
print("   fetch's community SDRF byte-identical to the trial SDRF:", meta.read_bytes() == sdrf.read_bytes())

print("== ExperimentalDesign.tsv")
d = (run / "04_search" / "design" / "ExperimentalDesign.tsv").read_text(encoding="utf-8").splitlines()
print("  ", d[0]); print("  ", d[1]); print("   rows", len(d) - 1)
print("   files == raws:", sorted(l.split("\t")[0] for l in d[1:]) == fetch)

print("== 06_differential/dia")
hdr = (run / "06_differential" / "dia" / "DifferentialResults.tsv").open(encoding="utf-8").readline().rstrip("\r\n").split("\t")
src = catdiff.read_text(encoding="utf-8")
block = src[src.index("DifferentialResultColumns"):]
block = block[:block.index("];")]
ours = re.findall(r'\("([a-z0-9_]+)"', block)
print("   header columns:", len(hdr), "ours:", len(ours), "equal:", hdr == ours)
if hdr != ours:
    print("   missing:", [c for c in ours if c not in hdr], "extra:", [c for c in hdr if c not in ours])
m = json.load(open(run / "06_differential" / "dia" / "DifferentialResults.metadata.json", encoding="utf-8"))
print("   metadata keys:", list(m))
print("   software:", m.get("software"), "definition_version:", m.get("definition_version"))
print("   summary.json:", (run / "06_differential" / "summary.json").read_text(encoding="utf-8")[:1300])
