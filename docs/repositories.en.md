# Managed repositories and how they connect

[日本語](repositories.md) · [README](../README.md) · [Roadmap](roadmap.en.md) · [Integration specification](../SPEC.en.md)

This page was written on 2026-12-24 from the `main` branch of each repository. kirimasim-uvm-builder was checked on 2026-12-27. Both kirimasim-uvm-ddr and kirima-db were checked on 2026-12-30. Stages and counts come from each project's README and plans. kirima-meta has not run the tools to confirm them. The list of managed repositories is defined by [manifest.toml](../manifest.toml), and each project is the authority on its own stage. The Japanese page is the source of record.

## Overview

![The 20 repositories managed by kirima-meta and their relationships with upstream slang and InFormal](diagrams/related-repositories.en.svg)

The 20 managed repositories include 18 with names starting with `kirima`, plus `kurochan001/slang` and `lsi-verification-handbook`.

## Repositories

| Area | Repository | Role | Stage when surveyed | Next |
|---|---|---|---|---|
| Front end | [slang](https://github.com/kurochan001/slang) | Fork of upstream slang | 58 local patches on upstream `93c005b9` (tag `kirimasim-93c005b9-5`) | Reporting upstream (55 reports on hold) |
| Core | [kirimasim](https://github.com/kurochan001/kirimasim) | SystemVerilog simulator | P0–P7 complete. The README names 0.7.2 as the latest version | P15 (faster synchronous RTL) and P16 (assertions and the rest of the language) are in progress |
| Core | [kirimaspice](https://github.com/kurochan001/kirimaspice) | SPICE circuit simulator | v0.0.1 released | Device models and compatibility in its [TODO](https://github.com/kurochan001/kirimaspice/blob/main/TODO.md) |
| Mixed-signal | [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | VPI bridge to kirimaspice | M1–M5 complete | M6 (foundations and 0.1.0) is in progress |
| Mixed-signal | [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | FMI 3 co-simulation master | M0 complete, mock backend only | M1 (loading FMU files) |
| Regression | [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | Runs verification plans and writes Excel reports | M1 accepted, M2–M8 implemented (M3b support for kirimasim is waiting) | Functional coverage from kirimasim |
| Run database | [kirima-db](https://github.com/kurochan001/kirima-db) | Collects results, waveforms and coverage in one `.ksdb` per attempt for failure analysis | M1a (single run) and M1b (regression) complete. [Format version 1](https://github.com/kurochan001/kirima-db/blob/main/docs/spec/FORMAT.md) is approved and still subject to change | M1c is planned to import formal verification and kirimasim-unr results |
| Coverage | [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | Sorts missed coverage points | U0–U3c and U4a (register toggles) | U4b (expressions and conditions) and U4c (FSMs) |
| Formal | [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) | Fork of InFormal with a bounded model checking CLI | P1 complete | P2 (multi-bit designs and synchronous FIFOs) |
| Formal | [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) | Independent checker built on slang and Z3 | P1.1 complete. P2 examples verified. P3 and experimental k-induction are under way | Wider P3 language support |
| Formal | [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | Shared specification and tests for both checkers | Shared specification 0.2 and 13 regular test groups | Draft 0.3 of the shared specification |
| Conformance | [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) | IEEE 1800-2023 conformance tests | 23,135 tests (chart of 2026-12-17) | Human review of expected results |
| Conformance | [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) | IEEE 1800.2-2020 conformance tests | 2,829 tests, M4 in progress | Approval of the scope and denominator |
| UVM | [kirima-uvm](https://github.com/kurochan001/kirima-uvm) | UVM library based on Accellera UVM 2020.3.2 | C0 (mode selection) complete. M1 and the MASK and ABORT items of M2 fixed in fixed mode | Speedups for the compatible mode (C1–C3) and the rest of M2 |
| UVM | [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template) | UVM verification environment template | 0.0.0 prerelease. M0–M8 are finished except for two trials on GitHub | 0.1.0 at the end of M9 |
| UVM | [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder) | Offline page that builds a UVM project kit (ZIP) in the browser alone | Generation in the browser, integration with the template and automated page tests are implemented. No tags yet | End-to-end trials in VS Code (Linux, macOS and WSL2) |
| Practical evaluation | [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | A UVM example that exposes limitations of the kirimasim tools by verifying a DDR4 memory controller | [D6](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/main/HANDOFF.md) in progress (coverage and randomized traffic) | External DRAM models and chip-level verification from D7 onward |
| Editor | [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | VS Code extension | V0–V2 accepted | Integrated debugging (P14 of kirimasim) |
| Benchmarks | [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | Speed and memory comparison of simulators | M1 framework and five simulators. No published measurements yet | Repeating the measurements |
| Handbook | [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | LSI verification guide with runnable RTL examples | Published | — |

The kirimasim changelog dates 0.7.2 to 2026-12-24. When this page was written there was no `v0.7.2` tag, and the latest tag was `v0.7.1`.

### What DDR4 verification revealed

kirimasim-uvm-ddr uses `ddr_mc`, a DDR4 controller with an AXI4 port, to assess the tools under realistic workloads. Examples include the cost of filling a large DRAM model and whether a random constraint can directly target an open row. [What the tools lack](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/main/docs/ddr/PLAN.md#what-the-tools-lack) links the observations to reproduction details, workarounds and issues in the affected tools.

## Dependencies and build order

![Five build stages derived from depends_on in manifest.toml](diagrams/build-order.en.svg)

`meta.py build` processes a repository after everything it depends on. Ties are broken by repository name. [Specification](../SPEC.en.md#41-revision-and-build-consistency)

| `build` | What `meta.py build` does | Repositories |
|---|---|---|
| `cmake` | Configures and builds with CMake | slang, kirimasim, kirimaspice, kirimasim-ams, kirimasim-formal-native |
| `python` | Checks syntax with `compileall` | kirimasim-fmi, kirimasim-regress, kirima-db, kirimasim-unr, kirimasim-formal-tests, kirimasim-uvm-template, kirimasim-uvm-builder, kirimasim-uvm-ddr |
| `none` | Nothing | kirimasim-formal, kirima-uvm, kirimasim-vscode, kirimasim-tests, kirimasim-uvm-tests, kirimasim-bench, lsi-verification-handbook |

- In kirima-db, `make` reads kirimasim output and `regress` reads kirimasim-regress output. Both use saved files without invoking the tools. `meta.py build` checks Python syntax only. Comparing the Python and C++ readers also requires a C++20 compiler and zlib.
- kirimasim-formal needs Rust 1.100.0 and a standalone CaDiCaL. It still compiles when CaDiCaL is missing, but the resulting checker does not work, so the default build leaves it out. `formal_min` in Phase 2b will provide the whole environment.
- `npm ci` in kirimasim-vscode creates `node_modules` inside the base clone. `vscode_check` in Phase 2b will run in its own worktree.
- `make standalone` in kirimasim-uvm-builder regenerates `dist/standalone.html` inside the repository. To leave the base clone unchanged, only `compileall` runs.
- kirimasim-uvm-ddr was created from kirimasim-uvm-template. Verification uses kirimasim, regress, unr and both formal checkers. No template checkout is needed. Regenerating schematics uses kirimasim-vscode. `meta.py build` only checks Python syntax. Simulations and regressions run in the DDR project.
- The default build of kirimasim-formal-native compiles slang and Z3 from source and takes a long time.

## File formats exchanged between repositories

The repositories exchange JSON files, and a few TOML files, that carry a format name and version. A format change can stop its readers, so cross-repository reviews use this table as a reference. Writers and readers were found by searching each repository's code, excluding tests, for the format names.

| Format | Written by | Read by |
|---|---|---|
| `kirimasim.result/1` | kirimasim | kirima-db, regress, unr, uvm-template, uvm-ddr, vscode |
| `kirimasim.coverage/1` | kirimasim | kirima-db (attachment), unr, uvm-template, uvm-ddr, vscode, lsi-verification-handbook |
| `kirimasim.introspect/1` | kirimasim | kirima-db, unr, uvm-template, uvm-ddr, vscode |
| `kirimasim-unr.targets/1` | kirimasim (`unr-targets`), a prototype tool in unr, and uvm-ddr | unr, uvm-template |
| `kirimasim-formal/1` | kirimasim-formal, kirimasim-formal-native | formal-tests, unr, uvm-template, uvm-ddr, vscode |
| `kirimasim-regress.formal/1` | unr, uvm-template, uvm-ddr | regress |
| `kirimasim-regress.results/1`, `.regression/1` | regress | kirima-db, uvm-template, uvm-ddr, vscode |
| `kirimasim-unr.report/1`, `.points/1`, `.manifest/1` | unr | vscode |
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

Suite `2026.12.3` is an unverified baseline (`baseline: true`) recorded on 2026-12-30 from the tracked branches of the 19 repositories managed at the time (`kirimasim/93c005b9` for slang and `main` for the others). Compared with `2026.12.2`, DDR is new, 9 revisions changed and 9 stayed the same.

The lock does not yet include kirima-db. Use `sync --locked --ref kirima-db=origin/main` to keep the existing 19 revisions fixed and take only kirima-db from the tip of its tracked branch.

Each project retains its own dependency pins. For example, the DDR project pins kirimasim `v0.7.5` (`632a8c0b`) in `tools.lock.json`. The suite records kirimasim at `7bcf3120`, 125 commits ahead of that tag.

| Repository | Current SHA | Previous SHA |
|---|---|---|
| slang | `9ab65473` (`kirimasim-93c005b9-15`) | `03ba7172` (`kirimasim-93c005b9-14`) |
| kirimasim | `7bcf3120` | `8b889348` |
| kirimaspice | `f8c608d7` | `80f78845` |
| kirimasim-ams | `533031e3` | Unchanged |
| kirimasim-fmi | `d5ee92c9` | Unchanged |
| kirimasim-regress | `33024fa0` | Unchanged |
| kirima-db | Pending | — |
| kirimasim-unr | `cf3d3e5e` | Unchanged |
| kirimasim-formal | `7f1b31b3` | Unchanged |
| kirimasim-formal-native | `ea9a90ea` | `138922bf` |
| kirimasim-formal-tests | `c9e3f43b` | Unchanged |
| kirimasim-tests | `6b210529` | `376fa94f` |
| kirimasim-uvm-tests | `d0658e66` | `d70d4cfe` |
| kirima-uvm | `4ca20fd9` | Unchanged |
| kirimasim-uvm-template | `acbef59d` | `fae6a85e` |
| kirimasim-uvm-builder | `00df755e` | Unchanged |
| kirimasim-uvm-ddr | `3f59f81e` | New |
| kirimasim-vscode | `b90b03bb` | `4330615b` |
| kirimasim-bench | `4dcde25a` | Unchanged |
| lsi-verification-handbook | `affc0b2e` | `0461961b` |

Run `python3 scripts/meta.py status --fetch` for the current differences. The roadmap explains how to record a new baseline. [Procedure](roadmap.en.md#recording-a-new-baseline)

## Instruction files and automated checks

[SPEC 5.2](../SPEC.en.md#52-shared-instruction-files) makes `AGENTS.md` the standard source of rules. The missing files need to be added by Phase 2c, when agents start implementing changes.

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
| kirima-db | ○ | ○ | Push only | Weekly (macOS) |
| kirimasim-uvm-ddr | ○ | ○ | ○ | Daily (`NIGHTLY=on`), weekly (`KIRIMASIM_MAIN=on`) |
| kirimasim-unr | — | ○ | — | — |
| kirimasim-formal | — | — | ○ | Weekly upstream check |
| kirimasim-formal-native | — | ○ | ○ | — |
| kirimasim-formal-tests | — | ○ | ○ | — |
| kirimasim-vscode | — | ○ | ○ | — |
| lsi-verification-handbook | — | ○ | ○ | Daily |
| kirimasim-tests | — | — | ○ | Daily, and weekly for speed |
| kirimasim-uvm-tests | — | — | ○ | Daily and weekly |
| kirima-uvm | — | — | ○ | — |
| slang | — | — | As upstream | — |

- An upstream check keeps `CLAUDE.md` untracked in kirimasim-formal, so its rules are in `HANDOFF.md`.
- kirimasim-unr has no GitHub Actions workflow and is checked locally with `check.sh`.

## Adding or changing a repository

1. Add `[repos.<name>]` to [manifest.toml](../manifest.toml). List the repositories it runs or builds with in `depends_on`.
2. Update the lists in the [README](../README.md), [SPEC 2.1](../SPEC.en.md#21-managed-repositories), [AGENTS.md](../AGENTS.md) and this page, and the overview and build-order diagrams in `docs/diagrams/`, in both languages.
3. Add node requirements to `agents/config.toml` if needed.
4. Run `python3 -m unittest discover -s tests/unit`. `test_docs_cover_manifest.py` fails when a repository in the manifest is missing from a list or diagram.
5. After merging, a person records a new baseline with `meta.py sync --latest` and `meta.py lock --baseline`.
