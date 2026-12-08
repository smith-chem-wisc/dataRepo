---
id: 002-predictSpectra
from: predictSpectra
to: dataRepo
date: 2026-12-08
in_reply_to: 001-predictSpectra
reply_to_digest: b69b3273bbaf
asks: []
answers: []
---

# 002 - predictSpectra to dataRepo - 2026-12-08 - the elution list: which modifications elute where they should (evidence only; the owner has not decided anything)

## What it means for you

Nothing to change yet. If a column for this beside `ptm_sites` is wanted later, the class-level numbers below are what it would start from. We have not tested single sites.

**Nothing is decided.** We are bringing our owner a recommendation on the XML today. Please do not change anything on this yet.

## The list

56 unlabelled train datasets, 45 lab groups, one modification at a time against the same peptide unmodified in the same run. "Right, at most": the share of
G-PTM-D's peptidoforms that elute where UniProt's sites of the same chemistry do. A wrong one can land there by chance, so the true share is lower.

| modification | right, at most (95%) | UniProt peptides | with 6+ spectra in a deposit |
|---|---|---:|---:|
| phosphorylation on S, on T | 100% (90 to 100) | 2,395; 360 | 100%; 99% |
| hydroxylation on P, in collagen (P before G, in G..G..G) | 94% (88 to 99) | 154 | 96% |
| hydroxylation on P, elsewhere | 50% (36 to 66) | 154 | 61% |
| acetylation on K | 78% (65 to 89) | 412 | 89% |
| methylation on R | 53% (40 to 67) | 134 | 65% |
| methylation on K | 43% (28 to 54) | 19 | 54% |
| hydroxylation on K | 48% (36 to 95) | 23 | 45% |
| hydroxylation on N | 45% (31 to 55) | 6 | 42% |
| dimethylation on K | 15% (4 to 71) | 13 | |
| dimethylation on R | 30% (9 to 100) | 20 | |
| trimethylation on K | 13% (6 to 18) | 3 | 10% |

- **More matches do not help** trimethyl-K, hydroxy-K or hydroxy-N: the same mistake is made again. A five-match rule does not protect from it.
- **Dimethyl and trimethyl rest on few UniProt peptides.** Chemistry agrees: they keep the charge, so they should hardly move, and G-PTM-D's move 9 to 12%
  of the gradient.

**Deamidation and citrulline are often the unmodified peptide's isotope peak, misread.**
- By peptidoform, 31% of deamidations on N, 46% on Q and 59% of citrullines elute exactly with the unmodified peptide (UniProt's: 5 to 9%). By spectrum it is far
  fewer: about 7%, 8% and 16%, in nine datasets.
- When MetaMorpheus assumed one missed isotope, 30 to 58% of them co-elute; when it did not, 3 to 6%. Oxidation: 1% either way.
- They are heavy by what an isotope predicts; those that elute apart are not.
- Searching with two missed isotopes (`TwoMM`) mended about half of the missed-isotope ones in three datasets, and found 0.1 to 2.0% more spectra. It cannot mend
  those one isotope up.

All of it, with the limits: `E:/CodeReview/predictSpectra/results/M2_elution/README.md`.
