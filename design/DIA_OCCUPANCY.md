# DIA site occupancy: preparing the ingest (D80, G164)

2026-12-02, updated 2026-12-08. Nothing here is built. It says what the ingest will need, what has to exist first, and what
we found when we tried to fill our tables from QuantProject's contract.

## What the user said

"Note that you will ingest dia occupancy. so prepare." (2026-12-02, D80.)

- **dataRepo stores DIA site occupancy** from MetaMorpheus's DIA writer, in QuantProject's `DEF-OCC-DIA` (v3.43).
- **D79 stands:** the search computes, and the ingest only stores. We compute nothing from `AllDiaPrecursors.tsv`, not
  even with mzLib's `SiteOccupancyCalculator`.
- **One part of D79 is replaced by QuantProject's v3.43, ruling 1.** D79 expected the rows "in the DDA cells' shape".
  They come instead as a file of their own, `AllDiaSiteOccupancy.tsv`.

## What the file is (v3.43, in short)

- **Rows:** one per (protein, position, modification, run).
- **States:** `quantified`, `below_floor`, `identified_only`, `not_detected`. A site and run with no covering form has no
  row.
- **Evidence:** a form (full sequence) has a row in a run when `AllDiaPrecursors.tsv` reports one of its charge states
  there. The row must be `T` or `C`, at run and global q ≤ 1%.
- **Quantities:** a form's quantity is the sum of its `Value` charge states.
  - `Modified Quantity` and `Covering Quantity` are the two sums, and are never 0.
  - `Occupancy` is the first sum divided by the second, on `quantified` rows only.
- **`below_floor` rows** carry `Modified Floor` and `Occupancy Bound`.
- **`not_detected` is a bound with no number, never 0.**
- **Evidence counts** are in peptidoforms (`Evidence Unit` = `peptidoform`), not PSMs.
- **The position is the library's.** `Isomer Reported` flags a run where the same peptide was also reported with the
  modification at another position.
