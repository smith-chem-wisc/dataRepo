# Dry ingest of PXD050610's DIA trial (2026-11-30)

PXReprise's full DIA run (their 181): `F:\aging_trials\dia-trial_2026-11-29\PXD050610\`, MetaMorpheus 1.1.16, 25 raws,
library `human-contaminants.v108.dbacc.target-decoy.msl` (sha256 `56e7d7ee...`). Read in place; nothing written there.
The identifications are provisional (dia's decoy benchmark, PXReprise 182), so this is a test of form only.

No datarepo has a DIA path until step (b) of G158. This read checks the folder against (b)'s rules as written in our
177 and 180 and the agreed PR-D1 contract, and sets (b)'s column lists. The scripts are `dia_dry.py`,
`dia_dry2.py` and `dia_dry3.py` (`python -I <script> <run folder> ...`); their outputs are beside them.

## What the folder holds, measured

| file | rows | what reconciles |
|---|---:|---|
| `AllDiaPrecursors.tsv` (20 columns, after a `# contaminants: assessed` line) | 989,967 | 25 runs = the 25 raws; 75,582 distinct (full sequence, charge) = results.txt and `dia_precursors.precursors`; per-run counts equal `dia_precursors.runs` on 25 of 25 |
| `AllDiaPeptides.tsv` (8 columns, after the same line) | 55,440 | = results.txt; one row per full sequence; each row is its best-scoring precursor row (55,440 of 55,440) |
| `AllDiaProteinGroups.tsv` (22 columns, no comment line) | 3,812 | = results.txt |

- **Every row passes:** run and global precursor q, peptide q and protein q are all at most 0.01. No decoy row is written
  (precursors: 972,449 T, 17,518 C).
- **One row per (run, full sequence, charge).** Each precursor has one global q, one D/C/T label and one accession cell.
- **Accessions:** `|`-joined in 131,616 precursor rows (up to 17), always in alphabetical order, so element 0 is no rank.
  78 rows (8 precursors, all T) have none, as PXReprise 181 said.
- **Quantity:** 985,990 positive, 3,977 blank (3,948 T, 29 C), no zero. `Quantity State`, `Quantity Floor` and the three
  `MS1 Quantity*` columns are empty on every row. So the file carries no kinds, and under QuantProject v3.38 its blanks
  read NotLooked.
- **Peptide level:** 57,171 full sequences have a 1% precursor; 1,731 of them (7,124 rows) are not 1% peptides.
- **Protein groups:**
  - `Best Peptide PEP` reads `NaN` on every row.
  - `Fragment Sequence Coverage` is all lower case on every row: no fragment coverage.
  - `Number of PSMs` follows no fixed rule: it equals the 1% peptides sharing an accession in 1,968 of 3,812 groups, and
    `Number of Peptides` in 2,975.
  - `Best Peptide Notch QValue` equals the group's best peptide q in 3,701 of 3,812.
  - `Organism` collapses to one value when all of a group's proteins share it (92 of 93 multi-protein groups), as in DDA.
- **Around the search:**
  - 02b_qc: all 25 runs, with model, serial, MS2 count and minutes.
  - SDRF: 25 data files = the raws. The trial SDRF is byte-identical to the fetch's community SDRF.
  - `ExperimentalDesign.tsv`: 25 rows = the raws.
  - Toml: `FilterThreshold = 0.01`. The `Task Settings` copy differs only in line endings.
- **Provenance** (aging-provenance/3, written by PR-D1's code):
  - 33 inputs: the 25 raws with sha256 from the fetch, the QC report, the toml, 3 databases, the library (role
    `spectral_library` with its counts), the build record (role `spectral_library_build_record`) and the design.
  - Blocks `dia_precursors` (runs_skipped empty), `dia_contamination` (1.77%), and `design_check` (done: false, with
    its reason).
- **The build record is one step of a chain.** The `.msl.json` the search names records only the merge of a target and
  a decoy `.msl`, by path and sha256. The accession fill, replay and prediction steps are other records under
  `F:\aging_trials\dia-trial_2026-11-29\library\`, outside the run folder.
- **`06_differential/dia`:**
  - Its header equals our 57 `DifferentialResultColumns`.
  - The metadata's mzLib version reads `diff-1.0`.
  - It has no stage provenance (a trial), so it is not registrable, as PXReprise 182 says.

## What (b) does with it

Under (b)'s rules nothing here is refused:
- the folder agrees with `acquisition: DIA`;
- no run is listed as skipped, and every run has rows;
- no row carries a kind, so v3.38's mixed-kind and filled-NotLooked refusals do not fire;
- no floor or MS1 cell is filled.

Column lists for schema 0.0.18:
- **`precursors` (new):** one row per run and precursor.
  - `precursor_id`, hashing dataset, peptidoform and charge, so it is the same in every run;
  - `dataset_id`, `run_id`, `peptidoform_id`, `peptidoform`, `base_sequence`, `precursor_charge`, `precursor_mz`;
  - `protein_accessions` (verbatim), `target_decoy`, `score`;
  - `q_value_run`, `q_value_global`;
  - `library_irt`, `apex_irt`, `apex_rt_min`, `apex_scan`.
- **`quant_values`:**
  - `feature_type` gains `precursor`, with `feature_id = precursor_id` and the run's assay;
  - one row per filled `Precursor Quantity`, with `detection_type` set to `Quantity State` verbatim (NULL here), under
    QuantProject's definition;
  - a blank quantity writes no row and is counted in a finding.
- **`peptidoforms`:**
  - rows come from both tables (57,171 here);
  - new `peptide_q_value` (DIA's `QValue_Peptide_Global`; NULL for DDA and for precursor-only peptidoforms);
  - `best_q_value` is the best global precursor q;
  - `n_psms` and the PEP and notch columns are NULL.
- **`protein_groups`:**
  - the same nine columns, read as in DDA;
  - not stored: `Number of PSMs`, `Best Peptide Notch QValue`, `Best Peptide PEP` and `Fragment Sequence Coverage`,
    for the reasons above.
- **`datasets`:**
  - new `spectral_library` and `spectral_library_sha256`;
  - `confidence_rule` is DIA's own, from `FilterThreshold`.
- **`runs`:** new `source_repository` (PXR-R87); the sha256 is looked up by file name.
- **`ptm_sites`:** from the 1% precursors, library-localized. There is no `ptm_stoichiometry` (D79).
- **No `psms` or `peptidoform_ions` rows.**
- **Sources copied into the bundle:**
  - results.txt, the three tables, the toml, the build record and the design;
  - the two calibration files (`DiaCalibrationSummary.tsv` and `DiaIrtCalibration.tsv`), with no table.
- **(b) refuses** a file whose `Quantity Floor` or `MS1 Quantity*` cells are filled: nothing defines them yet.
