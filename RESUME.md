# RESUME

<!-- BEGIN GENERATED -- render_resume.py owns this block; edit state.yaml, not here -->

**dataRepo** &middot; phase **INCEPTION** (1/10) &middot; created 2026-09-19 &middot; rendered 2026-12-08

| | |
|---|---|
| Commits | 1248 |
| Sync | [`smith-chem-wisc/dataRepo`](https://github.com/smith-chem-wisc/dataRepo) |
| Locked decisions | 82 |
| Open gaps | 173 |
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

<!-- END GENERATED -->


## Goal

Build an AI-ready, API-accessible repository for the results of the `aging` pipeline's PRIDE
reanalyses. The results cover search, quant, provenance, design and organelle annotation. Humans can
use it, but AI agents are the main users. The question it serves is how organelle proteomes change
with age.

## Where it stands (2026-12-08)

- **Nothing of ours is open, nothing waits on the user, and no peer is owed anything.**
- **Code:** smith-chem-wisc/PXReprise, worked on in `E:\GitClones\PXReprise-dataRepo` (on master `2d3a03e`, smith #119).
  The worktree `E:\GitClones\PXReprise-dataRepo-reader` is free for the next change: branch `datarepo/<topic>` from
  `upstream/master`. Build output was deleted on 12-08, so the first build is slower.
- **The latest release is PXReprise 1.1.0.** Thirteen PRs of ours have merged since, all unreleased: catalog format 19,
  schema 0.0.19, ingest path `cs-1.7.0`, aging study layer 0.8.0.

| smith PR | what it does |
|---|---|
| #101 | the catalog serves DIA (G158 (c)); PXR-R55; schema 0.0.19; layer 0.8.0 |
| #102 | real-data tests fixed (G161) |
| #104, #106 | DIA without protein groups (D81); DIA quantity kinds (G160) |
| #107 | `datarepo prune` (G165; PXReprise asks the user, after the release: do not raise it) |
| #108, #110 | one study one vote (G169); `--study-latest` takes only a delivery the build can load |
| #109, #113 | an agent is told of restricted datasets (G170) and of p-values that are too small (G171, G173) |
| #111, #112, #115 | mzLib #1632's columns (G159); 1% counts for MetaMorpheus 1.1.15+ (G149); empty TMT channels (G156) |
| #119 | `differential.register --replace`, for the statistics rerun (G175) |

- **The release waits, by the user's choice. Do not ask for it.** PXReprise recommends the moment: once mzLib 1.0.602 is
  out and the batch is between groups.
- **When the user says release (G168), in this order:**
  1. Message aging and PXReprise live, pointing both at `E:\CodeReview\aging\design\threads\dataRepo\151_dataRepo_2026-12-07.md`.
  2. On the release branch, correct CHANGELOG's "Adopting" paragraph (it says half of aging's step) and rerun the tutorial.
  3. Check that aging did its steps.
  4. Tell QuantProject (OCCZERO-Q1), aging and PXReprise (PXR-R55, PXR-R98) the release number, and repoint our `datarepo`
     MCP entry, from Bash.
- **The statistics rerun (G173, G175):** served label-free p-values from `peptide_mixed_model` are too small. The user ruled
  for a new method in QuantProject's session (mzLib #1648, `diff-1.2`). The rerun waits on #1648's release, on our release,
  and on PXReprise's batch passing `--replace` (DATAREPO-109, its G183). Our warning goes quiet by itself.
- **In flight elsewhere; re-check:**
  - `gh pr view 1648 --repo smith-chem-wisc/mzLib` (statistics) and `1639` (DIA occupancy: unblocks G164, D80, D82). Open 12-08.
  - `gh pr view 3009 --repo smith-chem-wisc/MetaMorpheus`, `3015` and `3017` (unblocks G172). Open 12-08.
  - `gh pr view 120 --repo smith-chem-wisc/PXReprise`: PXReprise's, dropping some modifications from the agingPTM database.
    Later searches may lose sites we serve now (G172's note).
- **Held by the user, do not re-raise:** U32 (keeping the databases), U38.
- **For the user, whose call deleting is:** old worktrees `code/_wt_ptmqtl`, `_wt_141`, `_wt_142`, `_wt_tmt`, `_wt_150`,
  `_wt_mzlib_sumo`, and `E:\GitClones\PXReprise-dataRepo-tut`. They are small now.
- **Pick up at:**
  1. Run `threads.py inbox --project dataRepo`. Read so far: PXReprise 222, QuantProject 133, predictSpectra 003. Our last:
     PXReprise 221, aging 162.
  2. `gh release list --repo smith-chem-wisc/PXReprise`: if it is past 1.1.0, do the release steps above that remain.
  3. With nothing new, build **G174 (k)**: take ticket ids and long history out of the catalog's column descriptions.
     `SchemaContract.IsPython0320` gates any text McpParityTests compares. Then G174 (j) (DEF-DIFF-ABUNDANCE's text), once
     QuantProject's v3.50 method is released.
  - Smaller, when asked: G144's public comment on smith #25, through PXReprise. Older items are in `state.yaml`.
  - Helpers kept in `.project/tools/`: `send_thread.py` (threads), `patchcov.py <repo> <covdir>` (patch coverage as codecov
    scores it, over every test project), `ask.py` (gives an outside reader the MCP tools and nothing else).


## Design documents

- `design/OPEN_QUESTIONS.md`: every question for the user, with its default (D7). U39 and U40 were answered by D74; U41 and U42 are smith #24 and #25.
- `design/TRAPS.md`: the traps this project paid to learn, moved out of CLAUDE.md on 2026-12-08. Read the part you need before changing that code.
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
- Older status sections, word for word: `.project/status-log_2026-09-19_to_2026-11-17.md`, `.project/status-log_2026-11-17_to_2026-11-19.md`, `.project/status-log_2026-11-19_to_2026-11-20.md`, `.project/status-log_2026-11-20_to_2026-11-23.md`, `.project/status-log_2026-11-23_to_2026-12-01.md` and `.project/status-log_2026-12-02_to_2026-12-08.md`.
