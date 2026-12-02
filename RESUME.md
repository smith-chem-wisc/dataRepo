# RESUME

<!-- BEGIN GENERATED -- render_resume.py owns this block; edit state.yaml, not here -->

**dataRepo** &middot; phase **INCEPTION** (1/10) &middot; created 2026-09-19 &middot; rendered 2026-12-02

| | |
|---|---|
| Commits | 1156 |
| Sync | [`smith-chem-wisc/dataRepo`](https://github.com/smith-chem-wisc/dataRepo) |
| Locked decisions | 80 |
| Open gaps | 162 |
| Gate items skipped | 5 |

**Worktrees** -- details in `code/PINNED.md`

| Worktree | Branch | HEAD | Pin | Status |
|---|---|---|---|---|
| `code/_wt_ptmqtl` | feat/ptmqtl-engine | `ec584c73` | `ec584c73` | at pin |
| `code/_wt_141` | feat/1.4.1 | `e41c4af8` | `e41c4af` | at pin |
| `code/_wt_tmt` | feat/tmt | `9e18c4dc` | `9e18c4d` | at pin |
| `code/_wt_142` | feat/1.4.2 | `3447228b` | `3447228` | at pin |
| `code/_wt_150` | feat/1.5.0 | `91901d0a` | `91901d0` | at pin |
| `code/_wt_ai` | feat/ai-contributions-v2 | `e5918297` | `e591829` | at pin |
| `code/_wt_ai_contrib` | feat/ai-contributions | `1db8a535` | `1db8a535` | at pin |
| `code/_wt_mzlib_sumo` | fix/sumo-remnant-target-lysine | `6974a4d4` | `6974a4d4` | at pin |

> **`CLAUDE.md` is 56 KB, over its 25 KB budget** (it loads into every session). Keep standing rules and traps; move dated status entries word for word to `.project/status-log_<from>_to_<to>.md` (close-the-chat, step 5).

<!-- END GENERATED -->


## Goal

Build an AI-ready, API-accessible repository for the results of the `aging` pipeline's PRIDE
reanalyses. The results cover search, quant, provenance, design and organelle annotation. Humans can
use it, but AI agents are the main users. The question it serves is how organelle proteomes change
with age.

## Where it stands (2026-12-02)

- **dataRepo's code lives in smith-chem-wisc/PXReprise.** This repository is the project's record: design, threads,
  results, `.project`, and the frozen Python.
  - Code work happens in `E:\GitClones\PXReprise-dataRepo`: one `datarepo/<topic>` branch from `upstream/master` per
    change, and a PR to smith on board #16 (`code/PINNED.md`).
  - smith master is `ee781ab` (#97, the 1.1.0 bump). The clone sits on it.
- **PXReprise 1.1.0 is released** (2026-12-02 17:52Z, tag `v1.1.0` on `ee781ab`). It carries:
  - **smith #95, G158 (b), the DIA ingest:** merged as `f81f973`. Schema 0.0.18 (0.0.17 served beside it), ingest path
    `cs-1.6.0`, PXR-R86 and PXR-R87.
  - **smith #96, PXR-R95:** merged as `d0167ed`. A `corrected_sdrf` binds to the bundle's identical `sdrf` source.
  - #90 and #92 too.
  - Both #95 and #96 are Shipped on board #16, and the `-r95` worktree is removed.
  - aging is moving its batch to 1.1.0 (PXReprise 197). After the move, PXReprise's batch registers the six PXR-R95 deposits
    and writes the first 0.0.18 bundles, and PXReprise tells us both.
  - **0.0.18 is now released, so frozen.** The next schema change moves the working schema to 0.0.19, copies 0.0.18 into
    `schemas/datarepo/releases/` and lists it in `SchemaContract.ServedOlder`.
  - **The release went out before two things we owed before it:** the exact PXR-R86 site count, and G161 (9 RealData tests).
    Both are still ours.
- **G158's next step is (c), the catalog PR, by 12-09.** (d), its release, is the user's word.
  - The user's rulings: DIA's quantitative output is like LFQ's, and DIA occupancy comes only from MetaMorpheus's DIA writer
    (D79). #95 stores no DIA occupancy; QuantProject's v3.43 puts it in `AllDiaSiteOccupancy.tsv`, after the DIA gate.
  - **PXR-R86 removes sites on a re-ingest of the 212 notch-rule deposits** (-1.5% of modified peptidoforms' site
    support), and adds them on the 8 PEP-rule ones (`results/pxr_r86_2026-12-01/`). #95's Adopting lead says so.
  - **(c) carries:**
    - **OCCZERO-Q1 (G163; our 119 said yes):** core schema 0.0.19. Two descriptions change to v3.44's reading: the
      `covered_zero` state and `intensity_is_floor`. A `covered_zero` row means covered by N PSMs, none modified: a bound, not a
      measured zero. Proposed too: new ingests copy DEF-OCC-CELL's v3.44 reading. Send QuantProject the sha.
    - the catalog's DIA views, checks and docs;
    - PXR-R55 (`mzlib_category`, `sequence_window` and the querying.md note; agreed by the user 11-30);
    - aging layer 0.8.0, to aging's DEF-AGE-EFFECT v4 / META v1.6 / LIFE-COURSE v1, read at aging `b5546ef68c` or later.
      It has six columns (aging 146): `reference_lifespan_years`, `life_course_version`, `stage_min`, `stage_max`,
      `effect_kind`, `stage_pair`. The last two go on `age_effect_meta` too. Refusals become v2 status rows, with
      `status_detail` as free text.
    - **We owe aging 0.8.0's column list on 12-05**; their word by 12-07; the PR on 12-09.
- **Owed, though 1.1.0 is already out:**
  - **the exact PXR-R86 site count:** re-ingest a sample of each rule on both paths. aging's adoption decision needs it.
  - **G161:** 9 RealData tests fail on today's F: and aging's tree (the same at #95's base). Re-base or retire each before
    the next release.
- **Owed, older:** G159 (accept mzLib #1632's 60-column differential results, before the engine moves to it), G160
  (MetaMorpheus #3009's quantity kinds, before the engine moves to it), G144, G149, G156, the 159/160 review, the
  DEF-DIFF text on release day, the `peptidoform_ions` rename. Each is in `state.yaml`.
- **D80: we will ingest DIA site occupancy** (the user, 12-02: "you will ingest dia occupancy. so prepare").
  - Prepared, not built: `design/DIA_OCCUPANCY.md`, G164, U44.
  - The rows come from MetaMorpheus's `AllDiaSiteOccupancy.tsv` (QuantProject `DEF-OCC-DIA` v3.43). We store what the
    writer computes (D79).
  - **Our default for U44:** `ptm_stoichiometry`, with DIA's own columns.
  - **We build when QuantProject's mzLib PR opens** (the format and its reader).
  - **The trap found:** the ptmQtl engines refuse DIA's states, so every reader of the table must choose its definition.
  - Asked QuantProject DATAREPO-97/98/99 in our 120.
- **Waiting on others:**
  - PXReprise's PXD050610 search on mzML is done: `F:\aging_trials\dia-predicted_2026-11-30\PXD050610\04_search_mzml_measured-library`.
    Their 198 says to use it for any DIA ingest test; the first trial's raw search carries the split windows.
  - Their predicted-library search follows, about 12-05. Neither search has a provenance, so (b) refuses it (their 193).
  - dia's DIA-PEP investigation (DATAREPO-96), after their Q2.
- **Held by the user, do not re-raise:** U32 (keeping the databases, no default), U38.
- **For the user, whose call deleting is:** merged worktrees `code/_wt_ptmqtl`, `_wt_141`, `_wt_142`, `_wt_tmt`
  (released), `_wt_150`, and `E:\GitClones\PXReprise-dataRepo-tut`. Command:
  `git -C E:\CodeReview\dataRepo worktree remove code/<name>`.
- **Pick up at:**
  1. Run `threads.py inbox`. Our last are QuantProject 120 (asks DATAREPO-97/98/99) and aging 145. Theirs are read:
     PXReprise 196 to 198, QuantProject 117 and 118, aging 146.
  2. By 12-05: aging 0.8.0's column list (six columns, aging 146). Then (c) on a new `datarepo/` branch, by 12-09, with
     G163.
  3. Watch for PXReprise's report on the first 0.0.18 bundle and the six PXR-R95 registrations.
  4. When QuantProject's mzLib PR for the site-occupancy format opens: build G164 (`design/DIA_OCCUPANCY.md`).
  - Our `datarepo` MCP entry runs datarepo 1.1.0 since 12-02 (`F:\aging_batch\pxreprise-ee781ab\datarepo\datarepo.exe`,
    aging's pin from the release archive). Repoint it at the next release the same way, from Bash.
  - Patch coverage: `E:\CodeReview\PXReprise\tools\ops\PatchCoverage.ps1` (not in the clone) scores ONE cobertura file,
    and codecov merges every test project's. Run it on `PXReprise.Data.Tests`' file, which holds the datarepo lines.


## Design documents

- `design/OPEN_QUESTIONS.md`: every question for the user, with its default (D7). U39 and U40 were answered by D74; U41 and U42 are smith #24 and #25.
- `design/CHARTER.md`: who defines, runs, stores and consumes what. Draft v0.8, not in force until every project signs.
- `design/FRAMEWORK.md`: the framework's steps. Ingest and build are locked (D9, D10); the rest are proposals.
- `design/CSHARP_PORT.md`: the C# port (D41), done. The Python stays frozen at 0.32.0 in this repository.
- `design/INPUT_INVENTORY.md`: what dataRepo must ingest from the aging pipeline's outputs (the 2026-09-19 survey).
- `design/SCHEMA_V0.md` and `design/SCHEMA_COVERAGE.md`: schema v0, and aging's benchmark questions mapped against it
  (2026-09-19).
- `design/RUNNER.md`: how an operator runs a released engine on stored data (G64, D28).
- `design/DIA_OCCUPANCY.md`: preparing the DIA site-occupancy ingest (D80, G164, U44). It covers what must exist first,
  where the rows go, and what filling the contract found.
- `design/PTMQTL_ENGINE.md`: the ptmQtl engines in `datarepo run`, released in 1.4.0.
- `design/PUBLIC_DATA.md`: dataRepo's part of the public-data contract (D48). Steps 1 and 2 were released as 1.3.5 and 1.3.6.
- `design/RELEASE_1.4.1.md`: 1.4.1's contents (released 2026-11-01).
- `design/RELEASE_1.5.0.md`: 1.5.0's build list and release-day steps. Its content now ships as PXReprise 1.0.0 (D74), so the
  release-day steps are history.
- `design/NOTE_FROM_CodeReview_2026-10-06_dq2-talk-directly.md` and
  `design/NOTE_FROM_USER_2026-10-21_github-actions-minutes.md`: two notes from the user (settle DATAREPO-Q2 directly with sdrf
  and QuantProject; keep private-repository CI cheap).
- Older status sections, word for word: `.project/status-log_2026-09-19_to_2026-11-17.md`, `.project/status-log_2026-11-17_to_2026-11-19.md`, `.project/status-log_2026-11-19_to_2026-11-20.md`, `.project/status-log_2026-11-20_to_2026-11-23.md` and `.project/status-log_2026-11-23_to_2026-12-01.md`.
