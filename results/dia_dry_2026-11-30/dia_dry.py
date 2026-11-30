"""Dry ingest read of PXReprise's PXD050610 DIA trial folder (read only, in place).

Usage: python -I dia_dry.py <run folder>
"""
import json
import sys
from pathlib import Path

import duckdb

sys.stdout.reconfigure(encoding="utf-8")
run = Path(sys.argv[1])
task = run / "04_search" / "mm" / "Task1DiaLibrarySearchTask"
con = duckdb.connect()


def tsv(path, skip):
    p = str(path).replace("\\", "/")
    return (f"read_csv('{p}', delim='\\t', header=true, skip={skip}, all_varchar=true, "
            f"quote='', escape='', null_padding=false, strict_mode=true)")


def q(sql):
    return con.execute(sql).fetchall()


def show(title, sql):
    print(f"-- {title}")
    for r in q(sql):
        print("  ", r)


con.execute(f"CREATE VIEW pre AS SELECT * FROM {tsv(task / 'AllDiaPrecursors.tsv', 1)}")
con.execute(f"CREATE VIEW pep AS SELECT * FROM {tsv(task / 'AllDiaPeptides.tsv', 1)}")
con.execute(f"CREATE VIEW pg AS SELECT * FROM {tsv(task / 'AllDiaProteinGroups.tsv', 0)}")

print("== precursors")
show("rows, runs, D/C/T", "SELECT count(*), count(DISTINCT \"File Name\") FROM pre")
show("D/C/T", "SELECT \"Decoy/Contaminant/Target\", count(*) FROM pre GROUP BY 1 ORDER BY 1")
show("q ranges (run, global)",
     "SELECT min(TRY_CAST(QValue_Precursor_Run AS DOUBLE)), max(TRY_CAST(QValue_Precursor_Run AS DOUBLE)),"
     " min(TRY_CAST(QValue_Precursor_Global AS DOUBLE)), max(TRY_CAST(QValue_Precursor_Global AS DOUBLE)),"
     " count(*) FILTER (WHERE TRY_CAST(QValue_Precursor_Run AS DOUBLE) IS NULL),"
     " count(*) FILTER (WHERE TRY_CAST(QValue_Precursor_Global AS DOUBLE) IS NULL) FROM pre")
show("rows with run q > 0.01, global q > 0.01",
     "SELECT count(*) FILTER (WHERE CAST(QValue_Precursor_Run AS DOUBLE) > 0.01),"
     " count(*) FILTER (WHERE CAST(QValue_Precursor_Global AS DOUBLE) > 0.01) FROM pre")
show("distinct (Full Sequence, charge): all, T+C, global q<=0.01 T+C",
     "SELECT count(DISTINCT (\"Full Sequence\", \"Precursor Charge\")),"
     " count(DISTINCT (\"Full Sequence\", \"Precursor Charge\")) FILTER (WHERE \"Decoy/Contaminant/Target\" <> 'D'),"
     " count(DISTINCT (\"Full Sequence\", \"Precursor Charge\")) FILTER (WHERE \"Decoy/Contaminant/Target\" <> 'D'"
     "   AND CAST(QValue_Precursor_Global AS DOUBLE) <= 0.01) FROM pre")
show("is one (run, Full Sequence, charge) one row? (dupes)",
     "SELECT count(*) FROM (SELECT \"File Name\", \"Full Sequence\", \"Precursor Charge\", count(*) n FROM pre GROUP BY ALL HAVING n > 1)")
show("one global q per precursor? (precursors with >1 distinct global q)",
     "SELECT count(*) FROM (SELECT \"Full Sequence\", \"Precursor Charge\" FROM pre GROUP BY ALL"
     " HAVING count(DISTINCT QValue_Precursor_Global) > 1)")
