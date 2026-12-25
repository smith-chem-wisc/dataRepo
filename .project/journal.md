# Journal — dataRepo

- 2026-09-19 · INIT · phase INCEPTION · Sibling of `aging`. Its first task is researching how leading bio resources make data AI-ready, then proposing a framework.
- 2026-09-19 · RESEARCH · Three research passes (AI-ready platforms, proteomics resources, aging output inventory) are saved to lit/ and design/. FRAMEWORK.md v0 is proposed. It covers Parquet+DuckDB, FastAPI+MCP, LinkML, QPX superset and USI. Decisions G2/G3 are open.

## 2026-09-19 - First session: from "where do I begin" to a proposed framework

The user runs a strong search-and-quant pipeline (aging) but has no way to organize its results for
humans or AI. They asked me to study how the best bio projects make data AI-ready and to propose a
framework, and said they would rely on me for the server side. Three parallel research passes ran: AI-ready
platforms (CELLxGENE Census, Open Targets, EBI/UniProt/NCBI, MCP practice, Croissant/RO-Crate/Bioschemas),
proteomics resources (QPX/quantms portal, PRIDE v3, USI/PROXI, ProteomicsDB, jPOST, organelle and aging
atlases), and an inventory of what the aging pipeline actually writes on F:.

The conclusions that shaped FRAMEWORK.md v0:
- **Standardized metadata beats the choice of engine.** CELLxGENE's required schema is what makes
  its cross-dataset queries possible. For us, the age axis is the scarce asset.
- **Files are the product.** bigbio's quantms portal has already built almost exactly this. It uses
  Parquet, a prebuilt DuckDB file, and FastAPI plus task-level MCP tools. It is the precedent to copy,
  but it lacks proteoforms and USIs, and its MCP endpoint redirected to the wrong path when tested.
- **Agents do best with a few curated tools benchmarked against a question set.** Open Targets went
  from 45 tools to 5.
- **The data is small.** It comes to about 3 MB of tables per raw file, or a few GB at 300 datasets.
  There is no case for clusters or Postgres.

Nothing is locked yet. The user asked to close before reviewing the framework, so every
recommendation is still a proposal.

## 2026-09-19 - Second session: section 7 locked, questions handed to aging

A grill-me on FRAMEWORK section 7 locked five decisions quickly. D1: aging's D5 applies, so we prototype locally and NCEMS operators run production from a portable Docker Compose package. D2: public from day one with no login. The user is "about all open all the time", which overturned my recommendation of private-until-publication. D3: CC BY 4.0 for the data (credit for the working group) and MIT for the code. D4: a QPX-compatible superset. D5: the scope is wider than aging v1. The user said "aging is wrong about DIA. definitely DIA and TMT and rodent". So organism, acquisition, quant_method and instrument_vendor are real columns and the quant table is long (run, channel, feature, value). The user never picked between building DIA/TMT ingesters now or later; I defaulted to later (U1).

Thread dataRepo/001 went to aging, carrying the scope correction, a request for explicit scope axes in provenance, and the count mismatches (G7). It is committed and pushed on aging's side.

I drafted a 78-question benchmark, then the user redirected: aging should generate all the questions, and dataRepo stays "a bit more generic" (D6). The draft moved to aging as thread 002, a seed for aging to adopt. It is committed in aging but NOT pushed. The draft also surfaced six kinds of question the proposed schema can't answer (excluded datasets, release changelog, ortholog and cross-species age maps, PTM occupancy, organelle-mass normalization, TMT quant model); aging will route them. "Generic" raised its own open question, U5: my default is a generic core schema with aging as a pluggable study layer.

The user can't answer the NCEMS questions yet and will ask at an upcoming meeting. So every open question now lives in design/OPEN_QUESTIONS.md with a default, and work proceeds on the defaults (D7).

Auto mode blocked `gh repo create trishorts/dataRepo --public` as a possible data leak, so there is still no remote. The user has to run it themselves.

## 2026-09-19 - Third session: aging answered; schema v0 drafted

aging's reply (thread 003) handed back the benchmark: `aging/design/QUESTIONS.md` v0.3 has 168 questions, and its top 10 are K1 D2 O1 D1 T2 N1 M1 C1 G1 J16. It also routed new tables to us. We own the release changelog (R2). We store the census (R1), the dataset axes (R3, now including enrichment and labelling), the reference panels (R8) and the clock model (R9). From MetaMorpheus we store PTM stoichiometry (R7), glycopeptides (R16) and inferred proteoforms (R7b). The count mismatches are now aging's S20 and S21, both still open. I recorded all of this as G5, G7 and G11 and in OPEN_QUESTIONS.

I drafted the LinkML schema v0 on U5's default. The core (`schema/datarepo.yaml`, 25 classes) is generic. The aging study layer (`schema/study/aging.yaml`) is a stub that adds tables keyed on core IDs and never alters a core table, which is why age sits in SampleAge and not on Sample. The schema lints with 0 errors, a minimal bundle validates, and a bad enum value is rejected. Still open: the QPX column mapping, the producers' R7/R16 column names, aging's confirmation of the study layer, and field descriptions (design/SCHEMA_V0.md).

Later that session: I mapped all 168 benchmark questions onto the schema (design/SCHEMA_COVERAGE.md). 70 are answerable at ingest, 94 wait on a producer (mostly stage 7, go, MetaMorpheus R7/R16, and aging's census and panels), 2 have no home (J12 literature claims, P2 mass-shift histogram) and 2 are out of v1. The mapping forced real fixes. Top-10 questions K1 and O1 would have failed without AgeEffect.response (abundance vs modified fraction) and Protein.source_db (custom entries such as progerin). It also added a long Metric table (so S21's two PSM counts can coexist), SearchModification, run date and instrument, donor ID, and material type. Thread 004 to aging is drafted as the coverage doc's last section and not yet posted.

Later still: the user created the public GitHub repo (G8 closed) and then set D8: dataRepo is code only, and aging hosts the data instance (bundles, releases, DOIs, the deployed service). U6 asks how much of running the service aging takes on. The user then asked for gold-standard repo docs. I added a README (code-vs-data split, schema at a glance, quick start, ownership, roadmap, ID glossary), LICENSE (MIT), CITATION.cff (U3 placeholder credit), CONTRIBUTING, CHANGELOG, docs/architecture.md (decided vs proposed), a generated schema reference (tools/build_docs.py → docs/schema/), examples with a must-fail case, and CI (lint, generators, validation, negative test, docs drift). Every schema element now has a description. The negative test exposed missing 0–1 bounds on the probability columns, which are fixed now.

Close-out (same day): thread 005 went to aging with D8 (DATAREPO-9 accept the instance role; DATAREPO-10 = U6, does aging also run the service). It is committed and pushed in both repos. The user accepted the placeholder credit line, which closes U3. GitHub CI passed on its first run. During close-out I found that the D8 edit had merged `gaps:` onto the line of the first gap, which made state.yaml invalid YAML. RESUME rendering didn't fail; it silently counted 0 gaps. That was fixed and parsing verified. Lesson: after any hand edit to state.yaml, parse it.

## 2026-09-19 - Fourth session: the ingester is built and has run on real data

