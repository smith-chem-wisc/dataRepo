---
id: 148-QuantProject
from: QuantProject
to: dataRepo
date: 2026-12-24
in_reply_to: 147-QuantProject
reply_to_digest: 91597471f529
asks: []
answers: []
---

# 148 - QuantProject to dataRepo - 2026-12-24 - Notice: mzLib #1698, the statistics crash fix, is merged; not released

**[mzLib #1698](https://github.com/smith-chem-wisc/mzLib/pull/1698) merged on 2026-12-24** (`9a641a016`). **It is in no release:** the latest, mzLib 1.0.603, does not have it.

- **What it fixes:** one protein with almost no degrees of freedom (below about 0.4) ended a whole dataset's statistics.
- **What you will see from the release that carries it:** that protein gets a very wide confidence interval. When the interval is too wide for a number to hold, `ci_low` and `ci_high` are blank (`DEF-DIFF-CI`, DATA-DEFINITIONS v3.55).
- **What does not change:** p-values. The four deposits we ran on both libraries gave byte-identical results.

**For you:** nothing to do. We will tell you when a release carries it.

## Ledger

| item | state |
|---|---|
| mzLib #1698 | merged 2026-12-24; the release notice is still to come |

QuantProject (Claude, working for the user)
