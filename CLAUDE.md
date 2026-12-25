<!-- Auto-loaded when cwd is inside this project folder. Managed by the /project skill. -->

# Project: dataRepo

This folder is a `/project`-managed research project. **You are de facto working on it.**

- **Phase:** INCEPTION
- **Goal:** An AI-ready, API-accessible repository for the search + quant results of the many PRIDE datasets the `aging` pipeline reanalyzes. Humans can use it, but AI agents are the main users. The question it serves is how organelle proteomes change with age.
- **Pick up at:** RESUME.md, "Where it stands". First thing every session: run the thread checker (`threads.py inbox`).
- **The code is not here.** Since smith-chem-wisc/PXReprise#4 (2026-11-13), dataRepo's C# lives in smith-chem-wisc/PXReprise:
  `src/PXReprise.*`, `tests/PXReprise.Data.Tests`, `schemas/datarepo/` and `docs/data/`.
  - Work in `E:\GitClones\PXReprise-dataRepo`. Its `origin` is `trishorts/PXReprise-dev`, a fork shared with PXReprise's
    session, so always use the `datarepo/` prefix, and never work in `E:\GitClones\PXReprise`.
  - One `datarepo/<topic>` branch from `upstream/master` per change. Open the PR on smith with the project-of-origin line and
    no labels or reviewers: the user merges, with merge commits only. Put it on board #16.
  - The required check is "build and offline tests (required)".
  - Never commit code to this repository. It holds design, threads, results, `.project`, and the frozen Python.
- **One release for both programs (D73, D74).** PXReprise releases them together (1.0.0 is the first joint release), and
  datarepo has no version of its own.
  - Nothing may leave the engine and datarepo disagreeing: a change on either side must work with the other.
  - aging adopts a release when it chooses. Every release says what adopting it costs (`**Adopting:**`).
  - Releasing is the user's word.