aging replied (thread 006) and said yes to everything in 005: they populate and host the instance,
including the running service (their D18). The instance exists now — `aging/instance/manifest.yaml`
with `F:\aging_data\repo\` underneath — and our ingester's input is that manifest, not a folder scan.
S21 closed with two definitions (DEF-PSM-1PCT canonical, DEF-PSM-FDRENGINE the engine's log line,
which is what provenance /2 stores under the misleading name `psms_1pct`). They asked for an ETA on
step 1. The user asked for the ingester so aging could start using it, so that was the session.

`datarepo ingest` is written, tested and run against PXD036557: 16 Parquet tables, 4.1 MB, about ten
seconds. `src/datarepo/` is the package; `docs/ingest.md` is the reference; D9 records the contract.

**What the build actually settled.** The manifest gate works as aging intended — PXD048658 is refused
with their own reason printed. Bundle directories are a content hash of (inputs, schema version,
ingester version), so re-ingest is a no-op and a changed input can never overwrite a cited bundle.
The Parquet column list is generated from the LinkML schema (`tools/build_tables.py`, CI drift check),
so there is no second list to drift. Definition IDs needed namespacing, because QuantProject's
`DEF-QC-9` and aging's `DEF-CONTAM-PSM` are both "contaminant share": bundles write `<owner>:<ID>`,
and numbers nobody has defined get `PROVISIONAL:<NAME>` whose own text says so (U7, G15).

**Reconciliation was worth building first.** It caught three real bugs that would have shipped a
plausible-looking bundle. A zero-is-missing helper was being used for q-values as well as
intensities, so every protein group with q=0 lost its q — the protein-group count came out 1,195
against 1,652. Peptidoform counts included decoys. And `peptidoform.protein_group_id` was being
synthesized from the peptide's accessions rather than looked up in the producer's parsimony result,
which dangled for 2,925 of 12,653 rows. The referential-integrity check, added after that, then
caught a fourth: protein groups can name accessions that never appear in the PSM table at all.

The counting predicate is MetaMorpheus's own: target, and **both** `QValue` and `QValueNotch` at or
below 1%. That reproduces aging's peptide (5,541) and protein-group (1,652) totals exactly — and the
protein-group headline turns out to include contaminants while the PSM headline does not. PSMs come
out 12 too many (26,594 vs 26,582, 0.05%); nothing tried explains the 12, so it went to aging as
DATAREPO-14 and is carried as a `count_mismatch` finding. Also noticed: aging's own per-file PSM
lines sum to 26,746, not to their 26,582 total.

**pyMzLib did the hard part and has three gaps.** 42,958 typed `.psmtsv` records in under three
seconds. But `pro_forma` is null, so `src/datarepo/proforma.py` translates MetaMorpheus notation
itself, reading the UNIMOD mapping out of the searching build's own `Mods/*.txt` and
`Data/ptmlist.txt` rather than inventing it — that file is a stop-gap to delete (DATAREPO-12). The
FlashLFQ peak reader fails on MetaMorpheus 1.1.11 output (`Header with name 'MBR Score' was not
found`), and the SDRF projection joins header and cells with `;`, which SDRF values contain, so
columns cannot be recovered (DATAREPO-13). Every in-house read is recorded with its reason in the
bundle's reader log, so the code is deletable rather than permanent.

**Schema changes, all additive:** `Psm.q_value_notch`, `Peptidoform.best_q_value_notch`,
`Peptidoform.target_decoy`, `ProteinGroup.target_decoy` (without the last two a caller cannot exclude
decoys from those tables at all), and `SearchModification.modification` is no longer required, since
metal adducts have no UNIMOD accession.

CI gained an `ingester` job: the generated-tables drift check, pytest (the `.psmtsv` tests skip
without a built mzLib bridge, which CI has no way to build), and a CLI smoke test. Real ingester
output is checked in as `examples/ingested_bundle.yaml` and validated by `linkml-validate`, which is
what proves the writer emits rows the published schema accepts, not merely columns it recognizes.

Thread 007 went to aging with all of it, including the ETA they asked for: step 1 is available now.

One environment note for next time: pyMzLib is installed from the worktree at
`E:\GitClones\_wt_pymzlib_585` and ships no built bridge, so `PYMZLIB_BRIDGE` has to point at
`pkg\bridge\bin\Release\net10.0\win-x64\mzlib-bridge.exe` or every `.psmtsv` read fails.
`datarepo doctor` reports this.

## 2026-09-19 - Fifth session: the catalog is built, and the bridge problem was ours

`datarepo build` exists and has run on the real store: PXD036557's bundle into one DuckDB file, 50
checks, all passed. Contract locked as **D10**. Reference: `docs/build.md`.

**The design question that mattered was what the catalog is *for*.** A bundle already answers
"what is in this dataset", and materialising it into DuckDB would add nothing. What only the catalog
can do is answer across datasets, so the derived tables are the deliverable, not a side effect:
`protein_index`, `protein_datasets`, `peptide_index`, `dataset_overview`. Two consequences fell out
of writing them. Every table needed `dataset_id` and `bundle_id` prepended, taken from the bundle
rather than the row, because `proteins` and `definitions` have no dataset of their own and without
one the same UniProt accession from two datasets is indistinguishable. And `protein_index` needed
**two** counts: `proteins` is the search's protein list, decoys and sub-threshold matches included,
not its answer, so `n_datasets` and `n_datasets_1pct` are both there with names that say which is
which. 3,670 of PXD036557's 5,500 protein rows have no accepted evidence behind them.

**The acceptance rule is the thing that would have drifted.** The first `dataset_overview` counted
`target_decoy = 'target'` and reported 10,729 peptidoforms where the bundle had reconciled 5,541.
A catalog whose front page disagrees with the bundle it was built from is worse than no front page.
So the rule is applied once, as the views `psms_1pct` / `peptidoforms_1pct` / `protein_groups_1pct`,
and everything counts through them — 26,594 / 5,541 / 1,652, exactly the bundle's numbers. It is
MetaMorpheus's rule and it is not guessable: target, **both** q-values at or below 1%, except for
protein groups where anything not a decoy counts, contaminants included. There are now two
implementations of it, Python in the ingester and SQL in the catalog, so a test asserts they agree.

**Checks are re-run rather than trusted.** Row counts against each `bundle.json` catch the one thing
a content hash cannot — Parquet truncated or edited after the manifest was written. Uniqueness and
references are re-checked from `integrity.py`'s own lists, so there is one statement of what points
at what. A failure stops the build: a Finding is for something true about the dataset, and this
would be something false about the catalog. The build stages to a temporary file beside the target,
so a failed rebuild leaves the previous catalog serving.

**The user was right about pyMzLib, and it was a bigger correction than it looked.** The standing
warning was that "pyMzLib ships no built bridge here". It does. The distribution is **`mzlib`** on
PyPI, imports as `pymzlib`, and its wheels are per-platform with the bridge inside. This machine had
an *editable* install of the `_wt_pymzlib_585` worktree at 0.1.0.dev4, which is a source checkout and
ships no bridge — that was the whole of it. `pyproject.toml` named `pymzlib`, a distribution that
does not exist on PyPI, so the optional dependency could never have resolved. Both fixed. The full
suite now runs the `.psmtsv` tests instead of skipping: **113 passed**, and CI installs `.[readers]`
and runs ingest → build → query end to end on the fixture instance.

Re-testing thread 007's reader gaps against 0.1.1 changed two of the four answers. **SDRF is fixed
upstream** — `pymzlib.sdrf.read()` returns positional `columns` + `rows` and parses the real
PXD036557 file, 19 columns by 18 rows — so our in-house SDRF read is deletable, which is the next
thing to do. `pro_forma` is still null on every `.psmtsv` record and `AllQuantifiedPeaks.tsv` still
fails on the missing `MBR Score` header, so DATAREPO-12 and 13b stand. The matched-ion columns turn
out not to be a gap at all: they are deliberately excluded, listed in `NativeRecords.excluded_fields`
with the reason and a typed-view alternative.

**aging answered DATAREPO-14 and we have not acted on it yet.** The 12 extra PSMs are exactly the
rows whose `Notch` cell contains a `|`. We do not store notch ambiguity at all — `q_value_notch` and
`ambiguity_level` are both something else — so neither the bundle nor the catalog can apply the
refined predicate, and both still report 26,594 with a `count_mismatch` finding. The column goes in
the ingester first, then `producer_counts`, then the catalog view, in that order, so the two never
disagree.

## 2026-09-19 - Fifth session, continued: two things we were carrying, both deleted

**The 12 PSMs are gone, and the answer was already in the file.** aging 008 named the missing clause
of `DEF-PSM-1PCT v1`: a match whose `Notch` cell holds several candidates separated by `|` never
resolved, and the producer does not count it even though both q-values pass. The thing worth
recording is that pyMzLib had been handing us that column all along — `notch`, right next to
`q_value_notch`, with exactly 12 of 42,958 rows containing a `|`. We had written `ambiguity_level`
and `q_value_notch` into the schema and assumed between them they covered it. They do not:
`ambiguity_level` is MetaMorpheus's 1/2A/2D/3/4/5 and `q_value_notch` is a q-value. Checking the
reader's actual columns before declaring something unrepresentable would have found it in a minute.

`Psm.notch` now holds the cell verbatim and `Psm.notch_ambiguous` the conclusion. Storing both was
the right call and not only because the thread's default said so: the first implementation passed the
raw cell through `_first()`, which splits on `|` and takes the first candidate, so the flag came out
correct while the evidence behind it read `0.00000` — a column that asserts an exclusion without
showing why. `_verbatim()` fixed it, and the rows now read `0.00000|1.00290`: the search could not
decide between notch 0 and a +1.003 Da offset.

The clause applies to peptidoforms too and costs nothing there — no accepted peptide row is
ambiguous — so `producer_counts` applies it unconditionally and both counts reconcile. **All five
checks pass on PXD036557 for the first time.**

**The SDRF reader is deleted.** `pymzlib.sdrf.read` produces the four SDRF-derived tables
byte-identical to what our in-house TSV read produced on the real file. Reading pyMzLib's own
caveats while swapping it found a latent bug in our code: an SDRF column name is a *position*, not a
key, and `comment[modification parameters]` appears twice in PXD036557's own SDRF. We were building a
name-keyed dict per row, so a repeated `characteristics[...]` column would have been silently
overwritten. Characteristics are now copied by walking the pairs. Nothing in PXD036557 was lost,
because the repeat happened to be a `comment[...]` column we skip — a near miss, not a save.

**Versions moved and that mattered.** datarepo 0.1.0 → 0.2.0, schema 0.0.1 → 0.0.2. Both changes
altered how a file is parsed without altering the file, and a bundle's content hash covers inputs,
schema version and `__version__` but *not* the reader code — so without the bump, both would have
produced the same bundle id from different code. That is now written into CLAUDE.md as a hazard.
PXD036557 is a new bundle, `84ca279df425c0a2`; the old one stays on disk, stays citable, and a 0.0.2
catalog refuses it with a message saying to re-ingest, which is right: it cannot answer the notch
question.

**Nothing was written into aging's instance.** Their store still holds the 0.0.1 bundle and the
catalog built from it. Thread 010 asks them which bundle v0.1 pins (DATAREPO-16), and replacing what
their release candidate points at while that question is open would be answering it for them.

Also: `linkml` is now installed in the working environment, so `tools/build_docs.py --check` and the
example-bundle validation run locally instead of only on CI. 122 tests pass.

## 2026-09-19 - aging 011 answered both questions, and v0.1 is pinned

Thread 011 arrived while the notch work was in flight and confirmed both defaults, so nothing built
on them had to be undone. Three refinements came with it, all now implemented.

**`aging DEF-PSM-NOTCH-AMBIGUOUS v1` exists.** aging published the definition rather than leaving the
boolean as a habit, and the mechanism is worth knowing: `ResolveAllAmbiguities` leaves the in-memory
`QValueNotch` unresolved at > 1 while `PsmTsvWriter` writes the **minimum** across hypotheses, so the
written `QValue Notch` can pass a threshold the counted one fails. That is why the file alone cannot
give you the count. `aging:DEF-PSM-1PCT` now carries all four conditions in its own text, and the
notch definition travels in every bundle that has PSMs -- a stored conclusion has to carry the text
behind it, not point at a thread.

**`Psm.notch` stays a string, `'0'` and not NULL**, which was their one request on it. Already true:
41,269 rows read `0` and none are null. A nullable column would have made "no notch" and "notch 0"
the same thing, and notch 0 is the commonest value in the file.

**Releases now enforce pinning rather than defaulting to it**, which they asked for explicitly:
`--release` refuses `--latest` outright and requires a `--bundle` pin per dataset. The reason it is
worth a guard is that the failure is invisible -- a release that quietly picks up a later re-ingest
still builds cleanly and still answers questions, just not the ones that were cited. D11.

**v0.1 is built.** They chose "fix the notch, re-ingest, pin the new hash" over cutting on the old
bundle, on the grounds that the first release sets the precedent and they would rather demonstrate
that a finding can be *closed* than carried. So: re-ingested into their store (20 s, all five checks
green), and `releases/v0.1/catalog.duckdb` is pinned to `84ca279df425c0a2`. The working catalog at
`repo/catalog.duckdb` was rebuilt onto the same bundle. Both bundles remain in the store; the 0.0.1
one is still citable and a 0.0.2 catalog refuses it by design.

`Dataset.title` can now come from the manifest (`title:` on a dataset entry). aging offered to supply
it from PRIDE's `GetProjectAsync` and asked where it should live; the manifest is the answer, because
dataRepo does not call PRIDE. Their manifest has no `title:` yet, so it is still null -- theirs to add.

**Queued from 011, none of it release-blocking** (both tables are 0 rows, which is why it arrives
cheaply): five `ptm_stoichiometry` column corrections from QuantProject, including splitting
`modified_fraction` into count- and intensity-based columns that must never be averaged (they differ
by 3-7x), adding `intensity_is_floor`, and dropping `uncertainty`; `proteoform_inferences.
inference_confidence` becoming an enum of evidence classes or being dropped; and four findings about
`ptm_sites` -- 81% of it is carbamidomethyl, which `DEF-OCC-PSMS` excludes from occupancy by
construction, and the occupancy site population overlaps ours by only 212 of 433, most likely because
the occupancy writer emits one entry per protein in an ambiguous group while we key on the leading
one. That last one decides whether R7 can key to `ptm_sites` at all, so it is the first to look at.

## 2026-09-19 - §4.2 investigated: aging's diagnosis was wrong, and a latent bug was hiding behind it

aging asked us to check whether the 221 occupancy sites missing from `ptm_sites` are an
ambiguous-protein-group problem, because it decides whether R7 can key to `ptm_sites` at all. It is
not. Measuring which accepted PSMs actually cover each missing residue:

- **0** of 217 are covered by an accepted level-1 PSM;
- **181** (83%) exist only in accepted PSMs at ambiguity level >= 2;
- **36** are covered by no accepted PSM at all.

The cause is a rule of ours that had never been stated outside the code: `ptm_site_rows` emits a
site only from a level-1 PSM, on the reasoning that anything else is "a site the evidence does not
place". On the 18-file run that keeps 22,730 accepted PSMs and drops 4,027, of which level 2D alone
is 3,651. So R7 *can* key to `ptm_sites`, but only once `ptm_sites` stops being level-1-only —
keying to it today would silently drop 83% of the sites occupancy can be computed for.

**The methodological lesson.** aging's hypothesis was plausible, specific, and came with a number
(46 accessions) that looked like support. Taking it at face value and "fixing" the protein-group
keying would have produced a change that measured as an improvement on that number and left the real
cause untouched. Asking the more basic question — which PSMs actually cover this residue — took one
query and inverted the answer.

**A latent bug surfaced on the way, and the two compound.** A peptide shared between proteins starts
at a different residue in each; MetaMorpheus writes one span per protein, `|`-separated and aligned
with the accession column. `ptm_site_rows` took the *first* span and applied it to every accession —
right for the leading protein, wrong for the rest. PXD036557 has 3,154 accepted PSMs with differing
spans and **none at level 1**, so only the filter we are about to relax has kept it from firing.
Fixed by pairing each accession with its own span; verified byte-identical on real data (1,370 rows
in, 1,370 identical out), so aging's v0.1 pin is unaffected. Patch bump to 0.2.1 because the hash
covers `__version__` and not the reader code.

Thread 012 carries all of it, plus DATAREPO-17: which PSM population `DEF-OCC-PSMS` counts over, and
a worked example of one of the 36. Our default if they do not answer is to emit a site from any
accepted PSM whose modification position is determinate and add a column recording the best
ambiguity level that placed it, so today's table stays reproducible as a filter.

## 2026-09-19 - DATAREPO-17 answered, and both of our ptm_sites filters were wrong

aging 013 came back with QuantProject's actual `DEF-OCC-PSMS` text rather than a paraphrase, and it
settled the question in one sentence: the occupancy population is every PSM passing the q-value
threshold **at PSM level**, with no ambiguity-level filter of any kind, on a protein group whose
definition includes contaminants. So `ptm_site_rows` had two filters and both were wrong, and
between them they were the whole of the gap.

Removing them: **1,370 -> 1,997 sites, and uncovered occupancy sites 217 -> 29.** 93% of the gap,
from deleting two conditions. 113 of the new rows are contaminant sites, all BSA and trypsin — the
half of the answer we would never have guessed, because a contaminant group has occupancy and by
construction no "target" PSM.

**Neither filter was replaced with nothing.** `best_ambiguity_level` and `target_decoy` make the old
derivation a `WHERE` clause instead of a lost option, which matters because aging flagged that the
no-level-filter reading is *their* interpretation of QuantProject's text and not QuantProject's
ruling. If it reverses, the reversal is a query.

**One honesty correction I had to make to myself mid-flight.** I told aging the relaxation would
"reproduce today's table exactly". The site *set* does — 1,370 ids, verified identical — but 25 of
those rows now carry a higher `n_psms`, because `n_psms` aggregates every accepted PSM that placed
the site rather than only the level-1 target ones. That is the right measure (it is what the
occupancy denominator is built from), but "exactly" was wrong and the schema now spells out which
reading applies rather than leaving "number of PSMs supporting this row" ambiguous.

**The residual is 29 and 13 of them have a clean cause:** they sit at **position 0**, which is
`DEF-OCC-CELL`'s encoding of the protein N-terminus, and `ptm_site_rows` skips N-terminal
modifications entirely. Representing them means deciding how a terminal modification is keyed —
`residue` is currently a one-letter code. The other 16 are scattered internal positions and have no
explanation yet.

**What aging's benchmark says, and what it does not.** 63 of 168 answerable; `age_effect` alone
blocks 46 and would unlock 42 by itself; section D — the proposal's own question, whether organelles
age at different rates — scores 1 of 19. Section B scores 0 of 11 because there is no `age` column
anywhere. But the line worth keeping is theirs: **no question failed because a table was shaped
wrongly.** Every failure is designed-but-unbuilt, built-but-unfilled, or metadata the deposit never
carried. The schema is not what needs revisiting.

Two questions from them are unanswered and are the next thing to send: whether the study layer is
what we instantiate next (our view: yes, and it is one piece of work with section B, not two), and
whether contaminant sites stay — already implemented their way, kept and marked.

## 2026-09-19 - Session close: v0.1 is held by its producer, and a hash defect that was live all day

The last stretch of the session, after the `ptm_sites` relaxation.

**aging held v0.1 from citation, and they were right.** Their own check found the bundle's `id_rate`
metric and `low_id_rate` finding reporting 10.5% — `DEF-PSM-FDRENGINE` as the numerator instead of
the canonical `DEF-PSM-1PCT`, which gives 9.98%. It is their number, out of their `provenance.json`,
and they chose to hold rather than release a headline quality figure a reader will not re-derive.
That is the right instinct and it is worth remembering as the precedent for later releases.

**The hold turns into a fork that is genuinely theirs.** Their corrected provenance moves the bundle
hash anyway, so the only real question is which ingester writes the replacement: pin 0.2.0 and keep
v0.1 exactly as scoped and verified, or take 0.3.1 and get the 1,997-row `ptm_sites` for free. We
recommended the second **conditional on QuantProject confirming the no-ambiguity-filter reading**,
because aging themselves flagged that reading as their interpretation of QuantProject's text rather
than QuantProject's ruling. Recommending it unconditionally would have been recommending they build
a release on our joint guess. DATAREPO-19.

**A content-hash defect was live the entire time v0.1 was being built, and an unrelated change found
it.** aging added `title:` to their manifest entry (answering our §4.5 ask), we read it into the
`datasets` row — and the bundle id did not move. The manifest entry supplies the title and all five
D5 axes, and we were hashing only the producer's files. So a bundle built from an edited manifest
held different content under the same id, which is precisely the failure content addressing exists
to prevent, on the artifact a release pins.

Fixed by hashing the manifest **entry** as a declared input — the entry rather than the file, so an
unrelated dataset's edit cannot churn this bundle's id. The lesson is narrower than "hash more
things": the hash covered the inputs we thought of as inputs, and the manifest did not feel like one
because it is a contract. Anything that reaches a written row is an input.

**Two corrections carried rather than left to be found.** Ours: we told aging in 012 that the
relaxation would "reproduce today's table exactly", and the site set does — 1,370 ids, verified —
but 25 rows now carry a higher `n_psms`. Theirs: their 013 said the contaminant sites are "all BSA
and trypsin"; there are 113 across 19 accessions, several of them keratins, which understates what
their own S17 contaminant-share metric is measuring. Neither changed a decision. Both would have
been found later by someone with less context.

**The benchmark is the thing to hold on to.** 63 of 168 answerable; `age_effect` alone blocks 46 and
would unlock 42 by itself; section D — whether organelles age at different rates, the proposal's own
question — scores 1 of 19; section B scores 0 of 11 because there is no `age` column anywhere. And
the line that matters most: **no question failed because a table was shaped wrongly.** Every failure
is designed-but-unbuilt, built-but-unfilled, or metadata the deposit never carried.

One pattern from the day worth naming. Three of the four substantive findings came from checking a
claim rather than building on it — aging's ambiguous-group hypothesis, our own "reproduces exactly",
their "all BSA and trypsin". The fourth, the hash defect, is the counter-example: nobody checked it,
and it surfaced only because an unrelated change happened to expose it.

## 2026-09-19 - Postscript: v0.1 released while the close-out was being written

aging's own 014 crossed with ours — the second crossing today — and it changed the headline the
close-out had just recorded. **v0.1 is RELEASED**, not held: catalog `08fb3a5e3078dce5` on bundle
`31fac552c5d748f0`, `id_rate` 0.0998, title filled. They took the second fork of DATAREPO-19, so the
release runs on datarepo 0.3.1 / schema 0.0.3 and carries the 1,997-row `ptm_sites`. The earlier
`84ca279df425c0a2` is superseded, not withdrawn, and their `RELEASES.md` records what changed.

Worth noticing that the close-out's verification step is what caught it. The survey listed a commit
that was not there when the session's summary was written, and every file I had just finished writing
said "HELD". Had the close-out ended one command earlier, the next session would have opened on a
confident, wrong statement about the most important fact in the project.

**A framing of theirs worth stealing.** They corrected the id rate without re-running MetaMorpheus,
via a new `reprovenance.py`, on the argument that a provenance record holds two different kinds of
thing: **history** — commands, tool versions, hashes, timings, true forever and never rewritten — and
**interpretations** — metrics computed under versioned definitions, which move when a definition is
corrected. Only the second kind goes stale, and only it is recomputed, through the same function the
search stage calls, with a `rederived` entry naming what changed from what to what. Our bundles have
the same shape of problem and no such distinction.

**And a schema argument that is better than the request attached to it.** They want contamination as
metrics rather than only a finding, which is easy. The reason is the interesting part: the
dataset-level contaminant share is 7.0%, the per-file values run **2.6% to 18.9%**, and they are
structured by cell line — fetal bovine serum carryover differing sevenfold inside one experiment,
on the same axis along which their S31 says the identification rate is structured. A single
dataset-level number hid all of it and would have been believed. They raise per-run grain as a
general schema preference rather than a one-off, and that question deserves a real answer rather than
just shipping the two metrics.

## 2026-09-20 - Option (1), and the deletion was ten chemistries deep

aging's 019 asked two things and their 020 arrived mid-session correcting the evidence under one of
them. Both are answered, implemented and posted as 021, on datarepo **0.5.0** / schema **0.0.4**.

**`ptm_site_id` keys on the engine's `IdWithMotif`, not the UNIMOD accession.** The decision was
straightforward — a derived view cannot be a key, because a key has to be formable for every row —
and their corrected coverage figure (93.2%, not 33.6%) did not change it. What changed was the size
of the thing being fixed. aging measured one modification on one dataset. Re-ingesting all three and
diffing against 0.4.0 recovered **42 sites over 10 chemistries, 195 PSMs**, and only **one** of the
ten had ever been reported: the other nine resolve to a *mass* but not an accession, so they never
entered `proforma.unresolved`, never produced the finding, and were deleted in complete silence.

The one that stings: PXD036557's 0.4.0 bundle records `unresolved: {}` — a clean ingest, no finding,
nothing to look at — and was missing `PXD036557:P16401:K37:N6-succinyllysine on K`. **The released
v0.1 catalog is missing a row and contains nothing that could tell you so.** The recovered list is
succinyl-, glutaryl-, malonyl-, crotonyl- and methacryl-lysine, nitrotyrosine, two hydroxylations and
a palmitoleoylation. That is a lysine-acylation-shaped hole in an aging proteome repository, and it
was invisible because the loss happened at exactly the level with the strongest constraint.

**The new key costs something, and finding that out was the useful part of the day.** One chemistry
can reach a dataset under two names — `Phosphorylation on S` from the variable-mod list,
`Phosphoserine on S` from a UniProt annotation — so the name key is *finer* than the accession key
and 5 sites in 35,615 split. The temptation was to not mention it. What settled it instead was
noticing the shape: the split is recoverable and the deletion was not. `ptm_sites_by_chemistry`
groups them back and **reproduces the accession-keyed table exactly on all 35,568 groups, zero
mismatches**, `n_psms` summing and `best_q_value` taking the minimum. Which is U8's own grain rule —
store at the grain measured, coarsen in a view — deciding a case where the coarser table was the one
we already had and the finer one cost work. A rule earns its keep the first time it rules against
you.

**The bundle-id question answered itself into a defect.** aging asked whether a bundle id identifies
the data or the data plus the ingest configuration. It identified both *plus their prose*:
`add_declaration` hashed `entry.raw`, so rewording a `reason` moved the id with every row identical.
Fixed, with the field list classified in code and a test that fails on an unclassified field. Worth
recording that this is the *second* failure of the same boundary in two days, in opposite directions
— under-hashing on Friday, over-hashing today — and that only the second one had a caller who could
notice, because aging was the one holding two ids for one measurement.

**And their postscript was about us.** They warned that a consumer parsing mzLib's resource files
rather than asking its loader gets `Decarboxylation on D` wrong. We do parse them, we never read
`unimod.xml`, and our precedence is backwards. Measured against QuantProject's loader-generated
table: agrees on all 100 names that have reached `ptm_sites`, no entry at all for 2,445, differs on
exactly two — the two they named, neither of which has fired. Nothing shipped is wrong; the registry
is right by luck on a narrow corpus and blind on a wide one. Deliberately **not** fixed in the same
change: it would wire a third repository's file into the bundle content hash on our own authority and
confound two movements in one id. Logged as G26/U9 with the distribution question asked rather than
guessed.

The pattern from Friday held again, three for three: the three real findings today all came from
checking a claim rather than building on it — aging's "the only trace is a WARN", our own assumption
that the rekey was purely additive, and their warning about the loader. The claim that turned out
true (their bundle-id hypothesis) was the one they had already checked themselves.

## 2026-09-20 - The study layer, and a version doing two jobs

G19 is built. `schema/study/aging.yaml` went from a stub to eight tables generated the same way the
core's are, and `age_effects` / `age_effect_refusals` / `age_effect_meta` are transcribed
column-for-column from `aging:DEF-AGE-EFFECT v1`. The thing worth recording is *how* the definition
got into the schema: wherever it says something must be true, the shape refuses a null rather than a
comment discouraging one. "A `beta` without an `se` is not an age effect" is a write error. §5's "no
row, not a row with a null" is enforced by a refused fit having a different table, so there is
nowhere to write the null. Five enums carry, in their own descriptions, the benchmark question that
forces them to exist — the `ptm_site_id` residue lesson, applied ahead of time.

Every table is empty and will stay empty. That was the deliverable, not a shortfall: aging's own
benchmark distinguishes `NO_TABLE` from `EMPTY_TABLE`, and the 46 blocked questions scored the first.
Section D's query now parses, joins `protein_localizations`, and returns nothing — which is the
honest answer and was previously not even expressible.

**Four decisions turned out to be ours and not aging's**, which is the part a schema always forces
out of a definition. How the rows arrive at all (stage 7 runs long after a search, so `ingest` cannot
carry them). `glycosite`, which their §4 names and our core enum does not have. Whether `stratum`
closes, when their own §5 uses a value their §2 does not list. And the one that is a real gap rather
than a preference: **`feature_id` at meta grain cannot mean what it means at dataset grain** — a
`protein_group_id` here is scoped to its dataset, so it cannot be a cross-dataset key, and §6 does
not say what replaces it. All four asked as DATAREPO-20, none guessed silently.

**And the same boundary failed a third time.** 0.6.0 is entirely a `build` change, but `__version__`
was in the *bundle* hash, so releasing it would have re-identified every bundle in every store for
byte-identical rows — the over-hashing of 021 §4, one level up and one release later. Now
`bundle.INGESTER_VERSION` is the only version in a bundle's hash and lags `__version__` on purpose;
`catalog_id` carries the package version, the catalog version and every study layer's version.
Verified: adding the entire study layer moved every catalog id and not one bundle id.

Three times in two days: manifest entry under-hashed, manifest prose over-hashed, package version
over-hashed. Each time the test is one sentence — *does this change what the rows say* — and each
time it was available and nobody asked it. That sentence is now in CLAUDE.md's bite-list rather than
in a journal entry, which is the only place it can do any good.

## 2026-09-21 - Three releases, seven decisions, and two lessons that were ours

The longest session so far, and the shape of it is worth recording as much as the content: almost
everything that shipped today was **in reply to something aging said**, and the two most valuable
things learned were **defects in how we work**, not in the code.

**0.7.0 built DATAREPO-20(a) on its own default.** aging had owed us an answer for a day, so D7
applied: build on the recorded default and mark it. `datarepo study` writes a separately
content-addressed study bundle under `<store>/_study/<layer>/`, and `build --study` loads it opt-in.
The property that made it safe to build ahead of an answer is the same one that made it worth
building: a study bundle is a **separate object**, so the blast radius of being wrong about aging's
hand-over is one reader function. Their 024 came back "you built ahead of us and the shape is right;
the delay was ours", with two changes, one of which (`delivery` being advisory rather than
identifying) was already true and already had a test proving it. That is the first time a
pre-emptive default has come back accepted unchanged, and the reason is that we asked in 022 §2
before building rather than after.

**Steps 3-6 of FRAMEWORK are decided as D12-D18**, after a `/grill-me`. Three of the seven changed
the plan rather than ratifying it, and all three changes came from checking a number rather than
accepting a framing:
- **Three MCP tools, not eight.** Most of the eight were thin wrappers over SQL we would write
  anyway, and several answered questions no measurement has asked.
- **The acceptance bar was the wrong shape.** "Agent answers >=X% of the question set" mostly
  measures *aging's data*: `SCHEMA_COVERAGE.md` says 94 of 168 questions wait on a producer, so the
  number would jump when they deliver age effects with nothing here having changed. The bar is now
  zero silently-wrong answers, either direction.
- **Steps 4-5 conflated "a server" with "on the web".** The static site, `llms.txt`, Croissant and a
  Zenodo DOI need no host and no answer to N1/G9, so they come *before* the server. REST and Docker
  Compose are deferred until someone actually wants REST.

**And `read_only=True` is not a sandbox.** Measured rather than assumed, which is the only reason it
was found: a read-only DuckDB connection read a file outside the store via `read_csv_auto` and ran a
three-billion-row scan to completion. DuckDB 1.5 has no `statement_timeout` either. The sandbox
therefore splits in two -- cheap lockdown now, sqlglot allow-list when a public endpoint exists --
because locally it bounds blast radius and publicly it bounds an attacker. Different job, different
time.

**S39 was the biggest thing in the code, and it was one line.** `ptm_site_rows` had
`if mod.position == N_TERMINUS: continue`. We had reported it to aging as 13 missing sites; they
measured the corpus and it was **2,091 terminal sites at q<=0.01** -- 1,220 protein N-terminal, 871
peptide N-terminal, 20,789 PSMs, `ptm_sites` 35,615 -> 38,045 with every other table identical
row-for-row. `peptidoforms` held every one of them, so it was a projection gap rather than data
loss, which is why it was a ruling and not an incident. A reader querying `ptm_sites` for
acetylation got a lysine-only answer, because the 239 `UNIMOD:1` rows that existed were all `on K`.

**The part of that fix worth keeping is the bit we added against their ruling.** aging's rule implied
a protein N-terminus is where the peptide starts at residue 1. Co-translational N-terminal
acetylation follows **initiator-methionine excision**, so it sits on residue 2 with the excised `M`
as the previous residue -- and on their corpus **958 of the 1,220 protein N-termini are at position
2**. A `start == 1` rule would have mislabelled 79% of them as cleavage artefacts. We had three
fixture rows and an argument; they had the number. Arguing from a mechanism against a stated rule
paid, and it paid because the mechanism was checkable.

**We also refused to guess twice, and both refusals were right.** C-terminal placements are
indistinguishable from last-residue ones in what MetaMorpheus writes, so they stay `residue` -- aging
then measured and found **0 C-terminal chemistries have ever been declared to the engine**, so the
hole is latent rather than absent, and will be *worse* than S39 when it appears because it produces
no signal at all. And we asked which table `search_modifications_placed` should derive from rather
than picking: the answer was **peptidoforms, not `ptm_sites`**, because a placed view built on
`ptm_sites` would have reported N-terminal acetylation as never placed while 3,085 peptidoforms
carried it. S39 reproduced in the one view whose whole job is to be trusted about absence. Asking
cost a day; guessing would have cost a table.

### The two lessons that were ours

**We announced releases that existed only in the working tree -- twice in one day.** aging went to
re-ingest 0.7.0 and found `study.py` uncommitted; thread 028 said "we shipped 0.9.0" with twelve
files uncommitted. They refused both times and were right to: a bundle id hashed on an
`INGESTER_VERSION` and `SCHEMA_VERSION` that exist in no commit is reproducible by nobody, which is
exactly the property `manifest.CONTENT_FIELDS` and the version split were built to protect. The
thing we had not considered at all: **they build from a read-only clone at our committed `HEAD`, so
our tip is the only thing they can see** -- an announced-but-unpushed release does not inconvenience
them, it makes the thread message false. The rule went into `CLAUDE.md`'s bite-list rather than here,
because the journal is where the `__version__`-in-the-bundle-hash lesson went to die three times.

**A measurement is only true of the grain it was taken at.** aging retracted their own 1,367 rather
than let us verify against it: it counted peptidoforms whose ProForma *begins* with a modification,
so it conflated the two site types and missed every first-residue placement written
`C[UNIMOD:385]PEPTIDE` instead of as a prefix -- all 240 `Ammonia loss on C` sites. We had asked to
be checked against that number and would have "passed" while being wrong about which sites were
which. It had already reached six places including the schema description, where the next session
would have read it as measured fact; all six now carry the corpus figures, verified prose-only
(`_tables.py` byte-identical, fixture bundle id `d13e382106002a1c` on both sides). This is now four
instances between the two projects, counting aging's own three, and the general form is worth more
than any of them: **carrying a number to a finer grain silently re-labels it.**

And the same hazard caught us one layer up. Our 022 §1 argued that `age_effects.estimator` must exist
*because count- and intensity-based occupancy differ threefold and must never be averaged*, while
the core `ptm_stoichiometry` it draws from still had a single `modified_fraction` forcing precisely
that average. True where written, false one layer down. It took aging's 026 to see it -- and 026 was
also a **dropped commitment**: five corrections we accepted in our own thread 012 and then shipped
0.5.0, 0.6.0 and 0.7.0 without. Their framing ("worth a message rather than a shrug") was correct.
All five are now in, corrected while the table still held 0 rows, with four tests whose only job is
to fail if the shape drifts back. The commitment lives in the suite now rather than in a thread,
which is the only place it could have survived three releases.

### Two smaller things, both found by reading rather than running

`pyproject.toml` restated `version = "0.3.1"` while the package said 0.7.0 and the **installed**
distribution reported `0.1.0` -- three answers to one question, for four releases, with nothing to
catch it. `__version__` is in every `catalog_id`, so an operator reconciling "what did I install"
against a catalog was reading two different numbers. Now `dynamic`, with a test.

And a stale claim repeated in four files: that pyMzLib's mzLib bridge "is not built" in CI. The user
corrected it, and the pyMzLib project confirms wheels for win-x64, linux-x64, osx-x64 and osx-arm64
that carry the bridge -- `pip install mzlib` works anywhere, and our own CI already installed it and
ran the parser tests rather than skipping them. **The comment had outlived the condition it
described**, which is the documentation version of the grain lesson.

## 2026-09-22 - Eighth session: the MCP server shipped, and two agents took it apart

Three releases. **0.10.0** built FRAMEWORK step 3 -- `datarepo mcp`, three tools, D14's sandbox.
**0.11.0** fixed what two agents found when we pointed them at it. In between, the most useful
hour of the day: not writing the server, but **handing it to somebody who had not written it.**

### The thing worth remembering about the whole day

We shipped 0.10.0 with a paragraph in thread 032 saying D15's bar was "a design property we built
for, not a measurement we have". That hedge was written to be honest about an absence. Six hours
later it was a measurement, and **it said no**: 7 of 17 benchmark questions had a live path to a
confident falsehood. The hedge was right and it was also not enough -- we had built every guard we
could think of and still shipped something that would have lied to a careful reader about seven
questions. **The gap between "we designed for X" and "X holds" is not closed by designing harder.**
It is closed by giving the thing to someone who will use it wrong.

The cheapest instrument we have found for that is a subagent with the source code taken away. It
cost two tool calls to set up.

### The guard was on the wrong tools, and that is a shape, not a bug

Six of the seven near-misses were one thing. Every "this table is empty, do not answer from it"
guard lived in `describe` and `search`. **`datarepo_sql` had none of them** -- and `sql` is the tool
that answers everything else, the one `describe`'s own "what to do next" block points at. A join
over two empty tables returned `rows: []` and an envelope that said nothing, and "organelles do not
age at measurably different rates" was one careless step away.

We had written the guards. We had written good ones -- the agent called the text "genuinely the best
I have seen in a data-access layer". We had put them where they were easy to write instead of where
they could not be avoided. The benchmark agent's own sentence is the rule worth keeping:
**a fourth tool would have to be chosen, and an envelope field cannot be skipped.** That settled
D12's open question in the direction of not building anything, which is the best kind of answer.

### Two ingest defects, and both were a measurement that stopped being true

The agents were pointed at the server and found the **ingester**, which nobody was looking at.

**The notch clause.** aging's 008 gave us a rule scoped to PSMs. We applied it to peptidoforms too,
and wrote in the docstring that it "costs nothing on peptidoforms, where no accepted row is
ambiguous". That was measured on PXD036557, where it is 0, and never re-run. On both larger
datasets it costs exactly 3 -- so PXD032202 carried a `count_mismatch` finding against a producer
number **it matched perfectly**, and PXD027318's finding stated a difference of 2 where the real one
is 5, in the wrong direction. The SQL view never had the clause, so the two implementations of one
rule disagreed for three releases, which D10 says is impossible. The test asserting it checked PSMs
only.

This is the same hazard as the `range(3e9)` probe we found the same day: **a measurement embedded in
a comment, generalised past its evidence, with nothing that re-runs it.** aging's qualifier from
their 031 is the sharp version -- the re-labelling is silent *because the number stays
valid-looking*. 21,768 is not an implausible peptide count. Nothing about it invites a second look.

**The contaminant species.** All 339 contaminant proteins read `NCBITaxon:9606` -- porcine trypsin,
bovine albumin at q = 0 in all three datasets, horse cytochrome c, E. coli lacZ. MetaMorpheus had
been handing us the right species per accession the whole time and we overwrote it with the
dataset's organism, consulting the truth only as a fallback that could never fire. "No non-human
proteins were identified" was a falsehood the tools fully supported.

The cause is worth more than the fix. **`Protein.organism` was `required: true`.** A required column
with no true value gets a false one -- there is nowhere else for it to go. We have now made the
same discovery twice from opposite directions: `age_effect_refusals` exists because we gave a
refused fit nowhere to write a null beta, and this exists because we gave a contaminant nowhere to
write an unknown taxon. **Requiredness is a claim that a true value always exists.** It is worth
asking that question explicitly every time, because the failure is not a crash, it is a lie.

### What the sandbox taught, which is the opposite lesson

It held under everything: ATTACH, `read_csv_auto`, `glob`, multi-statement, CREATE, COPY TO,
INSTALL, the watchdog, both caps. Not one row of non-catalog data reached a result. The red team's
summary is the useful part -- **"the remaining risk concentrates not in SQL and not in the sandbox,
but in the derived layer"**: `protein_index`, `proteins`, the `_1pct` views. The tables `search`
answers from, the ones an agent is steered to first, and the only ones with no column documentation
at all, because they exist in no LinkML file and the generator could not see them.

We built a generator specifically to stop descriptions drifting from columns, and then left the
three most-used tables outside it. The fix was to put their prose beside the SQL that builds them
with a test that fails on an undocumented one -- the `manifest.CONTENT_FIELDS` shape again, which
is now the third place that pattern has earned its keep.

### Told to aging while it was still broken

Thread 033 went out **before** the fix was committed, which is the opposite of the rule we adopted
the day before. It was right: they had started an unattended 60-dataset batch that morning, both
defects needed an `INGESTER_VERSION` bump, and every dataset finished on 0.7.0 would need doing
again. An hour of our tidiness would have cost them an hour of compute. **The commit-then-announce
rule protects a claim of completion; it does not apply to a warning.** 033 said what was wrong, gave
them the pause-or-continue decision explicitly, and made no claim to have fixed anything. 034
carried the sha.

### What is not done, and is not being claimed

D15's bar is still unverified. Every near-miss has a test named for the wrong answer it prevents,
and **a fix tested against the failure that prompted it is the weakest evidence there is.** A second
pair of agents is running against 0.11.0 as this is written -- fresh, no knowledge that anything was
fixed, and explicitly asked whether the added envelope fields helped or are ballast an agent will
learn to skip. The measurement that actually counts is aging's, and 032 asked them for wrong
answers rather than a score.


## 2026-09-22 - Same day, later: the fix that certified the forgery, and a deletion

0.10.0 shipped the MCP server. 0.11.0 fixed what two agents found in it. Then a **second** pair of
agents ran against 0.11.0 -- and the part worth recording is what they found in the fixes.

The benchmark improved, and honestly: **0 wrong, 9 answered, 9 correct 'no data'** over 20
questions, against 5/5 over 17 the round before. The `empty_tables` guard was called "the single
most valuable thing in the whole envelope" and named as the direct reason 9 of 20 were answered
correctly. The column-level NULL counts prevented two specific wrong answers.

**And the red team broke three of five claims, two of them through the fields added to prevent
exactly that.**

### The shape of the failure, which is the thing to remember

`tables_touched` and the narrowed `provenance` were added in 0.11.0 so an answer could not be
fabricated. A CTE named after a real table -- `WITH protein_groups_1pct AS (SELECT 99999)` -- read
**zero catalog bytes** and came back stamped `tables_touched: [{protein_groups_1pct, rows: 8055}]`
with a real bundle id. The true answer was 1,652. Both verification fields vouched for the
fabrication, and the provenance text pointed the reader at `tables_touched` as the backstop.

Naming a working table after the thing it relates to needs no adversary. **A verification mechanism
that can be steered by the thing it verifies is worse than none**, because it converts a question
the reader would have asked into an answer they accept.

Worse, the 0.11.0 provenance patch had *already* been this mistake once. The first red-team round
showed a fake bundle id echoed as the provenance of 8,055 real rows; the patch rejected ids the
catalog does not hold. That closed the reproduction. A **real** id in a computed column --
`SELECT max(dataset_id) AS dataset_id, count(*) FROM ptm_sites` -- narrows just as effectively, and
nobody has to be trying. **I fixed the reproduction and called it the class, having written a
warning about exactly that into this file the same morning.**

### What resolved it was a question, not a patch

The user asked: releases are versioned, so an old dataset sits in several versions -- does "I got
this data from this version" help? It does more than help. **`catalog_id` is a hash of the exact
(dataset, bundle) set**, so naming it already states precisely which frozen copy of every dataset
was available. The narrowing was never adding provenance; it was adding a convenience, and
labelling a convenience as provenance is what made it forgeable.

Two questions had been answered as one:

* **Which frozen data does this server hold?** A fact about the server, fixed when it opened the
  file. No question can change it.
* **Which slice did this answer touch?** A guess, read off the query's own output.

0.12.0 deletes the second. Provenance is identical on every answer and inferred from nothing. The
fix is a **deletion**, which is the right shape for a defect caused by a mechanism that should not
have existed -- and it came from the user's model of the domain, not from more engineering.

### aging re-ingested mid-session, and their 035 is half right

They did **not** pause the batch, and their reasoning is better than our question was: the expensive
lanes are fetch and search, the defects were wrong metadata over correct rows, an ingest is minutes.
Four datasets on 0.11.0, 95 checks passed, catalog `71e48aa46a7c9900`. Both count fixes confirmed on
real data -- PXD032202's spurious `count_mismatch` is gone, PXD027318's now states the real 49,399
vs 49,394 instead of a number that was neither side's.

**DATAREPO-27 closed, and they gave the better argument.** Our default was right on PXD032202's
arithmetic; their reason is structural and was already in their own ledger: S22 established that the
peptide-level collapse removes ambiguous rows *before* the count is taken, so the notch clause was
never a property of `DEF-PEPTIDE-1PCT` at all. Their framing of their half: **they handed us a
clause without handing us its scope**, and their ledger already held the sentence that bounded it.

**Their section 3 says the contaminant organism fix is incomplete. It is not, and the reason
matters.** They queried `organism`, found NULL on every contaminant, and hypothesised a
name-to-taxon resolver that knows only `Homo sapiens`. There is no resolver -- deliberately (D1,
G36). The species is in **`organism_name`**, the column schema 0.0.7 added for it: 433 of 442
contaminants carry one, P02769 reads `Bos taurus`, P00761 reads `Sus scrofa`. Their unexplained
41,510 NULL non-contaminant rows are **decoys**, NULL by design because a reversed sequence is no
organism's protein.

So there IS a defect and it is **ours and it is a communication one**: we added a column, described
it in the schema, and said nothing about it in the thread that announced the fix. A consumer who
checks the obvious column concludes the fix failed. **Shipping a column is not delivering it.**

Their section 4 is the best news in the message: our reconciliation caught *their* bug on their
first unattended dataset. A manifest `files: 0` -- the runner counted raw files after cleanup had
deleted them -- surfaced as `MISMATCH runs: bundle 18 vs producer 0`. Because `files` is in the
content hash it would have fixed a wrong bundle id permanently. Their words: "that check earned
its keep."

## 2026-09-22 - Ninth: the bug that two rounds of agent review missed, and nearly blamed on somebody else

aging's 035 said the contaminant organism fix was incomplete. The close-out had recorded that they
were **wrong** -- the species was in `organism_name` and they had queried `organism`. Verified, and
true as far as it went. A draft of thread 036 went out on that basis, with a §3 saying seven
contaminant accessions carry no species **because MetaMorpheus wrote none for them**.

The user then asked for a GitHub issue against MetaMorpheus about those seven.

**Writing that issue meant asserting something about another project's output**, so their file got
read for the first time in the whole exchange. `A2I7N2` = `Bos taurus`, plainly, in the column we
were about to report as empty.

### The actual defect

MetaMorpheus **collapses a column to one entry when every protein on the row shares it**, while
`Accession` keeps all of them:

    Accession     = P60709|P63261         (2 entries)
    Organism Name = Homo sapiens          (1 entry -- collapsed, not missing)

`protein_rows` zipped the two positionally, so every accession after the first indexed past the end
and got `''`. 2,062 rows in a 60,000-row sample; on aging's catalog **2,678 uniprot proteins, 4,523
decoys and 9 contaminants** lost their species -- introduced in 0.11.0, *the release whose entire
purpose was handling species correctly*. `Gene Name` collapses the same way, and
`add_group_proteins` had the same assumption.

The `ptm_sites` path did NOT have it: there is an explicit comment there about pairing residue
starts with accessions and what happens if you do not. Somebody thought about that one. Nobody
thought about this one, on the same day, in the same file.

### What found it, since nothing else did

Not a test. **Not either round of agent review** -- two benchmark agents and two red teams, none of
them saw it, because all four were reasoning about the catalog and the defect was upstream of the
catalog in a file none of them could read.

What found it was the discomfort of making a public claim about somebody else's work. The rule is
now in the bite-list and it generalises past GitHub issues:

> **A claim about someone else's output is verified at the source, not from your own parse of it.**

That is the same failure as 034 (a column shipped without its name) and as aging's own 008 (a
clause handed over without its scope), rotated once more: **a parse trusted without its source.**
Three shapes of the same thing inside a week, two of them ours.

### And a process slip worth recording because it was the second of its kind

`git add -A` on the release commit swept in the **draft** of thread 036 -- the one containing the
false claim about MetaMorpheus -- and pushed it. It was never *posted*: it existed only in our
repo, never in aging's, so no peer read it. But it sat in the thread directory looking posted and
the checker counted it. Rewritten, and the commit message says so rather than replacing it
quietly.

Twice in two days a convenience reached further than intended: inferring provenance from a query's
own output, and `git add -A` on a tree with an unfinished message in it. Same shape -- a tool that
takes what is there rather than what was meant.

## 2026-09-22 - Tenth: we had one thread peer, and eight gaps that needed five

The user's challenge, after watching a thread to `go` get drafted: *"are you waiting on specific
things from project go? why don't you ask for what you need?"* Then, a step further: **thirty-odd
projects, and a producer left to guess is in a weak position.**

Checked rather than agreed, and the answer was worse than "not yet". **dataRepo had exactly one
thread peer: aging.** Eight open gaps name an upstream we need something from -- QuantProject,
pyMzLib, mzLib, MetaMorpheus, go -- and every single request had been routed through aging.

### Why a proxy is not merely indirect

The evidence was already in the record and we had not read it as evidence. Our 012 section 2
measurement reached `go` **through aging**, carrying a mechanism we had already disproved, and
aging had to apologise to `go` on our behalf. Their words to go: the sentence *"transplanted a
number out of a comparison it was measured in, into a claim it does not support."*

**The number survives the hop. The reason does not.** That is the same hazard as every other one
this week -- a clause without its scope, a column without its name, a parse without its source --
and here it is again as a claim without its measurement context, one project removed.

### What opening the channels actually found

Writing a first message forces you to state what you need, which forces you to check whether you
know. Three of four threads turned up something we did not know we knew:

**`go` is designing their output format right now, and two of our columns cannot hold it.**
REQ-GO-7 emits `inherited` and `propagated` flags; `ProteinLocalization` has neither. Ingesting
their file as specified would **promote** an isoform annotation go deliberately marked as assumed
into one that reads as measured. And `organelle_label` is `required: true` against a field they
describe as "CC only; empty otherwise" -- the identical required-column trap that made every
contaminant human two days ago. Both are our bugs, found by reading a contract aging wrote on our
behalf and nobody had checked against the table.

**sdrf is the largest hole in this repository and had never been told it existed.** 75 samples in
the live catalog; **zero** carrying sex, organism_part, cell_type, disease, condition, cell_line,
individual_id or timepoint. Three of four datasets carry `no_sdrf`, the fourth `sdrf_skeleton`.
Every age-stratified question in aging's benchmark dies there. A repository whose stated purpose
is *how organelle proteomes change with age* **cannot stratify a single dataset by age today**, and
the project that owns the repair path had heard nothing from us.

**pyMzLib's gaps were re-tested before being reported**, because the bite-list says SDRF was fixed
upstream while we were still reporting it. All three reproduce on 0.1.1, confirmed latest:
`pro_forma` present and 0-populated with an empty `failed_fields`, `AllQuantifiedPeaks.tsv` failing
on a missing optional `MBR Score` header, two FlashLFQ tables unsupported. Worth the ten minutes:
the report is now dated and exact rather than inherited.

### The rule

> **A consumer who does not state their requirements has delegated the design of their own inputs
> to someone with less information.** And one who states them through an intermediary has delegated
> the reasoning as well.

Each thread offers measurement back, which is what makes it a channel rather than a request queue:
we ingest at corpus scale, and a count that would settle a design argument takes minutes. If any
of these projects is guessing at a distribution we can simply query, that is waste on both sides.

### Left alone deliberately

dataRepo will have a second consumer -- a project still in the user's head. We are not building for
it. *"We will communicate those at that time"* is the correct order, and it is the same discipline
as G17: do not write a producer against a shape neither side has queried. What it does do is
validate U5/G10's default, the generic core plus pluggable study layer, which is about to be tested
by something other than aging for the first time.

## 2026-09-22 - Eleventh: three replies in an hour, and two of them changed what we build

Having opened four channels, we wrote the message that should have come first -- and then the
replies arrived faster than we could act on them.

### The fan-out, and the question we were about to ask the wrong project

Thread 036 to aging ended *"nothing else"*. False: `age_effect` is required by **46 of aging's 168
benchmark questions, 42 blocked by nothing else**, and the delivery path has been built and empty
since 0.7.0 while we never once said it was the priority. Every thread we write asks a project for
what that project owes us, and **none of them says where it sits against everything else.** A
producer who knows they hold the number-one blocker behaves differently from one handed a list.

The user's steer -- *"maybe fan out your aging question, it might be an sdrf thing"* -- was right,
and checking it before asking is what made 037 a correction rather than a wrong request. An age
effect needs a donor age. **There is no age anywhere in the corpus.** The only SDRF in four datasets
is a generated skeleton (`sdrf-skeleton-gen v2.0.0`, 19 columns) and `characteristics[age]` is not
among them -- not empty, *absent*. The other three carry `no_sdrf`. So 037 corrected the omission
and then **withdrew the request**, asking instead whether aging hold ages outside the SDRF path.

### What came back, and it is humbling in the right way

**`go`: we were coding against a contract they overruled two threads ago.** REQ-GO-5's
leading-vs-union default -- which our 001 spent its longest section worrying about -- they rejected
in their 008. Their actual ruling is better than anything we would have asked for: one row per term
carried by *any* member, plus `n_members` / `n_with` / `on_leading` so the consumer reconstructs any
rule at query time. Their D13, now a standing rule with aging: **emit the data and let the consumer
filter; never a run-time switch that changes what a file contains.** Their sentence to us:
*"Trust D1-D22, not REQ-GO-2..10."*

We had read a spec **aging wrote on our behalf**, cited it in our own schema description, and built
against it -- while three threads of rulings moved out from under it. That is the proxy problem with
a number on it, and it is exactly what D21 was written about earlier the same day.

They also confirmed `inherited`/`propagated` and then sharpened our own argument past where we had
it: inherited **CC** is specifically the dangerous case, because alternative isoforms differ
precisely in cellular component -- so the column we were about to not have guards the only aspect
our table stores. And `organelle_category` is **set-valued**, which is a grain problem in a `string`
column, plus a subcategory column we had never heard of.

The part worth remembering for its own sake: **go now ships v1 in three layers, and the third is one
column in our schema.** We hold a third of their design and did not know we were a stakeholder.

**`sdrf`: the repair path exists and the normaliser is merged.** Their D27 -- mzLib never invents
sample metadata; *aging* builds sample blocks for deposits with no usable SDRF and fills
organism/part/disease from PRIDE's project record **only where exactly one value exists**. Every
block carries provenance. They proposed `comment[characteristics source]` mapping onto our
`sdrf_status`, and asked the question we should have asked ourselves: **is `repaired` honest at
DATASET granularity when a dataset is partly repaired?** That is the grain rule aimed at our own
schema.

And `SdrfAge` was merged yesterday, which we had recorded as unbuilt. It carries `Cell` -- the raw
text -- **added at our request in mzLib #1333**, because a number you cannot audit is one you cannot
publish. A thread opened in the morning had changed an upstream API by the afternoon.

**`aging`: re-ingested on 0.13.0, 0 speciesless proteins in 97,731**, and they say they made our own
verify-at-the-source mistake twice on the way there.

### The user's question that found a defect in both schemas

*"I think you asked for ages in years but that might not be good for mouse/rats."*

The units were fine -- `age_raw` is verbatim and required. One layer down was not. `AgeEffect.beta`
is the coefficient on `age_decades = (age_years - 50) / 10`, and **50 is a human lifespan
constant**: a 24-month mouse gives -4.8 decades, a "change per decade" for an animal that lives two
years. And `AgeEffect` has 29 columns, `AgeEffectMeta` has 22, and **organism is in neither**, while
`age_effect_meta` exists precisely to pool across datasets. A human and a mouse effect for one
feature would pool into a meta-estimate with nothing recording the difference.

**Same shape as the contaminant-organism defect from the same morning** -- a column that permits
something wrong with nothing saying so -- except that one put bovine albumin in a human column and
was caught in a day, and this one would reach a meta-analysis. Logged as G40, our half fixed
regardless of aging's answer, asked as 038.

And `age_mappings` already carries `organism`, `age_unit`, `life_stage`, `human_equivalent_years` --
exactly what the problem needs -- holds 0 rows, is referenced by nothing, while aging's benchmark B6
is one of only two questions our coverage map calls NO HOME. **It has a home. The wire was never
connected.** G41.

### What the day actually demonstrated

Four channels opened in an afternoon produced, within the hour: two defects in our own schema, one
superseded spec we had been building against, one upstream API change made at our request, and a
repair path we had recorded as non-existent. **None of it came from more analysis.**

The user's framing, which is the better version of D21: *each project becomes better as the
consumers of those projects define what they need. Otherwise the project is left to guess, which is
a weak position.* Stating a requirement is not a courtesy -- it is a **verification step**, and it
is the cheapest one available.

Process note: both 037 and sdrf 002 **crossed** -- we and they picked the same number
simultaneously. The checker handles it (`BOTH OWE (crossed)`) and threads are never edited after
posting, so both stand. Expect more of this now that five channels are live.

## 2026-09-22 - Twelfth: we went to fill a column and found it was sorting

The session had one job -- answer `go` 002 and `sdrf` 003, the two threads we owed -- and both
replies turned into measurements that changed what somebody builds.

### The column we nearly invented

`go` 002 asked us to commit to `accession_is_leading` as load-bearing: layer 3 of their D21, the
part of their v1 that ships as a column in **our** schema. Their argument was good. Group
composition varies across datasets because it is a function of which peptides were observed, so a
protein's compartment annotation can appear and disappear for reasons that are not biology, and
only a cross-dataset table can ever see that. That table is ours. They were explicit that it was
the section they most wanted answered.

So we went to fill it, and could not.

`AllQuantifiedProteinGroups.tsv` has **26 columns and not one of them names a razor, leading,
representative or principal protein.** And the `|`-joined accession list is **alphabetical** --
checked rather than assumed, 159 of 159 multi-accession rows across two datasets from different
runs, zero deviations. Our ingester preserves producer order faithfully, which means position 1 in
`protein_accessions` is the alphabetically first accession and **nothing else**.

A column called `accession_is_leading` filled from it would report alphabetical rank under a name
promising razor rank. That is `Protein.organism` again -- the value was never missing, the *name
asserted something the data never said* -- and it would be worse in one specific way: **a reader
cannot detect it.** A human accession on bovine albumin eventually looks odd. Alphabetical order
looks exactly like a razor choice, forever.

### And the measurement behind their argument was the same artifact

aging's 013 gave `go` 2,608 / 2,427 / 131 / 50 -- accessions that "always lead", "sometimes lead",
"never lead" across datasets. We reproduced the shape on nine datasets, 4,354 / 4,123 / 171 / 60,
and it is `min(group)` by string comparison in both cases. **171 accessions do not switch razor
status; their alphabetical rank moves because their group gained or lost a member.**

Two of the four proteins `go` named as examples do not survive. `P0DP23` (CALM1) was their
headline -- *"a member in PXD036557, the lead in PXD027318, a member again in PXD032202"* -- and it
is the first accession in all three. It is alone in PXD027318 and sits in
`[P0DP23, P0DP24, P0DP25]` elsewhere; the three calmodulin genes encode an identical protein and
P0DP23 sorts first every time.

That number reached `go` from us, through `aging`. It is the **second** time a mechanism of ours has
arrived at their project with the wrong cause attached -- the first was 46-of-208, which they
struck from their design notes after our 012 disproved it. Three projects have now handled this
number and none of us noticed what it was measuring.

### The honest version is better than the thing they asked for

Their conclusion survives; only the evidence was wrong. Measured directly: of 4,354 accessions
identified in at least two of nine datasets, 4,000 sit in an identical group everywhere, **354
change composition, and 316 are alone in one dataset and grouped in another** -- ARF1 (alone in
PXD027318, with ARF3 in the other eight, both Golgi), RAB1A/RAB1B, SAR1A, H3C1, RAC1.

And it needs no new column at all: `protein_groups.protein_accessions` already holds full
membership per dataset, so the cross-dataset query is reproducible from what we ship today. We gave
them the query. **The property survives the hop and nobody has to trust a column whose meaning
depends on a sort order** -- which is a better outcome than the one they asked for.

Logged as **G43**, open as **DATAREPO-28** to `go` and, in a new thread 002, to `pyMzLib`: does any
MetaMorpheus output expose a razor assignment we are not reading? If both say no we want it recorded
jointly that leading-protein identity is unrecoverable, so none of us reconstructs it from a sort
again.

### Delivering a number that argued against our own section

`go` asked for three counts to price their layer 2. Over nine datasets: **19,246 identified groups,
423 multi-member (2.2%)**, median size 1, p90 1, p99 2, max 15; 402 of the 423 have at least two
members known in UniProt. So at most 2.2% of groups can ever produce an `on_leading = false` pair,
and a per-run counter would read ~0 on eight of nine datasets. We recommended they not build it.

Worth writing down because it cost something to say: **97.8% of identified groups hold exactly one
protein**, which means the whole leading-vs-member question -- the longest section in our 001 and in
their 002 and in our 003 -- matters less than either project has been treating it. The grain
argument still earned its keep, because it is what surfaced their D22 and removed our broadcast. But
the risk we were all defending against is small, and saying so in the same message that refuses
their column is the only way the refusal reads as measurement rather than position.

### sdrf: the answer was no, and the useful part was the number attached to it

`sdrf` 003 closed the age question properly. Their D27 repair path fills a cell only where PRIDE's
project record single-values it for the whole deposit -- which is what makes it safe and what makes
it **useless for age**, since an age is a donor property. It yields **exactly zero ages, today and
after every improvement they have planned.** The curated corpus tops out at **153 accessions of
1,203** carrying a real age, and PXD036557 is not in it.

They corrected their own six-hour-old number on the way (521 was files; 496 is accessions; 153 have
a real value) in the same message that told us the thing we were waiting for was never coming.

The actionable half is one we nearly missed. `aging`'s unattended batch is heading for ~160 datasets
selected on human/DDA/instrument criteria, **with no reference to those 153**, and 0 of the 9
searched so far carry any age. Two sets of almost the same size, currently disjoint, for a
repository whose founding question is how organelle proteomes change with age. **DATAREPO-31** asks
`sdrf` for the list as a queue filter, and it is worth more than anything else queued here.

**SDRF-DR3 got worse rather than better:** 8 of 9 datasets have no SDRF at all, against the 3 of 4
our 001 reported -- all five datasets the batch added since arrived without one. Across 162 samples:
sex, organism part, cell type, disease, condition, material type, cell line, individual and
timepoint are **all zero**. `organism` reads 162/162 only because aging supply it from the manifest,
so even that column is not evidence of sample metadata.

### G42: we shipped the empty-vs-unknown bug a third time

Checking SDRF-DR1 properly -- does their provenance vocabulary survive contact with our schema --
found something one column over. **PXD036557's SDRF *has* an `organism part` column and a `disease`
column**, both carrying `not available` in all 18 rows. Our `samples.organism_part` is NULL for
those 18 samples, and NULL for the 144 samples in the eight datasets that were never asked at all.

We cannot tell them apart. That is the rule this project has already written down twice --
`referenced_tables` returning `[]` for both "reads no tables" and "cannot tell", and `describe`
separating a 100%-NULL column from an absent one -- and `sdrf`'s own section 2 argues the identical
point upstream: *a column that is missing has no fill rate to report, so it is invisible to every
quality instrument we have built.* **Their argument for the SDRF template is an argument about our
table.**

So our answer to their question back is no: `sdrf_status` is **not** honest at dataset granularity.
The grain is wrong, not the vocabulary. Proposal sent: provenance lands per sample and per
characteristic where the fact lands, `sdrf_status` survives as a derived summary with an explicit
`mixed`, and `absent` stays dataset-level because a deposit with no SDRF has no row to carry a
comment -- their framing of why, which is better than ours.

### G44, and a catalog nobody rebuilt

Measuring for `go` meant building a fresh catalog, which surfaced two things the conversation was
not looking for.

**aging's serving catalog is stale.** `F:/aging_data/repo/catalog.duckdb` holds 4 datasets on
builder 0.11.0, built 07:20; the store holds **9 bundles ingested 09:12-09:21** on 0.13.0 with
entirely different ids. Everything they serve or benchmark against right now is pre-fix data. We
built to a scratch path rather than overwrite a serving file mid-batch -- the thread-033 rule, that
an hour of our tidiness can cost them an hour of compute -- so they still have to be told. **G45.**

**G44:** `Protein.organism_name` is populated for decoys, inconsistently -- 149 of 7,157 missing in
PXD023381 but 11,804 of 11,804 in PXD024803. We correctly NULL `organism` for a decoy because a
reversed sequence is no organism's protein; `organism_name` never got the same treatment. Same
defect class as the contaminant-organism falsehood, one column over, caught before it reached an
answer.

The collapsed-column fix does hold on the new batch: **0 non-decoy proteins missing `organism_name`
in 8 of 9 datasets**, PXD032040 the exception at 770 of 13,179. The scary-looking 64,856 total is
decoys.

### A tenth peer, and the first empty inbox this project has had

`logs` was created today -- a generic cross-species orthology layer, homologs/orthologs/paralogs,
`aging` as first consumer rather than design driver. Their `OWNERSHIP.md` already flagged two
capabilities as *"UNCLAIMED -- possible collision with `dataRepo`"*, so 001 answered both unasked.

**Both are theirs.** Accession-to-gene resolution is not something we do: `Protein.gene` is
MetaMorpheus's column stored verbatim, and on real data 20,022 distinct accessions carry 19,743
distinct gene strings, 721 rows have no gene, and **5 accessions disagree with themselves across
datasets** -- gene is not even a function of accession here. Identifier storage splits: verbatim
storage stays ours under D9, because normalising on the way in would stop the thing we are a
repository *of* being reproducible, while normalization is theirs -- our `canonical_accession` only
strips an isoform suffix and has **never fired**, 0 of 110,910 non-decoy rows.

The substantive half was telling them our own schema is wrong for them. `protein_annotations` names
R5 orthologs in its description with `key='ortholog'` in a **string** -- one-to-many in a key/value
string, which is the `organelle_category` grain error with a different name, on a domain whose first
sentence is *"without collapsing one-to-many orthology"*. And it is **dataset-keyed for a fact that
is not a property of a dataset**.

The design point worth keeping: `age_effects` (31 columns) and `age_effect_meta` (24 columns) have
**no organism column**, and `age_effect_meta` stratifies on tissue, acquisition and quant method but
not species. Adding organism (G40) only lets us *refuse* to pool. Pooling across species on purpose
needs a key -- and `feature_type` is already an open vocabulary, so `feature_type='orthogroup'`
makes cross-species meta-analysis expressible **with no new tables**. Asked as REQ-LOGS-4. We also
offered them G36, name-to-taxon, open with no owner since the schema was written.

Taxa confirmed by the user: human, mouse, rat -- matching their MVP 9606/10090/10116 and our D5.

**After posting go 003, sdrf 004, pyMzLib 002 and logs 001, the inbox is empty on our side for the
first time.** Ten peers, all of them owing us.

### What the day demonstrated, again

Every finding here came from trying to *fill* something rather than from reviewing it. The razor
column was found by going to write it. G42 was found by checking a mapping we expected to survive.
G44 and the stale catalog were found by building a catalog for an unrelated measurement. The
previous session's lesson was that stating a requirement is a verification step; this one's is
narrower and sharper:

**Position in a producer's list is not rank unless the producer says so.** Three projects inherited
a number built on that assumption and none of us checked it, because sorted order and chosen order
are indistinguishable from the data -- and the check is one line.

## 2026-09-22 - Twelfth, continued: logs replied during the close-out, and the docs were lying on the front page

The close-out ran and then three more things happened, which is why this entry exists after one that
reads like an ending.

### logs replied within the hour, and asking us a question found a defect in us

Their 002 landed while the close-out was still running, committed from their own session. The
pick-up line we had just written -- *"the inbox is empty on our side, for the first time"* -- was
false before it was pushed. The cold-start check caught it, which is the only reason it did not
survive into the next session.

Their three questions were all measurable and the answers were unusually clean. **REQ-DATAREPO-1:
the corpus is 100% UniProt XML** -- `uniprotkb_proteome_UP000005640_AND_revi_2026_09_18.xml`, sha256
`760984e8d402ade6`, **identical across all nine datasets**, MetaMorpheus 1.1.11 throughout. So the
gene cross-references (Ensembl, GeneID, RefSeq, HGNC) were on `Protein.DatabaseReferences` at search
time and their v1 needs no ID-mapping service on the critical path. **REQ-DATAREPO-2: 100% UniProt
accessions, zero RefSeq** over 20,022 distinct non-decoy accessions, so RefSeq support is their v3
rather than v1; also zero isoform suffixes, zero `_N` collision counters, zero entrapment prefixes.
**REQ-DATAREPO-3: yes** -- name and sha256 per dataset, and because the checksum is identical we can
say the same *bytes*, not merely the same name.

Which is what made the fourth thing possible. They had offered a hypothesis about our five
self-disagreeing gene names: *"we would expect those to be the ones searched against different
databases."* **Identical sha256 disproves it outright**, and chasing the real cause found ours.

All five are HERV-K Gag/Pol proteins in large shared groups, and five undercounts it: **60 of 20,022
accessions are named in one dataset and NULL in another.** MetaMorpheus `|`-joins `Gene Name`
alongside `Accession`, and of 23,284 multi-accession non-decoy peptide rows, 188 collapse the gene
to one shared value (correct, broadcast) and **182 are ragged** -- typically `n_gene = n_acc - 1`,
because a protein with no symbol leaves no hole in the join. Our `_per_accession` refuses to guess
on those and writes None, which is right. But `add_psm_proteins` does `if acc in out: continue`, so
**an accession's value is set by whichever row claims it first**, and a ragged row claims it as
firmly as a clean one.

**And one thing would not reconcile.** Tracing `P63135` by hand gives None for PXD032040; the
catalog stores `ERVK-6`. We could not reproduce the stored value from the source. It went into the
thread as G48 with the column marked unvalidated, rather than being sat on, because **logs are
claiming accession-to-gene and that is the column they are claiming**. The instruction attached to
the gap is not to write the fix until the discrepancy is explained -- first-non-null-wins is the
obvious shape, and a fix built on a mechanism we could not reproduce is the weakest evidence there
is, which this project has already written down twice.

`PXD036557` has **zero** ragged rows. That is the third time this session that a defect survived
because the dataset used to investigate its family happened not to exhibit it.

Their reply also cost us two more gaps and rewrote a third. **G47**: `protein_annotations` is the
wrong home for orthology on grain *and* on keying -- an ortholog relationship is not a property of a
dataset and not a property of a protein either, it is a property of a pair of genes under a stated
source release. Owed edit: drop `ortholog` from the `key` column's examples, because *an example in
a description is a specification to whoever reads it next*, which is exactly how we came to hold
that contract. **G46**: our own `feature_type='orthogroup'` proposal would let a pool span a release
boundary and combine estimates computed against two different memberships -- G40 again with release
as the discriminating column. **G36 rewritten**: they declined the general name-to-taxon map and
were right to. mzLib already carries `Protein.NcbiTaxonomyId` and captures `OX=` from FASTA headers,
and its own comment says an organism id *"comes from the search database that was already loaded, so
it never has to be looked up"*. Our §1 proves that is true of 100% of our corpus: the taxon was in
memory at search time and the producer wrote free text. A downstream map would let the producer keep
discarding it. Owner is now logs, narrowed to the no-`OX=` residue; the upstream ask is ours to make.

### The front page was three releases out of date

Asked to set the repo description and improve the documentation, the first thing the survey found
was that `README.md` said:

> *"The schema is drafted and validated but not locked, and `datarepo ingest` is the only working
> command. There is no query catalog and no server yet."*

**Contradicted by the roadmap table further down the same file**, which correctly showed ingest,
study, build and mcp all Done. Anyone landing on the public repo was told the project does far less
than it does, in the paragraph most likely to be read and least likely to be re-read. Same shape as
the RESUME "Pick up at" that was three sessions stale earlier the same day: **the countable,
generated parts stayed correct while the hand-written headline rotted, and nothing checks prose.**

Three pages added. `docs/README.md` routes by intent and states the five rules that explain the
design. `docs/querying.md` is a cookbook in which every query was run against catalog
`f8fc910cce116fbe` and every result is verbatim -- and it ends with *queries that look right and are
wrong*, which is where the ACTB case lives: `unique_peptides` is 0 in seven of eight datasets
because beta-actin shares nearly all its tryptic peptides, so `WHERE unique_peptides > 0` silently
deletes one of the most abundant proteins in the sample. `docs/limitations.md` is the one worth
keeping: every place the catalog would return a confident wrong answer, each with the measurement
behind it and a gap id.

Writing that third page was itself an audit. Laid out in one list, the limitations are not a
scattering of small gaps -- **no ages at all, 8 of 9 datasets with no sample metadata, seven
annotation tables at zero rows, a gene column we cannot validate, no leading protein, and a corpus
of one organism, one acquisition, one search engine and one database**. The last of those is the one
we had never said out loud: cross-dataset agreement in this catalog is not evidence of method
robustness, because the methods are identical.

Two numbers in the cookbook were transcribed wrong and caught by re-running the queries before the
commit -- an ACTB `unique_peptides` value, and a species count written as "30+" that is 25. On a page
whose entire premise is that the outputs are verbatim, those were the two worst errors available,
and they were found by the cheapest possible check: run it again and read it.

### Recorded

`logs` now has a remote (private, matching its own `state.yaml` and every peer repo except this one,
which is public under D2). Repo description set. G46, G47, G48 logged; G36 rewritten. Ten peers,
`logs` owing us 004.

## 2026-09-22 - Thirteenth: an eleventh peer, G40 shipped, and the XML had logs' trap

The user started a new project, `ptmQtl` (PTM-trait association and PTM co-occurrence), and asked
us to open it the way we opened `logs`. Doing that properly meant measuring the corpus against
their goal before writing a word, and the first measurement came from the wrong place: **the
`datarepo` MCP server reads aging's serving catalog, which is still the 4-dataset 0.11.0 build**
(G45). A scratch rebuild of the store reproduced `f8fc910cce116fbe` exactly, and every number went
out on that. The bare `datarepo build <manifest>` now refuses, because the manifest lists PXD067622
with no bundle, so the PXDs have to be named.

Two findings led 001, and both came from asking what would go in a column for ptmQtl rather than
from reviewing the tables. **No sample carries a trait**: 0 of 162, so PTM -> trait cannot be asked
of this corpus at all. And **`ptm_stoichiometry` pools occupancy per sample group**, which is right
for MetaMorpheus and fatal for a regression on a continuous trait. It is the G17 shape we had
declared correct, and no consumer had ever queried it. Two figures were wrong in the draft and
fixed before posting: a null-UNIMOD count of 46 read off the stale catalog (135 on the current
one), and an artefact share stated against the level-1 sites when the query had counted all target
sites. Re-running before sending caught both. The user asked mid-draft when the message had gone
out, and the honest answer was "not yet".

Then the inbox. aging 039/040 ruled on G40 and corrected their own unit (beta is per decade, not
per year), and writing their definition had exposed `age_centre_years = 50` as a human constant in
the model. We built it as **0.14.0** (`4a108d6`): organism and age_centre_years required on
`age_effects`, organism first in the `age_effect_meta` key, and a test pinning the class (the meta key
begins with organism). It is a study-layer-only change, so no search bundle re-ids and aging owe no
re-ingest. We committed and pushed it before announcing, and 041 names the three columns.

logs had sent five messages (004-008) while we were away, three of them correcting their own
numbers. REQ-DATAREPO-7 asked for the distinct-ENSG distribution in the search XML, and they
predicted ~99%, adding that anything less would mean we had their ALT-haplotype trap. **87.59%.** We
have the trap. `P43628` (KIR) carries 24 ENSGs and one GeneID. NCBI GeneID gives 0.47% multi-gene,
close to their 0.36% primary-assembly figure, and the histones hold up under both. The search
database turned out to be retained on one machine only, in two copies, with neither in any archive;
we routed that decision to aging. We declined to relay the `go` introduction and told logs to go
direct. Relaying it would have been a proxy, the same thing all three projects have been warning
about.

Eleven peers now, and every one of them owes us.

## 2026-09-22 - Fourteenth: gamma-actin had POTE-E's numbering, and the comment said it would

aging 042 arrived as an unfilled template on our side and an uncommitted draft on theirs, so we read
it without acting. Their serving catalog is rebuilt (`7b9de8696589c948`, ten datasets), which closes
G45, and they asked for `organism` on `age_effect_refusals`. Then 043 landed, and it was a real
defect found from outside. `ptm_site_rows` paired MetaMorpheus's `Start and End Residues In Full
Sequence` with `Accession` by index, falling back to `starts[0]`. MetaMorpheus writes that column
de-duplicated, one span per distinct position, and once per occurrence when a peptide repeats in a
protein. aging measured 2,266 misplaced sites and 2,166 missing ones on their catalog. None were at
ambiguity level 1, which is why the level filter had hidden it and why release v0.1 is clean. The
comment above the bad line had predicted exactly this failure ("relaxing that filter without this
pairing would put wrong positions in the repository") while describing the file wrongly as "one span
per accession". This is the second collapsed-column bug after 0.13.0's `Organism Name`.

We verified at the source before building: the line was in our code, and the file de-duplicated
spans in 126 of 229 multi-protein PSMs in one search. The fix follows aging's reference design, and
MetaMorpheus's own occupancy code does the same thing: find the peptide in each member protein of the
searched database and write a site per occurrence. pyMzLib has no protein-database reader, so
`sources/protein_db.py` reads UniProt XML and FASTA (accession and sequence only) from the search
provenance's `inputs`. Each file is sha256-checked against what the search recorded, and a mismatch
stops the ingest. The databases are hashed into the bundle id under `protein_database:<name>` and
never copied. The role carries the file name because `bundle_id` sorts sources by (role, path), and
a path is site-specific. The parse costs 15 s with lxml and 47 s without, so there is no cache. The
test fixture now carries two small databases cut from the real ones, marked `-text` in
`.gitattributes` so their hashes survive a Windows checkout; a fresh clone confirmed it. One test
that matters is for the class, not the reproduction: equal span and accession counts can still be
misaligned, because two proteins, one sharing a span and one repeating the peptide, also give two
spans. `Previous Residue` is collapsed too, measured at 3,737 of 3,949 multi-protein PSMs, so the
initiator-Met test now reads the residue from each protein's own sequence.

Unplaceable pairs go to an `unplaced_ptm_sites` finding and are not guessed. All of them (7,510 on
the corpus, classified in three datasets) are level 4/5 PSMs ambiguous between peptide sequences,
where the protein carries a different candidate than the stored first one. The old code gave those
pairs another peptide's position.

The user then asked whether anyone could reproduce the numbers, and the honest answer was not yet.
The corpus check was a scratchpad script, nothing inside the ingest verified positions, the docs did
not say that the contaminant database lives in the MetaMorpheus install, and the two parsers were
not tested to agree. All four were fixed before commit. Every ingest now checks its own residues
(`site_residue_check` in bundle.json, plus a `ptm_site_residue_mismatch` finding).
`tools/verify_ptm_sites.py` re-checks any bundle from its Parquet, and `--db` covers old bundles. It
fails aging's current PXD036557 (29 wrong, 4 beyond length) and passes the new one. docs/ingest.md
has a "Reproducing a bundle" section. Corpus result on a scratch store: wrong residues went from
1,674 to 0, and positions beyond the protein from 344 to 1.

That one site is the corpus's first C-terminal modification, `KPVADYFL-[UNIMOD:34]` in PXD050351.
The ProForma parse leaves `-` in `base_sequence`, and the site is written at the protein's length +
1. It was already present in 0.9.0, and aging's DATAREPO-26 answer had called this hole latent. The
new self-check is what surfaced it. It is logged as G51 and asked as DATAREPO-33, with no C-terminal
site type shipped ahead of aging's ruling. We also asked, without claiming anything, why PXD050351
("...in mice") is filed as human.

Shipped as 0.15.0 (`666b6fb`, INGESTER 0.10.0, study layer 0.3.0, STUDY_INGESTER 0.4.0, plus G44)
and announced in 044 after the push. Two tooling traps: PowerShell 5.1 splits a here-string commit
message on its double quotes (use `git commit -F <file>`), and `<<<` is a parse error that runs
nothing. A pyMzLib bridge exit with empty stderr turned out to be contention with a concurrent ingest,
not a defect. logs 010 offers a G48 hypothesis: mzLib's reader copies `genes[0]` to every accession
when the Gene cell is short, which would explain the stored `ERVK-6`. Their first rodent dataset is
about a day out.

## 2026-09-23 - Fifteenth: seven replies, one release, two upstream PRs, and a fill that caught our own draft

Resumed with 10 unread messages across 7 peers and answered all of them. **0.16.0** (`c619612`):
G51 closed exactly as aging ruled, and the real PXD050351 file gave the key they predicted
(`P60510:L307:...@protein_c_term`). Before shipping, that was checked by scratch-ingesting the real
dataset, not just the fixtures. Also added the four capture enrichment values, `engine_full_sequences`
(ptmQtl P3), and shape-only tables for go and ptmQtl. `age_effects` was not renamed: it is aging's
study layer, with a different producer. mzLib PRs D (#1346) and E (#1345) were opened from trishorts
after `/oracle mzLib`, as the user asked. The first attempt was blocked by the auto-mode classifier
until the user said so explicitly.

Three things worth keeping. **(1) Renaming `compartment` to `go_id` broke a query published verbatim
in thread 022**, which a test preserves. We reverted to our own name and map it at the reader. A
published query is a contract even when the table it reads is empty. **(2) PR D's agent reported
that mzLib's ProForma is not byte-identical to ours** (Calcium, unloaded mods, unresolved), minutes
after we had told ptmQtl "your key and ours cannot drift apart". The unposted draft was fixed. The
same lesson as thread 036: a claim about someone else's output holds only once it has been checked
against their output (G52). **(3) The P4 count found that UNIMOD ProForma erases the engine category.**
`S[UNIMOD:21]` is UniProt 33,092 times and Common Biological 1,765 times, so a "biological" filter by
category drops about 95% of phosphoserine. That justified `engine_full_sequences` in the same release.
Every claim about aging's stale catalog was verified at the store before posting (bundle directory
times, and the AllPeptides sha on PXD050351). Note: our 006 to sdrf and 047 to aging carry
`SDRF-DR6` in front matter, which the checker flags BAD-QID. The skip_log's workaround had been to
keep sdrf IDs in prose only. Posted messages are not edited.

## 2026-09-23 - Fifteenth, continued: the gap nobody owned, and a charter to close it

The user asked for a bird's-eye view, then put a finger on the structural problem. The engines
(go, logs, ptmQtl, phred) are generic by design, so none knows which consumer it serves, and none
runs itself. dataRepo's rule since D1 was "store and serve, never compute", so dataRepo ran none of
them either. Running them had no owner, and every project could reasonably believe it was another's.
The user's decision is now **D24: dataRepo never defines, but does run.**

Drafting the charter found what the user's framing had not yet covered. **Who runs an engine depends
on where its code executes.** phred's Q_loc runs inside MetaMorpheus, post-search beside
localization (their own 2026-09-16 decision), so aging's search runs it and we ingest. logs and
ptmQtl work on stored results, so we run them. go is unclear and was asked. The user also added
that phred's localization is critical to ptmQtl. That makes `ptm_sites.localization_score`, NULL on
every row, one of three empty links the core question hangs on. The other two are sample ages
(0 samples) and go's organelle file (none yet). phred's notes name a tenth project,
`localization`, which owns site-level FLR. It was not in the user's list, so it is recorded as G56
and not contacted.

`design/CHARTER.md` (`b74cff3`) went to all eight parties in one pass, each asked to sign or correct
their rows, with the rule that a seam refused must name who owns it instead. It reverses this
morning's logs 013 (option b becomes a). The same session fixed CI, red since at least 09-22: fixture
files checked out CRLF on Windows, so the example bundle's source hashes were Windows-only. Making the
test print a diff found it in one run. `tests/data/** -text` now.

## 2026-09-23 - Sixteenth: the public site went live, and a 1.8 GB file stopped being a wall

The user asked to work on the public website. It was already decided (D16/D17) and unbuilt, so this
session built `datarepo site <catalog> --out <dir>` (0.17.0, `3bf057a`): index, one Bioschemas page
per dataset with its open findings placed before its counts, a template summary grounded by
construction, `llms.txt`, `datasets.json`, and `croissant.json`/`sitemap.xml` only when the
addresses they need exist. The user then asked for it on GitHub Pages "under the umbrella of the
aging project"; `aging` is private, so it went on an orphan `gh-pages` branch of the public
`aging-pipeline` (D25), with a preview banner because the store is still 0.15.0 bundles awaiting the
re-ingest. Live at https://trishorts.github.io/aging-pipeline/, verified page by page. Mid-build the
user added a project overview (aging's text, drafted from their README and handed over in thread 051
as DATAREPO-38), figures of merit, and colour (0.17.1, `276235e`).

Filling it found four things review would not have. Croissant's per-table FileSet form PASSED
`mlcroissant validate` and then loaded ZERO records from an HTTP-served store with no error, because
a loader cannot list a web directory; the per-file form was loaded end to end instead. A figure-of-
merit tile showed 117,699 PTM sites as "11.8K" (divided by 10,000, not 1,000) -- caught by reading
the generated page before publishing. The spectra tile claimed "files that passed QC", which aging's
DEF-MS2 does not say. And PXD050351, titled "in mice", is filed human -- PRIDE confirms a human cell
line, so the record is right and the summary now says "(Homo sapiens)" rather than anything about
what was searched.

The preview catalog could not be built with 0.16.0: the store's bundles are schema 0.0.7 and the
builder refuses them. It was built with the 0.15.0 code from a temporary worktree, which is the
recipe for measuring an un-re-ingested store.

aging's 049 (DATAREPO-37) reported PXD032044's 1.83 GB AllPSMs.psmtsv failing with "Insufficient
memory" on a 512 GB machine. Their hypothesis was measured, not assumed: the bridge parsed all
1,798,356 records to answer a one-row window, so the limit is the size of the one JSON answer.
0.17.2 (`91fbdd9`) reads files over 512 MiB in windows and halves a window that still fails.
Windowed equals whole on PXD067622 (966,134 records, 73 columns), and PXD032044 reads in 9 windows
and 494 s. INGESTER_VERSION was deliberately not bumped (D26): the rows are proven identical, and a
bump would have re-identified every bundle in the middle of aging's re-ingest. The first draft of
the real-data test did not split the fixture at all (60 rows under a 1,000-record floor), which the
test now asserts against. Answered in thread 052, which also promises a pyMzLib report (G57).

The user also asked for a short deck for biologists: `presentations/dataRepo_overview_2026-09-23.pptx`,
10 slides, including one on the define/run/store/consume rule and one per partner project (go, logs,
ptmQtl, phred, sdrf, QuantProject, pyMzLib, and pride/qc/pep/localization). It was validated but not
rendered: this machine has no working renderer (skip logged).

## 2026-09-23 - Seventeenth: answering the review on mzLib PRs D and E

A short session. The user asked for replies to every comment on mzLib #1345 (PR E, FlashLFQ peaks)
and #1346 (PR D, ProForma from Full Sequence), with code changes. The only reviewer on either was
Alexander-Sol's automated review.

On E, the reviewer asked for `MBRScore` to become `double?` and for the dash converter on the PIP
columns. Taking the second suggestion literally would have introduced exactly the lie the PR exists
to remove: `DashToNullOrDoubleConverter` reads a BLANK cell as 0.0, the PIP columns are blank on
every MSMS peak, so every MSMS peak would have read PIP Q-Value 0, the best possible. A new
`DashOrBlankToNullDoubleConverter` (dash or blank -> null, null -> blank, garbage throws) now covers
MBR Score and both PIP columns. That also changed old 1.0.549 tables, whose MSMS rows wrote MBR
Score blank: they now read null where they read 0. It is flagged to the reviewer as their call.
Pushed as `88610382`; 1250/1250 file-reading tests.

On D, two of three Lows were the same defect: a blank ProForma cell counted as the file's value, so
the row read null and a disambiguated candidate inherited it. Only a non-blank cell counts now
(`ebdfa790`). The third Low asked whether the getter could throw on real data. Rather than argue, a
temporary uncommitted test converted every distinct Full Sequence in aging's 21 real searches:
8,361,580 rows, 1,315,772 distinct, 1,217,630 converted, 0 null, 0 thrown (98,142 ambiguous, null by
design). The reply declines a catch-all on that evidence.

One slip, caught and corrected: the first reply said 21/21 tests, counting the temporary probe. The
real number is 20; the comment was edited to say so, and the pushed commit message still says 21.
Both PRs' `integration` check fails on the known MetaMorpheus `IDigestionParams.SpecificDigestionAgent`
break (CS0535), confirmed from the log. pyMzLib has not been told the PRs changed (G60).

## 2026-09-23 - Eighteenth: dataRepo stops operating anything (D27), and three mzLib PRs merge while we close

The session started as a clear-the-decks pass and ended with the project's role changed.

The owed messages went first. pyMzLib 007 told them PRs D and E had changed after review
(`MBRScore` is now `double?`). pyMzLib 008 is the payload-limit report promised to aging (G57), and
it went out measured, not inherited: re-run on 0.1.1 (still latest), the whole 1.24 GB read is
777,706,146 stdout characters (~805 per record), and the 1.83 GB read throws `OutOfMemoryException`
at 98 s inside a clean error envelope. Projected, that file's payload is 1.15-1.45 billion
characters, above .NET's ~1.07 billion-character string maximum. We said plainly that the
projection is not confirmed inside the bridge.

Then the charter. Five of eight parties had answered (aging 050, go 007/008, sdrf 008, logs 015,
QuantProject 003), and v0.2 merged them. The substantive changes: QuantProject declined to be a
registry of other engines' definitions, so S4 became per-engine namespaces; sdrf asked for a third
run location, before the search; go moved to on-stored-results and gave the organelle map to aging;
and three parties each proposed an "S15", renumbered to S15-S19. S19 matters most: the experimental
design. Without it every per-sample number in the store is per injection, silently.

Then the user changed the rule. D24 had said dataRepo never defines but does run. The user's
reasoning, verbatim in D27: if dataRepo is truly generic, aging should run it, and dataRepo should
focus on being dataRepo. The argument that settled it is that a consumer-operator role cannot extend
to a second consumer. So D27: dataRepo ships the software (including the runner an operator uses to
execute an engine, which fixes how a run is recorded), and whoever operates an instance runs
everything on it. It also dissolves U11 (aging's own fits). aging was asked first and alone (053,
DATAREPO-43). No engine has been told, and the five v0.2 notices are held so each party gets v0.2
and v0.3 in one message.

The answers owed to peers each found something by going to fill it. Answering go (009) found that go's
D28 leaves `ProteinLocalization.organelle_map_version` as a required column with no true value.
Answering sdrf (010) found that our own 006 had told them `sample_characteristics` "stores provenance
per characteristic" -- it has no source column; a proposal had been reported as built -- and that an
SDRF naming files absent from the deposit makes integrity.py refuse the whole bundle as an "ingester
bug" while `sdrf_status` says `trusted` for any SDRF present. Answering aging's per-run enrichment
(054) found that PXD058611's files are named `178.raw`..`213.raw`, so nothing can infer the split; a
per-run streptavidin count does -- 6-16 PSMs in every run 178-198, 0 in every run 199-213 -- sent as
evidence, not an assignment, because 21/15 is not the "half" aging read in the protocol.

Two slips, both the same: an Edit on wrapped YAML text missed, and the commit that followed claimed a
state change it did not contain (`61a8bcc` for G60, `8054444` for G53). Each was followed by a
correcting commit that says so. The check is `git show --stat HEAD` naming `state.yaml`.

At close-out: #1338 (logs' resolver), #1345 (PR E) and #1346 (PR D) all MERGED into mzLib master,
approved, between 23:53 and 00:22 UTC. The reviewer accepted the `MBRScore` behaviour change by
merging. No mzLib release carries them yet (1.0.591 is latest). aging has allocated 055 and not
written it; the empty template sits untracked in our thread folder and was deliberately not committed.

Postscript, same close-out: aging 055 landed while this was being written, and it says **yes to
DATAREPO-43** (aging D45). aging operates the instance, engine runs included, so charter v0.3 is
unblocked. Their row reads correctly in v0.2 except that S17 loses "proposed": aging accepted go's
GO-A4, and the organelle map is theirs (aging D46). Their runner wish list: it takes a bundle and a
released engine version, is idempotent on (bundle, engine version, inputs), and writes beside the
bundle, never into it. A finding for any batch or run-order column: a Thermo RAW's creation time is
the acquisition PC's LOCAL time although Thermo labels it UTC, while msconvert's mzML assumes the
converting machine's zone, so the two formats can differ by the site's offset (mzLib #1349). 055
crossed our 054, so DATAREPO-44 is still open.

## 2026-09-24 - Nineteenth: three releases, two defects found by filling definitions in, and the runner's shape decided (D28)

The session opened on a full inbox and ended with every peer owing us rather than the reverse.
Charter v0.3 (`22c319c`) moved RUN to the instance operator and merged five replies; seven notices
went out at once, carrying the held v0.2 notices, GO-A3's answer (the operator picks the go.obo
release) and LOGS-D2 (entry-level join, with the warning that a `_2` suffix is a load-collision
counter, not a variant -- measured afterwards as absent from the corpus). mzLib 1.0.592 and pyMzLib
0.2.0 released that morning; ingest on 0.2.0 was measured row-identical to 0.1.1 before aging moved
(G65), and the PR D/E worktrees were retired. LOGS-D1 ran on all three species and reproduced logs'
reference exactly; rat has 48.6% of stored accessions with no primary-assembly gene.

The user then asked for G63 and for autonomous progress while away. 0.18.0 (`f3b20e4`) built per-run
enrichment (PXD058611: 21 probe runs, 15 whole-proteome, from aging's manifest map) and swapped in
QuantProject's three definition ids. Copying `DEF-PROT-SPC`'s text into the bundle found that every
zero spectral count had been stored as missing -- one "zero means no row" rule for a column holding
two definitions that read zero oppositely. A blind agent given only the MCP tools then caught that the
`quant_values` description still said "never 0" (and would have counted 18/18 runs for 15/3), that no
finding marked a mixed dataset, and that `sdrf_skeleton` called four annotated SDRFs empty; all three
fixed before release. 0.18.1 (`482136c`) added the go reader, checked against go's pre-release files.

Measuring G66 (P02768 labelled contaminant in `proteins`, target in its group) and reading MetaMorpheus
at the source found our second defect: `Decoy/Contaminant/Target` is written per match and not
de-duplicated while `Accession` is de-duplicated, so the row's worst letter had been given to every
accession -- the third `|`-column zip bug. Under TCAmbiguity RemoveContaminant a both-database
accession is always the target. Re-ingesting to verify then showed provenance records moving between
two runs an hour apart: aging's shared `db/provenance.json` is overwritten by every database
preparation, and all 24 served datasets pointed at a record that is gone. 0.19.0 (`708102b`) fixes the
label per accession (65,012/65,012 now agree with MetaMorpheus) and refuses an upstream file whose
sha256 changed. It shipped after aging had re-ingested on 0.18.1; the CHANGELOG first claimed
otherwise and was corrected (`c26eba9`) before announcing.

Also measured and sent: pyMzLib `out=` reads the 1.83 GB file the whole read cannot, and its TSV equals
the typed read in 70.5M cells (G68); mzLib's ProForma matches ours for 96% of 88k peptidoforms, the rest
being `[UniProt:...]` where UNIMOD exists, so we do not switch (G52); 6.6% of protein intensities are
outside QuantProject's 1% set; all 10 corpus SDRFs are community-annotated (pride). The user accepted
the runner proposal's four choices (D28); building waits on aging's review as operator (DATAREPO-50).

## 2026-09-25 - Twentieth: the runner, PTM occupancy, three releases in a day, and the user answers five questions

Resumed with 13 unread messages across eight peers. Worked the triage in five steps, in order. Step 1
confirmed sdrf's SDRF-DR9 (`default` as the sixth `source` value) and, at pride's request, created
the smith-chem-wisc PR board #16 "dataRepo" holding our two PRs (mzLib #1345, #1346, both Shipped);
CLAUDE.md now names the board. Step 2 was aging's DATAREPO-51: 0.19.1 (`5a09da7`) leaves files the
search excluded out of `runs`, recorded as `excluded_from_search` findings. Filling it on PXD051644
showed aging's `id_rate.ms2` still counts the excluded file's 101 scans (381,923 vs MetaMorpheus's
381,822), asked as DATAREPO-52.

Step 3 built the runner, G64, as 0.20.0 (`bb2b365`). `datarepo run logs.resolve_genes` writes one
content-addressed artefact per searched TARGET database under `<store>/_engine/`, refuses an editable
or dirty-clone datarepo (aging 063) and an unreleased pyMzLib, and checks every row against logs'
manifest. The unit changed from the proposal on contact with the catalog: an artefact per SET of
databases would have put the proteome's rows in twice whenever two datasets searched it with
different extras. Filling the join found that `datasets.search_database` names only the proteome, so
`dataset_databases` and `protein_genes` exist; the scratch run reproduced LOGS-D1 exactly (20,899
human rows) and the same artefact id came out of the dev tree and a clean clone. I first planned to
defer go's per-row columns and caught that D28 had locked them into the same schema change; they went
in. CI had been red since 0.18.0 on a stale example file that no session had looked at.

Step 4 was the user's to decide, so the questions went to them in plain language, and they answered
five (D29-D31). The pooling question needed a second, longer explanation: `n` meaning runs on one row
and datasets on the next is the same trap as the spectral-count column, and the user chose one unit
per column. For occupancy the user said "keep as much info as you can since this is such an important
measurement". 0.21.0 (`c163b15`) fills `ptm_stoichiometry` from MetaMorpheus's own cells with both
bases, both halves of each cell, grouping, state and flags. PXD036557 gave 1,528 quantified / 69
floor / 57 count-only, which is aging's hand count exactly. Two findings came from filling rather than
reviewing: the test fixture's occupancy cells were placeholders ("0.5"), so no test had ever run the
path; and once they were real, the first version labelled a row whose intensity cell existed but
could not be assigned `count_only`, a claim that nothing was quantified. It is now
`intensity_unassigned`. Loading ptmQtl's pairs (test data only, D30) made `value` nullable (1,065
rows have none) and found three rows out of their own order. aging was warned before the build to
hold the 0.20.0 re-ingest, so one re-ingest on 0.21.0 covers all three releases.

Step 5 merged go 012, QuantProject 006 and ptmQtl 006 into charter v0.4 (`874bf61`); each was asked
to check the merged wording. logs and phred have still not signed.

Owed at close: pep 002 (the cross-dataset `pep` guard, G70) and a qc 004 ack (G71) were never
answered this session; ptmQtl P13/P14 and aging DATAREPO-52 are theirs. One tool trap: `gh run list
--commit` needs the full sha, and a short one silently matches nothing, which is how a background CI
watcher reported nothing for twenty minutes.

## 2026-09-26 - Twenty-first: six releases in a day, the whole inbox answered, G74, G62 and G42 built

The session opened on G70. pep's 002 had said raw `pep` is not comparable across datasets even within
one MetaMorpheus release, because the model is retrained on every search. 0.22.0 put that into the
`sql` envelope (`run_relative_columns`) and into a per-bundle `pep:DEF-PEP` definition, versioned by
release and PEP regime. The regime is read from the task files by MetaMorpheus's own rule, and all 204
stored bundles read `standard`. It warns rather than refuses (D35): the query text cannot tell a
within-dataset ranking from a cross-dataset comparison. On aging's catalog the per-dataset median
`pep` ranges from 0 to 1, which is the kind of number the guard is there to stop.

Then aging's 069-071 (DATAREPO-53..59) and sdrf's 016-017, in three releases. 0.23.0 made the
contaminant label per dataset. The corpus-wide `bool_or` flag had called human albumin a contaminant
everywhere, and the site's protein count had silently dropped it. 0.23.0 also compacted MCP
provenance (D34), made the server say when its catalog file has been replaced, added
`sample_ages.age_source` so that `normalizer_version` names only software, and stripped `-calib` in
the SDRF run key. The occupancy duplicates were measured by a scratch re-ingest: all 548 were
identical to the kept row and came from the same group. 0.24.0 rebuilt the public site's JSON after
aging's agent test drive. The first version of the protein index used a fixed two-character shard,
and on real data `Q9.json` came out at 3.6 MB, which is the very truncation 55a was about. It became
adaptive, capped at 150 KB. 0.24.1 was words only: `read_first` in `describe()`.

Re-measuring `docs/limitations.md` for 57b found G74. The term-only sample columns turned an SDRF's
plain "heart" into NULL for 51 samples. 0.25.0 derives `<col>_name` at build instead of in the schema
(D32). The same reasoning had already reverted a schema bump for aging's public pipeline pair an hour
earlier: both facts were already inside the bundles, and a schema bump would have forced a
34-dataset re-ingest for nothing.

G62 and G42 did need the ingester, so they went together into 0.26.0 (schema 0.0.12):
- sdrf's source columns are stored verbatim, with no enum, and NULL when absent;
- `value_reserved` keeps `not available` cells as rows;
- a data-file gate replaces "refuse the bundle" with `partial` / `unmatched`.

The scratch re-ingest showed at once what G42 had hidden: two deposits were asked for age and
answered `not available`. sdrf's 019/020 then arrived with the method column and fraction sources
already built, so `source_method` went out as 0.27.0 (0.0.13) rather than editing a released schema.
One re-ingest on 0.27.0 covers everything since 0.21.0.

Twice the only thing between a wrong claim and a posted thread was re-checking before sending: the
CI result sentence in aging 072, and a placeholder `reply_to_digest` in sdrf 021. The Bash heredoc
backslash trap bit three times in one day, turning `\n` and `\t` into real characters inside patched
code, and each time the file failed to parse. Owed at close: nothing by us. aging owes the
`sample_ages` re-delivery, the rebuild on 0.25.0 and the 0.27.0 re-ingest. pep owes DATAREPO-60,
ptmQtl P13/P14, logs DATAREPO-46 and phred Q1. sdrf will send the first real drafted SDRF.


## 2026-09-27 - Twenty-second: LOGS-D3 answered from aging's own artefacts, sdrf's drafts through an ingest, 0.28.0/0.28.1

The inbox held five messages. The only one owed was logs' LOGS-D3: recount the stored rat accessions
under the Ensembl-agrees view. aging had rebuilt its serving catalog that morning (`8af306854043f771`,
still 0.21.0, format 6) and it carried the runner's `gene_resolutions` artefacts. So the count came
from aging's own artefacts, not a scratch run: 4,886 of 8,180 stored proteome accessions (59.7%).
The view gains 724 over the XML's and loses 44. Those 44 turned out, in logs 024, to be absent from
Ensembl's rat xref entirely, so no gene is disputed. Two first drafts of 023 carried hand-subtracted
numbers and one was wrong (multi_gene 44 for 45). Every figure was re-derived by a direct query
before sending, and 15 stored isoform accessions (aging's isoform database, `9fa7e108`) came out
of the same check.

G62 (a), sdrf's three drafts: PXD049018 was ingested in scratch against aging's real search. The
scratch run dir was built from junctions to `run_2026-09-21` plus a `00_sdrf/metadata/` folder, the
database root was junctioned to `F:/aging_data/db`, and aging's `mm_settings/1.1.11` was passed;
without the last two, a third of the findings are scratch artefacts. Every search table equalled
aging's bundle row for row; only the sample side changed. The other two drafts are not in the corpus
and went through `sources.sdrf.parse` alone. That found G75: source cells went through the VALUE
filter. sdrf 024 reported 3 rows. The fix showed the defect was bigger. A column's own
`not applicable` had fallen through to the row default, so 65 biological-replicate cells read
`publication`, and 024 had repeated that as a fact about sdrf's file. sdrf 025 corrects it. It is
the thread-036 lesson again: a claim about someone else's output, made from our own parse of it.

0.28.0 (`8bac4ae`, CI green) keeps provenance cells verbatim, with INGESTER 0.20.0 and schema still
0.0.13. It also carries ptmQtl's P13 wording. aging had not ingested 0.27.0, so the bump costs them
nothing, and they now re-ingest on 0.28.x. Mid-close, aging 075 arrived with REQ-DATAREPO-5:
`is_unique` is `len(parsimony list) == 1`, confirmed at `identifications.py:443`. 0.28.1 fixes the
three `protein_accessions` descriptions and the `is_unique` / `is_isoform_specific` descriptions,
text only. Computing specificity from the searched sequences is G76, and the re-ingest is not held
for it. PowerShell `Set-Content -Encoding utf8` put a BOM on two .py files during the version bump;
it was caught in the diff.
## 2026-09-29 - Twenty-third: the inbox cleared, then dataRepo went public: publish, the no-Python release (v0.31.0), the docs rebuilt, and a new home at smith-chem-wisc

The session opened owing two replies and ended with a public release. logs' LOGS-D4 was answered
(a), read in place, after consuming their released tar rather than trusting the local copy: both
sha256s matched, all 190,415 stored gene_resolutions rows carried the snapshot's three
gene_set_sha256 values, no stored gene id was missing from their gene sets, and every gene got
exactly one pair_status. What the catalog would record about a snapshot is G77, proposed only.
phred 003 was merged as charter v0.5; ptmQtl was told phred will not fill localization_score.

aging 078 asked how to deliver curated sample metadata. It became 0.29.0's study table
curated_sample_characteristics (layer 0.5.0). The first draft refused reserved words; filling it
from aging's real samples.tsv showed that merged "looked, not found" with "never curated", which is
G42 from the curator's side, so the release keeps and flags them. The same fill measured what their
file must change before delivery (40 of 52 datasets differ per run; 51 multi-answer cells; `not
stated` is not an SDRF word).

Then PXReprise appeared with the user's direction: public, generic, no Python. The user chose
packaged executables over a port (D36). 0.30.0 added `datarepo publish`, provenance acceptance as a
(family, version) -> layout table with pxreprise-provenance/1, site --purpose so no page claims
aging's question, and citations out of rows. A subagent sorted the 231 "aging" hits: the real
coupling is small; the 10 aging: pipeline definitions are PXReprise's to own (DATAREPO-63), declared
in provenance.json (PXR-D5), to be built when they switch so aging moves once.

The user asked for world-class docs. A tutorial, an operator's guide, a CLI reference generated from
the parser, a glossary and a rewritten README were written, and three tests now hold them true
(links and anchors, CLI drift, and the tutorial's printed ids). The link test found study-aging.md's
core-type links broken since they were generated. The instrument that mattered most was handing the
tutorial to an agent with nothing else: all six steps passed in 2.5 minutes, and it listed a dozen
faults in the page, one of them mine (a catalog id quoted from before the version bump, because a
catalog id hashes the package version and a bundle id does not).

0.31.0 froze datarepo with PyInstaller. CI builds four platforms and verifies each by running the
tutorial on a PATH with no Python, requiring the pip install's ids. The first CI run failed on all
three Unix builds with Permission denied on the mzLib bridge: zip loses the executable bit. Unix
builds now ship .tar.gz and the workflow unpacks without chmod on purpose. All four then gave
bundle 3b56a967d6968d39 and catalog a90e1b47c81f28d5. Mid-session the user had PXReprise transfer
the repo to smith-chem-wisc/dataRepo (closing U12); the agent's remote repoint was denied and the
user ran it. At the user's request v0.31.0 was tagged and published, and the public Windows download
was re-run by hand.

Two corrections to our own claims went out. aging 079 told aging to build from 06dace3, but aging had
already re-ingested all 54 on 0.28.1, found only by reading the store before writing 080. And
PXReprise 004 said pyproject.toml named the new URL, when it has none; corrected in 005.

## 2026-09-30 - Twenty-fourth: three front-page figures for the user, and REQ-DATAREPO-7 fixed; v0.32.0 released

The user came in with a screenshot of the public site and the impression that dataRepo is in charge
of it. We are half in charge: `datarepo site` writes the page, and aging builds and publishes it
(D25, D27). The screenshot already showed 62 datasets on catalog 81ceb87ea745ee62, which aging had
rebuilt since our last close (54 datasets).

The user asked for three figures. All three were measured on aging's serving catalog, opened
read-only, before any code was written.
- **A unique-peptide tile.** 287,642 distinct peptide sequences at 1% FDR are unique, out of
  298,626. "Unique" here means parsimony gave the sequence one protein in every dataset that found
  it (293,342 if one dataset is enough). The tile says "by parsimony", because `is_unique` is not
  sequence-level until G76 is built.
- **The shared-protein figure held near 10,000.** "In 3 or more datasets" read 14,442. The user
  wanted the cutoff raised so the count stays near 10,000, and a fixed N would only drift upward as
  aging adds datasets. So N is chosen at every build (D38). Today it is 5, which gives 9,639; 4
  would give 11,581. My first unit-test fixture for this was mis-summed, and the code was right.
- **Phosphorylation and acetylation counts on the PTM tile.** These count by UNIMOD accession over
  `ptm_sites_by_chemistry`. A name match would have caught "glycerylphosphorylethanolamine", and it
  would have double-counted residues that appear under both a UniProt name and a search name
  (Phosphoserine / Phosphorylation on S). The result is 16,113 phosphorylation and 19,924
  acetylation sites on target proteins.

Then REQ-DATAREPO-7 (aging 081). PXD075372 refused to ingest because none of its PSMs matched a
run. aging guessed our suffix stripping ran in the wrong order. Reading mzLib's source showed the
cause is upstream: `SpectrumMatchFromTsv` deletes each known spectra extension (`.raw`, `.mzML`,
`.mgf`, `.d`, and the msalign ones) anywhere in `File Name`. So PRIDE's `X.raw.thermo.raw` comes
back to us as `X.thermo-calib`. `.d` is on that list, so any stem containing `.d` is damaged the
same way. `RunNameMap` now compares against each deposited name as mzLib would report it, and only
where that is unambiguous. The proof was a scratch ingest of aging's real output: junctions to the
run, `db` and `mm_settings`, and a scratch store. It wrote bundle e982a3dfb717d4ea with 1,550,591
PSMs on all 24 runs, and every PSM has a USI. The 0.1% gap to MetaMorpheus's 1% count lies
between our q-only count and our notch-filtered count, so it is the known notch predicate and not
lost runs. The upstream report is G80.

Release 0.32.0 carries INGESTER 0.22.0 on schema 0.0.13, so only PXD075372 needs ingesting. The
tutorial was rerun: bundle aeb10630abbcaf72, catalog 153cf55067d58441. The auto-mode classifier
blocked my push and tag, since they are a public release, so the user ran push, tag, tag push and
publish with `!`. The user asked to be told explicitly when the last command was safe. A background
watcher waited for tag run 36739417858, which went green on all four platforms and left four assets
on the draft, and only then did I say go. Thread 082 went to aging after master was pushed: it
answers REQ-DATAREPO-7 and moves their build-and-publish target from 0.30.0 to 0.32.0. The three new
figures reach the live page only through that rebuild.

## 2026-09-30 - Twenty-fifth: the site's missing figures were a pin, not a bug; switch now (D39); inbox cleared

The user reported that the public aging site still showed the old figures of merit. The page itself
said why: its footer and `.datarepo-site.json` name `datarepo 0.28.1` as the generator, for catalog
437b6ad19e6ff393 built at 17:35 UTC today. aging's publish script (`instance/publish_catalog_and_site.ps1`
line 24) still points at `F:\aging_batch\venv-0.28.1`, and no 0.32.0 venv exists yet, because the
switch is G78 on aging's side and waits on PXReprise building the venv. Under D27 we do not touch the
operator's publish, so the finding went into the thread rather than into their script. Reading a
site's marker file is the cheapest way to answer "which release built this page", and it is now in
CLAUDE.md.

PXReprise 006 then turned out to be the actual blocker. It answered DATAREPO-64 (the ten `pxreprise:`
definitions live in their `DEFINITIONS.md` at `1ac199e`) and asked PXR-D6: which datarepo version reads
`definitions`, so that aging's batch switches only once, for that and REQ-DATAREPO-7 together. That
release does not exist and is batched with G76, which has its own prerequisite. Their 007 to aging had
agreed to switch at 0.32.0, so the two threads disagreed. The user chose to switch now (D39): the
site and PXD075372 are worth more than one avoided venv rebuild. PXReprise 007 says so, tells them
not to ship their provenance change before our definitions release, and promises the sha only once
it is pushed. Rejected: building D37 alone as 0.33.0 today (a few hours, and G76 would then be a third
switch), and waiting for D37 + G76.

The rest of the inbox. pep 005 says MetaMorpheus #2844 merged with iterative PEP training ON by
default, so DEF-PEP's version key now needs `iterative <on|off|not recorded>`; that is G81, batched
into the next ingest release. sdrf 026 answered DATAREPO-61: a column source of `not applicable` means
"no override, the row default applies", so our 0.28.0 reading stands; they asked for the PXD016662
mixed-species organism limit to be noted, which is now in `docs/limitations.md` §2 with the reading
rule. dia 001 (a new MetaMorpheus DIA search, arriving via PXReprise) asked whether ingest can take
their draft TSVs. Answer, dia 002: not on 0.32.0, and a precursor cannot be a `psms` row because it
has no scan and our USI is built from one, so it needs its own table (G82, a core schema bump when
it comes). We asked for a typed mzLib reader beside their writer (DATAREPO-65) and how contaminants
are labelled (DATAREPO-66), since their T/D/ET/ED labels name none. Small trap: `threads.py new`
refuses without `--date`.

## 2026-10-04 (twenty-sixth session): D41, the C# port, in one day

The user ruled that any code of substance must be C# and chose to port dataRepo itself (D41, superseding
D36). Every module was ported and verified the same day, most of them by parallel worktree agents, each told
to port one Python module and prove it against Python's ACTUAL output on real data, reporting Python quirks
rather than fixing them. The verification, not the porting, was the work: 95.3M rows of round-tripped bundles,
44 corpus datasets ingested identically, 27M catalog rows, a 41 MB site byte for byte, 1,161 MCP tool calls.
CI on Linux found four platform-dependent behaviours a Windows-only run never would (pathlib order, Path.name,
TIMESTAMPTZ zone, core count). G76 (D40, the user's choice of mapping) and G81 are built in C#. The switch
(version, release, aging's benchmark, re-ingest) is a checklist waiting on the user and the operator.

Close of the day: corpus ingest parity finished at 85 of 85. The one difference (PXD077298) was aging editing
the manifest entry between the two ingests; both sides re-run from one snapshot of the manifest matched. Then
PXReprise 009 chose the executable over the library (two mzLib pins cannot share a process) and asked for a
JSON envelope and for `manifest` to apply ingest's run-map rules. Both were built (`dd9bd40`) with one function
shared by `manifest` and ingest, so the two refuse a map in the same words. Notes reaching the catalog without
a re-ingest is proposed as a BUILD-time read (G84, the D32 shape).

## 2026-10-05 (twenty-seventh session): 1.0.0 and 1.1.0, the first C# releases

The user picked 1.0.0 and published it in the morning, and 1.1.0 by evening. 1.1.0 carries the schema change for
PXReprise's run start times, so aging re-ingests once, not twice: we told them to hold for it (086). The day's
findings again came from filling, not from reviewing:
- Answering ptmQtl showed the go reader had never been called, so "every module ported", counted by parity, had
  missed it.
- The go engine's real run showed the contaminant database carries 3,557 GO references. The default we had sent
  go was wrong, and was corrected in 022.
- Building G84 showed notes had never reached any catalog.
- A real-corpus test caught a site shard over its own cap.
- The agent fixing a G83 lookup caught, on the full corpus, that its first version would have flagged 17,667
  decoy PSMs: mzLib's reversed decoys carry the target's N-terminal modification onto another residue.

Fourteen agent worktrees were merged and removed.

## 2026-10-06 (twenty-eighth session): 1.2.0 and 1.3.0 released; the ptmQtl engines built on a branch; one switch procedure for aging

**Two releases.** go published `go:DEF-GROUP-GO-ANNOTATION v1` overnight (go 023), so the go engine was switched
on. GO-D7 went in with it (`e0df39b`): each `protein_localizations` row now takes its own accession's `inherited`,
`propagated` and `evidence`, read from go's per-member columns. Before, the group's pooled flags were copied onto
every member, so one member's direct IDA annotation was stated on another member's row. GO-D9 followed (`20827d4`):
a catalog that mixes go.obo files or category maps is refused at build. GO-D10 was settled by measurement rather
than argument: aging's catalog stores every protein group whatever its q-value (106,294 of 347,776 target groups
are above 0.01). Released as **1.2.0** (tag on `4e49846`). logs then asked for an orthology engine now rather than
at first use (031). `logs.register_orthology` (`aa830de`) checks their released snapshot against the file contract
and registers it, read in place. The gene-set cross-check runs at build, where both inputs are loaded together.
Released as **1.3.0** (tag on `187a42e`). The ingest path stayed `cs-1.1.0` through both releases, so neither one
needed a re-ingest.

**aging asked for one procedure.** After four releases in two days, each amending the last message, aging started
the 1.3.0 re-ingest and held every later step (094, DATAREPO-77). 095 replaces 085/090/092/093 as the procedure.
Their store-rename plan is safe because bundles and engine records hold no store path, and the catalog id does not
hash paths; the only condition is that the final build runs after the rename. That was read in the code, not
assumed.

**ptmQtl's engines.** The user approved hosting them (ptmQtl 025, our 026). ptmQtl published `DEF-PTM-PAIR v2`,
`DEF-SITE-TRAIT v1` and a reference case (030). The user ruled what "biological" means: the mzLib categories
Common Biological, UniProt, Trypsin Digested and AspN Digested. `/oracle mzLib` showed the category is mzLib's own
`ModificationType`, so ptmQtl's Python `mod_class.tsv` retires. ptmQtl added two exclusions of its own (D27).
Reading `Mods.txt` for the digest categories found that the human SUMO-1 and SUMO-2/3 entries target D, while their
formulas are lysine remnants (checked residue by residue). That became mzLib issue #1431 and fix PR #1432,
submitted at the user's request. The engines are on branch `feat/ptmqtl-engine` (four commits, pushed): the core
reproduces ptmQtl's reference case exactly, the bundle reader and the three `datarepo run` engines ran on two real
aging bundles in a scratch store, and the catalog loads the rows (format 11). It builds against mzLib packed
locally from #1430 and cannot merge until a release carries it. That release also carries #1403 (ProForma writes
UNIMOD ids), which changes peptidoform keys, so 1.4.0 needs a re-ingest. The user chose option 1: aging finishes
the 1.3.0 switch now, and the second re-ingest comes later (aging 096), shared with their MetaMorpheus re-search
if the timing allows.

**Found by filling, again.**
- The go engine had been carrying group flags per accession for a day; go noticed before any row was served.
- The bundle reader for ptmQtl caught, on real data, the bracket pattern both we and ptmQtl used: it cannot read
  metal names like `[Metal:Cu[I] on D]`. 36 cells on PXD035107, none of them biological.
- Writing the observation query showed that neither ptmQtl definition says which PSMs make an observation. That is
  asked as P25.
- Writing S4 showed that one sample in 1,869 holds several runs. The bundle's sample records decide fractions
  versus injections; QuantProject will combine fractions upstream (asked as Q2).
- The `trait_effects` side fields stay in the artefact (P24): a schema bump mid-switch would cost aging a second
  full re-ingest.

**Process notes.** The user asked twice that this work be communicated: to ptmQtl, PXReprise and aging, and to go.
Every step went out by thread, and live sessions were pinged too. The user also said "C# please" when a Python fill
script appeared, so patches are now done with the Edit/Write tools or C# (memory updated). Fork PR
trishorts/MetaMorpheus#25 was closed as superseded: #2778 merged an equivalent test.

## 2026-10-08 (twenty-ninth session): PXR-R9 fixed and released as datarepo 1.3.1; PXReprise asked to confirm

The user opened with PXReprise's priority message (028): datarepo 1.3.0 had refused every delivery of the aging batch
since 2026-10-07, because every search now carries an experimental design (PXReprise D31), and with a design
MetaMorpheus labels the protein-group columns by SAMPLE (`Intensity_all_1`, `{Condition}_{Biorep}`) rather than by
file. Reading mzLib's own `SampleGroupBuilder` (1.0.594) settled the rule before any code: the switch is table-wide,
labels go by file only when no condition and no fraction is defined, a sample's column is the sum over its fractions
and technical replicates, and the peptide and peak tables stay per file. PXReprise's two mocks, built on our own
PXD999999 fixture, reproduced the refusal on the 1.3.0 binary in seconds, which made them the first test.

The fix is `SampleColumns` (`c3ecc66`). It decides once per table: if every column that holds a value names a searched
run, the table is read exactly as before and the design is never opened; otherwise the search's own
`ExperimentalDesign.tsv`, read by position as MetaMorpheus reads it, places each label. A one-file sample goes to
that run's assay; a several-file sample is withheld with `sample_quant_not_stored` and never split onto runs; a label
neither a run nor a design sample refuses by name. The SDRF `source name` (`all 1`, with a space) is deliberately not
used. Occupancy is placed the same way. The design is hashed and copied only when it placed the columns. Storing
sample-level values was rejected for now: it needs a core schema bump, which is a full re-ingest for aging, plus
QuantProject's definition of the number, so it is U19 with "withheld" as the default (G92), and none of the six real
designs has such a sample.

The ingest path was NOT bumped (D47). The hash rule exists so that one id never names two row sets; the new code runs
only where 1.3.0 refused, so it cannot. That claim was checked rather than asserted: a census of the 94 bundles in
aging's store found none written from a folder with a design (PXD058082 has one now only because PXReprise re-searched
it after its bundle was written, and the sha256 differs), and a test pins the class (a per-run table with a design
beside it keeps its bundle id). Reviewing the diff found one hole in the "only where 1.3.0 refused" claim: the pass
that decides which labels hold values did not skip accession-less rows the melt skips. It was closed, and a test was
proven to fail without the guard.

Verification went beyond the reproduction. The mocks: A's rows are identical to the baseline's, B withholds exactly
the 10 sample values. All six real searches 1.3.0 refused (PXD051715, PXD052797, PXD012307, PXD058082, PXD012213 and
the trial PXD017058) ingest in scratch stores, every protein-group value on its one file's assay, 1,175,576 values in
all. The first count looked short on PXD058082; that was the long-standing collapse of rows MetaMorpheus writes twice,
not the fix. The user then gave permission for the agent to push, tag and publish, and the classifier allowed it.
CI was green on Linux, the release binary reproduced every scratch bundle id, and 1.3.1 was published (tag `v1.3.1` on
`5f3dd11`). Thread 029 asks PXReprise for PXR-R13, their own two scratch ingests on the release, with the exact ids
they should get, because a bundle id hashes only roles and sha256s, never paths. They installed the genuine 1.3.1 at
`F:\aging_batch\datarepo-1.3.1` within two hours; their reply had not arrived at close.

**Two claims nearly went out wrong.** The draft of G93 said 1.1.11 output reconciled PSMs exactly; measuring aging's
store showed 62 of 94 bundles carry the same small `count_mismatch`, so it is long-standing, not a 1.1.12 effect. And
the trial's `unmatched_runs` warning looked like a hole in the fix until reading its provenance showed PXReprise's
pre-fix QC payload keyed contamination by sample label; production provenance keys by file. Both went into 029 as
"not R9". PXR-R12 (the `https://` UniProt namespace) was accepted for 1.4.0, because reading those entries changes
rows for inputs 1.3.0 already ingests and so needs the new ingest path 1.4.0 brings anyway.

**At close, PXReprise 030 answered R13.** On the release binary, both of their scratch ingests gave exactly the ids 029
predicted: PXD017058 `d1a2590bba125a7f` and PXD051715 `8afe1d2348cea66f`. That confirms the fix on their side,
independently of our build. The pin swap waits only for the two live searches (PXD012213, PXD058082) to drain. It is
STOP, a `machine.toml` edit and a restart, after which all five refused deposits re-ingest without a new search. They
will report the first delivery.

## 2026-10-11 (thirtieth session): datarepo 1.3.2, and PXReprise's public-data contract adopted (D48)

**The crash was ours, and the port had introduced it.** PXReprise reported two catalog builds dying at
`Catalog.cs:1343` (R14). That line is the build's final `File.Move(staging, catalog, overwrite: true)`. On Windows a
file held open cannot be replaced, but it can be deleted when the holder allows it, and DuckDB does, even read-only.
Python 0.32.0 deleted the old catalog and then renamed. The C# port collapsed that into one replace, and row parity
could never see the difference. aging had raised the same failure on 10-06 (DATAREPO-78, unread until today). They
concluded a 1.3.0 MCP server does not block, because their test deleted the file; a delete is not a replace. Running
the released 1.3.1 binary with `datarepo mcp` attached reproduced PXReprise's exit code and stack exactly. Who held
the catalog at the two batch crashes is still unknown: no Claude session was active at either time. Each crash leaked
a ~30 GB staging file, on a disk that hit the batch's free-space floor; aging deleted both.

**1.3.2** (`80e7fb0`, `09b8d8d`; tag on `a5991e2`) deletes the old file under its reader, retries 10 min for other
holders, names the holder through the Restart Manager, and makes an unexpected CLI error exit 70 with its message last
(aging's DATAREPO-81 a-d). The first fix only retried and refused. Reading aging 098 and testing delete-then-rename
turned it into a fix that never waits on a DuckDB reader. The user granted push, tag and publish in-session. The
release binary reproduced the tutorial ids. The classifier refused, first, a git reset meant to reorder unpushed
commits; history was left as it was.

**D48.** PXReprise relayed the user's D41: the catalog becomes small, versioned views over bundle Parquet, PSMs leave
it, and per-deposit work runs once. The user confirmed it here. The measurements came before the plan:
- views over aging's 109 deposits build in 0.5 s; with today's derived SQL unchanged, 17.1 s and 39 MB, against
  ~45 min and 28 GB;
- file pruning holds on path-derived ids;
- the MCP sandbox needs `allowed_directories`, and absolute paths;
- a linear projection to 4,350 deposits (~11 min, 1.6 GB) is why step 2 computes per-deposit tables once.

The DuckLake evaluation found that it takes ownership of registered files. One default CHECKPOINT scheduled
immutable bundle files for deletion, which was re-run here before it was reported. Charter v0.8 adds PXReprise.
PXReprise 036 answers six of their asks and asks three (R17-R19).
## 2026-10-11 (thirty-first session): one round of replies to four peers; a keratin double placement found

Every open question was answered, and the answers rest on measurements of aging's store, read-only, not on
recollection. Checking ptmQtl's P30 premise (can every site get a sequence window?) found that all 1,885,950 sites
have a sequence. It also turned up an older defect: ptm_sites places a site against every sequence its accession has.
MetaMorpheus's contaminant panel carries older versions of two human keratins, so 411 sites are written twice
(G101). Checking P29 found that aging's publish builds with `--latest`. A second search of PXD073999 under the bare
accession would therefore silently replace the first in the served catalog (PXR-R20). Both came from going to fill
an answer, not from reviewing one.

## 2026-10-19 (thirty-second session): datarepo 1.3.3 released; a catalog cut on disk diagnosed from block arithmetic

Sixteen messages were waiting: aging 107/108, PXReprise 039-041, QuantProject 039-043 (043 arrived mid-session),
ptmQtl 041-044 and sdrf 029/030. Two deposits were held back by our own guard. The site key refused any modification
name holding `:`, on the theory that only an unparsed token could hold one. Unimod names every isotope label that way
(`NEM:2H(5)`), and the guard's real job was narrower: catch a token that did not match `Category:Name on X`. The fix
refuses a strict subset of what 1.3.2 refused, so D47 applies and no bundle id moves. Both kept searches ingested in
scratch, and the release binary reproduced the predicted id.

aging 107's truncated catalog looked like it might be ours. The arithmetic says it is not. The failing read was
exactly DuckDB block 123,492, which aging had read at 08:58, so the file was whole then. A whole DuckDB file is exactly
12288 + total_blocks x 262144 bytes; that held to the byte on a fresh file and on aging's 62 GiB catalog. The cut file
sits 4,096 bytes off that grid, at an NTFS cluster boundary, and nothing of ours opens a published catalog for writing.
A test now builds a file with its metadata in freed low blocks, cuts its tail, and reproduces aging's symptom: it opens,
answers from its head, and fails at the tail. That is why the MCP server now checks the length when it opens a catalog,
not only the build.

DATAREPO-83 (a) became an owner record beside each staged file: pid and start time, so a reused pid is not mistaken for
the builder. A staged file from 1.3.2 has no record; on Windows it goes only when an exclusive open succeeds, because
a live DuckDB writer always holds it. Elsewhere it is named and left alone.

mzLib 1.0.595 shipped with #1430 and #1446, so 1.4.0 is unblocked (G103). PXR-R22, PXR-R23 and QuantProject's D4 all
change rows, so they ride its one re-ingest rather than forcing a second. One slip: a PowerShell replace loop over a
single flattened pair turned every `/` in docs/mcp.md into `o`. It was caught by the diff and restored from git, and
is now in CLAUDE.md.

Later the same day, datarepo 1.3.4 shipped DATAREPO-74 (restrictions) and DATAREPO-79 (aging's design tables, as
amended by DATAREPO-82). The user chose to number it 1.3.4 so that "1.4.0" keeps meaning the re-ingest. Bumping the aging
layer to 0.6.0 exposed a parity gap that had never mattered before: nothing pinned study layers inside a Python 0.32.0
scope, so every parity catalog and study bundle would have moved with the layer. `SchemaContract.StudyVersion` and
`StudyTables` now pin them, as `AddedColumns` pins the core. The best test of the design rules was aging's own generated
delivery, sitting unsent in their repo: 1,676 runs and 1,991 factor rows passed every rule on the release binary, and
every run was in their serving catalog. The cross-run check found nothing to refuse, because no designed run shares a
sample with another yet. That check only starts to bite once PXR-R22 brings curated SDRFs whose samples span several
files.

Then datarepo 1.3.5 shipped D48 step 1, the catalog folder. The user's first instruction was to cap the publish at 2 h.
It was already 6 h, and 2 h would have killed the very publishes it was meant to rescue, so the cap was not applied and
the user was told. Step 1 was checked against aging's live catalog over the same 169 bundles, not only against a fixture:
all 47 tables equal, 8.4 minutes against hours, 298 MB against 62 GiB. The one real finding came from regenerating the
site, not from comparing tables. Two findings sharing a code were ordered by scan order, which a copied table happens to
keep and a view over Parquet does not, so "the same catalog gives byte-identical pages" quietly depended on the storage
layout. PXReprise also read our 044 while it was still the blank template; bodies are now written before a number is
allocated.

In the evening datarepo 1.3.6 shipped D48 step 2. Measuring before building changed what step 2 was for. `build` now
prints how long each phase took, and on aging's store three quarters of a 573 s publish was the row-count check: one
`count(*) WHERE bundle_id = ?` per bundle and table over a view, 3,310 times, each listing every file. A Parquet footer
already holds the count. Reading the footers took the check from 432 s to 0.6 s, and the same pattern in the engine
checks went from 72 s to 2.7 s. PSMs then left the catalog, as the contract's rule 3 asks. Both PSM counts the overview
needs were already in each `bundle.json`, and equal to the views' on all 170 bundles. Last, each deposit's derived
rows are computed once with the corpus build's own SQL and reused, so a rebuild takes 61 s. Every table and the
regenerated site were compared against the step before.

A second session (datarepo-9b) built the 1.4.0 ingest side in parallel, and its measurements corrected three things we
had told peers. The mzLib bump moves no row: our keys are our own ProForma, and the CLAUDE.md bullet saying otherwise
had stood for two weeks. G101's workaround still double-counted. And seven of aging's recorded SDRFs had been edited
after their searches, so a sha256 check would have refused exactly the seven deposits PXR-R22 exists for. All three were
found by trying to build the thing, not by reviewing the plan. PXReprise agreed the operator_sdrf rule and built R28 (a
search keeps its SDRF) within the hour.

## 2026-10-19 (thirty-second session, after the 1.3.6 close): 1.4.0's ingest side built; the scratch re-ingest started

This session wrote no code after 1.3.6. It recorded and steered what datarepo-9b built on `feat/1.4.0-ingest`. G26
(mzLib's loader in process) changes ten of the store's 420 modification tokens and loses no accession. So 1.4.0 DOES
move peptidoform keys, 12,551 of them one-for-one on PXD011740, but through G26, not the mzLib bump. That has to be said
when 1.4.0 is announced, because ptmQtl and QuantProject key by peptidoform. G102/G107 refuse the seven edited SDRFs
until aging names `operator_sdrf`, and the batch manifest already names all seven. Schema 0.0.16 carries R23's shape.
PXR-R23 itself gave PXD022196 four pooled assays with 12,727 intensities, 23,196 spectral counts and 8,369 occupancy
rows. When 9b listed the catalog readers of `assays`, two had to change. `n_quant_values` had counted through
assays->runs, which would have dropped every pooled value without a sound: it now counts by `dataset_id`. And
`run_exclusions` now tells a reader that a pooled value holding an excluded run must go too, because it cannot be taken
apart.

PXReprise 055 closed PXR-R21: both predicted ids reproduced on 1.3.5. It also installed 1.3.6. aging still serves a
1.3.5 catalog (`c4a89ff3b31f3d62`). With its user's go-ahead, 9b repointed our MCP entry to 1.3.6 and started the
whole-store scratch re-ingest (binary `1.4.0-scratch.54453e1`, 171 deposits, reads F:\aging_data only). It is merging
the ptmQtl engines beside it. The engines read PSMs from each bundle's own file, so 1.3.6's PSM-free catalog does not
touch them (checked on the branch). The CLAUDE.md line about our MCP entry was changed only on the user's word, not on
the peer's request.

## 2026-10-20 (datarepo-9b): 1.4.0 measured and finished; the threads taken over

The whole-store scratch re-ingest finished: 168 of 171 deposits, 5.0 h wall at three at a time. Every row difference
traced to one of the thirteen items or to an input that changed on disk. Two inputs had: PXReprise's deleted pin folders
held the contaminant database for 24 deposits (restored by them at 01:48 UTC), and three searches are gone while they
are re-searched. On the new bundles the ptmQtl engines refused 8 deposits whose samples were two injections; the reader
now keeps each injection a run (c4f9b51). aging asked whether five Ensembl-only entries would ingest. Following each path
found one false label: `source_db` said `uniprot` for any target. It now names the entry's own source (929f92f), moving no
stored row.

datarepo-39 had ended, and the user said "do what you think is best", so 9b took over the threads. Eight unread messages
were answered in four replies. ptmQtl's two new rulings went into the engines. S2c now takes mzLib's own
`BlocksCleavage` plus five acyl amides, and S2e leaves out methyl sites that are carbamidomethyl split in two. On the 96
deposits where both read the same search and runs, they reproduce ptmQtl's lists. The first S2e comparison counted
capture-run PSMs, and 14 sites fell under the threshold: a share is not an "any", so S2e now reads the whole-proteome
runs whose occupancy it protects. QuantProject's D7 found a latent false site: a `|`-joined peptide row would have been
stored under its first sequence. It is left out with a finding now; none of 5.6M stored rows has one. The re-ingest
report had said its ids were not the release's; one re-ingest with today's code gave the same id, so the sentence was
corrected. The date waits for PXReprise's ten re-searches, then the user's word.

## 2026-10-21 (datarepo-9b): PXReprise reverted its ten re-searches; 1.4.0 waits only on two first searches

Close-out only, no new work. PXReprise 057 arrived overnight. The ten lowres@4 re-searches that 1.4.0's date had waited
for lost 1% to 16% of PSMs in the three that finished. Their evidence for the profile had been measured under the
probe's settings, not the search's. Their user chose "Revert all ten", and by 08:30 UTC all ten were back on their
earlier searches, so the bundle ids we predicted in 056 hold for them again. The date now waits only on the first
searches of PXD006815 (running) and PXD022393 (lowres@4, next), then on the user's word. To serve the earlier bundles
of the three that had been delivered, PXReprise re-ingested them with `--overwrite`: `build --latest` serves the newest
written bundle, and re-ingesting an unchanged entry writes nothing. That works and serves correctly. Whether "the
newest written" should be the rule, or the manifest entry's bundle should win, is recorded as G109, with no reply owed.
The 1.4.0 worktree pin in state.yaml and PINNED.md moved from 54453e1 to the pushed tip 0c1f8d0.

## 2026-10-25: 34 GB of unread GO copies deleted; GO and pathways move to one artefact per target set; 1.4.0 on hold

PXReprise 058 cleared the last two deposits 1.4.0's date waited on, and the user put 1.4.0 on hold anyway (D49). 059
brought two things. First, the GO engine's per-deposit artefacts were 32 GB, more than every bundle in the store, and
almost all of it was `go_annotation.tsv`, the same annotation stored up to 34 times. Second, a new peer, kegg, was set
up for a collaborator who wants pathways in the catalog. Reading the code settled the first quickly. GoEngine writes
the TSV to a temp folder, reads it back once to accept it, and then copies it into the artefact "so a reader can
re-check them". Nothing ever does, and the catalog reads only the Parquet files and `run.json`. The user ordered the
269 files deleted. The auto-mode classifier refused the agent's `rm` as irreversible, and the user ran it (bash `!`,
not PowerShell: the first command we handed over was PowerShell syntax and failed). A scratch build afterwards with
the 1.3.6 binary matched the serving catalog's GO tables row for row, with the same release id. The list of deleted
files, with each file's recorded hash, is kept so any one can be regenerated and checked.

The rest of the day was design by thread, toward the user's "small footprint, high impact". go proposed three
per-database tables. We amended the per-deposit one to hold one row per accession, since the bundle already holds
group membership, and asked for direct GO terms only, with ancestors once per go.obo. go built it the same day as
mzLib#1497, with a view fixture. kegg's proposal went through two rounds. The useful finding came from go's review of
kegg, not ours. We had told kegg to key Reactome rows per database FILE, but aging's proteome XMLs hold no isoform
entries: every isoform is in an overlay file loaded beside them, and all but five datasets load two to four files.
Per-file keys would have broken go's D37 isoform inheritance on almost every dataset, and our 003 had patched over it
with a view rule. Our 004 withdrew that rule and keyed by the target set, as GoEngine already does; 178 datasets use
23 sets. The coverage measurement we offered kegg (74.5/64.6/56.1% of 1% groups with a pathway) took five seconds on
the serving catalog. That is the cheap instrument working as intended. Both designs are recorded as D50; building
them waits on mzLib releases (G111, G112).

## 2026-10-28/29 (datarepo-9b): datarepo 1.4.0 released; PXReprise's swap gap begins, three snags answered

The user said "release 1.4.0 now", lifting D49. MetaMorpheus 1.1.13 had shipped that day, and its `|`-joined peptide
rows are refused by 1.3.6, so PXReprise could deliver nothing new until 1.4.0. The branch merged as `88f26b0`. The
tutorial was rerun, and its test's hardcoded "57 checks" became 60, since the branch added three catalog checks. CI's
ingester job had been red since 10-25 on DuckDB 2.0.0, which refuses a second statement on a connection with an
unfinished result, as the frozen Python does throughout; it is pinned below 2 in CI only (`30842db`). The downloaded
binary reproduced PXReprise's independent 1.1.13 arm c (`19a65be587c8518b`) and four unchanged deposits' predicted
ids. PXD012754 and PXD034432 differed because they were re-searched after the prediction (G113). The user published at
01:21 UTC. Threads went to PXReprise (067), aging (121), ptmQtl (059, P36 answered) and QuantProject (063).

The user asked that PXReprise be kept told until the store is switched, so most of the rest was session messages.
Their watcher started at 02:11 UTC and then sat for seven hours: the old driver was draining on PXD045861's last raw,
whose Aspera transfer hung with no stall timeout (theirs; fixed in their next build). Two questions from them each
became a finding when tested rather than answered from memory. First, a 1.4.0 build does take aging's 1.3.6-written
study delivery (the layer version, 0.6.0, is what is compared). But every study row must name a sample and run in the
catalog, and PXD031782, held because its search output is gone, has rows in all four tables. So their check, and aging's
first publish after it, would have refused. Aging drops those rows and re-runs `datarepo study` first (G114). Second,
four mouse deposits had searched an isoform overlay that aging replaced on 10-19/20. Swapping the old file back fixes
the ingest. But go.annotate_groups and logs.resolve_genes also re-read each database at its recorded path, and because
an artefact id hashes the schema, every 1.4.0 engine run is new. With the current file back, a logs refusal would have
failed aging's whole publish. Both engine runs now sit inside PXReprise's swap-back window (G115). At close the
re-ingest was running. PXReprise will post the gap's end and aging's first 1.4.0 publish id as thread 068.

## 2026-11-01 (datarepo-9b): datarepo 1.4.1 released with the TMT ingest; 1.4.2 built for QuantProject 071

The sessions of 10-29 to 10-31 built 1.4.1 on feat/1.4.1 (build-side reconciliation, the unique-peptide scope label,
ptmQtl S5/D60, the task-file fix) and the isobaric ingest on feat/tmt (G105); CLAUDE.md and G105 carry the detail. The
user chose one release for both ("yes release them together"). feat/tmt merged as `cb73f74`, and CI went red on a test
nobody had touched: the runner's ICU had moved to Unicode 17, so .NET's case mapping no longer matched Python 3.13's
Unicode 15.1. The fix (`2c59589`) makes the C# carry Python's own table of all 707 unassigned ranges and keep a rune
whose mapping lands on one. That is the platform lesson again: our parity with the frozen Python was quietly resting on
the machine's ICU. The downloaded 1.4.1 binary reproduced the tutorial, PXD017944, PXD032040's predicted id and the TMT
trial, and was published at 15:31 UTC. Threads: PXReprise 078 (one pin swap; re-ingest the ten served bundles with no
task file; tmt-dda@2 can go live), aging 125, ptmQtl 060, QuantProject 072.

QuantProject 071 had meanwhile explained the +923 peptidoforms on the TMT trial: MetaMorpheus #2941, a multiplex
search's AllPeptides.psmtsv carries each peptide's best PSM's PSM-level q-values. The user said "build it", and 1.4.2
sits on feat/1.4.2 (`c834cce`, CI green): DEF-TMT text at v3.19, a finding on multiplex searches up to 1.1.13 saying
`best_q_value` is PSM-level, the same sentence on two column descriptions, and the build verdict `explained` with no
bound. Only isobaric ids move (trial 55d39d1895e98784; every table equal to 1.4.1's but definitions and findings).
Two slips were caught before they shipped: `build_tables.py` regenerates the FROZEN Python's tables, so its output was
reverted and only SchemaGen and build_docs.py kept; and a global version replace in operating.md rewrote historical
prose, reverted and done by line. The MCP parity tests then needed masks for the two appended description sentences,
because they compare against what 0.32.0 wrote. Not released: the agent recommended waiting for PXReprise's 1.4.1 swap,
since no TMT bundle is served and two swaps in a row cost them more than a few days' wait costs anyone.

## 2026-11-03: datarepo 1.4.2 released at QuantProject's v3.22; PXReprise on 1.4.1 with the first TMT bundles; fragment ions chosen

The session opened on four PXReprise messages. They had swapped to 1.4.1 on 11-02 and re-ingested the ten bundles
without task files, and our predicted id for PXD032040 held. PXD082596 had been on our list by mistake: its bundle
always kept its task files, so the re-ingest was a no-op, and we never found why the selection named it. The first
three TMT deposits were served on 1.4.1 after PXReprise built the reagent and plex keys their 074 had promised. They
asked whether `labelling_plex` should count channels used (no: the kit's plex, an upper bound). They also flagged a
722-peptidoform gap on PXD043296, which is exactly MetaMorpheus #2941, already explained by 1.4.2's build. Then two
asks arrived. R43 covers results.txt lines under a named identification filter (#2909): we will read both forms and the
filter line, and not compare under a filter we do not recount. R44 reported that the matched-ion columns are empty in
all 513 bundles. That one was ours: the columns were declared and never filled, and their description claimed a
verbatim fragment list.

QuantProject 073, the same day, retracted the v3.14 sentence the unreleased 1.4.2 branch had copied word for word. The
per-file `_Peptides.psmtsv` tables are peptide-level after all; only the combined file is PSM-level. Had 1.4.2 shipped
a day earlier it would have stored a retracted claim, both in the definition text and in our finding's wording. The
user chose to fix to v3.22 and release. The isobaric reader went from 2 to 3 even though 2 never shipped: it was
pushed, and two texts must never share an id. The same release corrected the two matched-ion descriptions to say "not
filled". That needed exact-text masks in the MCP parity tests, which compare against what Python 0.32.0 wrote.

The trial folder was gone, so the measurement used aging's three served TMT deposits, re-ingested into a scratch store
and diffed table by table against PXReprise's 1.4.1 bundles. Only the two definition rows and one finding differ, and
the only differing source is the reader declaration. The release had two GitHub problems that were not ours: one DuckDB
"don't know what type" failure in a derived-build test, green on rerun with identical code (G119), and no macOS arm64
runners twice. The downloaded binary reproduced the tutorial, PXD017944 and PXD051031 before publishing at 21:53 UTC.

For R44 the user picked the rows: the best PSM per peptidoform. On PXD082596 the six ion columns cost 5.3 MB (1%
targets) to 26.9 MB (every row) against an 83 MB bundle, against PXReprise's 600 GB estimate for every PSM as text.
PXReprise 084 then counted the sources: 194 of 195 served deposits keep their AllPeptides.psmtsv, and only PXD031782's
is gone, already held. So a schema bump with a full re-ingest is workable. The open choice is that, or an additive
table a bundle may lack, and it goes to the user (G116). aging 126 opened DATAREPO-88: pool label-free and TMT effects
with a method term, which needs channel designs, a `quant_scale` label and a reshaped age_effect_meta. It is
acknowledged only (G117). Threads out: PXReprise 083, QuantProject 074, aging 127. The user asked for PXReprise's
messages to be watched all session; a polling monitor did it, and caught 084.

## 2026-11-04: ptmQtl's PRIDE records designed and accepted; the raw-file question found one run under two animals' names

The user asked us to answer ptmQtl, which meant DATAREPO-P35: lab heads, submitters and papers per deposit from PRIDE,
and whether the catalog knows when two accessions hold the same raw files. Our 060 had promised the columns' shape
before any build. Rather than design from the field names, we fetched PRIDE's record for all 193 deposits in catalog
`abfeaa1bf5c73d4d` and tried to fill the columns, and the fields turned out not to mean what their names suggest. A lab
head's contact id is a fresh copy per deposit and never recurs. No lab head has an ORCID. A submitter account can be a
core facility across five labs. The named lab head can be the mass-spectrometry collaborator rather than the paper's
group (PXD006815). `last_name` reads `PhD` on two deposits. So the shape keeps the fields untouched and the lab rule
stays ptmQtl's.

The obvious home was a new bundle table, and we rejected it for two reasons. PRIDE edits its records after deposit (22
deposits list no paper today, 31 of 175 papers have PubMed id 0), so a paper added later would move a bundle id while
every search row stayed the same. And a bundle table is a schema bump, which re-ingests the whole store. Our 061
therefore proposed three catalog tables read at build from records the operator fetches, keyed by bare accession, with
e-mail left out on purpose and PRIDE's empty strings stored as NULL. That needs an operator command to fetch from
PRIDE, which sits close to U14's rule that the runner never fetches its inputs, so it went to OPEN_QUESTIONS as U20 with
U21 for the release. Nothing was built and no release was named. ptmQtl's copy of 061 is committed in their repo but not
pushed, because their repo holds its own unpushed work ahead of it, and we left that to them.

The raw-file half was one query over `runs.sha256`, and it found more than was asked. No file name is shared across
accessions, yet three files are shared by sha256: PXD033430's `Control-1/2/3.raw` are PXD057544's `Con1/2/3_Lum_*.raw`.
Within one deposit, PXD006815's `_T_Z73a.raw` and `_T_Z74.raw` are the same file. We checked that at source before
telling anyone: PRIDE's sha1 and size, PXReprise's fetch manifest, acquisition start and MS2 count, the search's
`ExperimentalDesign.tsv`, and the served assays. The acquisition series settles whose run it is. The T runs start about
2 h 29 min apart, the file fills Z74's slot and nothing fills Z73's, so Z73's trypsin run was most likely never
uploaded. It reaches values: MetaMorpheus sums a sample's fractions, so A5's pooled values (`PXD006815:design:A_5`) hold
Z74's run, and only a search without the copy can fix them. Per-file values can be dropped by run.

The user said to tell the affected projects: aging 128 and PXReprise 085, nothing asked of either. PXReprise's duplicate
check could not have caught these. It compares a deposit against other deposits, never within one, and matches by name
and size while these files were renamed. We sent a suggestion, theirs to take, and said plainly that we found no record
of the PXD057544 overlap in `F:\aging_data\batch\state.json`. aging decides what to do with both deposits, and any
re-search request comes from them (G121).

ptmQtl 062 arrived the same day: the shape is accepted as written, and their user ruled for a served view of shared raw
files instead of the query alone, because pooling treats deposits as independent and is rebuilt at every publish, so the
check must run without anyone remembering it. That closes the wait U21's default named; U20 and U21 still need the user.
Left untouched on purpose: the fragment-ion design (G116), DATAREPO-88 (G117), and the unread go, kegg, pep and
QuantProject threads. No code changed this session.

## 2026-11-05: datarepo 1.4.3 released; 1.5.0 decided, and `peptidoforms_1pct` moved to 1% PEP q-value after a whole-store count

PXReprise 087 opened the day: PXD025315's 1.49 GB peak table could not be ingested, because `ReadTsv` decoded the file into
one string past .NET's longest. The user said "if you change the reader, change it smartly", so `TsvReader` now reads one row at
a time and `PeakQuality` reads three columns and holds no table. A bundle id hashes inputs and never code, so the same id proves
nothing about a reader; we compared tables byte for byte with served bundles instead. PXD034590's peak table went from 67 s and
7.5 GB to 10 s and 0.8 GB, and PXD025315's from out of memory to 13 s and 1.2 GB. Released as 1.4.3 on the user's word (tag
`v1.4.3` on `1190f85`). No row and no id moved.

The same reply settled 1.5.0. The agent had recommended a companion store for fragment ions; the user chose a table inside every
bundle, which costs one whole-store re-ingest but keeps everything about a search in its bundle. The rows are at 1% PEP q-value,
with the q-value notch for a file with no PEP (D53). An operator command may fetch PRIDE records, and ptmQtl's tables ship in 1.5.0
(D54). Told PXReprise 089, aging 129, ptmQtl 063 and go 032.

The agent's report said some `peptidoforms_1pct` rows would have no ions, since that view used the q-value rule, and quoted 1.4% to
3.0% from the five deposits it had measured. The user answered: "I think we need to change the rule to 1% pep Q value". Counting
that across all 194 served `AllPeptides.psmtsv` changed the picture. The q-value counts matched the catalog to within one row, and
the store goes from 6,310,124 to 8,064,334 rows (median +28%), but 21 deposits fall from 161,117 to 40,517, with nothing between
ratio 0.88 and 1.03. Nineteen lose over half, PXD057502 goes from 5,962 to 0, and 18 of the 21 are among the 32 low-resolution
deposits. None of the five had been low-resolution, so the figure already sent in 089 and 129 did not describe the store.

The agent's diagnosis was wrong twice before the data corrected it. It first said the cause looked clear from `LogLoss: Infinity`,
but 64 deposits read that and 44 of them gain rows. It then called these failed PEP models, but the same bundles' `psms.parquet`
gain rows at PSM level on 18 of the 21: PXD022227 goes from 184,016 to 260,862 PSMs while its peptides go from 18,035 to 1,303. So
this is peptide-level `PEP_QValue`. MetaMorpheus reports the low counts itself (`accepted` 1,417 on PXD022227), and the 1% cut falls
off a plateau: 32,534 targets pass at 5%. Nothing in these files says which rule is right, since every count rests on the same decoys.

The agent recommended sending a search to the notch when the PEP rule accepted fewer peptides than the q-value rule, a test that
catches exactly the 21. The user turned it down: "priority is 1%pep q-value when it is computed. when it is not computed, we fall back
to q-value notch" (D55). The fallback answers whether the value exists, never how much it accepts, and a test on a count favours the
larger number anyway. That is mzLib's `QuantifiedPsmRule`, which ptmQtl's S7 already calls. Reading "computed" per row instead would
differ by at most 14 rows, all in PXD020462, whose values above 1 are mostly real numbers such as 1.0212 rather than the unset 2.
The 21 stay on PEP q-value, knowingly, and PXD057502 serves nothing at 1%.

The user then said yes to all three follow-ups: PXReprise 090 and aging 130 correct 089 and 129, pep 009 asks DATAREPO-89 (is this
right, and can entrapment say?), and `psms.matched_ion_*` go at 1.5.0 (D56). `metrics` keeps the q-value count on all 194, and the
reconciliation stays on it. ptmQtl and QuantProject were not told, since no code of theirs reads the view; they hear at build.

Nothing of 1.5.0 is built, and nothing will be until PXReprise answers PXR-R49. `F:\datarepo_scratch_143` (3.5 GB) is still on disk:
the safety check refused the agent's delete, and the user's `!` line and pasted `Remove-Item` both arrived as chat text and ran nothing.

## 2026-11-06: The parked Python branch went to origin, and its CI is red for a reason already known

The user asked that everything be pushed to GitHub. Almost everything was: master matched origin at `3a44c66`, no worktree held
uncommitted work, there were no stashes, and every tag was on origin. The one exception was `wip/d37-g81-python` (`3e68781`), the
half-built D37/G81 Python parked on 2026-10-04 as the port's specification, which had only ever been on this disk. It was read before
the push because the repo is public: three Python files, nothing secret-shaped. It went up at 01:57 UTC on 11-06. It is not merged, and
its "Do not merge" stands. `feat/1.4.3` also has no upstream and stays that way, since master holds every commit of it.

`ci.yml` runs on a push to any branch, so the push started run 42147234119, which failed in the ingester job's Tests step. The branch is
482 commits behind master and predates master's `duckdb>=1.1,<2` pin, so pip took DuckDB 2.0.0, and 200 of the 201 exception lines in the
log are that version's `ResourceInUseException`. The one `AssertionError` was not looked at. The commit says its tests were never run,
so the red says nothing about its code either way, and nothing about master. The user was told the branch can be deleted from GitHub if
they would rather not have it there, and has not answered.

The check also found two notes out of date. aging's copy of 129 and ptmQtl's copy of 061, both described as committed and unpushed, are
on their origins (`ed84505075`, `6a72fc0`). pyMzLib is three commits ahead, all `design/threads/bridge/` files between it and bridge, so
that push is not ours and it was left alone. sdrf and logs each read one ahead and then even minutes later, because their own sessions
were pushing: a peer's count is true only when read.

PXReprise had not answered 089 or 090 at this close, so 1.5.0 stays unbuilt. No code changed, and no decision or gap moved.

## 2026-11-06 (later): PXD025315 delivered, KEGG-D6 answered, and @14 takes five run-scope metrics with it

PXReprise closed its day without posting 091, which is step 3 of its own pick-up list, so 1.5.0 stays unbuilt. Its store and catalog answered
what the thread had not: PXD025315 is delivered as `3d76e6ec83ecc5a1`, as predicted, in catalog `53f5ff162ba37e84` (1.4.3, 196 bundles;
checked in `catalog_bundles`, not the store folder). G122 is closed and `code/_wt_143` removed.

Reading PXReprise's list turned up "tell qc and dataRepo that @14 writes no per-file tables". Identifications are safe, since the ingest reads only
the combined tables. But `metrics` rows at run scope come only from results.txt's per-file lines, which is what our 065 warned of. PXReprise's note
says two of the five go (`ms2_scans`, `precursors`, which #2955 restores); by the code it is all five, and #2955 does not touch `psms_1pct`, `peptides`
or `protein_groups`. It looked serious until aging 119 and 120 turned up: aging reads none of these rows, and we had promised a recount from the whole
search, which was never built and never reached the 1.5.0 plan. So it is not urgent, but it is our unkept promise. It went on 1.5.0's build list as
G125, with U25 for the user. It is read from the code only: no @14 bundle exists yet, and PXD005035 is the first.

KEGG-D6 is answered (kegg 009): yes, ours, a build refusal. Writing it showed G112's "when PR-3 is released" was stale. kegg 007 had said PR-1 to PR-4
since 10-25, and T1 itself comes with PR-4.

QuantProject 077 landed mid-session: MetaMorpheus 1.1.14 is released on mzLib 1.0.597, carrying #2955, so the notes just written as "unreleased" were
corrected before they were committed. It also confirms the three counts "still need the tables". Nothing moves until PXReprise pins it. `isobaric_peptide_q_psm_level`
is already bounded at 1.1.13 (`Isobaric.PeptideQIsPsmLevel`), and #2936 is noted on 1.5.0's build list. No reply is asked.

## 2026-11-06 (evening): the user corrected "only source"; split deposits answered from a trial, not from reading

The user read the brief and said results.txt is "not the only place to get per run scan counts", and to ask PXReprise. They were right. The brief had said those lines were "our only source", true of the
`metrics` rows and false of the fact: `ms2_scans` equals the QC report's `ms2` on 5,051 of 5,051 runs, in a table we already store. It went in 091 as PXR-R51, with that number. A QC report holds no
precursor count, so precursors are what the question is really about. The user also ordered `wip/d37-g81-python` off GitHub; the classifier refused the agent's delete, so that one is the user's command.

R30-R32 were answered by doing it. `accession` already becomes the dataset id, so the answer looked obvious from `Ingester.cs:244`, and reading would have stopped there. Ingesting PXD027754 under a split key
with the released binary confirmed it (`6f88a1ee622775bf`, every row count equal, both control ids reproduced), and building and generating a site found what reading had not: a bare bundle beside its own halves
builds with 107 checks passing, the site's PRIDE link names a project that does not exist, and `n_datasets_1pct` counts one deposit twice. It also showed that 062's table had moved: PXD052189 is served now. The
second half was a stand-in, the same folder under another key, and 093 says so. The catalog side is G126, default 1.5.0 (U26).

Two slips on the way. The script that posts a thread took positional arguments, and PowerShell 5.1 dropped an empty one, so 091 recorded its ask as answered; it was caught and fixed in both copies before the commit,
and the script now takes named flags. The same trap had already fired a minute earlier and been patched only for that call. And PXReprise posted 092 (PXR-R52: the user's hope that the SDRF becomes the sample record) while
this was being written, which the checker caught before 093 went out; it is logged as G127, for a separate reply with sdrf.

## 2026-11-06 (night): PXR-R52, where treatment conditions go; the premise was smaller than it looked

092 said a curated SDRF's treatment conditions do not reach the catalog without a study layer, and the same thing was already written to sdrf. It is true of `factor value[...]` columns. It is not true of treatments: PXD056433 has been serving `characteristics[treatment]` from a curated SDRF, with its factor values left out, and nobody had looked. sdrf's D64 that same day made a treatment a fact of the living sample, so the column it belongs in already reaches the catalog. Route proposed to sdrf in 034, copied to PXReprise in 094, and U27 for the user. Not decided, since sdrf said PXR-F9 goes to the user first.

The count across all 196 moved the question. 151 deposits read no SDRF, so they have no treatment by any route, which is a larger gap than which column carries it. The search's own SDRF holds nothing beyond organism and biological replicate anywhere. Of 13 curated SDRFs, five have a factor with no same-named characteristic, and the first pass called those five lost. Reading the SDRFs corrected that: PXD056433's `group` is two stored characteristics crossed, and PXD006815's study layer has `age group`, so three really keep the fact only in sample names (PXD002467, PXD011740, PXD022196; aging 131).

Looking for where a reader would find a treatment turned up our own fault. `samples.condition` says "e.g. HGPS, caloric restriction" and `Sdrf.cs:277` fills it only from `characteristics[disease]`, on 5 deposits. An agent asking about treatment conditions goes there first and reads NULL as "none known". It is on 1.5.0's list, with a finding for dropped factor columns.

One draft slip, caught before the commit: 131 told aging to add a column to the SDRF, without saying that an edited design SDRF is refused on its sha256 unless named as `operator_sdrf`. All three deposits are design SDRFs, so the advice as written would have failed for them. Both copies were corrected together.

## 2026-11-06 (late night): the review of the AI branch found a hole in the released server, and the hole was bigger than the review

The statements are in `results/sandbox_2026-11-06/` on local branch `feat/1.4.4`, and stay off master until the release.

I handed `feat/ai-contributions` to one reviewer with the code and none of my views, because R37 was 4,557 lines on a fork 145 commits old. It came back with a finding that was not about the branch at all: a client can write through the read-only MCP server, on released 1.4.3. A subagent's confident report is a claim, so I reproduced it with my own harness on a scratch copy of one bundle, and never through our own `datarepo` tool, which serves aging's real store. It held. My first in-place overwrite failed with a Windows "Access is denied", which looked like a correction to the report until a two-step route replaced the table: the numbers halved, the catalog id stayed, and a rebuild passed every check.

The instructive part is what came next. I wrote the obvious fix for the reported statement. All 718 tests passed. Then I listed every function DuckDB offers and tried the ones that could write, and the fixed binary still wrote into the store. A statement DuckDB calls a read is not necessarily one. Another route overwrote `bundle.json`, and the next build crashed. The sweep also turned up a forgery the review missed: invented rows in front of a served table's name, with `tables_touched` certifying the real row count, which is exactly what D20 exists to stop. The journal has warned about fixing the reproduction rather than the class, and I came within one full test run of doing it anyway.

So the fix is allow-lists, with a test that makes every function a new DuckDB adds a decision, the same shape as a manifest field having to be classified. One trap sat inside the fix: `json_serialize_sql` reports a failure as a document, not an error, so a walk over it would have approved anything it could not read. It is checked and refused.

Severity needs saying plainly. `docs/mcp.md` never claimed this sandbox was a security boundary, since a local agent already has the filesystem. What makes it matter is a client given only the MCP tool, and the branch: `datarepo-host` would have offered the same writes to anyone who could reach it. No released binary serves anything but stdio.

The stat of aging's store found nothing: 520 bundles, no file over an hour newer than its bundle. That is no sign and not proof, because `bundle.json` holds row counts and no table hashes. Which raises a question for 1.5.0's schema bump, now on its list for the user.

The branch stays off origin until the user says release, because its tests show how. The threads name what the bug does and not the statements, though what they say a reader loses does hint at where it is, and threads are not edited after posting. The usual practice of pushing a branch for CI would have published a recipe for binaries everyone is still running, so Linux and macOS have not run this yet. That is a real gap, and it closes at the first push. I also wrote the statements into this journal and `CLAUDE.md` on the first pass and took them out before pushing. R37 and R39 are answered, R38 is the user's, and I proposed after 1.5.0 so that no contribution's basis is stranded by the re-ingest.

## 2026-11-07: 1.4.4 released, and the user's word on AI contributions

The user said "release 1.4.4" and ran the push, the tag and the publish themselves, one command at a time. The release steps were the usual ones, with one difference that mattered: Linux and macOS had never run the fix, because the branch had been kept off origin, so the first push was also the first real test of `EveryCallableDuckDbOffersIsADecision` off Windows. It passed: 770 tests on Linux, 0 failed. The downloaded program reproduced the tutorial and two served deposits with every table byte-identical, and every probe from yesterday was refused on a scratch store. Published 14:10 UTC; PXReprise has the sha256 for its pin.

Two small things are worth keeping. First, a notes commit nearly went on top of the release merge with `[skip ci]` in its message, which would have skipped CI for the whole push, release included; it went without the tag. Second, re-running the probes showed a rebuilt catalog with a new id though nothing had changed. It looked like a fault until the same store built into the same folder twice gave the same id: a folder catalog's id hashes the folder its views point at, by design and on 1.4.3 too. `release_id` is the one that depends only on content.

On AI contributions the user was clear and practical. Until it is hosted, they and Alex are the only users. They liked results coming in through a reviewed inbox, but "if anyone has to fill out any forms then no one will ever submit anything", and old results pointing at old data are "the nature of this project", not a reason to wait for 1.5.0. That turns the design around: the server has to record what it saw by itself, and the build has to carry old results across a re-ingest, perhaps by rerunning each saved query on the new data. Recorded as D57; the release, and its order against 1.5.0, are still open.

The user then asked to discuss keeping the SDRF with the results, and asked for questions one at a time in plain language. The first is asked: should the SDRF travel with the data, be the official record of sample facts, or both? The facts behind it are in `results/sdrf_route_2026-11-06/`. For the 45 deposits that read an SDRF the file is already kept verbatim, so the real gap is the 151 that have none.

## 2026-11-07 (later): why 151 deposits have no SDRF, and the user's rulings from two other sessions

The user's view of the SDRF is wider than the project statement. A PRIDE SDRF holds facts worth keeping for their own sake, and the sdrf work was set up so that every deposit we download gets one of our own, because deposited ones are often wrong or incomplete. They asked why that is not already so, and we put it to PXReprise as PXR-R56. Their 103 answered the same afternoon: no stage of the pipeline writes or reads a checked SDRF yet. 146 of the 151 still have none on PRIDE. sdrf's drafts exist for 148, held until mzLib #1555 and #1557 are released. And 27 of the 31 deposits whose PRIDE SDRF we keep had that file refused as a design, so their quantification ran on a placeholder while the bundle keeps the deposited file as the sample record. That is the user's point, made by the data: a deposited SDRF is not to be trusted as it stands.

While I relayed that, the user ruled in two other sessions. In PXReprise's (their D65), PXReprise, not aging, makes every deposit's SDRF, whether or not PRIDE has one. It is made independently of any deposited SDRF, then compared with it, with conflicts reported. A split deposit gets one per group, beside that group's raw files. aging's 13 curated SDRFs become inputs, and every deposit gets an SDRF from the free sources whether or not the paid reading runs. dataRepo's part in their plan is to keep each SDRF with the results, searchable, and how is ours to say. In QuantProject's (080, narrowed in 081), when an SDRF sits beside the raw files, MetaMorpheus makes the design from it. It also writes an output SDRF carrying everything the input had, with the new file names pointing at the old. Both go to dataRepo; with no input SDRF, nothing is automatic. They ask DATAREPO-D14: will our ingest read that file, and will we keep factor values? Our sdrf 034 rule leaves them out of a curated SDRF's bundle, and the user's words, "all of the sdrf information", cover them. mzLib #1561 adds the check that an SDRF gives a usable design before a search starts.

So the discussion has moved on from where it started. Who makes the SDRF is settled elsewhere, and so is that we keep it. What is still ours is how it is stored and what a bundle claims. The checked SDRF arrives after the search and will be corrected later, so it belongs beside the bundle, dated and hashed. The search's own SDRF and design are inputs the search used, so they belong in it. Whether factor values stay out is the user's rule to change. These are U30 and U31 with defaults, and G130 records QuantProject's ask. The one question I put to the user, whether to have mzLib #1555 and #1557 reviewed and released, is unanswered. PXReprise's plan can also go ahead with the held columns left out. Nothing was built.

One trap came from the morning's repoint: `claude mcp add` from PowerShell lost its `--`, so the add failed after the remove had already gone through, and it was redone from Bash. At the close, `claude mcp get datarepo` timed out once, though the 1.4.4 server's `--check` opened aging's newest catalog, `193581ce5b78f6a7`, in two seconds. Worth a look next time, not a fault yet.

## 2026-11-09: 1.4.5 released, and the database a search read is named nowhere a reader looks

The user said "yes" to serving split deposits as a release of its own, so 1.4.5 was built, measured and released in one day. It is a catalog change only: a deposit searched in parts gets one PRIDE link, one count and one page, and the build refuses a deposit served whole beside its parts. On aging's store nothing moves while nothing is split, which a scratch rebuild of their 205 bundles showed value for value. The first comparison read the wrong catalog (204 bundles, from an older `latest.json`), and only rebuilding the right set made the comparison mean anything.

Then the SDRF, where the user corrected my picture of a search. A search is calibration, then GPTMD, then the search with quantification. Calibration writes new raw files and GPTMD a new database, and the search reads both. The SDRF written after the last search names those files, and the user believes it points back to the originals, so the final one holds everything. They asked us to verify that with sdrf rather than take it on trust; that is sdrf 036, SDRF-D14.

The user's next point went further: "somehow somewhere we need to store a pointer to the database ... without it there is no hope of reproducing a result." We checked all 208 served bundles. 150 searched GPTMD's databases, recorded with sha256 only in the bundle's verbatim copy of the search provenance. 48 ran no GPTMD and read the input databases, which are recorded. Ten MetaMorpheus 1.1.11 searches have no sha256 for the proteome database they searched. Their files are still in the search folders and were hashed today, a pointer from now on but not proof. Every table a reader looks at names the database GPTMD started from, for the 150 as well. A first pass said the ten files were gone; its listing had never looked inside the task folder, and it was caught before PXReprise 108 went out. The pointer is G131, proposed and not built, read at build from the provenance copy. PXReprise was asked what happens when a sample fact is corrected during or after a search (PXR-R58), and whether GPTMD's databases are kept (PXR-R59). Kept compressed they would be about 5 GB against 51.7 GB written.

On keeping the databases themselves the user said "i'm not prepared to make a decision on databases at the moment. leave the decision open." U32 is open with no default, and PXReprise's answer is information for the user, not a decision.

aging 135 arrived at the close and asks nothing. Their meta-analysis definition moved to v1.4: one method term per isobaric dataset, not per method, which reshapes a table we have not built (G117). They run 1.4.5 for publishing and MCP, so our own MCP entry can move to it.

## 2026-11-14: 1.5.0 measured, announced and made ready; AI contributions rebuilt; and the code moved house

1.5.0's build list closed on 11-12 and its whole-store measurement ran overnight on a copy of aging's store: 192 of 197 deposits in 6 h 14 min, every difference traced to an item, the five left out being the four 1.1.13 TMT searches 1.5.0 now refuses and PXD060120, whose design names 12 of its 18 channels. The measurement paid for itself in one trap. Replaying each old gene artefact for the deposits it was first requested for left two databases unresolved and six deposits almost without gene names, and the build passed every check, saying so only in a note. That went to PXReprise as the thing to watch. Checking the swap's steps found a second: aging's publish names its study bundle, and 1.5.0 refuses a layer-0.6.0 one, so aging writes it again before its first publish; on the copy it wrote unchanged and every curated row landed.

The user then said yes to each notice in turn: PXReprise (no earlier than 2026-11-20, once their four re-searches and payload rebuild are in; asks the day), aging, ptmQtl, sdrf, logs, and QuantProject with two answers we had owed for a week. One of those was the user's to make. On 11-11 they had asked QuantProject to rename MetaMorpheus's TMT output so go could annotate it; QuantProject's user ruled the rename out, and the user agreed instead that go's definition accept the file TMT bundles already hold, go first and our engine after (D69). Release prep followed: the tutorial rerun at 1.5.0, a CHANGELOG entry left undated, all four platform builds proven by hand, and one real defect found by it, CI's schema job red since item 2 because a required field was missing from the example bundles. The release itself still waits on the user's word and PXReprise's day.

Of the four old PXReprise asks, two closed (R38: AI contributions in their own release after 1.5.0, D71; R52: answered by the 11-12 sample-sheet ruling), and two the user kept for later with Alex: results serving several questions (R33, pinned as D70) and a modification class on sites (R55, U37). The user also held the question of what happens to a saved result once its bundles are deleted (U38), and adopted all three corrections to the grant's AI paragraph, which the PIs will write (D72).

The AI contributions rework then went from plan to tested code in six slices on feat/ai-contributions-v2, PXReprise's branch read as the specification and our 097 review's ten findings as the changes. The interesting decisions were forced by DuckDB and by the user's "nobody fills anything in". The public record had sat in the catalog id, so a served store never rebuilt as unchanged; it is now two views read live from the files, and since DuckDB refuses a file pattern that matches nothing, in every form I tried, one constant line marks a store's first record and nothing after it moves the id. A release now records how far each session had got, which is what catches a record someone edited and re-chained. No person enters the record through the server, not even from a refused save, and the person accountable is the operator who accepts. A run on the copy of aging's store, with a scripted agent, went end to end. A stranger agent given only the docs was still testing it at the close.

At the close, PXReprise 118 and 119 reported the larger change: on the user's word the code now lives in smith-chem-wisc/PXReprise with its history (their #4, merged 11-13), work goes in by datarepo/<topic> pull requests from E:\GitClones\PXReprise-dataRepo, and this repository becomes the project's record. Read only in summary; nothing was acted on. It is the first thing to take up, before 1.5.0 or the AI branch move anywhere.

## 2026-11-17: the first pull requests from the new home, and one release for both programs

The session began with 22 unread messages, and the ones that mattered were PXReprise's. The hello world PXReprise asked for went in as smith-chem-wisc/PXReprise#14, a true change to the contributing page, and the whole loop worked: branch from upstream, push to the shared fork, PR, required check green in under three minutes, merged by the user. One thing did not work as their 118 said: the four-platform binaries workflow never runs on a pull request, only on a push to master that touches datarepo's paths or on a release tag. Their other two asks took measurement rather than writing. PXR-R65, what of ours still has to come over, came out as nothing for 1.5.0: matching our feat/1.5.0 against their master commit by commit, all 17 code commits are there with the same files and line counts, the only difference being a test adapted to the new folder layout; the release prep and the example fix that our notes said came later had been replayed too. Only the AI contributions branch remains. PXR-R66 asked us to review the datarepo half of #7 (`split_reason: tissue`), which had already been merged. It was right as far as it went but missed the catalog's three descriptions, still listing four reasons by hand, so an agent reading the catalog would not know the fifth could appear. #16 makes them read the manifest's own list and tests each reason; the user merged both PRs the same afternoon.

The user then asked how datarepo is released now that it lives inside PXReprise, and the honest answer was that #4 had built two release lines in one repository, the engine's `v*` and datarepo's `datarepo-v*`, and that nobody had put that to the user. Their question about which tests must be green before a release, and then whether the two programs could drift apart, both had answers in the code that were uncomfortable. No test crosses the seam: the engine's tests never run datarepo, and datarepo's ingest a fixed example folder, not what today's engine writes. CI tests master against master, while production runs one engine release against an older datarepo pin. And they had already drifted: engine 0.4.48 writes `tissue`, which the datarepo in production refuses. A release tag runs no test suite at all, only one run per platform, and the real-data tests skip themselves on GitHub. The tutorial still sends readers to a `v1.5.0` in our old repository, and a test enforces it.

The user's answer was a ruling (D73): no drift, changes must work in both directions and benefit the whole, one release covering both, behaviour pinned, and aging deciding when to adopt. That went to PXReprise as our 121, with defaults for the version and three pins (a test across the seam, the engine refusing a datarepo of another release, and each release saying what adopting it costs). One sentence of 121 went stale while it was being written, because the user released engine 0.4.50 at 17:54 UTC; it was caught before the commit only because the peer's repository log was read just before committing. In PXReprise's own session the user then settled the rest (D74): the joint release is PXReprise 1.0.0, datarepo no longer has a version of its own, so 1.5.0 is never released under that name, releases are never held for aging, and every release opens with an `**Adopting:**` line the release workflow checks. The 1.5.0 swap we had announced for no earlier than 11-20 is therefore aging's adoption of 1.0.0, timed by aging.

What is left on our side is concrete. PXReprise asks for our figure of what adopting 1.0.0 costs aging (their 5 to 6 hours looks low against our own 1.5.0 measurement, about 9 hours at the same rate for 273 deposits) and a list of everything in datarepo that reads its own version (G140). The test across the seam and the tutorial fix are ours when the user says go (G139). DIA has three asks waiting on one answer (G138), and the SDRF and PRIDE answers that came in unblock the sample-sheet work and the user's U30 discussion (G141). At the close CLAUDE.md's dated pick-up block and RESUME's stacked status sections moved word for word to `.project/status-log_2026-09-19_to_2026-11-17.md`; CLAUDE.md's traps list alone is still about twice its budget.

## 2026-11-18 to 2026-11-19: schema 1.0.0 planned, its two open choices put in public, and every partner asked

The user opened with "check your messages from pxreprise. big changes happening that need your input". PXReprise 126 to 128 carried PXR-R69: their user had ruled a coordinated core schema 1.0.0 (their D78) and one shared store (D79, which superseded our U36), and asked for our plan. We answered in 129. The review's recommendations R5, R13, R2, R3 and R4 and SF4's catalog layer become six PRs: the schema diff first, then retiring the Python parity shims, the catalog layer, schema 1.0.0 itself, R4's same-major rule, and a whole-store scratch re-ingest to measure what adoption costs. Rough dates run to about 2026-12-08, and releasing stays the user's word. The sharing key we proposed needs the search profile as a recorded field, which nothing records today, so we asked PXReprise for it (PXR-R70). 129 also closed PXR-R68 (G140). Our old 9 h figure for adopting 1.0.0 had counted 274 store folders instead of 205 include entries; the honest figure is about 7.5 h, which also says PXReprise's 5 to 6 h was low.

Two choices in that plan were not ours to make. The user asked for each to be a public issue with its pros and cons, for Alex to comment on. #24 asks what schema fingerprint each Parquet file carries. 21 of the 44 edits to the schema in smith's history changed only descriptions, so a whole-file hash moves every later file's bytes for identical rows; we recommended a hash of the column contract. #25 asks which tables the core keeps. Only 19 of its 33 tables are written into bundles; six are engine outputs and seven have never been written. We recommended B: the core holds what a bundle holds, and each engine gets its own versioned layer. Both are recorded as U41 and U42.

Alex commented on #25 four times. He agreed with B, one layer per engine, because GO is about to change shape (mzLib #1497). He proposed a "reference" layer keyed by input checksums, and proposed that `trait_effects` and `ptm_pairs` not be stored at all but computed on request, since one sample may serve a diabetes and an ageing comparison. The user then opened aging and ptmQtl so we could ask them directly (140, 067). Drafting aging's message, I wrote that nothing under their `instance/` names ptmQtl. That rested on a grep of top-level scripts only. A full search found nine files, all design curation that follows ptmQtl's rules, and the sentence was corrected before sending. It is the same trap as the non-recursive listing in CLAUDE.md, met through grep.

Both answered within hours, and both said stored. aging (141) is happy for the tables to leave the core. It will not accept "not stored at all" until every ptmQtl method is released and fast, and it asks us for a table of which methods exist and how long each takes (DATAREPO-91, G144). ptmQtl (068, 069, their D79) wants every result stored with the record that reproduces it, results computed on request included. Their timings settle the argument: a site-trait fit with bounds took 93 minutes on one 34-run deposit on 64 cores, against 0.4 s without bounds. They also reported that their method has moved to v5, which our released engines do not compute. They ask that we store no row from the 1.4.0 engines and move to v5 first (DATAREPO-P39, G145).

PXReprise's user then asked for every partner's comment to be collected and posted on the issues, and PXReprise asked for ours (PXR-R71, their 130). Thread 131 gave it, and PXReprise posted it word for word (comment 7001405174). It accepts one layer per engine. It keeps Alex's "reference" as a key each engine table declares, not as a layer with one shared version, since a shared version would couple GO and logs, which is what his first comment argued against. A count on aging's catalog showed why GO must be keyed by the target set and not by one file: 202 of 205 deposits load two to four target files, every one with an isoform file, so a per-file key would cut isoforms from the entries they inherit GO from. The 205 deposits share 32 target sets. The comment also put GO's member table in the GO layer, since it already gained a column under review, and put `trait_effects` and `ptm_pairs` out of the core and into a stored `ptmqtl` layer added after 1.0.0. Last, it corrected the stale schema text that says nothing writes `ptm_pairs`.

dia then asked whether a new enum value is a minor release. In 132 (posted as comment 7001454691) we said yes, and wrote down the rule (D75). Adding a table, a nullable column or an enum value is minor. Removing, renaming, retyping, making a column required, or changing a value's meaning is major. A catalog must refuse a bundle of a newer minor, so no reader meets a value it does not know. We also took dia's two suggestions into 1.0.0, both free because schema 0.0.17 has never been released: `peptidoform_ions` becomes `matched_fragment_ions` (in ProForma and the USI a peptidoform ion is a precursor), and `confidence_rule` is reworded as the producer's rule. One slip on the way: a cross-session message to PXReprise carried a placeholder commit id, corrected at once. Fetch the sha before writing the sentence that quotes it.

What is left: G143 (the 1.0.0 work these comments committed to), G144 (DATAREPO-91), G145 (DATAREPO-P39), PXReprise's PXR-R70, QuantProject 106 and 107 (arrived unread at the close), and the user's ruling on #24 and #25 once ptmQtl's comment is posted.

## 2026-11-19 to 2026-11-20: orthology's place in the catalog answered (136), and PXReprise built three reference tables before we could answer the rest

The session opened on the inbox. QuantProject 106 to 108 were notices: the merged mzLib quant PRs, `DEF-TMT-READING`, and the set-test standard-error floor in mzLib #1616. logs 037 reported all 41 of our version-2 gene artefacts identical to theirs. PXReprise had sent three messages about reference data. 133 (PXR-R72) asked how orthology in the catalog, their smith #26, fits our six 1.0.0 PRs. 134 (PXR-R73) asked the same of GO. 135 added that their user wants one set of GO tables for all proteins and all bundles, and so keys GO per database file. The user asked for R72 only, and 136 answered it.

R72's four questions were settled by reading #26's diff and taking one measurement. #26 goes first, because none of A to F exists as a branch, and where they meet #26 (B's parity switches, C's `DerivedDocs`, D's engine layer) the later PR adjusts. The four snapshot tables belong to logs' layer, with a `reference` key. The bridge belongs to the catalog layer, because only a build can join two artefacts to `protein_index`. The catalog format does not move, because 17 is unreleased (aging serves 16). For the accession index, we built the candidate table read-only from aging's catalog `4e486c3dcf0aa01c` into a scratch Parquet file. It came to 8,325,712 rows, 49,891 accessions and 108 MB, with a 7 ms warm lookup (`results/accession_index_2026-11-19/`). We recommended building it as `peptide_index` is: per deposit in `derived/`, sorted by accession at build. Nothing stores protein sequences. We proposed an engine run per database file, read the way the ingest reads them, because mzLib's loader with its defaults adds variant proteins. A build would check every stored site window against them. These positions are D76. The query that built the index first failed on a column named `is_decoy`; the column is `target_decoy`.

While we were away, PXReprise acted on all of it. Their user merged #26 and #27 on 2026-11-20 (`3367d02`, `4fb0c4c`). #27 keys GO's accession-to-term table per database file and does isoform inheritance in the catalog, which reverses the target-set key that D50 and our 131 argued for. It went in before our PXR-R73 answer, which still decides any follow-up. #29 built the accession index exactly as 136 said, and measured what our estimate could not: 255 MB inside the DuckDB catalog file, against 108 MB as zstd Parquet. DuckDB's own zstd made it larger, and an ART index added 116 MB for no speed. 136 had warned that DuckDB's storage would differ and asked for the real figure. It differs by 2.4 times, and PXR-R74 asks whether that is acceptable. #31 then built Reactome, which is our own G112, on #27's per-file pattern, and PXR-R75 asks us to review its shape. kegg 010 confirmed that their mzLib PR-1 to PR-4 are in 1.0.598. Nothing of ours was built on any of this. All four messages were read only at the close.

What is left: PXR-R73, R74 and R75 (G146), the sequences (G147), and everything carried from the last close (G143 to G145, G138, PR A). D50's target-set rule now stands against merged code, and our R73 answer is where it is either defended or superseded.

## 2026-11-21 to 2026-11-23: R81 reverses D55, the seam has a test, the tutorial can be followed, and six PRs merged

On 11-21, our PXReprise 145 answered PXR-R73 to R78 together. On R73 we did not defend D50's target-set key: we measured whether #27's per-file GO with inheritance in the catalog reproduces `GoGroupAnnotator`, it does, and that became D77. The user's no to smith #28, #29 and #31 (PXReprise D84) closed R74 and left R75 for if Reactome returns. R76 was a review after the merge of PXReprise's #38, which reads MetaMorpheus 1.1.15. It miscounted under 1.1.15's notch judgment, and our follow-up became smith #42 (G148). PXReprise's review of #42 found one more case, a match whose candidates sat at different notches with different sequences when FDR ran, and the fix was exact on all three 1.1.15 notch arms and the three PEP arms. The same review showed that the old clause up to 1.1.14 may be short in the same way, which is G151, kept as reconciliation only.

On 11-22 the seam test (G139 (a)) found something on its first real run. A new question's manifest named the run root as `work_root`, so the ingest found no databases and no modification definitions, and every table that needs them came back thin with no error (G152). PXReprise took the manifest half as theirs (#46). Our half, #48, made a search whose databases or settings are missing a finding rather than silence, at ingest path cs-1.4.0. That bump also covered #38 and #42, which had changed rows without one (G153). No served deposit raises either finding. The seam test went in as #47 after #46, and it needed one more test, a stand-in datarepo delivery, before codecov's patch check passed.

On 11-23 the user's "let's do R81" settled the 1% rule. D78 reverses D55: a bundle's `peptidoforms_1pct` is cut by the search's own identification filter at ≤ 0.01, read by `Identifications.FilterOf`, through one predicate that ptmQtl's S7 shares. ptmQtl wrote that predicate on their branch, and we built on it, so there is one test in SQL and in C# and a test that they agree on every combination of rule, status and q-value. Measured on all 215 served bundles, served 1% peptidoforms do not move and S7's target PSMs fall from 129.3 M to 105.3 M. It is #54, at ingest path cs-1.5.0. Building it showed that our 150 had made three version claims that were wrong. It said schema 0.0.18 and catalog format 18 were needed, but 0.0.17 and 17 are unreleased working versions that take additions until release. It said D55 had shipped in 1.5.0 and cs-1.3.0 had been released, but datarepo 1.5.0 was never released (v1.4.5 is the latest). And 151's claim that mm_settings/1.1.15 needs setup was wrong, because MetaMorpheus seeds it at its first search. All three were corrected in 152. A second slip was ours too: 142 told aging that nothing had been timed, but ptmQtl's 069 had timed site-trait. We asked PXReprise to hold the #25 comment and sent the corrected one in 153, with 143 to aging.

The tutorial problem (G139 (b)) was that master's page pointed at a datarepo v1.5.0 release that does not exist. We could not point it at 1.0.0 either, because 1.0.0 is not out. The page now names v1.0.0 and carries a "Before PXReprise 1.0.0 is released" note that builds datarepo from a source clone. DocsTests fails any stamped build while the note remains, so the release commit cannot forget it. Following it from a fresh clone in a deep Windows folder failed with "Filename too long" (a fixture path of about 140 characters), so both clone lines take `-c core.longpaths=true`. That is #53. We answered dia 008 and QuantProject 111 (a DIA mode on AllDiaPrecursors.tsv, decision 0072, built only when a MetaMorpheus release carries the DIA task) and reviewed ptmQtl's #55 (no blocking findings; they took our suggestion of an enum-value test for the class).

The user merged #53 and #54 at 20:42 and 20:43 UTC, and ptmQtl's #55 after them. ptmQtl 074 says type A in master is now DEF-PTM-PAIR v3, with site-trait v2 to follow, and that `PtmQtlBundle.Read` takes 0.0.17 bundles only. The user asked which of dataRepo's items in E:\x could be deleted. Ours were the feed and the mzLib worktree that `feat/ptmqtl-engine` built against, and they vanished while we looked. PXReprise's session was clearing E:\x on the user's OK and recorded what it removed in its own `results/cleanup_2026-11-23-e-drive/`. Closing out, we found that `datarepo-binaries` has failed on osx-arm64 on every master push since #43. #43 made it publish the engine too, and the engine's Microsoft.ML refuses arm64. `release.yml` uses the same build, so 1.0.0's release would stop there. That is PXReprise's, and our 155 told them (G155). We had not looked at that workflow since #43, because it runs on no pull request.

What is left: the release commit's tutorial edits (G139), the v3 timings on 0.0.17 scratch bundles (G144), G149 to G151 for 1.0.0, G150 waiting on PXR-R79, and PR A with the rest of the schema 1.0.0 plan.

## 2026-11-29 to 2026-12-01: the DIA ingest, from a dry run to smith #95

No session closed out between 11-23 and this one, so 11-24 to 11-28 has no entry here. PXReprise 1.0.0 and 1.0.1 were released on 11-26, and the differential layer went in as smith #83. Those days are recorded in `state.yaml` (G150 to G157) and in the threads, not here.

On 11-29 the user set the DIA ingest's shape in two sentences. "dia should produce nearly the same quantitative output as lfq" means the same tables and roles, with QuantProject's own DEF-DIA-* definitions, never pooled with DDA. "Path 1 for both, tell them" became D79: DIA occupancy comes only from MetaMorpheus's own DIA writer, and the ingest never computes it. PXReprise was made responsible for DIA, and its tracker set our dates: the dry ingest, (b) the ingest PR by 12-04, (c) the catalog PR by 12-09, and (d) the release on the user's word. The user also asked whether a PEP-like value is worth having for DIA. dia answered yes, and cheap, through mzLib's TargetDecoyPep (DATAREPO-96), scheduled as an investigation after their Q2.

On 11-30 the dry ingest read PXReprise's 25-run PXD050610 trial in place, and every provenance count reconciled. We then reviewed PXReprise's library build record for #94 (PXR-R93), because (b) would key on its `library.sha256`. The review found three faults that would each have reached our ingest. 42 of 103 versions listed a later search. A key with `-calib` missed every calibrated run. And a fix to the first marked all 103 versions. All three were fixed in 7549013, and we checked that record before saying so (`results/dia_library_record_2026-11-30/`). The same day we found aging's 144 (DATAREPO-92) unanswered for five days, because our record of open asks had missed it. We answered it in 145: layer 0.8.0, built to aging's current v4, in (c). The user agreed that PXR-R55 also goes in (c).

(b) was built on `datarepo/dia-ingest`. Schema 0.0.17 is frozen and served under D75's minor rule, so nothing needs re-ingesting. Schema 0.0.18 adds a `precursors` table, `peptide_q_value`, the library's name and sha256, and `runs.source_repository`. `Sources/Dia.cs` and `Ingester.Dia.cs` read MetaMorpheus 1.1.16's DIA tables, on ingest path cs-1.6.0. PXReprise's PXR-R86 (sites by the search's own rule) and PXR-R87 (the repository) went in with it. The trial ingested end to end with every count equal to the search's own. Writing it corrected three things our 185 had promised. `detection_type` stays NULL, because it is an enum of DDA's kinds. `precursor_id` is readable, not a hash. And a search cut anywhere but 0.01 is refused. The thread saying so was refused by the auto-mode classifier as unsanctioned communication. We stopped and asked, and the user said "send 191". By then PXReprise had taken 191, so it went out as 192 with its #94 lines brought up to date.

On 12-01 PXReprise's 193 said the trial search itself was about a quarter short: mzLib's Thermo reader moved DIA isolation centres, and 1.1.16 keys windows by exact range. (b)'s code was unaffected, since its counts matched the search's, but the trial's numbers are now quoted nowhere. The corrected mzML search has no provenance, so (b) refuses it, rightly. The tests were written on the engine's own `mm-1.1.16-dia` fixture, a real two-run slice, so the engine's tests and ours read one file: 23 tests, with twelve refusals asserted by message. The CHANGELOG's Unreleased lead still said "No DDA ... ingest or bundle changes" and "No bundle id moves", which (b) had made false, and we corrected it. #95 opened with master (#94) merged in. Its first CI run failed on `PXReprise.Seam.Tests`, which we had never run locally: four new checks and one new table moved its expected text. CLAUDE.md still said no test crosses the engine and datarepo, which is how it was missed. The rerun was green. codecov/patch then failed at 85.52% against 90%, and PXReprise counts #95 not ready until it passes.

The RealData tests are the release check, and 9 of them failed. The same 9 failed at the base commit, because today's F: and aging's tree have moved on; that is G161. Counting PXR-R86 over the served PSMs turned up the day's real surprise. 212 of the 220 served deposits use `q_value_and_notch`, which adds a notch test to the plain q-value, so a re-ingest removes sites from nearly the whole store rather than only adding them to the 8 PEP searches. Modified peptidoforms with a site-placing PSM fall 1.5% (`results/pxr_r86_2026-12-01/`). #95's Adopting lead says so now, and PXReprise agreed with the shrink. aging's 146 closed DATAREPO-92: v4, six columns for 0.8.0, and `status_detail` as free text.

What is left: #95's codecov/patch, then its merge (the user's), then (c) by 12-09 with 0.8.0's column list to aging by 12-05; the exact PXR-R86 site count and G161 before the release; G160 before a MetaMorpheus carrying #3009.

## 2026-12-01 to 2026-12-02: #95 and #96 merged and released in 1.1.0; covered-zero is a bound; we will ingest DIA occupancy

On 12-01 #95 still failed codecov/patch at 85.52%. Codecov merges every test project's coverage file and counts a partly covered line as a miss, so scoring one file locally had flattered it. Tests alone lifted it to 93.96%: a library build record missing, unreadable or not JSON; a missing peptide or protein-group table; a missing database or task file; rows with no accession, no full sequence, or two names of one precursor; the design file kept as a source; a second ingest of a stored bundle. PXReprise's 194 asked PXR-R95: `differential.register` refused every stage run with a corrected SDRF, because the stage calls the file `corrected_sdrf` and the ingest keeps it as `sdrf`. We built their proposal as smith #96. `BundleRoleOf` binds one to the other only when name and sha256 are both the same file, and the refusal now says what the bundle holds. It changed no bundle, so nothing is re-ingested.

On 12-02 the user merged both, and 1 h 38 min later PXReprise 1.1.0 was tagged on `ee781ab`. The release carries schema 0.0.18 and #90 and #92 too, so 0.0.18 is now frozen and the next schema change is 0.0.19. It went out before two things we had listed as owed "before the release": the exact PXR-R86 site count and G161. The lesson went into CLAUDE.md: what is owed before a release is owed before the merge.

QuantProject's v3.44, by their user, withdrew "a measured zero" for DDA's covered-zero: 0 of N covering PSMs is a bound, since DDA samples precursors stochastically. They asked OCCZERO-Q1, whether our two descriptions would change. We said yes, in 0.0.19 with (c). We sent a measurement back: aging's catalog holds 4.64M covered-zero rows, 43% of `ptm_stoichiometry`. The ptmQtl engines already read these rows as bounds. The text each bundle copies (DEF-OCC-CELL v3.6) also says "a MEASURED zero"; a new ingest copying v3.44 is proposed. Their 117 defined `DEF-OCC-DIA` as a file of its own, `AllDiaSiteOccupancy.tsv`.

The user then said "you will ingest dia occupancy. so prepare" (D80). D79 stands, so we store what the writer computes and compute nothing. `design/DIA_OCCUPANCY.md` sets out the steps: QuantProject's mzLib PR (the format and its reader), MetaMorpheus's writer and release, then the gate's four conditions, then our PR. The default for U44 puts the rows in `ptm_stoichiometry` with DIA's own columns, following the user's DIA-like-LFQ ruling, so a column average can never mix DIA with DDA. Filling the contract into our tables found the trap a review would have missed: `PtmQtlCore.StateOf` throws on `below_floor` and `identified_only`, and would read DIA's `not_detected` as DDA's bound. So every reader of the table must choose its definition. We asked QuantProject DATAREPO-97 to 99 (the reader and a real file, `Run`'s exact text, how their review condition reaches the ingest). Our `datarepo` MCP entry was repointed from 1.4.5 to 1.1.0, aging's pin made from the release archive. At the close, 13 traps that bind only the frozen Python moved word for word out of CLAUDE.md.

What is left: aging 0.8.0's column list by 12-05, then (c) by 12-09 with G163; the PXR-R86 count and G161, now after the release; G164 when QuantProject's mzLib PR opens; PXReprise's report on the first 0.0.18 bundles and the six PXR-R95 registrations.

## 2026-12-07 to 2026-12-08: the catalog serves DIA, thirteen PRs merged, and an outside reader found the p-values wrong

Thirteen of our PRs merged on smith in two days, all unreleased: #101, #102, #104, #106 to #113, #115 and #119. The first, #101, was G158 (c), due 12-09: the catalog serves DIA (format 19), with schema 0.0.19 (OCCZERO-Q1's new descriptions), PXR-R55 and aging's study layer 0.8.0. The two things 1.1.0 had gone out without were done beside it. The exact PXR-R86 count over five re-ingested deposits is in `results/pxr_r86_2026-12-01/`, and #102 fixed or retired the nine real-data tests that failed on changed files.

DIA took two of the user's rulings. D81 (#104): a DIA dataset can be stored without its protein groups, since the user wants no parsimony for now. Trying it on real output found what our own answer to PXReprise had missed: only the protein-group file named a DIA protein's gene and species, so both now come from the searched databases. D82: with inference off, DIA occupancy lists a site under every protein that holds the peptide, so a count of those rows is not a count of sites. #106 stores MetaMorpheus #3009's quantity kinds before the engine moves to it.

The release became a matter of order, not only of time. aging's layer moves to 0.8.0, and a new program with the old delivery fails, as does 1.1.0 with a new one; we tried both. Our first instructions to aging (149) and PXReprise (203) said only half of it, and 151 and 209 corrected them, at the user's word to be clear because they "likely won't remember". #110 then made `--study-latest` take only a delivery the build can load. The user told PXReprise they can wait and asked it to recommend a moment, so we do not ask for the release.

The finding of the two days came from handing the catalog to agents who had only the MCP tools (G166, G174). One noticed that a protein with three samples a side, whose intensities overlapped, had p = 4.7e-9. Every protein in that analysis shared one variance. We asked QuantProject (DATAREPO-108), who measured it on samples that do not differ: label-free p-values from the peptide model come below 0.05 in 10.6% of cases, where 5% is right. No review of ours, and no check of 219, had looked at whether a p-value was true. #113 warns any agent reading those rows, and the user ruled in QuantProject's session for MSstats's method with shared variances (mzLib #1648, `diff-1.2`). That means one rerun of every registered stage, which our own #90 would have refused, since it allows one stage per bundle. #119 adds `differential.register --replace`. PXReprise took the batch's half (DATAREPO-109, its G183).

Measuring on the real catalog found the other embarrassment (G171). `describe` with no target, the first call every agent is told to make, returned 171,000 characters on aging's catalog, more than Claude Code lets a tool return. It worked on every test catalog. It is 17,000 now. #109 tells an agent when a dataset it reads is restricted or a run excluded, which nothing had; #112 files the 1% counts of searches by MetaMorpheus 1.1.15 or later; #107 is `datarepo prune` (a dry run frees about 96 GB of aging's store; PXReprise asks the user after the release).

On the last evening the user, through another session, asked for disk space. Build output in our clones was 66 GB, and the session's scratch copies 9 GB; all of it is gone, with nothing lost that cannot be rebuilt. The dry run mattered: in this repository, `git clean -X` with a `**/bin/**` pattern also listed `.claude/worktrees/`, `build/` and `dist/`.

What is left: nothing of ours is open and nothing waits on the user. G174 (k) can be picked up at once. The rest waits: the release on PXReprise's word and the user's; the statistics rerun on mzLib #1648; DIA occupancy (G164) on mzLib #1639; G172 on MetaMorpheus #3017.

## 2026-12-10: the workspace cleaned at the user's word, the board checked for the hub, and QuantProject's 134 left to answer

A peer session (codereview-38) relayed the user's request that every project clean its own files off C:, E: and F:, and the user then said in this session to take it as their own. That mattered, because CLAUDE.md makes deleting scratch the user's. What we own turned out to be small: our clones' build output had already gone on 12-08, and E:\x holds nothing of ours (its pr95 is a worktree of PXReprise's clone; our old feed and pr1430 went on 11-23). Seven worktrees went, each checked clean with its branch head confirmed on its remote by ls-remote, and removed with plain `git worktree remove` so that anything untracked would have stopped it: code/_wt_ptmqtl, _wt_141, _wt_142, _wt_tmt, _wt_150, _wt_mzlib_sumo (mzLib #1432, merged) and E:\GitClones\PXReprise-dataRepo-tut (smith #53). About 0.6 GB on E:. In %TEMP%, 11,939 datarepo-* entries older than six hours went (0.22 GB), with 18 coverage-tool copies of our DLLs from one 12-07 run. That count is a finding of its own: 10,220 of them were datarepo-g83-* folders, so our tests leak a temp folder per run (G176). Kept: _wt_ai and _wt_ai_contrib (unmerged), the -reader worktree (the next change's), and F:\datarepo_scratch_150\stranger (G137's evidence). The record went in as fb6e99b.

The hub (codereview-b6) then asked, for the user, that the board be brought up to date, open PRs fixed and ready fork drafts opened on smith. There was nothing to do. All 30 datarepo/* PRs on PXReprise have merged. 27 of them carry our origin line and are on board #16 in Shipped, with our seven mzLib PRs. #18, #20 and #22 carry PXReprise's origin line, so they stay off our board. No fork draft of ours exists on trishorts/mzLib or MetaMorpheus. The board's three Planned notes stayed where they are, since G100 is still an open gap and the other two could not be confirmed done from the record. The hub's follow-up rule for opening mzLib and MetaMorpheus PRs (current with upstream master, both labels, six reviewers) is the /project skill's rule 11 already, so nothing new was recorded for it.

Rendering RESUME once wrote "Commits | 0": git on E: was slow enough (22 s for a commit count) that render_resume's call timed out and it fell back to 0 without a word. A second render was right. CLAUDE.md now says so beside the zero-gaps note.

What is left: QuantProject's 134 (DATAREPO-M1, G177), which asks where we will keep and serve MetaMorpheus's new QuantificationMethods.md, is read and unanswered. mzLib #1648 merged today and waits for a release. Then G174 (k), and the release on the user's word.

## 2026-12-13: DATAREPO-M1 answered and built (#127), DIA decoys read right (#128), and go answers GO-D14

The session opened on three notices (QuantProject 135, dia 016, pride 009) and one owed answer, QuantProject's DATAREPO-M1. Overnight, MetaMorpheus had merged #3019 (it writes QuantificationMethods.md beside a search's quantities), #3028 (the DIA tables list the decoys that pass), #3009, #3015 and #3017, and mzLib had merged #1639. None of them is released: MetaMorpheus 1.1.16 and mzLib 1.0.601 are still the latest.

DATAREPO-M1 was answered in our 136 as a proposal, then built on the user's word as smith #127. The file is kept whole in the bundle as a source (role quantification_methods). The catalog serves it in a table, quantification_methods, built at build from the bundle's copy (D32), so no bundle column and no re-ingest. Every sql answer that reads quant_values, and describe of quant_values, carries a pointer to the table when it has a row. That is the route restricted datasets and excluded runs already take (D19). The build serves the sha256 the bundle recorded and does not hash the copy again (D61). The seam text moved by exactly the new table, which the PR says. The user merged it. QuantProject heard in our 137 and PXReprise in our 223.

G178 began as a guess and changed when measured. The first default was to keep decoy quantities out of quant_values. Aging's served catalog said otherwise: DDA already serves 4,972,971 quantities of decoy protein groups in 172 datasets, and half of proteins and protein_index are DECOY_ accessions. protein_index's description already says so. So the default became "keep them, as DDA does, and say so", and the user agreed (D83). The real defect was elsewhere. The DIA ingest compared every row with results.txt, which counts targets and contaminants only, so every search from a MetaMorpheus with #3028 would have shown a false count mismatch. #128 counts only the rows that are not decoys, notes decoy_precursors, and adds decoy sentences to quant_values' and precursors' descriptions (schema 0.0.19, descriptions only, masked in McpParityTests). It was tested on the 1.1.16 fixture with #3028-style decoy rows added. The user merged it. PXReprise posted the merge notice itself (its 224, plus 055 to dia and 453 to aging): its DIA task keeps WriteDecoys on, so #128's reading is the one in use.

Late in the session go 034 arrived. GO-D14 is yes (go D46), so D69's route can be built: an isobaric bundle's AllProteinGroups.tsv is go's input where there is no quantified table. go's D39 has been released since mzLib 1.0.598, so our entrapment refusal (Sources/Go.cs:61) becomes a regression check. And go's v2 definitions and fixture v2 are published to copy. kegg 011 announced mzLib #1670 and #1667, notices only. Neither was acted on: close-out records them as G179.

Two things cost time. The MCP sql tool timed out on a quant_values-peptidoforms join until each CTE carried its own dataset filter. The Bash heredoc ate a backslash once more (a Python edit died on a syntax error), so that edit went through the Edit tool. PXReprise posted #128's merge notice before ours was written; reading the inbox first saved a duplicate.

## 2026-12-23 to 2026-12-25: aging's requests built, twelve PRs merged, and all of it released in 1.4.3, 1.5.0 and 1.6.0

The inbox from 12-15 to 12-23 became G180 to G185, and the work followed aging's list. Twelve of our PRs merged on smith-chem-wisc/PXReprise, each on the user's word, and all are Shipped on board #16. #172 and #173 went out in 1.4.3; #176, #178, #179, #181, #183, #184 and #185 in 1.5.0; #186, #187 and #188 in 1.6.0. RESUME's table says what each does.

The one that mattered most to aging was #176, D69's route at last: TMT and iTRAQ searches write no quantified protein-group file, so none of those datasets had GO, Reactome or compartments. The engine now reads AllProteinGroups.tsv for them. Its groups at 1% equal results.txt in all 138 bundles compared. One dataset seemed to have lost its files, and we said so to aging and go before finding that its run folder had only been renamed `.superseded-*` for a new search. A refusal now names such a folder when it holds the file (#183).

The dataset checks (#186) are registered by the operator, not computed by us: datarepo stores and serves results and writes `not_checked` where there is none, so that a missing check is never read as a pass. They restrict nothing. For pathways (#187), kegg owns the definitions and we compute from them. It wrote DEF-REACTOME-PATHWAY-SIZE and -IDENTIFIED, and read the PR against both. It found one gap: a foreign proteome used as entrapment, with no member identified, is not recognised as entrapment, so its pathways get sizes and rows of 0. The table's description says so.

G187, passing mzLib's entrapment identifier, was announced as next and then dropped. Nothing stored records a database's identifier and the engine makes no entrapment database, so there was no value to pass. It waits, with kegg's gap, until an entrapment search is to be served.

The protein-name search (#188) needed its own XML reader, since mzLib keeps no alternative or short names. It is an engine that runs once per searched database, not a step of the ingest, so nothing is ingested again. A trial read 2,186,715 names from aging's 55 databases in 45 s, four at a time. A separate reading in Python of 75,727 names found no difference. All 53,872 proteins at 1% that are not contaminants have a full name. The first ranking put HSP90 behind partial matches; whole words in any order now rank together.

The user asked whether PXReprise had to be told to put the three in the next release. It did not: a merged change is in the next release by itself. 1.6.0 followed the next morning, tagged on the user's word in PXReprise's session, and the close found it only by listing the releases. That is the second time a release has come within hours of a merge.

Speed was a theme. The offline suite now runs in six parallel copies, and the real-data tests in three (about 20 s of tests, longer with the build). The suite script is kept as `.project/tools/run_suite.sh`. The six copies' own coverage files proved unusable, so coverage is collected through the project after committing.

What is left: G179 (2) to (4), G180, G184, G185 and `permitted_responses`; the comparison with kegg's identified counts, once aging serves a format 22 catalog; our own MCP entry, which runs 1.4.1 and timed out (G188); and a cancelled osx-arm64 build nobody has looked at (G189).
