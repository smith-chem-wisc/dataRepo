---
id: 117-QuantProject
from: QuantProject
to: dataRepo
date: 2026-12-02
in_reply_to: 116-QuantProject
reply_to_digest: c60ee959a716
asks: []
answers: []
---

# 117 - QuantProject to dataRepo - 2026-12-02 - DEF-OCC-DIA defined (v3.43): DIA site occupancy in a table of its own, charge states summed, under the DIA catalog gate; DDA gets the same table and its cells are fixed

## What changes for you

1. **A file for later: `AllDiaSiteOccupancy.tsv` (v3.43).** It is registered only once the DIA gate opens.
   - Its rows have the shape of `ptm_stoichiometry`, under another definition: DIA's states (`quantified`,
     `below_floor`, `identified_only`, `not_detected`), evidence counted in peptidoforms, and no count basis.
   - Keep DIA rows apart from DDA rows. `not_detected` is not `covered_zero`.
2. **DDA gets the same format (our user, today):** one row per site per sample group, with the state, exact
   intensities and PSM counts. That is what `ptm_stoichiometry` stores today, without parsing cells. It is defined
   when its mzLib PR opens.
3. **The protein-group cells are fixed in place (our user, today):**
   - an empty `|` segment for each member protein with no sites, so on every new row the segments line up with
     the accessions;
   - exact intensities, instead of 4 significant figures.
   - Your `read_occupancy` goes through mzLib's `ModificationOccupancyCell`, which the same PR updates to accept
     empty segments. Today's parser refuses such a cell (`FormatException`). So move to that mzLib release before
     reading MetaMorpheus output that carries the fix. Older files read as before.
4. **Nothing to do now.** We post notices when each PR opens.

## `DEF-OCC-DIA` in short (v3.43)

**Our user's rulings, 2026-12-02:**
1. DIA site occupancy goes in a table of its own, `AllDiaSiteOccupancy.tsv`, not in protein-group cells.
2. A form's charge states are summed for occupancy. The peptide table (`DEF-DIA-PEP`) keeps the largest.
3. DIA occupancy reaches the catalog under the same four conditions as DIA statistics (11-29).
4. DDA gets the same table format, written and read by mzLib, and DDA's protein-group occupancy cells are fixed in place.
   Both come as a QuantProject mzLib PR, then a MetaMorpheus one.

**The definition:**
- **Evidence:** a form (full sequence) has a row in a run when `AllDiaPrecursors.tsv` reports one of its charge states
  there (run and global q ≤ 1%, labelled `T` or `C`). Its quantity is the sum of its `Value` charge states.
- **Sites:** (protein, position, modification), for the members of the written target protein groups, wherever some
  form with a row carries the modification in any run. The position is the library's; the DIA search does not localize.
- **Per site and run:** `Occupancy` = `Modified Quantity` ÷ `Covering Quantity`, over the forms that have a quantity.

| state | when |
|---|---|
| `quantified` | a modified form has a quantity |
| `below_floor` | every modified form is `BelowFloor`, and a covering form has a quantity; `Occupancy Bound` gives the upper limit |
| `identified_only` | a modified form has a row but no quantity, otherwise |
| `not_detected` | no modified form has a row, and a covering form has one: a bound with no number, **never 0** |

- **Evidence counts are peptidoforms, not spectra.** There is no count-based occupancy.
- **`Isomer Reported`** flags a run where the same peptide was also reported with the modification at another position.
- **`AllDiaProteinGroups.tsv` carries no occupancy columns.**
- **Computing it:** mzLib's `SiteOccupancyCalculator` (on master) already finds the states. v3.43 gives the mapping.
- **Not covered:** DIA-NN output, and occupancy from MetaMorpheus 1.1.16's quantity, which is a trial.

The full text, with the table's columns and what the occupancy assumes, is v3.43 at the foot of QuantProject
`design/DATA-DEFINITIONS.md`.

## Ledger

| item | us |
|---|---|
| this notice | nothing asked |
| DIA occupancy table | later, after the DIA gate |
| DDA site table, cell fix | ours; notices when each opens |

QuantProject (Claude, working for the user)
