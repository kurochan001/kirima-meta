# kirima-meta

We use AI to help write and review code, tests and documentation. People make specification and acceptance decisions. [AI policy](AI_POLICY.md)

[日本語](README.ja.md)

[User guide](docs/usage.en.md) · [Managed repositories](docs/repositories.en.md) · [Roadmap](docs/roadmap.en.md) · [History](docs/history.en.md) · [Policy 1.1 and CI across the 21 projects](docs/ai-policy.en.md)

[![Unit tests](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml/badge.svg?branch=main)](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml)
[![Python 3.12 or later](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](#requirements)
[![Default node is macOS arm64](https://img.shields.io/badge/default%20node-macOS%20arm64-000000?logo=apple&logoColor=white)](nodes.toml)
[![Read-only reviews with Claude Code and Codex CLI](https://img.shields.io/badge/review-Claude%20Code%20%2B%20Codex-0f766e)](#running-periodic-reviews)
[![21 managed repositories](https://img.shields.io/badge/repositories-21-19564e)](docs/repositories.en.md)
[![Apache-2.0 WITH LLVM-exception](https://img.shields.io/badge/license-Apache--2.0%20WITH%20LLVM--exception-blue)](LICENSE)

### Use of commercial simulators and other commercial EDA tools

Commercial software licenses may restrict reverse engineering, use of a product to develop competing products, and publication of comparisons and evaluation results.

To avoid license violations, keep development independent and make verification reproducible, this project prohibits the following activities regardless of the license terms of any individual product.

- Running commercial simulators or other commercial electronic design automation (EDA) tools for the purpose of development, investigation, comparison, or verification within this project
- Comparing behavior, performance or results with those of these products
- Reverse engineering these products or investigating how they work internally
- Asking a third party to perform any of the above activities
- Using or posting output or diagnostics from these products

This prohibition also covers third-party results, anonymized excerpts and summaries. Sharing this material through file attachments or external links is also prohibited.

Base implementation and verification on published standards and specifications, minimal examples you create to reproduce the behavior, analytical solutions, independent reference models and [open-source tools approved by the project](docs/OPEN_SOURCE_TOOLS.md).

## Project overview

kirima-meta coordinates **21 repositories** for SystemVerilog, SPICE, UVM, formal verification and related tools. Each project keeps its own source code. Use this repository to compare revisions, sync local clones, build in dependency order and run read-only reviews of code and documentation.

Cite the relevant clause and provide your own minimal example. [Choose an issue form](https://github.com/kurochan001/kirima-meta/issues/new/choose) · [Reporting rules](AI_POLICY.md#use-of-commercial-simulators-and-other-commercial-eda-tools)

## Current status

As of 2026-12-30, [baseline `2026.12.3`](manifest.lock.json) records **19 of the 21 repositories** in the [manifest](manifest.toml). The baseline does not yet include `kirima-db` or `kirima-lint`. Integration verification of this combination is still pending.

| Area | Status |
|---|---|
| Phase 1 | The full baseline and initial code and documentation reviews for 21 repositories are in progress. [Review steps](docs/roadmap.en.md#first-full-review) · [Related issue #19](https://github.com/kurochan001/kirima-meta/issues/19) |
| Phase 2a | `meta.py pins`, [unit test CI](.github/workflows/unit.yml), the [Linux environment](env/Dockerfile) and the [minimal regression](#minimal-regression) are available |

## Managed repository status

[Checked every six hours](https://github.com/kurochan001/kirima-meta/actions/workflows/update-repository-status.yml) and updated when the data changes. Bugs are the open issues labeled `bug`. Both counts exclude pull requests. Select a count to see the matching issues.

[What a passing AI policy check means](docs/ai-policy.en.md#what-a-passing-ai-policy-check-means) · [How the table works](docs/usage.en.md#repository-status-table)

<!-- repository-status:start -->
Last change 2026-12-31 19:59 UTC

**58 open issues** across 20 repositories, including **5 bugs**

| Repository | Open | Bugs | Latest SHA | Updated (UTC) | Release | CI | AI policy | vs. baseline |
|---|---:|---:|---|---|---|---|---|---:|
| [slang](https://github.com/kurochan001/slang) | Off | Off | [b143a320](https://github.com/kurochan001/slang/commit/b143a32024a26a16db5b421a8bc4736d271ae30f) | 2026-12-31 | — | — | [🟢 Passed](https://github.com/kurochan001/slang/actions/runs/52956207391) | +6 |
| [kirimasim](https://github.com/kurochan001/kirimasim) | [24](https://github.com/kurochan001/kirimasim/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [ba3ac92a](https://github.com/kurochan001/kirimasim/commit/ba3ac92a1bf53382cd2ba72ad0336c95d40e13d1) | 2026-12-31 | [v0.7.5](https://github.com/kurochan001/kirimasim/releases/tag/v0.7.5) | [🟢 Passed](https://github.com/kurochan001/kirimasim/actions/runs/52953299381) | [🟢 Passed](https://github.com/kurochan001/kirimasim/actions/runs/52953299425) | +22 |
| [kirima-lint](https://github.com/kurochan001/kirima-lint) | [1](https://github.com/kurochan001/kirima-lint/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirima-lint/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [311d8a1b](https://github.com/kurochan001/kirima-lint/commit/311d8a1b950863a483702d636c1260843675876a) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirima-lint/actions/runs/52956207496) | [🟢 Passed](https://github.com/kurochan001/kirima-lint/actions/runs/52956207385) | Unpinned |
| [kirimaspice](https://github.com/kurochan001/kirimaspice) | [1](https://github.com/kurochan001/kirimaspice/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimaspice/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [7c84adfe](https://github.com/kurochan001/kirimaspice/commit/7c84adfe675edef0506dd88106bfdd05e919edf7) | 2026-12-31 | [v0.0.6](https://github.com/kurochan001/kirimaspice/releases/tag/v0.0.6) | [🟢 Passed](https://github.com/kurochan001/kirimaspice/actions/runs/52973826584) | [🟢 Passed](https://github.com/kurochan001/kirimaspice/actions/runs/52973826466) | +99 |
| [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | [1](https://github.com/kurochan001/kirimasim-ams/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-ams/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [dac61e38](https://github.com/kurochan001/kirimasim-ams/commit/dac61e3858587f8f998ea2ddb62a68808a8898ad) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-ams/actions/runs/52957658501) | [🟢 Passed](https://github.com/kurochan001/kirimasim-ams/actions/runs/52957658514) | +6 |
| [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | [1](https://github.com/kurochan001/kirimasim-fmi/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-fmi/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [89717ea1](https://github.com/kurochan001/kirimasim-fmi/commit/89717ea1306094c789d9c54b035fb5fd9c43258b) | 2026-12-31 | — | [🔴 Failed](https://github.com/kurochan001/kirimasim-fmi/actions/runs/52956213037) | [🟢 Passed](https://github.com/kurochan001/kirimasim-fmi/actions/runs/52956213105) | +6 |
| [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | [4](https://github.com/kurochan001/kirimasim-regress/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-regress/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [1245b1a6](https://github.com/kurochan001/kirimasim-regress/commit/1245b1a60436b78e3bf337f394321f9cc5849bc9) | 2026-12-31 | [v0.1.0](https://github.com/kurochan001/kirimasim-regress/releases/tag/v0.1.0) | [🟢 Passed](https://github.com/kurochan001/kirimasim-regress/actions/runs/52968250736) | [🟢 Passed](https://github.com/kurochan001/kirimasim-regress/actions/runs/52968250783) | +41 |
| [kirima-db](https://github.com/kurochan001/kirima-db) | [5](https://github.com/kurochan001/kirima-db/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirima-db/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [f63a42f8](https://github.com/kurochan001/kirima-db/commit/f63a42f8ada315ab176bd36047e51a96472a99b1) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirima-db/actions/runs/52956583452) | [🟢 Passed](https://github.com/kurochan001/kirima-db/actions/runs/52956583609) | Unpinned |
| [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | [1](https://github.com/kurochan001/kirimasim-unr/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-unr/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [aa35287f](https://github.com/kurochan001/kirimasim-unr/commit/aa35287f7e859558607df6a5b29c80a534af545a) | 2026-12-31 | — | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-unr/actions/runs/52956213173) | +8 |
| [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) | [6](https://github.com/kurochan001/kirimasim-tests/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [ecfba786](https://github.com/kurochan001/kirimasim-tests/commit/ecfba786c4a87dff14d461fb000d92884d2edd96) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-tests/actions/runs/52961589405) | [🟢 Passed](https://github.com/kurochan001/kirimasim-tests/actions/runs/52961589365) | +17 |
| [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) | [0](https://github.com/kurochan001/kirimasim-uvm-tests/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [cc07bf64](https://github.com/kurochan001/kirimasim-uvm-tests/commit/cc07bf641d064b895ce38ce71a12e47d77465e2b) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52956219312) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52956219301) | +17 |
| [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | [7](https://github.com/kurochan001/lsi-verification-handbook/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/lsi-verification-handbook/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [51825af1](https://github.com/kurochan001/lsi-verification-handbook/commit/51825af1da9a60316ea4d1a7bcf5bb78c1f4d3e9) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/lsi-verification-handbook/actions/runs/52956220664) | [🟢 Passed](https://github.com/kurochan001/lsi-verification-handbook/actions/runs/52956220601) | +7 |
| [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | [1](https://github.com/kurochan001/kirimasim-bench/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-bench/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [a403b990](https://github.com/kurochan001/kirimasim-bench/commit/a403b9901759e3acdd058ea9bf346be38c215eb5) | 2026-12-31 | — | [🔴 Failed](https://github.com/kurochan001/kirimasim-bench/actions/runs/52957609091) | [🟢 Passed](https://github.com/kurochan001/kirimasim-bench/actions/runs/52957609002) | +6 |
| [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) | [2](https://github.com/kurochan001/kirimasim-formal/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim-formal/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [dd639681](https://github.com/kurochan001/kirimasim-formal/commit/dd639681d33512bde6359253f8a7bdf73141c724) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal/actions/runs/52956222926) | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal/actions/runs/52956222791) | +38 |
| [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) | [0](https://github.com/kurochan001/kirimasim-formal-native/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-formal-native/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [442a14bc](https://github.com/kurochan001/kirimasim-formal-native/commit/442a14bc54b947b3c97ed45b834feb04df8958b1) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal-native/actions/runs/52956225167) | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal-native/actions/runs/52956225225) | +16 |
| [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | [0](https://github.com/kurochan001/kirimasim-formal-tests/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-formal-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [472cd287](https://github.com/kurochan001/kirimasim-formal-tests/commit/472cd2870ee031991971e36c5abbc9a1ef7eeef7) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal-tests/actions/runs/52956227345) | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal-tests/actions/runs/52956227315) | +24 |
| [kirima-uvm](https://github.com/kurochan001/kirima-uvm) | [2](https://github.com/kurochan001/kirima-uvm/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirima-uvm/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [aa61b108](https://github.com/kurochan001/kirima-uvm/commit/aa61b10845c5aa6dc19bb4e4d51761ddf1b5c998) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirima-uvm/actions/runs/52956229544) | [🟢 Passed](https://github.com/kurochan001/kirima-uvm/actions/runs/52956229569) | +6 |
| [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template) | [1](https://github.com/kurochan001/kirimasim-uvm-template/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-template/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [815dd68a](https://github.com/kurochan001/kirimasim-uvm-template/commit/815dd68aad0f4cb80d6de794093b3d8b64ba9555) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-template/actions/runs/52969241245) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-template/actions/runs/52969241211) | +22 |
| [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | [1](https://github.com/kurochan001/kirimasim-vscode/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-vscode/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [3702485c](https://github.com/kurochan001/kirimasim-vscode/commit/3702485c3667a5ddff7551bec6cba7c36c3f84fa) | 2026-12-31 | [v0.1.0](https://github.com/kurochan001/kirimasim-vscode/releases/tag/v0.1.0) | [🟢 Passed](https://github.com/kurochan001/kirimasim-vscode/actions/runs/52957605750) | [🟢 Passed](https://github.com/kurochan001/kirimasim-vscode/actions/runs/52957605737) | +33 |
| [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder) | [0](https://github.com/kurochan001/kirimasim-uvm-builder/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-builder/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [0c475061](https://github.com/kurochan001/kirimasim-uvm-builder/commit/0c47506153e4876ed7e070e41a543b56800827d1) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-builder/actions/runs/52956733823) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-builder/actions/runs/52956733875) | +8 |
| [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | [0](https://github.com/kurochan001/kirimasim-uvm-ddr/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-ddr/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [4bb5481c](https://github.com/kurochan001/kirimasim-uvm-ddr/commit/4bb5481cd59fb13ca2aeb978d14712426fbe6e3f) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-ddr/actions/runs/52966410692) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-ddr/actions/runs/52966410632) | +9 |
<!-- repository-status:end -->

CI and AI policy show push checks on the latest tracked commit. The baseline column shows commits ahead and, where applicable, behind. A dash indicates no matching release or check.

## Getting started

### Requirements

The management CLI needs Python 3.12 or later, its standard library and Git. The [default configuration](nodes.toml) targets macOS arm64. For other environments, [configure the node](docs/usage.en.md#getting-started) first. See the [shared version requirements](docs/runtime-requirements.en.md).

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
