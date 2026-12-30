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
| Protection of main in kirima-meta | Done | Settings of the other repositories and of release tags have not been checked |
| Extension to 17 repositories | Done | — |
| Addition of kirimasim-uvm-builder (18 repositories) | Done | — |
| Baseline for 18 repositories | Done (suite `2026.12.2`, 2026-12-27, 18 repositories) | — |
| Addition of kirimasim-uvm-ddr and baseline for all 19 repositories | Done (suite `2026.12.3`, 2026-12-30) | — |
| Addition of kirima-db (20 repositories) | In the manifest | A person records the 20-repository baseline after merge |
| One review of every repository | Not started | Place the approved record in `reviews/logs/` |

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
| Standard environment | `env/Dockerfile` with GCC / Clang, CMake, Python and Icarus Verilog | — |
| CI for unit tests | Run `tests/unit` of kirima-meta on every PR | — |
| Version pin check | `meta.py pins` collects the versions pinned by each repository and lists them next to the lock | A list of files to read ([current table](repositories.en.md#versions-pinned-by-each-repository)) |
| Core smoke tests | `ams_kirimasim`, `ams_iverilog`, `regress_min`, `handbook_all` | Standard environment |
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

Other open decisions are in [SPEC section 14](../SPEC.en.md#14-open-decisions).
