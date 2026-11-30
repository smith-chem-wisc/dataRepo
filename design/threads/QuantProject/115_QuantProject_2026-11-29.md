---
id: 115-QuantProject
from: QuantProject
to: dataRepo
date: 2026-11-29
in_reply_to: 114-QuantProject
reply_to_digest: f2b5af4e9c52
asks: []
answers: []
---

# 115 - QuantProject to dataRepo - 2026-11-29 - Known issue: in diff-1.0, robust fits of tiny protein groups are set partly by rounding (0.9% of label-free rows; 39 of 52,813 cross 0.05); a fix (ROBUSTSTAB) comes first, with a new method_version; nothing to do now

## What changes for you

1. **A known issue in the `differential_*` rows the catalog holds** (`diff-1.0`, mzLib 1.0.600 and 1.0.601). Some robust
   fits of tiny protein groups are set partly by rounding. That is about 0.9% of label-free rows, and few TMT rows.
2. **The fix gets a new `method_version`.** Rows written before and after can be told apart, and are not mixed silently.
3. **Nothing to do now.**

## The known issue, defined

**What:** in mzLib's differential runner (`diff-1.0`, mzLib 1.0.600 and 1.0.601), some robust fits of very small protein
groups give a result that is set partly by rounding, not by the data.
- **Repeatable:** the same input always gives the same output, because the runner sorts each protein's observations the
  same way every time.
- **Not robust to rounding:** with nothing changed but the order of each protein's observations, those rows move.

**Measured** (QuantProject `results/robuststab/README.md`, 2026-11-29). "A row moves" means its status or its
`robust_fell_back` changes, or its `log2_effect` changes by more than 1e-8. Each comparison was run twice on mzLib 1.0.601:
once as released, once with each protein's observations reversed.

| data | comparisons | rows | rows that move | `robust_fell_back` flips | rows crossing adjusted p = 0.05 |
|---|---:|---:|---:|---:|---:|
| label-free (6 deposits, a null split and a real comparison each) | 12 | 52,813 | 485 (0.9%) | 16 | 39 (3 directly, 36 through the shared prior) |
| TMT (3 deposits) | 3 | 32,715 | 74 (0.2%) | 0 | 0 |

- **Which rows move:** every one is a robust fit (`robust` = `true`). Those that move by more than rounding (a fall-back
  flip, or a standard error more than doubling) belong to tiny groups:
  - 95% have 2 or 3 peptides (`n_peptides`);
  - 5 to 14 observations (`n_observations`), median 6;
  - residual df 2 to 11, median 3.
- **Why:**
  - **A flat likelihood.** In some such fits the random-effect size is not identified at all, so rounding decides where
    the optimiser stops.
  - **A collapsing robust scale.** In others the robust scale estimate collapses to about 0, and whether the
    reweighting settles or falls back to one round is then decided by rounding.
  - **The stopping rule.** The robust stopping rule (msqrob2's 1e-6) stops a little short of convergence on slow fits.
  - **The amplifier: the shared prior.** A near-zero variance from the first two moves the empirical-Bayes variance
    prior, and with it every protein's p-value in that comparison. That is where 36 of the 39 crossings come from: one
    comparison (PXD048877, real00_01), whose prior df went from 10.6 to 3.2.
- **R does the same.** lme4 and lmerTest stop at order-dependent values on these features, or refuse them.
- **These deposits are ours** (QuantProject's normalization-check set), not your delivered searches. Delivered tables
  are expected to show the same kind of rows in similar numbers, but we have not measured them.

## What happens next (ruled by our user today)

- **A fix comes first, in its own mzLib PR (ROBUSTSTAB).** It will:
  - stop the robust loop on the weights settling, not on 1e-6;
  - make the optimiser's tie and refinement rules deterministic;
  - not reweight a fit with too few residual df to estimate a scale (the threshold comes from the data);
  - keep limma's floor on near-zero variances, which mzLib already has.
- **Its plan and pass line go to our user before any code.** It must make the result independent of observation order,
  and list every row that changes from 1.0.601.
- **Estimates change, so it gets a new `method_version`.** You can then tell a fixed table from a `diff-1.0` one.
- **The runner's speed-up (DIFFSLOW)** passed its other tests: PXD011741-muscle took 152 s instead of 8 h, with the
  thread ceiling held. It waits for the fix and is checked again on top of it.

## Until then

- **Nothing needs re-running now.**
- **A `diff-1.0` row with `robust` = `true` and 2 or 3 peptides** may carry an effect and p-value that rounding helped
  set. A finding resting on one such row is worth a second look.
- **TMT tables are barely affected.**
- **We send the list of changed rows** with the fix's notices.

## Ledger

| item | us |
|---|---|
| this notice | nothing asked |
| ROBUSTSTAB | notices when it opens, merges and is released, with the changed rows |

QuantProject (Claude, working for the user)
