# Managed repositories and how they connect

[日本語](repositories.md) · [README](../README.md) · [Roadmap](roadmap.en.md) · [Integration specification](../SPEC.en.md)

This inventory reflects the branches tracked in the [manifest](../manifest.toml) on 2026-12-30. The project documents describe current work. The [baseline](#distance-from-the-current-lock) lists the specific revisions that kirima-meta recorded. [Previous surveys and baseline history](history.en.md)

## Overview

![The 21 repositories managed by kirima-meta and their relationships with upstream slang and InFormal](diagrams/related-repositories.en.svg)

The 21 managed repositories include 19 with names starting with `kirima`, plus `kurochan001/slang` and `lsi-verification-handbook`.

## Repositories

| Area | Repository | Role | Stage when surveyed | Next |
|---|---|---|---|---|
| Front end | [slang](https://github.com/kurochan001/slang) | Fork of upstream slang | 88 local patches on upstream `93c005b9` at `kirimasim-93c005b9-15` | Compare the [kirimasim register](https://github.com/kurochan001/kirimasim/blob/7bcf3120fba1a56af7074f81d958527b20958a60/docs/notes/slang-patches.md) with the [local snapshot](../tracking/slang-patches.toml) |
| Core | [kirimasim](https://github.com/kurochan001/kirimasim) | SystemVerilog simulator | Released [v0.7.5](https://github.com/kurochan001/kirimasim/releases/tag/v0.7.5). P0–P7, P15 and P16 complete | Arrays and structures in P17 and testbench performance in P18 |
| Core | [kirimaspice](https://github.com/kurochan001/kirimaspice) | SPICE circuit simulator | Released [v0.0.5](https://github.com/kurochan001/kirimaspice/releases/tag/v0.0.5) with pause and resume for transient analysis | Device models and compatibility in its [TODO](https://github.com/kurochan001/kirimaspice/blob/main/TODO.md) |
| Static analysis | [kirima-lint](https://github.com/kurochan001/kirima-lint) | Detect unintended behavior in RTL and testbenches before simulation | P0 design phase. Four initial diagnostics and [29 prioritized pitfalls](https://github.com/kurochan001/kirima-lint/blob/3c0a5d44c71e22a8503d3f7172b44c4d57b513ef/docs/PITFALLS.md) | [P1](https://github.com/kurochan001/kirima-lint/blob/3c0a5d44c71e22a8503d3f7172b44c4d57b513ef/docs/PLAN.md) will select a slang revision and prototype the CLI |
| Mixed-signal | [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | VPI bridge to kirimaspice | M1–M5 complete | M6 (foundations and 0.1.0) is in progress |
| Mixed-signal | [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | FMI 3 co-simulation master | M0 complete, mock backend only | M1 (loading FMU files) |
| Regression | [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | Runs verification plans and writes Excel reports | M0–M8 implemented, including functional coverage from kirimasim | [Reporting launch errors](https://github.com/kurochan001/kirimasim-regress/issues/6) and checkpoint integration |
| Run database | [kirima-db](https://github.com/kurochan001/kirima-db) | Stores results and evidence in `.ksdb` databases | Imports single runs (M1a), regressions (M1b), [formal and UNR reports (M1c)](https://github.com/kurochan001/kirima-db/blob/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e/docs/USER_MANUAL.md#import-formal-results) | [Run discovery](https://github.com/kurochan001/kirima-db/issues/1) and [baseline inclusion](https://github.com/kurochan001/kirima-meta/issues/19) |
| Coverage | [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | Sorts missed coverage points | U0–U3c and U4a (register toggles) | U4b (expressions and conditions) and U4c (FSMs) |
| Formal | [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) | Fork of InFormal with a bounded model checking CLI | P1 complete | P2 (multi-bit designs and synchronous FIFOs) |
| Formal | [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) | Independent checker built on slang and Z3 | P1.1 complete. P2 examples verified. P3 and experimental k-induction are under way | Wider P3 language support |
| Formal | [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | Shared specification and tests for both checkers | Shared specification 0.2 and 13 regular test groups | Draft 0.3 of the shared specification |
| Conformance | [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) | IEEE 1800-2023 conformance tests | [Nightly results](https://github.com/kurochan001/kirimasim-tests/blob/results/README.md) track test counts and requirement coverage | Human review of expected results |
| Conformance | [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) | IEEE 1800.2-2020 conformance tests | 2,829 tests, M4 in progress | Approval of the scope and denominator |
| UVM | [kirima-uvm](https://github.com/kurochan001/kirima-uvm) | UVM library based on Accellera UVM 2020.3.2 | Compatible and fixed modes available. The project reports 2,620 matches in 2,829 tests in fixed mode | Investigate the remaining differences and improve compatible mode performance |
| UVM | [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template) | UVM verification environment template | `v0.0.0` prerelease and M9 implementation available | Confirm completion of M9 and prepare 0.1.0 |
| UVM | [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder) | Offline page that builds a UVM project kit (ZIP) in the browser alone | Generation in the browser, integration with the template and automated page tests are implemented. No tags yet | End-to-end trials in VS Code (Linux, macOS and WSL2) |
| Practical evaluation | [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | A UVM example that exposes limitations of the kirimasim tools by verifying a DDR4 memory controller | [D6](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/main/HANDOFF.md) in progress (coverage and randomized traffic) | External DRAM models and chip-level verification from D7 onward |
| Editor | [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | VS Code extension | `v0.1.0` released. V0–V2 accepted | Integrated debugging (P14 of kirimasim) |
| Benchmarks | [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | Speed and memory comparison of simulators | Runners for W1–W4, including seven UVM cases in W3 | Repeat measurements and publish the results |
| Handbook | [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | LSI verification guide with runnable RTL examples | Published [kirimasim case study](https://github.com/kurochan001/lsi-verification-handbook/blob/main/docs/case-study-kirimasim/README.md) and RTL examples | [Regression integration](usage.en.md#minimal-regression) |

See the [M1c instructions at `6cdd2f1a`](https://github.com/kurochan001/kirima-db/blob/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e/docs/USER_MANUAL.md#import-formal-results). The `kirima-db formal` command reads checker and regression reports with `--report` and a completed UNR analysis directory with `--unr`. A successful import records evidence. Consult the original report for proof and reachability verdicts.

### What DDR4 verification revealed

kirimasim-uvm-ddr uses `ddr_mc`, a DDR4 controller with an AXI4 port, to assess the tools under realistic workloads. Examples include the cost of filling a large DRAM model and whether a random constraint can directly target an open row. [What the tools lack](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/main/docs/ddr/PLAN.md#what-the-tools-lack) links the observations to reproduction details, workarounds and issues in the affected tools.

## Dependencies and build order

![Five build stages derived from depends_on in manifest.toml](diagrams/build-order.en.svg)

`meta.py build` processes a repository after everything it depends on. Ties are broken by repository name. [Specification](../SPEC.en.md#41-revision-and-build-consistency)

| `build` | What `meta.py build` does | Repositories |
|---|---|---|
| `cmake` | Configures and builds with CMake | slang, kirimasim, kirimaspice, kirimasim-ams, kirimasim-formal-native |
| `python` | Checks syntax with `compileall` | kirimasim-fmi, kirimasim-regress, kirima-db, kirimasim-unr, kirimasim-formal-tests, kirimasim-uvm-template, kirimasim-uvm-builder, kirimasim-uvm-ddr |
| `none` | Nothing | kirima-lint, kirimasim-formal, kirima-uvm, kirimasim-vscode, kirimasim-tests, kirimasim-uvm-tests, kirimasim-bench, lsi-verification-handbook |

- kirima-lint currently contains design documents only. The slang fork at `9ab65473` is a candidate. There is no pinned dependency and no executable, so the manifest skips builds and smoke tests.
- The kirima-db commands `make`, `regress` and `formal` read saved output. The `formal` command runs neither the checkers nor kirimasim-unr, so the build order is unchanged. `meta.py build` checks Python syntax only. Comparing the Python and C++ readers also requires a C++20 compiler and zlib.
- kirimasim-formal needs Rust 1.100.0 and a standalone CaDiCaL. It still compiles when CaDiCaL is missing, but the resulting checker does not work, so the default build leaves it out. `formal_min` in Phase 2b will provide the whole environment.
- `npm ci` in kirimasim-vscode creates `node_modules` inside the base clone. `vscode_check` in Phase 2b will run in its own worktree.
- `make standalone` in kirimasim-uvm-builder regenerates `dist/standalone.html` inside the repository. To leave the base clone unchanged, only `compileall` runs.
- kirimasim-uvm-ddr was created from kirimasim-uvm-template. Verification uses kirimasim, regress, unr and both formal checkers. No template checkout is needed. Regenerating schematics uses kirimasim-vscode. `meta.py build` only checks Python syntax. Simulations and regressions run in the DDR project.
- The default build of kirimasim-formal-native compiles slang and Z3 from source and takes a long time.

## File formats exchanged between repositories

Short names omit the `kirimasim-` prefix. The JSON and TOML format names were checked against implementations and manuals. The formal and UNR rows include M1c support in kirima-db.

| Format | Written by | Read by |
|---|---|---|
| `kirimasim.result/1` | kirimasim | kirima-db, regress, unr, uvm-template, uvm-ddr, vscode |
| `kirimasim.coverage/1` | kirimasim | kirima-db (attachment), unr, uvm-template, uvm-ddr, vscode, lsi-verification-handbook |
| `kirimasim.introspect/1` | kirimasim | kirima-db, unr, uvm-template, uvm-ddr, vscode |
| `kirimasim-unr.targets/1` | kirimasim (`unr-targets`), a prototype tool in unr, and uvm-ddr | unr, uvm-template |
| `kirimasim-formal/1` | kirimasim-formal, kirimasim-formal-native | kirima-db, formal-tests, unr, uvm-template, uvm-ddr, vscode |
| `kirimasim-regress.formal/1` | unr, uvm-template, uvm-ddr | kirima-db, regress |
| `kirimasim-regress.results/1`, `.regression/1` | regress | kirima-db, uvm-template, uvm-ddr, vscode |
| `kirimasim-unr.report/1`, `.points/1`, `.manifest/1` | unr | kirima-db, vscode |
| `kirimasim-uvm-template.create/1` | uvm-template | vscode, uvm-builder |
| `kirimasim-uvm-template.project/1` (TOML) | uvm-template | vscode, uvm-builder, uvm-ddr |
| `kirimasim-uvm-template.sim/1` (TOML) | uvm-template, uvm-builder | uvm-template, uvm-ddr |

VPI, the kirimaspice C API, command-line arguments and exit codes are interfaces too.

![Nine interfaces to monitor and their smoke tests](diagrams/interfaces.en.svg)

The checks for each interface are listed in [SPEC 2.2](../SPEC.en.md#22-nine-interfaces-to-monitor).

## Versions pinned by each repository

The table shows dependency versions specified in the sources recorded for suite `2026.12.3`. These may differ from the revisions in the kirima-meta lock.

| Pinned in | Dependency | Version | Where |
|---|---|---|---|
| kirimasim | slang | `kirimasim-93c005b9-15` (`9ab65473`) | `cmake/Dependencies.cmake` |
| kirimasim-formal-native | slang | `kirimasim-8970e0b1-1` (`1340a98f`) | `CMakeLists.txt` |
| kirimasim-formal-native | formal-tests | `43058a89` | `.github/workflows/native.yml` |
| kirimasim-formal-tests | slang | `1340a98f` | `versions.json` |
| kirimasim-formal-tests | kirimasim | `2772e55f` | `versions.json` |
| kirimasim-formal-tests | formal, formal-native | `97fcdeb5`, `2d85e596` | `versions.json` |
| kirimasim-ams | kirimasim | `v0.5.0` (`ec31382c`), `main` in Nightly | `.github/workflows/ci.yml`, `nightly.yml` |
| kirimasim-ams | kirimaspice | `60c52d5b`, `main` in Nightly | Same as above |
| kirimasim-bench | kirimasim | `v0.7.1` (`e7a1e0c8`) | `simulators/lock.toml` |
| kirimasim-uvm-template | kirimasim | `v0.7.4` (`52b90da9`) | `tools.lock.json` |
| kirimasim-uvm-template | formal, formal-native | `5cca4536`, `1cecfc14` | `tools.lock.json` |
| kirimasim-uvm-template | regress, unr, vscode | `ee3f6afd`, `c29566a7`, `19292db8` | `tools.lock.json` |
| kirimasim-uvm-builder | kirimasim-uvm-template | `1f7377a7` | `.github/workflows/ci.yml` |
| kirimasim-uvm-builder | kirimasim | `v0.7.1` (release binary) | Same as above |
| kirimasim-uvm-ddr | kirimasim | `v0.7.5` (`632a8c0b`) | `tools.lock.json` |
| kirimasim-uvm-ddr | formal, formal-native | `5cca4536`, `1cecfc14` | `tools.lock.json` |
| kirimasim-uvm-ddr | regress, unr, vscode | `ee3f6afd`, `c29566a7`, `4330615b` | `tools.lock.json` |
| kirimasim-uvm-tests, kirima-uvm, kirimasim-uvm-template, kirimasim-uvm-builder, kirimasim-uvm-ddr | Accellera UVM | 2020.3.2 | `third_party/uvm.lock`, `tools.lock.json` and others |

The table shows three differences.

- slang is split across two versions. kirimasim has moved to a base from upstream on 2026-12-17, while kirimasim-formal-native still uses the previous one. The procedure that reuses an existing kirimasim build (`KIRIMASIM_BUILD`) stops at configuration time when the slang SHAs differ.
- The table lists five kirimasim pins, `v0.5.0`, `2772e55f`, `v0.7.1`, `v0.7.4` and the DDR project's `v0.7.5`.
- formal-tests and uvm-template pin different versions of the two checkers. The versions that passed the shared tests are not the ones the template uses.

A difference is not an error by itself. A verified combination requires integration tests on one set of versions. [`meta.py pins`](../README.md#check-dependency-pins) compares the references between managed repositories in this table with the lock. It excludes external dependencies such as Accellera UVM. [Roadmap](roadmap.en.md#phase-2a-core-integration-verification)

## Distance from the current lock

[Suite `2026.12.3`](../manifest.lock.json) records unverified revisions from `kirimasim/93c005b9` in slang and `main` in 18 other repositories. [Changes since the previous baseline](history.en.md#changes-from-2026122-to-2026123) are in the history.

Until the baseline covers all 21 repositories, `sync --locked --ref kirima-db=origin/main --ref kirima-lint=origin/main` keeps 19 revisions fixed and selects the branch tips of kirima-db and kirima-lint. Replace each `origin/main` with the corresponding SHA to reproduce the same configuration.

Each project retains its own dependency pins. For example, the DDR project pins kirimasim `v0.7.5` (`632a8c0b`) in `tools.lock.json`. The suite records kirimasim at `7bcf3120`, 125 commits ahead of that tag.

| Repository | Baseline SHA |
|---|---|
| slang | `9ab65473` (`kirimasim-93c005b9-15`) |
| kirimasim | `7bcf3120` |
| kirimaspice | `f8c608d7` |
| kirimasim-ams | `533031e3` |
| kirimasim-fmi | `d5ee92c9` |
| kirimasim-regress | `33024fa0` |
| kirima-lint | Pending |
| kirima-db | Pending |
| kirimasim-unr | `cf3d3e5e` |
| kirimasim-formal | `7f1b31b3` |
| kirimasim-formal-native | `ea9a90ea` |
| kirimasim-formal-tests | `c9e3f43b` |
| kirimasim-tests | `6b210529` |
| kirimasim-uvm-tests | `d0658e66` |
| kirima-uvm | `4ca20fd9` |
| kirimasim-uvm-template | `acbef59d` |
| kirimasim-uvm-builder | `00df755e` |
| kirimasim-uvm-ddr | `3f59f81e` |
| kirimasim-vscode | `b90b03bb` |
| kirimasim-bench | `4dcde25a` |
| lsi-verification-handbook | `affc0b2e` |

Run `python3 scripts/meta.py status --fetch` for the current differences. The roadmap explains how to record a new baseline. [Procedure](roadmap.en.md#recording-a-new-baseline)

## Instruction files and automated checks

[SPEC 5.2](../SPEC.en.md#52-shared-instruction-files) defines `AGENTS.md` as the standard source of rules. Each tracked branch has `AGENTS.md` and [policy CI](ai-policy.en.md). Before Phase 2c, review the build instructions, test commands and interface constraints in these files.

| Repository | `AGENTS.md` | `CLAUDE.md` | CI on push or PR | Scheduled runs |
|---|:---:|:---:|:---:|---|
| kirimasim | ○ | ○ | ○ | Daily |
| kirimaspice | ○ | ○ | ○ | Daily |
| kirimasim-ams | ○ | ○ | ○ | Daily |
| kirimasim-fmi | ○ | ○ | ○ | — |
| kirimasim-regress | ○ | ○ | ○ | — |
| kirimasim-bench | ○ | ○ | ○ | — |
| kirimasim-uvm-template | ○ | ○ | ○ | Daily, and weekly on kirimasim `main` |
| kirimasim-uvm-builder | ○ | — | ○ | — |
| kirima-db | ○ | ○ | ○ | Weekly (macOS) |
| kirimasim-uvm-ddr | ○ | ○ | ○ | Daily (`NIGHTLY=on`), weekly (`KIRIMASIM_MAIN=on`) |
| kirima-lint | ○ | — | Policy only | — |
| kirimasim-unr | ○ | ○ | Policy only | — |
| kirimasim-formal | ○ | — | ○ | Weekly upstream check |
| kirimasim-formal-native | ○ | ○ | ○ | — |
| kirimasim-formal-tests | ○ | ○ | ○ | — |
| kirimasim-vscode | ○ | ○ | ○ | — |
| lsi-verification-handbook | ○ | ○ | ○ | Daily |
| kirimasim-tests | ○ | — | ○ | Daily, and weekly for speed |
| kirimasim-uvm-tests | ○ | — | ○ | Daily and weekly |
| kirima-uvm | ○ | — | ○ | — |
| slang | ○ | — | Upstream and policy | — |

- An upstream check keeps `CLAUDE.md` untracked in kirimasim-formal, so its rules are in `HANDOFF.md`.
- kirimasim-unr checks the policy on GitHub Actions and runs its tool tests locally with `check.sh`.

## Adding or changing a repository

1. Add `[repos.<name>]` to [manifest.toml](../manifest.toml). List the repositories it runs or builds with in `depends_on`.
2. Update the lists in the [README](../README.md), [SPEC 2.1](../SPEC.en.md#21-managed-repositories), [AGENTS.md](../AGENTS.md) and this page, and the overview and build-order diagrams in `docs/diagrams/`, in both languages.
3. Add node requirements to `agents/config.toml` if needed.
4. Follow the [AI policy adoption guide](ai-policy.en.md). Check local and upstream rules, both languages, README disclosure, agent and contributor instructions, and the scope of commit checks. Record adoption only after inspecting the target revision.
5. Run `python3 -m unittest discover -s tests/unit`. `test_docs_cover_manifest.py` fails when a repository in the manifest is missing from a list or diagram.
6. Once the manifest change reaches `main`, a person [records the new baseline](roadmap.en.md#recording-a-new-baseline). Check both languages of the README, user guide, inventory, specification, handoff, roadmap and diagrams. Move previous versions to the [history](history.en.md).
