import sys, duckdb
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1].replace("\\", "/") + "/04_search/mm/Task1DiaLibrarySearchTask/"
con = duckdb.connect()
r = lambda f, s: f"read_csv('{t}{f}', delim='\t', header=true, skip={s}, all_varchar=true, quote='', escape='')"
con.execute(f"CREATE VIEW pre AS SELECT * FROM {r('AllDiaPrecursors.tsv',1)}")
con.execute(f"CREATE VIEW pep AS SELECT * FROM {r('AllDiaPeptides.tsv',1)}")
con.execute(f"CREATE VIEW pg AS SELECT * FROM {r('AllDiaProteinGroups.tsv',0)}")
q = lambda s: con.execute(s).fetchall()
print("precursor full sequences, of them not in peptides:", q("SELECT count(DISTINCT \"Full Sequence\"), count(DISTINCT \"Full Sequence\") FILTER (WHERE \"Full Sequence\" NOT IN (SELECT \"Full Sequence\" FROM pep)) FROM pre"))
print("precursor rows whose full sequence is not a 1% peptide:", q("SELECT count(*) FROM pre WHERE \"Full Sequence\" NOT IN (SELECT \"Full Sequence\" FROM pep)"))
print("Number of PSMs = peptides-table rows with the group's whole accession cell / sharing any accession:",
  q("""WITH pp AS (SELECT "Full Sequence" f, string_split(coalesce("Protein Accession",''),'|') a FROM pep),
   g AS (SELECT "Protein Accession" acc, string_split("Protein Accession",'|') ga, CAST("Number of PSMs" AS INT) n FROM pg),
   c AS (SELECT g.acc, g.n, count(*) FILTER (WHERE array_to_string(pp.a,'|') = g.acc) exact, count(*) FILTER (WHERE len(list_intersect(pp.a, g.ga))>0) anyx
         FROM g, pp WHERE len(list_intersect(pp.a, g.ga))>0 GROUP BY ALL)
   SELECT count(*) FILTER (WHERE n=exact), count(*) FILTER (WHERE n=anyx), count(*), list((acc,n,exact,anyx)) FILTER (WHERE n<>anyx)[1:4] FROM c"""))
print("Unique+Shared peptides vs Number of Peptides:", q("SELECT count(*) FILTER (WHERE CAST(\"Number of Peptides\" AS INT) = CAST(\"Number of PSMs\" AS INT)), count(*) FROM pg"))
print("Best Peptide Notch QValue = min peptide q over the group's peptides (any accession shared):",
  q("""WITH pp AS (SELECT CAST(QValue_Peptide_Global AS DOUBLE) qv, string_split(coalesce("Protein Accession",''),'|') a FROM pep),
   g AS (SELECT "Protein Accession" acc, string_split("Protein Accession",'|') ga, CAST("Best Peptide Notch QValue" AS DOUBLE) b FROM pg)
   SELECT count(*) FILTER (WHERE abs(b - m) < 1e-12), count(*) FROM (SELECT g.acc, g.b, min(pp.qv) m FROM g, pp WHERE len(list_intersect(pp.a, g.ga))>0 GROUP BY ALL)"""))
print("peptides: one row per Full Sequence; its File Name/charge = the precursor row with best (lowest) run q? check score max:",
  q("""SELECT count(*) FILTER (WHERE p.Score = m.ms), count(*) FROM pep p JOIN (SELECT "Full Sequence" f, max(CAST(Score AS DOUBLE)) msd, arg_max(Score, CAST(Score AS DOUBLE)) ms FROM pre GROUP BY 1) m ON m.f = p."Full Sequence" """))
