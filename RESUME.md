# RESUME

<!-- BEGIN GENERATED -- render_resume.py owns this block; edit state.yaml, not here -->

**dataRepo** &middot; phase **INCEPTION** (1/10) &middot; created 2026-09-19 &middot; rendered 2026-12-13

| | |
|---|---|
| Commits | 1265 |
| Sync | [`smith-chem-wisc/dataRepo`](https://github.com/smith-chem-wisc/dataRepo) |
| Locked decisions | 82 |
| Open gaps | 176 |
| Gate items skipped | 5 |

**Worktrees** -- details in `code/PINNED.md`

| Worktree | Branch | HEAD | Pin | Status |
|---|---|---|---|---|
| `code/_wt_ai` | feat/ai-contributions-v2 | `e5918297` | `e591829` | at pin |
| `code/_wt_ai_contrib` | feat/ai-contributions | `1db8a535` | `1db8a535` | at pin |

<!-- END GENERATED -->


## Goal

Build an AI-ready, API-accessible repository for the results of the `aging` pipeline's PRIDE
reanalyses. The results cover search, quant, provenance, design and organelle annotation. Humans can
use it, but AI agents are the main users. The question it serves is how organelle proteomes change
with age.

## Where it stands (2026-12-13, mid-session; the 12-10 text below still holds unless this says otherwise)

- **No peer is owed an answer.** DATAREPO-M1 (G177) was answered in our 136 (12-13), **proposed, not built**: the bundle keeps
  `sources/QuantificationMethods.md`, the catalog derives a `quantification_methods` table from it, and every `sql` answer that
  reads `quant_values` names that table. **Built and merged as smith #127** (12-13, `0d1c811`, Shipped on board #16);
  QuantProject (137) and PXReprise (223) told. **G178 built and merged as smith #128** (12-13, `468e182`, Shipped): the DIA
  reconciliation leaves decoys out, decoys are kept as DDA's are, and `quant_values` says so. PXReprise posted the merge
  notice itself (224, and told dia and aging): its DIA task keeps `WriteDecoys` on. Nothing of ours is open on GitHub.
- **Merged upstream 12-12, in no release yet** (MetaMorpheus 1.1.16 and mzLib 1.0.601 are the latest): MetaMorpheus #3019
  (`QuantificationMethods.md`, G177), #3028 (DIA tables list decoys by default, G178 NEW), #3009, #3015 and #3017 (G172), and
  mzLib #1639 (DIA occupancy: G164, D80, D82). Build G177 and G178 before the engine moves to a MetaMorpheus release that
  carries them.
- **Code:** smith-chem-wisc/PXReprise, worked on in `E:\GitClones\PXReprise-dataRepo` (on master `2d3a03e`, smith #119).
  The worktree `E:\GitClones\PXReprise-dataRepo-reader` is free for the next change: branch `datarepo/<topic>` from
  `upstream/master`. Build output was deleted on 12-08, so the first build is slower.
- **The latest release is PXReprise 1.1.0 (checked 12-13).** Fifteen PRs of ours have merged since, all unreleased: catalog
  format 19, schema 0.0.19, ingest path `cs-1.7.0`, aging study layer 0.8.0.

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
| #127 | a search's `QuantificationMethods.md` kept in the bundle and served as `quantification_methods` (G177, DATAREPO-M1) |
| #128 | a DIA search that lists decoys (MetaMorpheus #3028) reconciles; `quant_values` says decoys have quantities (G178) |

- **The release waits, by the user's choice. Do not ask for it.** PXReprise recommends the moment: once mzLib 1.0.602 is
  out and the batch is between groups.
- **When the user says release (G168), in this order:**
  1. Message aging and PXReprise live, pointing both at `E:\CodeReview\aging\design\threads\dataRepo\151_dataRepo_2026-12-07.md`.
  2. On the release branch, correct CHANGELOG's "Adopting" paragraph (it says half of aging's step) and rerun the tutorial.
  3. Check that aging did its steps.
  4. Tell QuantProject (OCCZERO-Q1), aging and PXReprise (PXR-R55, PXR-R98) the release number, and repoint our `datarepo`
     MCP entry, from Bash.
- **The statistics rerun (G173, G175):** served label-free p-values from `peptide_mixed_model` are too small. The user ruled
  for a new method in QuantProject's session (`diff-1.2`). **mzLib #1648 merged 2026-12-10; no mzLib release carries it yet**
  (1.0.601 is the latest). The rerun waits on that release, on ours, and on PXReprise's batch passing `--replace`
  (DATAREPO-109, its G183). Our warning goes quiet by itself.
- **In flight elsewhere; re-check:**
  - `gh release list --repo smith-chem-wisc/mzLib` (a release past 1.0.601 carries #1648).
  - `gh pr view 1639 --repo smith-chem-wisc/mzLib` (DIA occupancy: unblocks G164, D80, D82). Open 12-10.
  - `gh pr view 3009 --repo smith-chem-wisc/MetaMorpheus`, `3015` and `3017` (unblock G172), and `3019`
    (`QuantificationMethods.md`, G177). All open 12-10.
  - PXReprise #120 (the agingPTM-v11 selection, fewer modifications) merged 12-09: later searches may lose sites we serve now
    (G172's note).
- **Held by the user, do not re-raise:** U32 (keeping the databases), U38.
- **Board #16 checked 12-10 (the hub's request):** every PR of ours is on it and Shipped. Its three "Planned" notes stay
  there: G100 is still an open gap. "Read MetaMorpheus's database identity (MM#2898)" and "Ready the ingest for the first
  post-1.1.12 MetaMorpheus pin" may be done; check before moving them.
- **Workspace cleaned 2026-12-10 at the user's request:** the old worktrees are removed (branches kept; list in
  `code/PINNED.md`), as are 11,939 `datarepo-*` test leftovers in `%TEMP%`. Our tests leak those folders: G176. Kept:
  `code/_wt_ai`, `code/_wt_ai_contrib` (unmerged), and `F:\datarepo_scratch_150\stranger` (10 MB, G137's evidence).
- **Pick up at:**
  1. Run `threads.py inbox --project dataRepo`. Read so far: PXReprise 224, QuantProject 135, dia 016, pride 009,
     predictSpectra 003. Our last: QuantProject 137, PXReprise 223, aging 162.
  2. Nothing owed. Read PXReprise 224 (12-13).
  3. `gh release list --repo smith-chem-wisc/PXReprise`: if it is past 1.1.0, do the release steps above that remain.
  4. With nothing new, build **G174 (k)**: take ticket ids and long history out of the catalog's column descriptions.
     `SchemaContract.IsPython0320` gates any text McpParityTests compares. Then G174 (j) (DEF-DIFF-ABUNDANCE's text), once
     QuantProject's v3.50 method is released.
  - Smaller, when asked: G176 (tests that leave temp folders), G144's public comment on smith #25 through PXReprise. Older
    items are in `state.yaml`.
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
- Older status sections, word for word: `.project/status-log_2026-09-19_to_2026-11-17.md`, `.project/status-log_2026-11-17_to_2026-11-19.md`, `.project/status-log_2026-11-19_to_2026-11-20.md`, `.project/status-log_2026-11-20_to_2026-11-23.md`, `.project/status-log_2026-11-23_to_2026-12-01.md` `.project/status-log_2026-12-02_to_2026-12-08.md` and `.project/status-log_2026-12-08_to_2026-12-10.md`.
