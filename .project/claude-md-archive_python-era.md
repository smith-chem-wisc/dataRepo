# CLAUDE.md archive: traps of the Python era

History, not rules. These bullets were moved word for word from CLAUDE.md on 2026-12-02 to bring it toward its
25 KB budget. They are true of the frozen Python 0.32.0 in this repository, the pyMzLib-based ingester, and the C#
that lived under `dotnet/` here before it moved to smith-chem-wisc/PXReprise (2026-11-13). The code in PXReprise
is not bound by them. Read one when working on the frozen Python or on a Python-parity question.

- **Validating is not loading.** Croissant's per-table FileSet form PASSED `mlcroissant validate` and
  then loaded **zero records** from an HTTP-served store, with no error: a loader cannot list a web
  directory. Test a published format by consuming it (`mlcroissant` `Dataset(...).records(...)`,
  with `mlcroissant[parquet]`, since without pyarrow it also fails), not by validating it. Same shape
  as "reviewing asks is it right, filling asks what goes here".

- **aging's store holds 54 bundles on schema 0.0.13 (ingester 0.20.0, 2026-09-29)**, beside older
  ones. A scratch catalog builds on current code if you name those bundles (`--latest`). **Read the
  store before telling aging to re-ingest:** 079 told them to build from a commit after they had
  already re-ingested, and only reading `bundle.json` versions caught it before 080.

- **A windowed pyMzLib read re-parses the whole file per window** (~55 s for 1.8 GB). Windows are
  512 MiB of source (1.24 GB is known to read whole, 1.83 GB not). A proven-identical reader change
  does not bump `INGESTER_VERSION` (D26); a probably-identical one does.

- **Old (Python-era) note: schema edits need TWO regenerations:** `python tools/build_docs.py` **and** `python tools/build_tables.py`
  (the ingester's Arrow schemas), or CI fails on drift. If the change affects what the ingester writes,
  also `python tools/build_example_bundle.py`. Lint with `--config .linkmllint.yaml`: enum values like
  DDA and TMT are kept on purpose. LinkML isn't installed globally; use `pip install -r requirements-dev.txt`
  in a venv.

- **pyMzLib is `mzlib` on PyPI**, and imports as `pymzlib`. Its wheels are per-platform and carry
  the mzLib bridge, so `pip install mzlib` is all it takes and **`PYMZLIB_BRIDGE` is not needed**.
  That variable is only for a source checkout, which ships no bridge — this machine ran an editable
  install of the `_wt_pymzlib_585` worktree for a while, which is where the old warning came from.
  `datarepo doctor` prints the version and the bridge path it resolved.

- **Reading mzLib's resource files is not the same as asking mzLib's loader.** `modlist.py` parses
  `Mods/*.txt` and `Data/ptmlist.txt` itself, never reads `Data/unimod.xml`, and prefers `Mods.txt`
  where the loader prefers Unimod. It agrees with the loader on all 100 modification names that have
  actually reached `ptm_sites`, and differs on two that have not (`Decarboxylation on D`/`on E`, a
  real mzLib defect). The authority is QuantProject's loader-generated
  `IdWithMotif-to-Unimod.<mzlib>.tsv`; replacing the registry with it is G26.

- **Parsing producer formats is pyMzLib's job.** Where the ingester reads one itself the reason is in
  `src/datarepo/readers.py` and in each bundle's reader log, with the request that lets it be deleted
  (G14). Don't add an in-house parser for a format pyMzLib covers, and **re-test the gaps against the
  current release before repeating them** — SDRF was fixed upstream while we were still reporting it.
  For an SDRF use `pymzlib.sdrf.read`, never the generic `read_records`, which is still lossy on one.

- **`datarepo run` refuses THIS tree, by design** (editable install; aging 063). To test the runner on
  real data, call `engines.logs.run(..., install={...stand-in...})` from Python and say it is a scratch
  run, or install a clean clone at a commit into a venv. Never soften the refusal to make a test pass.

- **A catalog id hashes the package version; a bundle id does not.** So every release makes a
  printed catalog id stale. `tests/test_getting_started.py` fails until the tutorial's version and
  ids are rerun; update the page, never the test.

- **C# port: parity is measured against what Python WROTE, never against what we expect it wrote.** Every
  port in `dotnet/` was checked by running the Python on the same inputs (scratch scripts, never shipped) and
  comparing rows, bytes or JSON. `dotnet/PORTING.md` is the convention; `DataRepo.Parity` is the tool
  (`roundtrip`, `ingest`, `compare`, `build`, `site`, `site-compare`, `study`). `IngestRules.Python0320` keeps
  0.32.0's rows reproducible forever and hashes ids from `parity-python-0.32.0`, so a parity bundle can
  never pass for a real one.

- **The ports surfaced platform-dependent Python.** pathlib sorted `Mods/*.txt` case-SENSITIVELY on Linux and
  case-insensitively on Windows, so the same search resolved modifications differently by OS (the C# pins the
  Windows order every stored bundle used). `dataset_databases.database` is `Path(p).name` of a Windows path.
  DuckDB renders TIMESTAMPTZ in the session's zone (Chicago here, UTC on CI). **CI on Linux is what finds
  these; never call a port done on a Windows-only run.**

- **`*.parquet` is gitignored repo-wide (D8).** The C# test fixtures need the `!/dotnet/tests/...` exception
  that exists; a new fixture folder elsewhere would silently not be committed and CI fails (it did, once).

- **One version for the whole C# solution** (`dotnet/Directory.Build.props`, `0.0.0-dev` until CI stamps a
  release with `-p:Version` and `-p:SourceRevisionId`). It reaches bundle.json, `catalog_id` and the site's
  generator; three projects once read three different values. `datarepo run` refuses a `-dev` build.

