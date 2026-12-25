# RESUME

<!-- BEGIN GENERATED -- render_resume.py owns this block; edit state.yaml, not here -->

**dataRepo** &middot; phase **INCEPTION** (1/10) &middot; created 2026-09-19 &middot; rendered 2026-12-25

| | |
|---|---|
| Commits | 1352 |
| Sync | [`smith-chem-wisc/dataRepo`](https://github.com/smith-chem-wisc/dataRepo) |
| Locked decisions | 83 |
| Open gaps | 187 |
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

## Where it stands (2026-12-25)

- **No PR of ours is open, no peer is owed an answer, and nothing waits on the user.**
- **PXReprise 1.6.0 is the latest release** (tag `v1.6.0` on `94fa2ba`, 2026-12-25). Everything of ours is in it: schema 0.0.19,
  ingest path `cs-1.7.0`, catalog format 22. All three are frozen, so the next change to one needs a new number.
- **What this session's PRs do, all merged by the user and Shipped on board #16:**

| released in | PXReprise PRs | what they do |
|---|---|---|
| 1.4.3 | #172, #173 | an answer warns only about the datasets it names; PSM counts at 1%, gene names in differential results |
| 1.5.0 | #176, #183, #184 | TMT and iTRAQ datasets get GO, Reactome and compartments; an answer names datasets never annotated; pathways found by name |
| 1.5.0 | #178, #179 | a protein carries its own species (human APOE in a mouse study); DIA forms that co-elute with their unmodified form |
| 1.5.0 | #181, #185 | mzLib #1711's counts of individuals; QuantProject's DEF-TMT-LAYOUT and DEF-RUN-LAYOUT |
| 1.6.0 | #186, #187, #188 | dataset checks; proteins per pathway, had and identified; a protein found by its name |

- **aging serves catalog `15366f1dc4f0d16e`** (format 21, built by 1.5.0; the publish ended 10:37Z on 12-25 with exit code 0, after
  155 min). PXReprise tells aging before it restarts on 1.6.0 (its 599 to aging).
- **What aging still has to do, all told to them:**
  - For 1.6.0 (our 175 to 178): one swap, `datarepo run datarepo.protein_names <PXD...> --store <store>` with no `--input`, and one
    rebuild. To use the dataset checks, they register them in the manifest.
  - For 1.5.0 (our 174): re-ingest PXD071775 and PXD065636; whether that is done is not known here. The isobaric datasets are
    annotated: 315 of 317 bundles are served GO and Reactome (PXReprise 599).
- **Our own `datarepo` MCP entry is out of date and did not answer on 12-25.** It runs `F:\aging_batch\pxreprise-4bf9ce3` (1.4.1)
  against a catalog built by 1.5.0, and timed out after 30 s. The cause was not looked into.
- **`datarepo-binaries` failed on master at `94fa2ba`:** its osx-arm64 job was cancelled after 15 minutes, as in the first 1.5.0
  release run. The other three platforms passed, and so did the 1.6.0 release run. Nobody has looked at why; it may be a time limit.
- **Code:** `E:\GitClones\PXReprise-dataRepo` (master = upstream `94fa2ba`). The worktree `E:\GitClones\PXReprise-dataRepo-reader`
  (on merged `datarepo/protein-names`) is free: branch `datarepo/<topic>` from `upstream/master`.
- **In flight elsewhere; re-check:**
  - `gh release list --repo smith-chem-wisc/PXReprise`, and mzLib (1.0.603) and MetaMorpheus (1.1.18) the same way. mzLib #1711 and
    #1712 (QuantProject) were open on 12-24. If #1711 changes before it merges, check #181's reader again.
  - The statistics rerun (G173, G175): mzLib #1648 is in 1.0.602, and `--replace` in 1.2.0. PXReprise runs it. How far it has got was
    not checked this session.
- **Decided, do not reopen:** the entrapment identifier (G187) waits with kegg 021's gap until an entrapment search is to be served,
  because nothing stored records the identifier. `proteins.length` waits for the next change that re-ingests the corpus.
- **Held by the user, do not re-raise:** U32 (keeping the databases), U38.
- **Pick up at:**
  1. Run `threads.py inbox --project dataRepo`. Our last: PXReprise 240, aging 178, kegg 022, QuantProject 154, go 036.
  2. Repoint our `datarepo` MCP entry, from Bash, at the program aging then runs (`builder_version` in
     `F:\aging_data\repo\catalogs\latest.json`; 1.5.0 is `F:\aging_batch\pxreprise-9fabbff`), and check that it answers.
  3. If `latest.json` says catalog version 22, compare `reactome_dataset_pathways` with kegg's
     `results/pathway_size/identified.out` (177 datasets), as promised to kegg, and check that `protein_names` has rows.
  4. Build **G179 (2) to (4)**: the entrapment check at `src/PXReprise.Ingest/Sources/Go.cs:61`, go's v2 definitions copied
     verbatim from go's `design/DEFINITIONS.md`, and GO-D11 closed. Read `design/threads/go/034_go_2026-12-13.md` first.
  5. Then G180 (a fitted differential row whose `ci_low` and `ci_high` are null), G184 (tell a reader that DIA amounts are
     provisional), G185 (a re-ingest that only adds `--mm-settings` answers `unchanged`), and `permitted_responses`, which means
     nothing when empty (G181). G174 (k) and G176 are smaller.
  - Helpers kept in `.project/tools/`: `send_thread.py` (threads), `run_suite.sh <repo> <outdir>` (every offline test in six
    parallel parts plus the seam tests, 4 to 6 min), `patchcov.py <repo> <covdir>` (patch coverage as codecov scores it),
    `ask.py` (gives an outside reader the MCP tools and nothing else).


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
- `design/NOTE_FROM_CodeReview_2026-12-15_mzlib-1.0.602-released.md` and `design/RELEASE_NOTES_mzLib_1.0.602.md`: the hub's
  notice that mzLib 1.0.602 is out, what it means for us, and its full notes.
- Older status sections, word for word: `.project/status-log_2026-09-19_to_2026-11-17.md`, `.project/status-log_2026-11-17_to_2026-11-19.md`, `.project/status-log_2026-11-19_to_2026-11-20.md`, `.project/status-log_2026-11-20_to_2026-11-23.md`, `.project/status-log_2026-11-23_to_2026-12-01.md` `.project/status-log_2026-12-02_to_2026-12-08.md`, `.project/status-log_2026-12-08_to_2026-12-10.md`, `.project/status-log_2026-12-10_to_2026-12-13.md` and `.project/status-log_2026-12-13_to_2026-12-25.md`.