show("one D/C/T and one accession per precursor? (violations)",
     "SELECT count(*) FILTER (WHERE nd > 1), count(*) FILTER (WHERE na > 1) FROM (SELECT count(DISTINCT \"Decoy/Contaminant/Target\") nd,"
     " count(DISTINCT coalesce(\"Protein Accession\", '')) na FROM pre GROUP BY \"Full Sequence\", \"Precursor Charge\")")
show("blank accession: rows, precursors, D/C/T",
     "SELECT count(*), count(DISTINCT (\"Full Sequence\", \"Precursor Charge\")), list(DISTINCT \"Decoy/Contaminant/Target\")"
     " FROM pre WHERE \"Protein Accession\" IS NULL OR \"Protein Accession\" = ''")
show("accession cells with '|' or ';' (rows)",
     "SELECT count(*) FILTER (WHERE \"Protein Accession\" LIKE '%|%'), count(*) FILTER (WHERE \"Protein Accession\" LIKE '%;%') FROM pre")
show("Full Sequence with '[' (rows, precursors)",
     "SELECT count(*), count(DISTINCT \"Full Sequence\") FROM pre WHERE \"Full Sequence\" LIKE '%[%'")
show("top modifications in Full Sequence",
     "SELECT m, count(*) FROM (SELECT unnest(regexp_extract_all(\"Full Sequence\", '\\[([^\\]]*)\\]', 1)) m FROM pre) GROUP BY 1 ORDER BY 2 DESC LIMIT 12")
show("Full Sequence = Base Sequence where no '[' (violations)",
     "SELECT count(*) FROM pre WHERE \"Full Sequence\" NOT LIKE '%[%' AND \"Full Sequence\" <> \"Base Sequence\"")
show("Precursor Quantity: blank, zero, positive, unparsable",
     "SELECT count(*) FILTER (WHERE \"Precursor Quantity\" IS NULL OR \"Precursor Quantity\" = ''),"
     " count(*) FILTER (WHERE TRY_CAST(\"Precursor Quantity\" AS DOUBLE) = 0),"
     " count(*) FILTER (WHERE TRY_CAST(\"Precursor Quantity\" AS DOUBLE) > 0),"
     " count(*) FILTER (WHERE \"Precursor Quantity\" <> '' AND TRY_CAST(\"Precursor Quantity\" AS DOUBLE) IS NULL) FROM pre")
show("blank quantity by D/C/T", "SELECT \"Decoy/Contaminant/Target\", count(*) FROM pre WHERE coalesce(\"Precursor Quantity\", '') = '' GROUP BY 1")
for col in ["Quantity State", "Quantity Floor", "MS1 Quantity", "MS1 Quantity State", "MS1 Quantity Floor"]:
    show(f"'{col}' non-blank rows, distinct values (first 8)",
         f"SELECT count(*) FILTER (WHERE coalesce(\"{col}\", '') <> ''), list(DISTINCT \"{col}\")[1:8] FROM pre")
show("Score range", "SELECT min(TRY_CAST(Score AS DOUBLE)), max(TRY_CAST(Score AS DOUBLE)) FROM pre")
show("charge range", "SELECT min(CAST(\"Precursor Charge\" AS INT)), max(CAST(\"Precursor Charge\" AS INT)) FROM pre")
show("ApexScanNumber blank / non-int", "SELECT count(*) FILTER (WHERE coalesce(ApexScanNumber,'')=''), count(*) FILTER (WHERE TRY_CAST(ApexScanNumber AS BIGINT) IS NULL) FROM pre")

dp = json.load(open(run / "04_search" / "provenance.json", encoding="utf-8"))
runs_dp = dp["dia_precursors"]["runs"]
per_run = dict(q("SELECT \"File Name\", count(*) FILTER (WHERE \"Decoy/Contaminant/Target\" <> 'D' AND CAST(QValue_Precursor_Run AS DOUBLE) <= 0.01) FROM pre GROUP BY 1"))
per_run_all = dict(q("SELECT \"File Name\", count(*) FILTER (WHERE \"Decoy/Contaminant/Target\" <> 'D') FROM pre GROUP BY 1"))
print("-- per-run counts vs provenance dia_precursors.runs (T+C, run q<=0.01 | all T+C rows)")
mism = 0
for f, n in sorted(runs_dp.items()):
    if per_run.get(f) != n:
        mism += 1
        print("   differs:", f, n, per_run.get(f), per_run_all.get(f))