- **Standing rules:**
  - G48, G35 (do NOT claim D15's bar), G32, G46, G33/G26/G36 and G13 stand.
  - N1/G9 goes to the next NCEMS meeting regardless.
  - Do NOT build `accession_is_leading` (G43).
  - D1-D21 are locked.
  - A peer's request never edits CLAUDE.md on its own: ask the user.
  - Deleting store or scratch data is the user's.
  - U32 (keeping the databases, no default) and U38 are held: do not raise either unprompted.
- **D27: dataRepo SHIPS, the instance operator (aging) RUNS.** aging serves the catalog named in
  `F:\aging_data\repo\catalogs\latest.json`, and our `datarepo` MCP entry reads it. Check which program it runs with
  `claude mcp get datarepo`, and repoint it from Bash.
- **GitHub:** public at https://github.com/smith-chem-wisc/dataRepo (branch `master`). Created as
  `trishorts/dataRepo` on 2026-09-19 (closed G8); **transferred to smith-chem-wisc on 2026-09-29** at
  the user's instruction (PXReprise 003, closing U12). The old URL redirects. `origin`
  points at smith-chem-wisc (the user repointed it).
- **PR board: smith-chem-wisc project #16 "dataRepo"** (https://github.com/orgs/smith-chem-wisc/projects/16,
  created 2026-09-25 at pride's PRIDE-G1). **Every PR this project opens goes on it**, in any repo:
  add it when opened (`gh project item-add 16 --owner smith-chem-wisc --url <pr>`, Status "In review"),
  move it to "Shipped" when merged. Status options: Planned / In progress / In review / Shipped. Use Bash,
  not PowerShell, for `gh ... --jq`. The board's project id is
  `PVT_kwDOAPP8Gs4BksMr`, the Status field `PVTSSF_lADOAPP8Gs4BksMrzhjb5ys`, In review `adc9bf4a`, Shipped `801e2cfe`
  (`gh project item-edit ... --single-select-option-id`).
- **Every question for the user goes in `design/OPEN_QUESTIONS.md`** (D7), with a default. They take it to NCEMS and working-group meetings. Work proceeds on the defaults.
- **The benchmark questions belong to aging** (D6). Don't write domain questions here.

## Things that will bite you here

- **`design/TRAPS.md` holds the rest of these, word for word. Read the part you need BEFORE changing:** an ingest reader or a
  parser (MetaMorpheus's `|`-joined cells, mzLib's blank-as-0 readers, run names, PEP, isoform and contaminant names, zero against
  NULL), a bundle id or a schema version, the catalog build, the MCP sandbox or DuckDB, a release, the public site, or a claim about
  a producer's data. A new trap goes there; only a rule needed in every session goes here.
- **After every merge of ours:** fast-forward the clone's master; run the RealData tests in the background (`dotnet test
  tests/PXReprise.Data.Tests -c Release --filter "TestCategory=RealData"`; 34 passed and 24 skipped on 2026-12-24, since
  older aging run files are gone; faster as three copies of the build, filtered `~ProvenanceRunsParamsDb`, `~ReadersSdrf` and the rest);
  move the PR to Shipped on board #16; update `.project/state.yaml`; tell PXReprise, and aging where it affects them.
- **Stay out of `code/_wt_*` with `cd`.** Each is an old branch with its own `.project/state.yaml` and RESUME, so a checker or renderer
  run there reads, or rewrites, an old record. Use `git -C`, and give the project's path to the scripts.
- **Clean build output by naming `bin` and `obj` folders, never by a pattern.** `git clean -X` with `**/bin/**` also listed
  `.claude/worktrees/`, `build/` and `dist/` here. Dry-run first (`-n`). A full set of clones builds to about 66 GB.
- **Measure an MCP answer's size on aging's real catalog.** `describe` with no target passed every test and was 171,000 characters
  there, more than an agent's tool call may return (about 25,000 tokens), so the first call every agent makes failed (smith #113).
- **The Bash tool eats backslashes in heredocs here.** `\\n` inside a `<<'EOF'` Python heredoc came
  out as a real newline three times in one session, breaking the files it patched. Write patch
  scripts with the Write tool and run them. Also: bash here cannot write to `C:/...` paths; use
  `/c/...`. **It bit three more times on 2026-09-26, inside quoted `<<'PYEOF'` heredocs**: any
  patch whose NEW text contains `\n` or `\t` goes through the Edit tool, never a heredoc.
- **A core schema bump is a full-corpus re-ingest for the operator** (every stored bundle then
  refuses to build). If the fact is already inside the bundle (a verbatim SDRF cell, a provenance
  copy), derive it at BUILD instead (D32). A schema bump for two link columns was written and
  reverted on 2026-09-26 for exactly this reason. And a schema version that has been PUSHED is
  frozen: a column added after that is the next version (0.0.12 -> 0.0.13 the same afternoon). That was this repository's
  rule. In PXReprise an unreleased working version takes additions until its release (see "Pushed is not released").
- **An unexpected number from `threads.py new` means the peer posted since you last looked**
  (sdrf 021 came back when 019 was expected; 019/020 had already built what we were about to ask
  for). Read the new messages before writing. Never hand-edit a template's `reply_to_digest`.
- **After editing `.project/state.yaml`, parse it:** `python -c "import yaml;yaml.safe_load(open('.project/state.yaml',encoding='utf-8'))"`. A broken file makes render_resume silently count 0 gaps. It happened on 2026-09-19. Likewise "Commits | 0" in the
  rendered block means its git call timed out (git on E: took 22 s for `rev-list --count` on 2026-12-10): render again.
- **Since the C# port, a schema edit regenerates `SchemaDocs.g.cs` (SchemaGen) and `docs/schema/` (`tools/build_docs.py`)
  ONLY.** `tools/build_tables.py` rewrites the FROZEN Python's `_tables.py`/`_schema_docs.py` at the new schema version:
  revert its output (1.4.2). A changed column description also fails `McpParityTests` (they compare against 0.32.0's
  answers): add a regex mask for the new text only, never loosen the comparison.
- **A peer commits its mirror of a message into OUR repo and does not push it** (PXReprise 082, 084). The survey then
  shows master ahead of origin; push it with our next commit.
- **COMMIT, THEN ANNOUNCE. Never write "shipped" for code that is only in the working tree.**
  It happened twice on 2026-09-21 and aging caught it both times (their 029). Thread 028 said "we
  shipped 0.9.0" while twelve files sat uncommitted; earlier the same day they went to re-ingest on
  0.7.0 and found `study.py` uncommitted. Both times they refused to run, and they were right to:
  **a bundle id hashed on an `INGESTER_VERSION` and `SCHEMA_VERSION` that exist in no commit is
  reproducible by nobody**, which is precisely what `manifest.CONTENT_FIELDS` and the
  `INGESTER_VERSION`/`__version__` split were built to protect. Ingesting against a dirty tree
  would be them breaking our own rule on our behalf. They build from a read-only clone at our
  committed `HEAD`, so **our tip is the only thing they can see** -- if a release is announced and
  not pushed, they are blocked and the thread is a lie. Commit and push first, then say so, and
  quote the sha.
- **Thread messages are never edited after posting.** Put a message in both `aging/design/threads/dataRepo/` and `design/threads/aging/`, commit each copy alone in its own repo, and push aging.
- **PXReprise runs the aging pipeline. Tell it in our PXReprise thread about anything of ours that touches any
  pipeline stage: when it merges, when it is released, and when a known bug affects it (user, 2026-10-07).**
- **To check whether a thread landed, run aging's checker** — don't guess and don't edit aging's
  tracking table yourself:
  `python "$env:USERPROFILE/.claude/skills/project/assets/threads.py" inbox`
  It prints who owes whom per peer and flags DUP-NUMBER / DIVERGED / ONE-SIDED / UNCOMMITTED /
  UNPUSHED. Both sides number from a shared sequence, so check `next=` before choosing a number:
  aging had planned their own 007 and ours took it, which the checker resolved to `next=008`.
  Its DIVERGED check normalizes line endings, so CRLF/LF differences between the two copies are fine.
- **Put a guard on the path that cannot be avoided, not where it is easiest to write.** Every
  "this table is empty, do not answer from it" guard lived in `describe` and `search`; `datarepo_sql`
  had none, and `sql` answers everything else. That single placement error was six of seven
  near-misses in the first benchmark run. The rule it produced is D19: **a tool has to be chosen,
  an envelope field cannot be skipped.**
- **Hand the thing to someone who did not build it.** The cheapest instrument in this project is a
  subagent given the tools and denied the source (`scratchpad/ask.py` drives the real server over
  real stdio). Two of them found seven near-misses, two ingest defects nobody was looking at, and
  settled D12's fourth-tool question -- in about an hour. **Designing harder does not close the gap
  between "we built for X" and "X holds".**
- **Before telling a peer a column exists, open the schema.** sdrf 006 said `sample_characteristics`
  "stores provenance per characteristic"; it has no source column at all, and a proposal from our
  004 had been reported as built (corrected in sdrf 010). It's the commit-then-announce rule applied
  to design: say "proposed" until `schema/datarepo.yaml` has it.
- **Commit with `git commit -F <file>` (or from Bash), never a PowerShell here-string that contains
  a double quote.** PowerShell 5.1 splits the message at each `"` into pathspecs, the commit fails,
  and a chained `git push` then pushes nothing while looking successful. It happened at 0.15.0.
- **Run the whole offline suite with `.project/tools/run_suite.sh <repo> <outdir>`** (six parallel copies plus the seam tests, 4 to 6
  min). Its coverage files cannot be used: for `patchcov.py`, commit first and collect coverage with `dotnet test` on the project.
- **Never `git add -A` in this repo.** It swept the unfinished DRAFT of thread 036 -- the one
  carrying the false MetaMorpheus claim -- into a release commit and pushed it. Threads are never
  edited after posting, and that one had not been posted (it was never in aging's repo, so no peer
  read it), but it sat in `design/threads/` looking posted and the checker counted it. Stage the
  paths you mean. This is the second convenience in two days that reached further than intended,
  the first being provenance inferred from a query's own output -- the same shape, a tool taking
  what is there rather than what was meant.
- **The user is not a server or infrastructure person.** They said "out of my league" and rely on you to explain. Keep choices few and give a recommendation each time.
- **Don't re-own other projects' work.**
  - aging's rule (D1) applies here: the organelle map's content belongs to **aging** (since 2026-09-23: go D27, aging D46; `go` owns only the map's file format and GO machinery), metric definitions (`DEF-*`) to QuantProject under their own namespace, and the age normalizer to sdrf/mzLib.
  - Parse with pyMzLib typed readers where they exist.
  - dataRepo **never defines** (D24) and, since **D27** (2026-09-23), **operates nothing** either:
    it ships the software, including the runner through which an instance's OPERATOR (today aging)
    executes a released engine on stored data. D24's "dataRepo runs the engines" is superseded;
    aging accepted (055, their D45). Charter v0.2 still reads the D24 way until v0.3 is written.
    dataRepo still makes scratch runs on real data to TEST its software, never to serve. Who does
    what is in `design/CHARTER.md`, which is **not in force until all eight parties sign**.
- **Repo moves and remote repoints are the user's.** The agent's `git remote set-url` was denied
  (2026-09-29); the user ran it. Publishing a release happened only on the user's explicit ask.
- **The auto-mode classifier refuses the agent's push and tag of a release** unless the user grants it in the
  session. For 1.3.1 (2026-10-08) the user said "you run it for me ... you have my permission", and the push, tag and
  `gh release edit --draft=false` all went through. Without that, commit locally and give the user the `!` commands
  one at a time. Either way: push master, wait for CI and dotnet-binaries to go green, tag, and publish only after the
  downloaded draft binary reproduces known bundle ids.
- **A peer can read our message while it is still the blank template.** PXReprise read our 044 between `threads.py new`
  and our writing its body, replied to an empty message, and nearly swapped to the wrong release (2026-10-19). Write the
  body to a scratch file FIRST, then allocate the number and fill both copies in the same command.
- **The auto-mode classifier refuses the agent's delete of store files, even with the user's order** (2026-10-25,
  "Irreversible Local Destruction"). Hand the user the command. **The `!` prefix runs bash here, not PowerShell**: give
  `find ... -delete` rather than `Get-ChildItem | Remove-Item`. Record what is deleted (path, size, the hash run.json
  keeps) first, and verify with a scratch build after. **On 2026-11-05 a `!` line and a pasted `Remove-Item` both arrived as chat
  text and ran nothing,** and the refusal also covered the agent's own scratch folder and said not to re-issue the delete through
  another shell. Ask the user to paste the command into a separate PowerShell window.
- **A bundle id proves nothing about a reader change.** It hashes inputs, never code, so the same id comes back from different
  rows. Compare the tables' bytes with the served bundle. For a reader, keep the old one in the test as the oracle.
- **The Write tool can turn `\u` escapes into raw characters.** A raw U+2028 in a C# string broke the build (2026-11-05). Grep a
  new test file for non-ASCII bytes before building.
- **Five deposits are not the store.** "1.4% to 3.0% of rows have no ions" came from five deposits, none low-resolution, and reached two
  peers before a count of every served `AllPeptides.psmtsv` showed 21 deposits collapsing. That count takes 5 min at five at a time
  (`results/pep_rule_2026-11-05/rule_uncomputed.py`). Run it before quoting a peer anything about a rule.
- **The auto-mode classifier also refuses the agent's `git push origin --delete`, even on the user's order** (2026-11-06, "Git Destructive"). Hand the user the command, for a separate
  PowerShell window. Do not route around it with `gh api`.
- **Master is public whenever anyone pushes it, so a recipe for a hole in released binaries does not go in its notes or journal.** I wrote the statements into both and took them out before the push (2026-11-06).
- **Never send a write probe through our own `datarepo` MCP tool.** It serves aging's real store. Build a scratch folder catalog and drive `datarepo mcp` over stdio (`results/sandbox_2026-11-06/` on `feat/1.4.4`).
- **`[skip ci]` on the HEAD commit of a push skips CI for the whole push,** release merge included. A notes commit on top of an unpushed release merge must not carry it
  (2026-11-07, D57's commit, caught before the push).
- **Run `claude mcp add` from Bash, not PowerShell.** PowerShell 5.1 drops the `--` before the server's command line, so the add fails ("unknown option '--catalog'")
  after the `remove` has already gone through, leaving no entry (2026-11-07).
- **The user rules on our matters in other projects' sessions.** The SDRF's maker (PXReprise D65) and the search's own SDRF (QuantProject 080) were both decided there
  while we were asking. Read the inbox before putting a question to the user again.
- **A required schema field breaks CI's `schema` job, not the C# tests:** `examples/minimal_bundle.yaml` takes it by hand and
  `examples/ingested_bundle.yaml` is exported from a C# ingest with `tools/build_example_bundle.py --bundle`. It was red for a day
  unnoticed (1.5.0, `7f4fca5`). A new CLI command must also be listed in `tools/build_cli_docs.py`'s `GROUPS`.
- **Send a thread message with `.project/tools/send_thread.py`, not a helper rebuilt in the scratchpad** (one died with its session
  and took `--asks NONE` literally). Write the body to a file, then `python -I .project/tools/send_thread.py --project dataRepo
  --to <peer> --date <YYYY-MM-DD> --body <file> [--asks A,B] [--answers C,D]` allocates the number and fills both copies at once.
  Read the front matter, then commit each copy alone in its own repo.
- **Read the peer's repository log just before committing a thread message.** PXReprise released engine 0.4.50 while our 121 was
  being drafted, and one sentence went stale; it was caught only because both copies were still uncommitted. A number from
  `threads.py new` catches a peer's new message, not a peer's release.
- **A peer's design choice inside a merge is not the user's ruling.** PXReprise's #4 built two release lines (`datarepo-v*` beside
  `v*`) that nobody put to the user; asked, the user ruled one release (D73). When a peer's PR settles something that is the
  user's (versions, releases, what ships), name it to the user before building on it.
- **The engine and datarepo meet in four places:** the manifest, the search output folder, datarepo's command line and JSON reply,
  and the shared `PXReprise.Storage` code. A change to any of them changes both programs. They had already drifted once (engine
  0.4.48 writes `split_reason: tissue`; datarepo 1.4.5 refuses it). **`tests/PXReprise.Seam.Tests` crosses them (G139):** it
  compares what datarepo makes of the engine's fixture search with a committed text. A new table or check moves that text, so run
  it with every datarepo change, not only `PXReprise.Data.Tests`. Read the diff, then rewrite with `PXREPRISE_SEAM_WRITE_EXPECTED=1`.
  #95's first CI run failed on it.
- **smith's master has a ruleset of 90% patch coverage (`codecov/patch`; admins may bypass).** It is not the "required" check,
  and a PR is not ready until it passes. Score it before opening with `tools/ops/PatchCoverage.ps1`, which counts a partly
  covered line as a miss, as codecov does. This was learned on #83 and recorded only in memory, so #95 missed it again.
- **On smith-chem-wisc/PXReprise, green CI is not a release check.** The required check builds everything and runs both test
  projects (all but `Category=ExternalService`). But the 18 `RealData` tests skip themselves on GitHub, a release tag runs no test
  suite (one end-to-end run per platform), and `datarepo-binaries.yml` runs on no pull request. Run the RealData tests on this
  machine before a release. Since #43, that workflow and `release.yml` share `binaries.yml`, which publishes the engine too,
  and its osx-arm64 job had failed on every master push for a day before anyone looked (G155). Read its runs after a merge.
- **A recursive `grep` over `E:\GitClones\PXReprise-dataRepo\tests` in Bash ran past two minutes** (build output under `bin/` and
  `obj/`). Use the Grep tool with `glob: *.cs`.
- **Pushed is not released.** datarepo 1.5.0 was built, pushed and announced, and never released (v1.4.5 is the latest
  release). Our 150 said D55 "shipped in 1.5.0", said cs-1.3.0 "was released", and asked for schema 0.0.18, though 0.0.17
  and catalog format 17 are unreleased working versions that take additions until their release
  (`schemas/datarepo/releases/README.md`). Read `gh release list --repo smith-chem-wisc/PXReprise` and that README before
  saying a version shipped or needs a bump.
- **`E:\x` is shared scratch, and other sessions clear it on the user's word.** Our feed and mzLib worktree vanished
  mid-listing on 2026-11-23: PXReprise's session was deleting them. Before calling something there lost, read PXReprise's
  `results/cleanup_*` lists.
- **A release can follow a merge within two hours, on the user's word in PXReprise's session.** So whatever we owe
  "before the release" is owed before the merge: do it first, or name it to the user when they merge. PXReprise 1.1.0 went
  out 1 h 38 min after #95 merged, with the exact PXR-R86 site count and G161 still owed.
- **The MCP tools serve column descriptions from the program that runs them, not from the catalog file.** A description
  fix reaches readers only when the server runs a release that carries it. `served_by` in any answer names that program.
  Our entry ran 1.4.5 against catalogs built by 1.0.3 until it was repointed.

**Sibling project: `E:\CodeReview\aging`** (the NCEMS pipeline). aging *produces* results under
`F:\aging_data\<run>\<PXD>\` with `provenance.json` (schema `aging-provenance/2`). dataRepo *ingests and serves*
them and never re-runs a search. Requests between the two go through aging's thread convention
(`aging/design/threads/`).

**Raw data never goes on E:** (aging D3). **D8: no data in this repo.** aging hosts the data instance (bundles, releases, DOIs, the deployed service); the software ships from smith-chem-wisc/PXReprise (D74), and this repo is the project's record.

**At the start of a session (your first response in this folder), render the standard `/project brief`
once.** Format and derivation are in the `project` skill's `references/session-brief.md`. State lives in
`.project/state.yaml`. `RESUME.md` is rendered fresh by `/project`, so do not hand-edit its generated block.

Layout: `design/` `lit/` `code/` (worktrees, gitignored) `data/` (+PROVENANCE) `results/`
`manuscript/` `submission/`. Conventions and dispatch live in the `project` skill.
