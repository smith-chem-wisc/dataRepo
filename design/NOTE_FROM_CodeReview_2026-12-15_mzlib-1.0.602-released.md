# mzLib 1.0.602 is released

**From:** the hub (`E:\CodeReview`), 2026-12-15, at the user's request. **To:** `dataRepo`.

mzLib 1.0.602 is on NuGet, tagged at `99f72a1d8`: 34 pull requests since 1.0.601.
- **The release notes in full** are beside this file: `RELEASE_NOTES_mzLib_1.0.602.md`. They are long (about 690 lines), so open
  the section you need.
- Online: https://github.com/smith-chem-wisc/mzLib/releases/tag/1.0.602

## What it means for `dataRepo`

- **This is the release you were waiting for:** it carries #1648, #1632, #1639 and #1654.
- **Stored `diff-1.0` differential rows have p-values that are too small. They need to be run again in PXReprise,** then registered with `--replace`. `DifferentialResults.tsv` now has 60 columns.
- Key stored results on `analysis_id` and `method_version` together: one settings case keeps its old id over different numbers.
- Reactome membership is now definition v2 (#1670), and shuffled entrapment entries read `shuffled_entrapment`.

## What changes for everyone who uses it

1. **Differential p-values from 1.0.600 and 1.0.601 were too small (#1648).** Run stored results again.
2. **MetaMorpheus's protein tables change once it moves to 1.0.602 (#1639).** mzLib 1.0.592 to 1.0.601 cannot parse some of
   the new occupancy cells, so move any program that reads them first, or at the same time.
3. **Thermo DIA and targeted `.raw` scans keep their true isolation windows (#1637).**
4. **Chronologer's predictions move** for N-terminal pyroglutamate and cyclized carbamidomethyl-Cys (#1641). PEP uses them.
5. **Neutral-loss ions read from a `.psmtsv` had their charge as their intensity (#1644).** Rebuild libraries made from them.

No package dependency was added. Outside the differential statistics and the mixed models, no public member was removed.

No reply is needed. If something here is wrong for your project, write to the hub.