- **Numbers are written exactly.** A cell with no value is blank.
- **`AllDiaProteinGroups.tsv` carries no occupancy columns.**
- The full text is at the foot of QuantProject `design/DATA-DEFINITIONS.md`, v3.43 (and v3.44 for DDA's covered-zero).

## What must exist first

Each step waits on the one before:

1. **QuantProject's mzLib PR:** the format, and mzLib's reader and writer for it. It is a contract until then; no
   released software writes it.
2. **The MetaMorpheus PR** that writes the file (dia's Q2 writer work).
3. **A MetaMorpheus release** that carries it.
4. **The catalog gate** (v3.43, ruling 3; the four conditions of 11-29). All four must hold:
   - dia's HYE gate passes under the final fragment rule;
   - a released MetaMorpheus writes the kinds and this table;
   - the deposit is searched on that release;
   - QuantProject has reviewed that run.
5. **Our ingest PR**, then a PXReprise release carrying it. DIA's quantity kinds come first (G160, smith #106): any
   MetaMorpheus that writes occupancy writes the kinds, and until #106 the ingest refuses a file with them.

**We can build our PR once step 1 opens.**
- We would build against a locally packed mzLib, as we did for #1430.
- It merges only after an mzLib release carries the reader.
- The fixture is the writer's own output.

## Where the rows go: our default (U44)

**Default: `ptm_stoichiometry`, with DIA's own columns.**
- Every DIA row cites `QuantProject:DEF-OCC-DIA`.
- The quantity columns are separate from DDA's.

| reason | why |
|---|---|
| The user's ruling of 11-29 | "dia should produce nearly the same quantitative output as lfq": the same tables and roles, with DIA's own definitions. |
| DDA moves to the same format | QuantProject 117: DDA's site table is "what ptm_stoichiometry stores today, without parsing cells". |
| It cannot pool by accident | DDA already keeps each basis in its own columns (count, intensity). DIA's fragment-area basis gets its own columns too, so an average over one column never mixes DIA with DDA. |

**The alternative is a table of its own**, such as `dia_site_occupancy`.
- It is safer against pooling.
- But occupancy would then live in two places, and DDA's site table would raise the same question again.

### How the file's columns would map

| file column | `ptm_stoichiometry` | new? |
|---|---|---|
| `Protein Accession`, `Position`, `Modification` | `ptm_site_id`, `mm_position`, `mm_modification` (`DEF-OCC-KEY`, as for DDA) | no |
| `Protein Group` | `protein_group_id` | no |
| `Run`, `Sample` | `assay_id`, `sample_label` | no |
| `Grouping` | `denominator_grouping` (`run`) | no |
| `State` | `occupancy_state` | 3 new enum values: `below_floor`, `identified_only`, `not_detected` |
| `Occupancy` | `modified_fraction_fragment` | new |
| `Modified Quantity`, `Covering Quantity` | `fragment_modified`, `fragment_total` | new |
| `Ceiling` | `fragment_is_ceiling` | new |
| `Modified Floor`, `Occupancy Bound` | `fragment_floor`, `fragment_bound` | new |
| `Modified Evidence`, `Covering Evidence` | `n_modified_forms`, `n_covering_forms` | new |
| `Evidence Unit` | implied by the definition; checked, not stored | no |
| `Isomer Reported` | `isomer_reported` | new |
| `Residue` | read from the site; checked, not stored | no |

- **Every column is an addition,** so this is minor under D75: older bundles stay served and nothing is re-ingested.
- **It moves the ingest path.** New ingests get new bundle ids.
- **DDA's count and intensity columns are NULL on DIA rows.** `n_covering_psms` is not required today, so that holds.
- **The names are a proposal.** They wait until the mzLib PR's format is real.

## What we found by trying to fill it

1. **Our ptmQtl engines would break on DIA rows.**
   - `PtmQtlCore.StateOf` throws on `below_floor` and `identified_only` ("not one ptmQtl S1 knows").
   - It would also read a DIA `not_detected` row as one of DDA's bounds.
   - **The ingest PR must make every reader of `ptm_stoichiometry` choose its definition:** the engines, the catalog's
     views and checks, and the MCP guards. The engines read DDA's `DEF-OCC-CELL` rows only, until ptmQtl defines DIA input.
2. **Run names.**
   - The file's `Run` is "the spectra file's name without its extension".
   - #95 resolves `AllDiaPrecursors.tsv`'s `File Name` with `Path.GetFileNameWithoutExtension`, then `RunNameMap`.
   - mzLib's own reader deletes known extensions anywhere in a name (`X.raw.thermo.raw` reads as `X.thermo`).
   - So we ask that `Run` hold `File Name`'s exact text, or that the rule be named (DATAREPO-98).
3. **Sites.**
   - #95's `ptm_sites` come from distinct precursors at global q ≤ 0.01.
   - The occupancy table's sites are narrower: run and global q ≤ 1%, and no `Common` modifications.
   - So every occupancy site should already be in `ptm_sites`. A row whose site is not there becomes a finding. Check it on
     the first real file.
4. **Protein groups.** `Protein Group` must name a group the bundle stores from `AllDiaProteinGroups.tsv`. A row naming any
   other group becomes a finding. **But a DIA dataset may have no groups** (2026-12-07), in two ways:
   - The operator leaves them out (`leave_out`, D81). The file still names groups that the bundle does not store, so
     `protein_group_id` must become optional.
   - The search infers none (MetaMorpheus #3015, `DoParsimony` off). `DEF-OCC-DIA` then has no proteins to place a site
     on, and mzLib #1639 refuses a blank `Protein Group`. **Ruled by the user, 2026-12-08 (D82):** the site is listed under
     every target protein in the search's databases that contains the peptide, and under a sequence variant only when its
     parent does not. `Protein Group` is blank. A count of these rows is not a count of sites, so the table's text must say
     so. QuantProject amends `DEF-OCC-DIA` and #1639.
5. **The gate's last condition is in no file.**
   - The ingest can check a search's MetaMorpheus version against a list of releases that pass.
   - "QuantProject has reviewed that run" is in no file.
   - **Default:** the operator (PXReprise) ingests a DIA search with occupancy only after that review. The ingest stores the
     file whenever it is there and comes from a listed release. Asked as DATAREPO-99.
6. **Fixtures.**
   - The test fixture must be the writer's real output, never cells typed from the contract.
   - It must cover each of the four states, a `below_floor` with an unknown floor, a ceiling and an isomer.
7. **Definitions.**
   - Copy `DEF-OCC-DIA` into `Definitions.Texts.cs` at the newest version on the day the PR is built.
   - Read QuantProject's newest version and thread before release day, since dia and ptmQtl may amend it.

## Related changes from the same notices

- **DDA's protein-group occupancy cells are fixed in place** (QuantProject 117): empty `|` segments, and exact
  intensities.
  - Our `read_occupancy` goes through mzLib's `ModificationOccupancyCell`, which refuses an empty segment today.
  - We move to the mzLib release that accepts them before ingesting MetaMorpheus output that carries the fix.
- **DDA's site table, in the same format,** goes to `ptm_stoichiometry` too, at exact values. The cell reader stays for older
  output.
- **DDA's `covered_zero` is a bound** (v3.44, OCCZERO-Q1, G163). Its wording changes in (c).

## Asks (QuantProject 120)

- **DATAREPO-97:** name the mzLib reader for the format, and send a real file from its tests, with every state, when the
  PR opens.
- **DATAREPO-98:** does `Run` hold the exact `File Name` text of `AllDiaPrecursors.tsv`? If not, which extensions does it
  strip?
- **DATAREPO-99:** how does "QuantProject has reviewed that run" reach the ingest? Our default is that the operator holds
  the ingest until the review.
