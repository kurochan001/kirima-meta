# kirima-meta roadmap

[日本語](roadmap.md) · [README](../README.md) · [Managed repositories](repositories.en.md) · [Integration specification](../SPEC.en.md)

This is the plan as of 2026-12-30. [SPEC section 12](../SPEC.en.md#12-phased-roadmap) defines the phases and their exit criteria. This page gives the order of work and what each item needs first. It makes no commitment to dates. The Japanese page is the source of record.

![Five stages from Phase 1 to Phase 3, with Phase 1 in progress](diagrams/roadmap.en.svg)

## Why the plan changed

The initial 11 repositories grew to 17 with formal verification, UVM and VS Code. The UVM kit generator kirimasim-uvm-builder joined on 2026-12-27. Adding kirimasim-uvm-ddr on 2026-12-30 brought the total to 19 and introduced a realistic verification project for assessing the tools. The run database kirima-db brings the total to 20.

- Integration tests now have to cover checkers, coverage analysis, a UVM library and verification environments as well as simulators and mixed-signal tools. They also need Rust, CaDiCaL, Z3 and Node.js.
- Doing all of this in a single Phase 2 would push the first verified lock far into the future. Phase 2 is therefore split into three stages, and the core of the original 11 repositories is verified first.
- The versions pinned by each repository have drifted apart. slang in particular is split across two versions. A version check is planned for the same stage as the first integration tests. [Current differences](repositories.en.md#versions-pinned-by-each-repository)

## Phase 1: Inventory, diagnostics and reviews

Status: in progress.

| Item | Status | What remains |
|---|---|---|
| Inventory, sync, builds and baseline | Done | — |
| Read-only reviews with Claude Code and Codex CLI | Done | — |
| Protection of main in kirima-meta | Done | Repository and release tag settings have been checked. Administrators decide on any changes |
| Extension to 17 repositories | Done | — |
| Addition of kirimasim-uvm-builder (18 repositories) | Done | — |
| Baseline for 18 repositories | Done (suite `2026.12.2`, 2026-12-27, 18 repositories) | — |
| Addition of kirimasim-uvm-ddr and baseline for all 19 repositories | Done (suite `2026.12.3`, 2026-12-30) | — |
| Addition of kirima-db (20 repositories) | In the manifest | A person records the 20-repository baseline after merge |
| One review of every repository | In progress | Place the approved record in `reviews/logs/` |

### Recording a new baseline

A person runs these commands locally whenever a new baseline is needed, for example after the managed repositories change. Agents do not run `lock`. Suite `2026.12.3` was recorded on 2026-12-30.

```bash
python3 scripts/meta.py doctor
python3 scripts/meta.py sync --latest
python3 scripts/meta.py status
python3 scripts/meta.py build --dry-run
python3 scripts/meta.py lock --baseline --suite-version <next-version>
```

- For slang, check that the head of the branch `kirimasim/93c005b9` in `manifest.toml` is a tagged commit. On 2026-12-30 it was the commit tagged `kirimasim-93c005b9-15`. If the branch has moved ahead, select a tag with `--ref slang=<tag>`.

### First full review

With 20 repositories, `--kind all` creates 40 tasks. Run them by area while watching usage.

| Round | Repositories | Focus |
|---:|---|---|
| 1 | slang, kirimasim, kirimasim-formal-native | Front-end versions and patches |
| 2 | kirimaspice, kirimasim-ams, kirimasim-fmi | C API, VPI and time synchronization |
| 3 | kirimasim-formal, kirimasim-formal-tests, kirimasim-unr | Meaning of verdicts, exit codes and `kirimasim-formal/1` |
| 4 | kirimasim-regress, kirima-db, kirimasim-uvm-template, kirimasim-uvm-builder, kirimasim-vscode | Result and coverage formats, mapping regression attempts to `.ksdb` directories, and the `dv.py create` contract |
| 5 | kirima-uvm, kirimasim-tests, kirimasim-uvm-tests, kirimasim-bench, lsi-verification-handbook | Basis of expected results, reported counts and reproducibility |
| 6 | kirimasim-uvm-ddr | Reproduction steps, workarounds and tool issues for bugs and performance problems found in DDR4 verification |

## Phase 2a: Core integration verification

This stage produces the first verified lock.

| Item | Content | Needs first |
|---|---|---|
| Standard environment | [env/Dockerfile](../env/Dockerfile) with GCC, Clang, CMake, Python and Icarus Verilog 13.0 | Implemented |
| CI for unit tests | [unit.yml](../.github/workflows/unit.yml) runs `tests/unit` on PRs and pushes to `main` | Implemented |
| Version pin check | `meta.py pins` collects the versions pinned by each repository and lists them next to the lock | Covers references between managed repositories in the [current table](repositories.en.md#versions-pinned-by-each-repository) |
| Core smoke tests | [regress_min](../README.md#minimal-regression) is available. `ams_kirimasim`, `ams_iverilog` and `handbook_all` remain | Standard environment and tool dependencies |
| Verification and lock | `meta.py verify`, `lock --verified-run`, `cleanup`. Add a field to the lock that names the smoke tests that passed | Core smoke tests |
| Locked CI | Integration build and smoke tests on PRs that change the manifest or lock | Verification and lock |

Exit criterion: pass the core smoke tests on Linux and macOS and create one verified lock. For the nine repositories in the added areas, this lock records only the SHA. The lock shows which smoke tests were run.

## Phase 2b: Extension to the added areas

The smoke tests use the checks that already exist in each repository. kirima-meta does not copy their expected results.

| Smoke test | Existing check | Pass condition | Additional environment |
|---|---|---|---|
| `formal_min` | `./check.sh` in kirimasim-formal-tests (7 conditions, 42 runs) | Verdicts, 26 pieces of evidence and 6 counterexample replays match expectations | Rust 1.100.0, CaDiCaL, Tcl 8.6, Z3 |
| `unr_min` | `./check.sh` in kirimasim-unr with `KIRIMASIM`, `FORK` and `NATIVE` | Passes through the replay of witnesses | Same as `formal_min` |
| `uvm_min` | Short set of kirimasim-uvm-tests (31 tests) | The official library and the compatible mode of Kirima UVM give the same verdicts | Accellera UVM 2020.3.2, obtained separately |
| `template_smoke` | `dv.py doctor` and `dv.py sim --test t_smoke` in kirimasim-uvm-template | Prints `pass t_smoke` | Same as above |
| `vscode_check` | `npm ci` and `./check.sh` in kirimasim-vscode | Passes | Node.js 24 |

This stage also adds a weekly watch on upstream slang (`check-slang-upstream.py`) and a weekly integration run on the heads of `main`. kirimasim-formal checks InFormal updates in its own weekly workflow, so kirima-meta does not duplicate that watch.

Exit criterion: create a verified lock that covers all 20 repositories.

## Phase 2c: Coordinated implementation

- SSH task execution, `implement` for Codex CLI and the OpenCode adapter
- Stable implementation in one repository first, followed by multi-repository DAG runs and automatic repair
- `AGENTS.md` for the repositories that lack it ([current status](repositories.en.md#instruction-files-and-automated-checks))
- Issues for periodic reviews

Exit criterion: complete one two-stage cycle from kirimaspice to kirimasim-ams, covering implementation, integration smoke tests, PRs, post-merge verification and the lock.

## Phase 3: Quality trends and FMI

- Conformance and performance data with regression detection. kirimasim-tests and kirimasim-uvm-tests publish nightly results on their `results` branches, and the data can be read from there
- `fmi_min`, enabled once kirimasim-ams produces FMUs in M14–M16 and kirimasim-fmi runs them in M5
- The antigravity adapter, patch-relay and shared ADRs

Exit criterion: monthly regression detection runs without false alarms, and antigravity completes one documentation review.

## Strengthening AI-assisted development (proposal)

Status: proposal, not yet approved. Approved items go into [SPEC section 12](../SPEC.en.md#12-phased-roadmap) before work starts.

Separated permissions, separate sessions for separate tasks, the clean-room rule and approval of changed expectations ([check_expected_change.py](https://github.com/kurochan001/kirimasim/blob/main/tools/check_expected_change.py) in kirimasim) are already in place. What is missing is a record of people checking AI output, a way for AI agents to use the tools, and a way to measure the work of AI.

The "Today" column was written on 2026-12-30 from the documents, test headers and commit trailers of the public repositories. No simulator or checker was run.

| No. | Item | Today | Exit criterion | Where |
|---|---|---|---|---|
| A1 | People check a sample of expected results | AI checked every expectation in kirimasim-tests against the standard (`:spec_check: ai`). A sampling tool exists, but `coverage/human-review.json` holds no verdicts | Record verdicts for the [first 62 tests](#a1-the-first-62-tests) and publish the bound on the error rate | kirimasim-tests |
| A2 | Record AI use the same way everywhere | Six repositories have no `Assisted-by` rule: kirima-uvm, kirimasim-tests, kirimasim-uvm-tests, kirimasim-uvm-builder, kirimasim-vscode and lsi-verification-handbook. All six have commits with `Co-Authored-By` since 2026-12-15. Model names are written in different ways (`claude-opus-5-5` and `Claude Opus 5.5`, for example). Reports of periodic reviews record the model as `default` | One shared rule in kirima-meta, referenced by each repository. `collect-diff.py` counts commits per model, and the Report names the actual model | kirima-meta and the six repositories |
| A3 | Machine-readable diagnostics | `--diag-format=json` is in the [CLI specification](https://github.com/kurochan001/kirimasim/blob/main/docs/spec/CLI.md) but is not implemented | The ID, position and clause number of each error and warning can be read as JSON | kirimasim |
| A4 | An entry point for AI agents | The [P14 plan](https://github.com/kurochan001/kirimasim/blob/main/docs/notes/p14-integrated-debug-plan.md#out-of-scope) of kirimasim leaves an MCP server out of scope, for a separate proposal. Only kirimasim-formal has an MCP server, inherited from InFormal | A server that meets the [conditions](#a4-conditions-for-the-entry-point) lets an agent trace the failure of one DDR mutant from the result file to the failed check and its time | A new repository (working name kirima-mcp) |
| A5 | Measure AI work again on the same problems | The [trial record](https://github.com/kurochan001/kirimasim-uvm-template/blob/main/docs/ai/TRIALS.md) has 13 entries, most of them from a single session. No rule asks for a new measurement when the model changes | A record compares two models under the [conditions](#a5-how-to-measure) | kirimasim-uvm-template, kirimasim-uvm-ddr |
| A6 | Held-out functional tests | Speed measurements have a [holdout set](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md), and the template has mutants that sessions do not see. All language conformance tests are public, so the AI that implements a feature can read them | Pass rates on public and held-out tests can be shown side by side | A new private repository |
| A7 | Check for similar code that comes from training | The [AI policy](https://github.com/kurochan001/kirimasim/blob/main/docs/spec/AI_POLICY.md#clean-room) keeps GPL and LGPL source away from AI sessions. It cannot stop a model from reproducing code that it learned in training, and no check looks for this | One [check](#a7-conditions-for-the-check) before a release, with a record of a person's decision on the results | kirimasim, kirimaspice |

### Order of work

The full review of Phase 1 and "CI for unit tests" of Phase 2a come first. Only A1 can start without them.

1. A1: this is work for a person who reads the standard. It cannot be given to AI.
2. A2: alongside Phase 2a.
3. A3: before A4, which uses it.
4. A4: after the first verified lock of Phase 2a.
5. A5, A6 and A7: alongside Phase 2b. They do not depend on each other.

### A1: the first 62 tests

With the Nightly results of 2026-12-29, `tools/review_sample.py` in kirimasim-tests divides the tests that no fixed simulator release has confirmed into the strata below. The 272 formal tests and 35 tests without a result for their current content are not included.

| Stratum | Simulators that agree | Tests | Read first |
|---|---|---:|---:|
| `reference_pass` | At least one of the latest Icarus Verilog, Verilator and Lyra | 6,933 | 0 |
| `kirimasim_ghost` | Only kirimasim and Ghost | 1,644 | 60 |
| `ghost_only` | Only Ghost | 80 | 0 |
| `pass_nowhere` | None | 2 | 2 |

`kirimasim_ghost` comes first because a test passes there even if the expectation and kirimasim misread the standard in the same way. kirimasim disagrees with the tests in `ghost_only`, so their expectations are checked when the implementation is fixed.

```bash
python3 tools/review_sample.py sample --results results/latest --output review-sheet \
  --seed 20261230 --count pass_nowhere=2 --count kirimasim_ghost=60
```

The [sampling procedure](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/review-sample.en.md) explains how to get the results and record verdicts. If the 60 tests contain no error, the one-sided 95% upper bound on the error rate of this stratum is 5.0%. If an error is found, check the tests of the same clause and read more tests.

The 2,829 tests of kirimasim-uvm-tests have also been checked only by AI. That repository has no sampling tool. Decide whether to port it after seeing the results from kirimasim-tests.

### A4: conditions for the entry point

- The first version only reads. Running simulations and writing files need a separate proposal.
- It reads the [existing formats](repositories.en.md#file-formats-exchanged-between-repositories), such as `kirimasim.result/1`, `kirimasim.coverage/1` and `kirimasim-formal/1`. It adds no new format.
- It does not judge pass or fail. It returns the verdict of each tool unchanged and never presents `BOUNDED_SAFE` or `INCONCLUSIVE` as proven.
- It reads nothing outside the directories that the user names. Text in designs, logs and waveforms is returned as data, not as instructions ([SPEC 5.6](../SPEC.en.md#56-external-input)).
- The MCP dependency stays in this repository. The other tools do not gain it.

### A5: how to measure

- The problems are mutants that change the design (`rtl/`): 40 in the template and 76 in DDR. The other 166 DDR mutants change the verification environment or the models and are not used here.
- The AI writes tests, and `scripts/mutate.py --tests` counts the mutants that they find.
- The AI session does not see the mutant files. They are public, so a model may have learned them. Mix in new ones each time.
- Run at least three sessions per condition and record the spread.
- Record the model ID, prompt version, mutants found, tokens and what a person had to correct.
- Measure again when the model or the prompt version changes.

### A6: conditions for the held-out tests

- The implementing AI receives only the number of passes and failures per area. It does not receive test names, contents or logs.
- A test whose content was shown in order to fix a failure moves to kirimasim-tests, and a new test replaces it.
- The repository does not go into `manifest.toml`, because users of the public version could then no longer run `sync`.

### A7: conditions for the check

- A script makes the comparison. A person decides what to compare with (Verilator and Icarus Verilog, for example). That source stays outside the work areas of AI agents.
- The output names only our own files and lines and the degree of similarity. It contains no code from the other project.
- Similarity does not show whether a license was violated. A person judges the results.

### Limits on new repositories

| Subject | Proposal |
|---|---|
| kirima-mcp (working name) | Create it for A4. Public, and managed by kirima-meta |
| Held-out tests | Create a repository for A6. Private, and not managed by kirima-meta |
| kirima-db | Added to the [manifest](../manifest.toml) as the 20th repository after it became public. Suite `2026.12.3` covers the previous 19 repositories |
| AI measurements and shared rules | No new repository. Measurements go into kirimasim-uvm-template and kirimasim-uvm-ddr, and rules into kirima-meta |

## Text updated in other repositories

The statements that became outdated with 17 managed repositories were corrected in both languages on the `main` branch of each repository on 2026-12-24.

| Repository | Updated text | Commit |
|---|---|---|
| kirimasim | The number of managed repositories in the README, the table of the six formal, UVM and VS Code repositories, and the diagram | [ed5e3c2f](https://github.com/kurochan001/kirimasim/commit/ed5e3c2f) |
| kirimasim-formal | The managed scope in the README and the diagram | [7f1b31b](https://github.com/kurochan001/kirimasim-formal/commit/7f1b31b) |
| kirimasim-formal-native | The registration, the different slang pins of this checker and kirimasim, and the diagram | [0590be8](https://github.com/kurochan001/kirimasim-formal-native/commit/0590be8) |
| kirimasim-formal-tests | The relationship with kirima-meta in `docs/related-repositories`, `docs/spec` and the diagram | [c9e3f43](https://github.com/kurochan001/kirimasim-formal-tests/commit/c9e3f43) |
| kirimasim-unr | The managed scope in the README and the diagram, with a new row for the checkers | [cf3d3e5](https://github.com/kurochan001/kirimasim-unr/commit/cf3d3e5) |
| kirimasim-uvm-template | The decision to register, in plan 0.36 and the handoff | [9258676](https://github.com/kurochan001/kirimasim-uvm-template/commit/9258676) |

The baseline in kirimasim's `docs/COMPATIBILITY` remains. It will be updated after the new lock.

The kirimasim README and diagram should be checked in that repository after adding kirimasim-uvm-builder, kirimasim-uvm-ddr and kirima-db. kirima-meta does not edit them.

## Decisions needed

- Whether to move kirimasim-formal-native to `kirimasim-93c005b9-15` to match kirimasim or keep two versions of slang
- Whether to add a version number to the kirimaspice C API. `transient.h` has no version macro or function today, and `capi = "1"` exists only as a declaration in `manifest.toml`
- Whether CI should download Accellera UVM for `uvm_min` or use a local copy
- Required platforms for the 20 repositories. The kirimasim-formal README confirms only Linux x86-64
- Which of A1–A7 in [Strengthening AI-assisted development](#strengthening-ai-assisted-development-proposal) to start
- Who writes the held-out tests (A6). If the AI that implements a feature also writes them, both can contain the same misreading of the standard

Other open decisions are in [SPEC section 14](../SPEC.en.md#14-open-decisions).
