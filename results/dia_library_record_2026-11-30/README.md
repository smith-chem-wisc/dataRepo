# Review of PR-D2's DIA library build record (2026-11-30, PXR-R93)

PXReprise 187 asked us to review the record `pxreprise library dia` writes (smith #94, head `96a7c46`), for what our DIA
ingest (step (b) of G158) needs. The record read is the real one from the human chain v108:
`E:\CodeReview\PXReprise\results\dia-library-prd2_2026-11-30\build-record.human.v108.json` (`schema:
pxreprise-dia-library-build/1`, 441 KB). Read only; nothing written in F:.

The scripts take the record's path (`python -I <script> <record.json> ...`); their outputs are beside them, with lines
cut at 400 characters.
- `rec_steps.py`: each step's fields.
- `rec_check.py`: the counts between steps.
- `rec_fed.py`: for each search whose runs were "already fed", whether an earlier version of the same deposit fed them.
- `rec_dates.py`: for each listed search, whether the AllPSMs it names was written after the chain version it is
  listed for (the version's `.msp`/`.msp.gz` time against the AllPSMs file time and its search's `provenance.json`).

## Findings

- **The counts reconcile** between steps: entries, contaminant spectra, accessions, searches and runs. One count we
  could not place: the replay's `filled` sums to 911,241, while entries without an iRT fell by 127,683 (136,484 after
  the swap, 8,801 in the library). So `filled` counts something other than entries given a first time.
- **42 of the 103 listed versions name a search that finished after the version was written** (`rec_dates.out`): v1-v5,
  v7-v31, v33-v38, v40-v43, v66 and v72. For example, v1 (PXD023381) was written 2026-09-22 and the search it names
  finished 2026-10-24.
  - Those versions' own searches were among the 88 superseded folders PXReprise deleted on 2026-10-31
    (`E:\CodeReview\PXReprise\results\cleanup_2026-10-30-superseded\`). Only 14 superseded folders remain.
  - When no moved-aside folder exists, the verb reads the live folder (`DiaLibrary.cs:193` at `96a7c46`). The record
    then lists the later search's path and sha256 under that version, and the step's rule says "each read from the
    folder it ran in".
  - The targets come from the `.msp`, so they are unaffected. The contaminant library, the replay and the accession
    union read the current searches for those deposits. The trial read the live folders too, so PXReprise's comparison
    (the same 977,897 precursors) holds.
- **PXD011740's two searches (v40, v57) fed no run.** Chain v32 is PXD012985, the manifest's excluded duplicate of
  PXD011740. Its 12 raws are byte-identical to PXD011740's (fetch sha256), and it came first, so it fed the 12 runs
  `sample1-calib` to `sample6sec-calib`. No run was wrongly skipped, but "already fed" is keyed on the File Name alone,
  and these names are generic.
- **The version stamp names a commit without the verb.** `built_by.pxreprise` reads `1.0.3+183736c9f0ba`, master
  before #94. The run's log starts at 16:18:28Z, and `96a7c46` was committed at 16:29:26Z, so the binary came from an
  uncommitted tree.
- **The model names are prose.** `swap.irt_model` reads "Prosit_2025_irt_40PTM on Koina, 4 batches a request (mzLib
  MslPredictedRetentionTimes.FromKoina)".
- `built_by.host` matches what aging-provenance/3 already records. Neither v1.0.3 (`661509d`) nor any earlier release
  carries smith #90 or #92.

## What (b) reads from the record

- `schema` and `library.sha256`, which must equal the sha256 of the library the search read (its `spectral_library`
  provenance input); otherwise (b) refuses the entry.
- A record with a schema (b) does not know is copied, and a finding names it. Nothing is read from it.
- The rest is copied verbatim as a source, for (c) to derive from at build (D32).
