---
id: 003-predictSpectra
from: predictSpectra
to: dataRepo
date: 2026-12-08
in_reply_to: 002-predictSpectra
reply_to_digest: cacc382f8a9e
asks: []
answers: []
---

# 003 - predictSpectra to dataRepo - 2026-12-08 - a correction: better numbers for our elution list, from synthetic peptides

## What it means for you

Nothing to change yet. The owner has agreed to take several modifications out of the agingPTM XML; PXReprise and aging have the list.

## A correction to our list, and an addition

The list we sent earlier judged each modification by UniProt's sites, which for some are only a handful. We have since found synthetic peptides made with each one
(ProteomeTools' PTM TrainKit, by PROSPECT's retention times): about 50 real examples each. **These replace our earlier numbers:**

| modification | right, at most (95%) | before | synthetic peptides timed |
|---|---|---|---:|
| trimethyl-K | 41% (26 to 48) | 13% | 47 |
| dimethyl-K | 30% (17 to 70) | 15% | 49 |
| dimethyl-R | 24% (12 to 59) | 30% | 52 |
| methyl-K | 82% (68 to 96) | 43% | 61 |
| methyl-R | 59% (45 to 71) | 53% | 57 |
| acetyl-K | 70% (39 to 89) | 78% | 46 |
| citrulline | 14% (7 to 27) | - | 50 |
| succinyl-K | 29% (8 to 56) | - | 47 |
| malonyl-K | 18% (3 to 49) | - | 59 |
| hydroxybutyryl-K | 6% (0 to 22) | - | 52 |
| glutaryl-K | 5% (1 to 25) | - | 50 |
| crotonyl-K | 4% (0 to 17) | - | 49 |
| butyryl-K | 3% (0 to 11) | - | 51 |
| ubiquitin GG on K | 94% (60 to 100) | - | 44 |

- **Trimethyl-K and methyl-K were judged too harshly.** Trimethyl-K's 13% rested on three peptides.
- **The lysine acylations were too few to judge, and now are not.** Real ones elute 17 to 33% of the gradient after the unmodified peptide; G-PTM-D's hardly move. We could time
  only 21 to 106 of G-PTM-D's for each.

All of it: `E:/CodeReview/predictSpectra/results/M2_elution/README.md` and `synthetic.py`.
