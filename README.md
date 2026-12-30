# kirima-meta

[日本語](README.ja.md) · [User guide](docs/usage.en.md) · [Managed repositories](docs/repositories.en.md) · [Roadmap](docs/roadmap.en.md) · [History](docs/history.en.md)

[![Unit tests](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml/badge.svg?branch=main)](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml)
[![Python 3.11 or later](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](#requirements)
[![Default node is macOS arm64](https://img.shields.io/badge/default%20node-macOS%20arm64-000000?logo=apple&logoColor=white)](nodes.toml)
[![Read-only reviews with Claude Code and Codex CLI](https://img.shields.io/badge/review-Claude%20Code%20%2B%20Codex-0f766e)](#running-periodic-reviews)
[![21 managed repositories](https://img.shields.io/badge/repositories-21-19564e)](docs/repositories.en.md)
[![Apache-2.0 WITH LLVM-exception](https://img.shields.io/badge/license-Apache--2.0%20WITH%20LLVM--exception-blue)](LICENSE)

kirima-meta coordinates **21 repositories** for SystemVerilog, SPICE, UVM, formal verification and related tools. Each project keeps its own source code. Use this repository to compare revisions, sync local clones, build in dependency order and run read-only reviews of code and documentation.

We use AI to help write and review code, tests and documentation. People make specification and acceptance decisions. [AI policy](AI_POLICY.md) · [Policy 1.1 and CI across the 21 projects](docs/ai-policy.en.md)

Our verification and comparison work excludes commercial simulators and other commercial programs. We do not run them, reverse engineer them or use their output. Report problems with clause references and your own reproducer. Exclude third-party results and anonymized summaries from these products. [Choose an issue form](https://github.com/kurochan001/kirima-meta/issues/new/choose) · [Reporting rules](AI_POLICY.md#commercial-simulators-and-other-commercial-programs)

## Current status

As of 2026-12-30, [baseline `2026.12.3`](manifest.lock.json) records **19 of the 21 repositories** in the [manifest](manifest.toml). The baseline does not yet include `kirima-db` or `kirima-lint`. Integration verification of this combination is still pending.

| Area | Status |
|---|---|
| Core releases | [kirimasim v0.7.5](https://github.com/kurochan001/kirimasim/releases/tag/v0.7.5) · [kirimaspice v0.0.5](https://github.com/kurochan001/kirimaspice/releases/tag/v0.0.5) · [Revisions in the baseline](docs/repositories.en.md#distance-from-the-current-lock) |
| Phase 1 | The full baseline and initial code and documentation reviews for 21 repositories are in progress. [Review steps](docs/roadmap.en.md#first-full-review) · [Related issue #19](https://github.com/kurochan001/kirima-meta/issues/19) |
| Phase 2a | `meta.py pins`, [unit test CI](.github/workflows/unit.yml), the [Linux environment](env/Dockerfile) and the [minimal regression](#minimal-regression) are available |
| Known issues | [A non-executable runner interrupts regression reporting](https://github.com/kurochan001/kirimasim-regress/issues/6) · [`--runs` misses nested and single-file databases](https://github.com/kurochan001/kirima-db/issues/1) |

## Getting started

### Requirements

The management CLI needs Python 3.11 or later, its standard library and Git. The [default configuration](nodes.toml) targets macOS arm64. For other environments, [configure the node](docs/usage.en.md#getting-started) first.

Run these commands from the root of kirima-meta. The sync step creates or updates base clones in the workspace. Use a separate `--ref` for `kirima-db` and `kirima-lint` while the other 19 repositories use their recorded revisions.

```bash
python3 scripts/meta.py doctor
python3 scripts/meta.py sync --locked --ref kirima-db=origin/main --ref kirima-lint=origin/main
python3 scripts/meta.py status
python3 scripts/meta.py pins
python3 scripts/meta.py build --dry-run
```

The tip of `origin/main` can change. To reproduce the same configuration, save both commits shown by `status` and replace each `origin/main` with the corresponding SHA on the next sync. [Sync and build instructions](docs/usage.en.md#getting-started) · [Command reference](docs/usage.en.md#commands)

Keep local settings, credentials and logs private. Read the [security guidance](SECURITY.en.md) before running any code from the clones.

## System overview

![The 21 repositories and their connections. kirima-lint is in the design phase. kirima-db reads single runs, regressions, formal checks and UNR results.](docs/diagrams/related-repositories.en.svg)

The teal outline marks the managed repositories. Arrows point from each tool to what it uses. At the lower right, [kirima-db M1c](https://github.com/kurochan001/kirima-db/blob/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e/docs/USER_MANUAL.md#import-formal-results) imports a single run with `make`, regression results with `regress`, and formal and UNR reports with `formal`. [File formats](docs/repositories.en.md#file-formats-exchanged-between-repositories)

| Area | Repositories | What they do |
|---|---|---|
| Core | [kirimasim](https://github.com/kurochan001/kirimasim), [kirimaspice](https://github.com/kurochan001/kirimaspice), [slang fork](https://github.com/kurochan001/slang) | SystemVerilog and SPICE simulation |
| Static analysis | [kirima-lint](https://github.com/kurochan001/kirima-lint) | [Proposed diagnostics (P0)](https://github.com/kurochan001/kirima-lint/blob/3c0a5d44c71e22a8503d3f7172b44c4d57b513ef/docs/PLAN.md) for RTL and testbench errors before simulation. No executable yet |
| Mixed-signal and co-simulation | [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams), [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | Connect digital and analog simulation, FMI 3 co-simulation |
| Regression and coverage | [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress), [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | Run and report verification plans, sort missed coverage |
| Run database | [kirima-db](https://github.com/kurochan001/kirima-db) | Store run, regression, formal and UNR results in `.ksdb` files or directories for failure analysis |
| Formal verification | [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal), [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native), [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | Two bounded model checkers with different engines and their shared tests |
| UVM and editor | [kirima-uvm](https://github.com/kurochan001/kirima-uvm), [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template), [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder), [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | UVM library, verification environment template, UVM project kits made in the browser, and VS Code extension to run tools and compare results |
| Practical evaluation | [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | Verify a DDR4 memory controller with an AXI4 port in a realistic UVM environment to uncover [bugs, missing features and performance issues](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/main/docs/ddr/PLAN.md#what-the-tools-lack) in the kirimasim tools |
| Tests, benchmarks and handbook | [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests), [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests), [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench), [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | Conformance tests, performance comparison, and runnable RTL examples |

## Check dependency pins

`status` compares each clone's HEAD with the baseline. `pins` reads the versions each project requests for its dependencies. For example, `python3 scripts/meta.py pins --repo kirimasim-ams` shows the simulator versions the bridge selects. [Reading the output](docs/usage.en.md#check-dependency-pins)

## Running periodic reviews

Use `python3 scripts/dispatch.py review --repo kirimasim --since v0.7.5 --kind all --dry-run` to prepare evidence for both reviews without starting an external CLI. A person must confirm that the source and evidence may be shared with the external service before execution. [Review procedure](docs/usage.en.md#running-periodic-reviews) · [Selecting Codex CLI](docs/usage.en.md#selecting-codex-cli) · [Security](SECURITY.en.md)

## Tests

Run `python3 -m unittest discover -s tests/unit` locally. GitHub Actions runs the suite on Linux and macOS for pull requests and pushes to `main`. [Latest runs](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml)

Run `python3 scripts/check_ai_policy.py --shared` to check the English and Japanese policies and links. There are 84 issue forms across the 20 managed projects with Issues enabled. The slang fork has Issues disabled. The [AI policy workflow](.github/workflows/ai-policy.yml) also checks trailers in new commits.

### Minimal regression

[`regress_min`](tests/smoke/regress_min/run.py) runs the first Icarus test in the handbook plan and checks the verdict and Excel report. Use `--all-icarus` for the full Icarus selection. [Setup and example](docs/usage.en.md#minimal-regression)

## Further reading

[Integration specification](SPEC.en.md) · [Evaluating AI-assisted verification](docs/ai-verification-review.en.md) · [Development handoff](HANDOFF.en.md) · [Repository layout](docs/usage.en.md#repository-layout)

## License

Unless otherwise stated, the original code and documentation in this repository use the [Apache License 2.0 with LLVM Exceptions](LICENSE). See each managed repository for its own license.