print("   runs differing:", mism, "of", len(runs_dp))
fetch = sorted(p.name for p in (run / "02_fetch" / "spectra").iterdir())
print("-- File Name values vs 02_fetch/spectra:", sorted(per_run) == fetch, len(fetch))

print("== peptides")
show("rows, distinct Full Sequence, D/C/T", "SELECT count(*), count(DISTINCT \"Full Sequence\"), list(DISTINCT \"Decoy/Contaminant/Target\") FROM pep")
show("D/C/T", "SELECT \"Decoy/Contaminant/Target\", count(*) FROM pep GROUP BY 1 ORDER BY 1")
show("q range, > 0.01", "SELECT min(CAST(QValue_Peptide_Global AS DOUBLE)), max(CAST(QValue_Peptide_Global AS DOUBLE)), count(*) FILTER (WHERE CAST(QValue_Peptide_Global AS DOUBLE) > 0.01) FROM pep")
show("blank accession", "SELECT count(*) FROM pep WHERE coalesce(\"Protein Accession\", '') = ''")
show("distinct File Name", "SELECT count(DISTINCT \"File Name\") FROM pep")
show("peptide's (File Name, Full Sequence, charge) found among precursors (missing)",
     "SELECT count(*) FROM pep p WHERE NOT EXISTS (SELECT 1 FROM pre r WHERE r.\"File Name\" = p.\"File Name\" AND r.\"Full Sequence\" = p.\"Full Sequence\" AND r.\"Precursor Charge\" = p.\"Precursor Charge\")")
show("peptide Full Sequences with no global-1% precursor (T+C)",
     "SELECT count(*) FROM pep p WHERE NOT EXISTS (SELECT 1 FROM pre r WHERE r.\"Full Sequence\" = p.\"Full Sequence\" AND CAST(r.QValue_Precursor_Global AS DOUBLE) <= 0.01)")
show("distinct base sequences among peptides", "SELECT count(DISTINCT \"Base Sequence\") FROM pep")

print("== protein groups")
show("rows, D/C/T", "SELECT count(*), list(DISTINCT \"Protein Decoy/Contaminant/Target\") FROM pg")
show("D/C/T", "SELECT \"Protein Decoy/Contaminant/Target\", count(*) FROM pg GROUP BY 1 ORDER BY 1")
show("Protein QValue range, > 0.01", "SELECT min(CAST(\"Protein QValue\" AS DOUBLE)), max(CAST(\"Protein QValue\" AS DOUBLE)), count(*) FILTER (WHERE CAST(\"Protein QValue\" AS DOUBLE) > 0.01) FROM pg")
show("'|' in accession; Number of Proteins in Group > 1", "SELECT count(*) FILTER (WHERE \"Protein Accession\" LIKE '%|%'), count(*) FILTER (WHERE CAST(\"Number of Proteins in Group\" AS INT) > 1) FROM pg")
for col in ["Best Peptide PEP", "Best Peptide Notch QValue", "Number of PSMs", "Fragment Sequence Coverage", "Gene", "Organism", "Sequence Coverage Fraction"]:
    show(f"'{col}' blank rows, distinct count, sample",
         f"SELECT count(*) FILTER (WHERE coalesce(\"{col}\", '') = ''), count(DISTINCT \"{col}\"), list(DISTINCT \"{col}\")[1:5] FROM pg")
show("accessions (split on |) not found in precursors' accessions",
     "SELECT count(*) FROM (SELECT DISTINCT unnest(string_split(\"Protein Accession\", '|')) a FROM pg) g"
     " WHERE NOT EXISTS (SELECT 1 FROM pre r WHERE r.\"Protein Accession\" = g.a)")
