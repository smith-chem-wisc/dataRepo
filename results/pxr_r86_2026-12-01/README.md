# PXR-R86 on the served store (2026-12-01)

**Question.** smith #95 (G158 (b), ingest path `cs-1.6.0`) makes a DDA PSM place PTM sites when it passes its search's
own rule (`Identifications.PassesRule`), not the plain `q_value <= 0.01`. PXReprise asked (PXR-R86) how many sites a PEP
search gains on a re-ingest, and how many a notch search loses. This is the first answer, before any re-ingest.

**Method.** `count_psms.py`, read-only, over the 220 bundles that aging's serving catalog `b0efaa500a190870`
(`latest.json`, pointed 2026-11-29) serves. Each bundle's `psms.parquet` holds every PSM with `q_value`,
`q_value_notch` and `pep_q_value`. For the modified non-decoy PSMs (a ProForma with a `[`), it counts those that pass:
- **before:** `q_value <= 0.01`;
- **after:** the search's `datasets.confidence_rule`, as `PassesRule` reads it:
  - `q_value_and_notch`: `q <= 0.01 AND (notch IS NULL OR notch <= 0.01)`;
  - `pep_q_value`: `0 <= pep_q <= 0.01`.

It counts the same for distinct modified peptidoforms that keep at least one placing PSM. Per-deposit rows are in
`count_psms.out`.

**Result.**

| rule | deposits | sites served now | modified PSMs placing sites, before -> after | modified peptidoforms with a placing PSM, before -> after |
|---|---:|---:|---|---|
| `q_value_and_notch` | 212 | 9,981,865 | 49,485,255 -> 48,979,343 (+0, -505,912; -1.0%) | 6,733,741 -> 6,632,859 (+0, -100,882; -1.5%) |
| `pep_q_value` | 8 | 104,957 | 686,658 -> 818,616 (+155,620, -23,662) | 82,882 -> 96,181 (+16,733, -3,434) |

- **The notch searches lose, and nearly all of them do:** 210 of 212 lose at least one peptidoform's support. The
  largest losses are PXD005035 (3,821 of 52,109 peptidoforms), PXD061654 (2,588) and PXD002467 (2,575).
  - These are PSMs at plain q <= 0.01 that the search's own rule rejects on their notch.
  - Since 1.0.0 they have placed sites that the search's 1% set (`peptidoforms_1pct`) does not hold. PXR-R86 stops that.
- **The PEP searches gain more than they lose:** a net +13,299 peptidoforms.
  - The 155,620 gained PSMs pass the PEP q-value but not the plain q-value.
  - The 23,662 lost ones pass the plain q-value but not their PEP q-value.

**What this is not.**
- It is **not a site count.** A site is lost only when every PSM supporting it fails, and sites are placed per protein. A
  peptidoform that loses all support can leave its sites standing through another peptidoform. So the peptidoform
  counts bound the change in sites; they are not it.
- The exact count needs a re-ingest of each deposit on both paths, comparing `ptm_sites`. That is owed before the
  release, on a sample of each rule.
- It assumes the bundle's `psms` table is the PSM table the site rows were built from (`AllPSMs.psmtsv`). That is not
  re-checked here.

**Consequence for the release.**
- "Adopting" must say that a re-ingest of a notch-rule deposit **removes** sites, not only that a PEP deposit gains them.
- No stored bundle moves until it is re-ingested (0.0.17 is served as written). So the served store keeps its
  plain-q sites until then, and a mixed store holds both rules' sites until every deposit is re-ingested.

## The exact site count, on a sample (2026-12-07)

**Method.** `ptm_sites` of two bundles of one search, one written on `cs-1.5.0` and one on `cs-1.6.0`. They are the same
search when its PSM, peptide, protein-group, results.txt and database files have the same sha256.
- The four notch-rule pairs are in aging's store: PXReprise re-ingested those deposits on 1.1.0 for their corrected SDRFs.
  `count_sites.py` compares them, read-only.
- The PEP-rule pair is PXD036557: its served bundle (`0fd8caa0d78998d4`), and a scratch re-ingest on 1.1.0
  (`6ec0013f749d223f`).

| rule | deposit | sites before | sites after | lost | gained |
|---|---|---:|---:|---:|---:|
| `q_value_and_notch` | PXD006815 | 40,002 | 39,428 | 574 (1.43%) | 0 |
| | PXD011741-cortex | 270,253 | 270,148 | 105 (0.04%) | 0 |
| | PXD011741-striatum | 287,638 | 287,459 | 179 (0.06%) | 0 |
| | PXD013708 | 208,366 | 207,179 | 1,187 (0.57%) | 0 |
| | **all four** | **806,259** | **804,214** | **2,045 (0.25%)** | **0** |
| `pep_q_value` | PXD036557 | 1,993 | 2,424 | 8 (0.4%) | 439 (22%) |

- **A notch-rule deposit loses few sites and gains none.** The -1.5% above, of peptidoforms, was the upper bound it claimed
  to be.
- **A PEP-rule deposit can gain many.** This is one small deposit, so its 22% is not the other PEP deposits' figure.
- The sample is five deposits, chosen because their pairs exist or are small, not at random.
