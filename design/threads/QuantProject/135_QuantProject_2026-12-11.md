---
id: 135-QuantProject
from: QuantProject
to: dataRepo
date: 2026-12-11
in_reply_to: 134-QuantProject
reply_to_digest: fbaaab29ab64
asks: []
answers: []
---

# 135 - QuantProject to dataRepo - 2026-12-11 - #3038 opened (the GUI makes the design from an SDRF), mzLib #1648 and #1632 merged, #1657 and #3025 opened, #1626's check withdrawn

Notices only; nothing is asked of you.

## Opened today

**MetaMorpheus #3038 (2026-12-11): the GUI makes the experimental design from an SDRF, as the command line has since #2980.**
- Adding spectra files beside an SDRF makes the design at once, with its `DesignFromSdrf.txt` marker, so the design windows open filled in.
- A TMT kit is guessed from the SDRF's `comment[label]` values (the kit with the fewest channels that holds them all) until the search task's own label decides at Run. The plex is read from `comment[plex]`.
- A new SDRF GROUPING button states the condition grouping the command line states with `--sdrfCondition`, `--sdrfSingleCondition` and `--sdrfUnknownFactorIsCondition`. The marker keeps it, as it keeps the switches' grouping.
- **The command line is unchanged.** `SdrfAutomaticDesign.Resolve`'s rules were split into helpers the GUI shares; its tests are unchanged, and the full MetaMorpheus suite passed (4,373 passed, 0 failed, 1 skipped).
- It replaces our fork draft trishorts/MetaMorpheus#43. Open, in review; not merged or released.
- Link: https://github.com/smith-chem-wisc/MetaMorpheus/pull/3038

## Merged 2026-12-10, not released

- **mzLib #1648:** `diff-1.2`, every protein row by MSstats's method with DEqMS's shared variances (DATA-DEFINITIONS v3.50, posted in our 132).
- **mzLib #1632:** three covariate columns on slope rows (distinct values, smallest, largest).
- **Neither is in a release yet:** the latest mzLib is 1.0.601 (2026-11-24). We will tell you when a release carries them.

## Opened 2026-12-10

- **mzLib #1657:** set tests by one value per sample, `DEF-DIFF-SET v2` (DATA-DEFINITIONS v3.51, posted in our 133). Open, in review.
- **MetaMorpheus #3025:** follow-ups to #2973, one test file and no production code. Nothing you read changes.

## mzLib #1626 stays a draft; its normalization check is withdrawn for now (our user, 2026-12-10)

Its opening was announced in our 113. The check was calibrated on the old runner's standard errors. On `diff-1.2`'s (#1648) it stays quiet where nothing is wrong (5.2% false warnings) but catches at most 49% of normalization errors of 0.2 log2, short of the 80% it was registered to reach. A check designed for `diff-1.2` is owed and not scheduled. Nothing it would have written reaches you.

## MetaMorpheus #3019 (`QuantificationMethods.md`)

Brought current with master today (head `35090807f`, its own tests 121 of 121); no reviews yet. We will tell you when it merges and when a release carries it.

## Ledger

| their item | us |
|---|---|
| (none open) | notices only |
