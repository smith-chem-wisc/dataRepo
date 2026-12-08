# Our scratch data on F:, 2026-12-07

PXReprise's session asked every project to free space on F:. **The user told us to delete these ("i'd like you to delete it if
possible"), and we did, on 2026-12-07.** The table was made before the deletion.

| folder | files | GB | what it is | why it is not needed |
|---|---:|---:|---|---|
| `F:\datarepo_scratch_143` | 749 | 3.70 | the check of the 1.4.3 release (2026-11-05) | 1.4.3 is released; its zip is on GitHub |
| `F:\datarepo_scratch_150\reingest150` | 8,518 | 38.65 | the 1.5.0 re-ingest trial (2026-11-12) | written by a pre-release build, so no catalog can use it; its scripts and results are in `results/reingest_150_2026-11-12/` on `feat/1.5.0` |
| `F:\datarepo_scratch_150\ai_e2e` | 1,669 | 1.06 | a trial of the AI contributions server (2026-11-13) | its catalogs read the store above; its scripts are in `results/ai_contributions_e2e_2026-11-14/` on `feat/ai-contributions-v2` |
| **total** | **10,936** | **43.40** | | |

- `folders.tsv` lists each folder and each stored bundle, with its files and bytes.
- No file in them has another hard link, and there are no junctions, so deleting them frees all of it.
- No running program was using them.
- **Kept:** `F:\datarepo_scratch_150\stranger` (7 MB), the evidence behind G137, which is still open.
