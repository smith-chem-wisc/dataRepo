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
