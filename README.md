# kirima-meta

[User guide](docs/usage.en.md) · [Managed repositories](docs/repositories.en.md) · [Roadmap](docs/roadmap.en.md) · [History](docs/history.en.md) · [日本語](README.ja.md)

[![Unit tests](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml/badge.svg?branch=main)](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml)
[![Python 3.12 or later](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](#requirements)
[![Default node is macOS arm64](https://img.shields.io/badge/default%20node-macOS%20arm64-000000?logo=apple&logoColor=white)](nodes.toml)
[![Read-only reviews with Claude Code and Codex CLI](https://img.shields.io/badge/review-Claude%20Code%20%2B%20Codex-0f766e)](#running-periodic-reviews)
[![21 managed repositories](https://img.shields.io/badge/repositories-21-19564e)](docs/repositories.en.md)
[![Apache-2.0 WITH LLVM-exception](https://img.shields.io/badge/license-Apache--2.0%20WITH%20LLVM--exception-blue)](LICENSE)

kirima-meta coordinates **21 repositories** for SystemVerilog, SPICE, UVM, formal verification and related tools. Each project keeps its own source code. Use this repository to compare revisions, sync local clones, build in dependency order and run read-only reviews of code and documentation.

We use AI to help write and review code, tests and documentation. People make specification and acceptance decisions. [AI policy](AI_POLICY.md) · [Policy 1.1 and CI across the 21 projects](docs/ai-policy.en.md)

### Use of commercial simulators and other commercial EDA tools

Commercial software licenses may restrict reverse engineering, use of a product to develop competing products, and publication of comparisons and evaluation results.

To avoid license violations, keep development independent and make verification reproducible, this project prohibits the following activities regardless of the license terms of any individual product.

- Running commercial simulators or other commercial electronic design automation (EDA) tools for the purpose of development, investigation, comparison, or verification within this project
- Comparing behavior, performance or results with those of these products
- Reverse engineering these products or investigating how they work internally
- Asking a third party to perform any of the above activities
- Using or posting output or diagnostics from these products

This prohibition also covers third-party results, anonymized excerpts and summaries. Sharing this material through file attachments or external links is also prohibited.

Base implementation and verification on published standards and specifications, minimal examples you create to reproduce the behavior, analytical solutions, independent reference models and open-source tools approved by the project.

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
Last change 2026-12-31 06:47 UTC

**61 open issues** across 20 repositories, including **6 bugs**

| Repository | Open | Bugs | Latest SHA | Updated (UTC) | Release | CI | AI policy | vs. baseline |
|---|---:|---:|---|---|---|---|---|---:|
| [slang](https://github.com/kurochan001/slang) | Off | Off | [7443a877](https://github.com/kurochan001/slang/commit/7443a877c85f23c748f7e217c64fba7bdaf5b98e) | 2026-12-31 | — | — | [🟢 Passed](https://github.com/kurochan001/slang/actions/runs/52906627876) | +4 |
| [kirimasim](https://github.com/kurochan001/kirimasim) | [21](https://github.com/kurochan001/kirimasim/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [bea1b2a8](https://github.com/kurochan001/kirimasim/commit/bea1b2a813c31581822bb3e5feb744c9fef34df5) | 2026-12-31 | [v0.7.5](https://github.com/kurochan001/kirimasim/releases/tag/v0.7.5) | [🟢 Passed](https://github.com/kurochan001/kirimasim/actions/runs/52890150222) | [🟢 Passed](https://github.com/kurochan001/kirimasim/actions/runs/52890150249) | +20 |
| [kirima-lint](https://github.com/kurochan001/kirima-lint) | [1](https://github.com/kurochan001/kirima-lint/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirima-lint/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [47733f3f](https://github.com/kurochan001/kirima-lint/commit/47733f3f7b5aab0840350ccb3a5a478e37955272) | 2026-12-31 | — | [🟡 Pending](https://github.com/kurochan001/kirima-lint/actions/runs/52917382055) | [🟢 Passed](https://github.com/kurochan001/kirima-lint/actions/runs/52917382131) | Unpinned |
| [kirimaspice](https://github.com/kurochan001/kirimaspice) | [1](https://github.com/kurochan001/kirimaspice/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimaspice/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [9228bdf6](https://github.com/kurochan001/kirimaspice/commit/9228bdf65e300d76a12ef0b58ffaf91ca4285536) | 2026-12-31 | [v0.0.6](https://github.com/kurochan001/kirimaspice/releases/tag/v0.0.6) | [🟢 Passed](https://github.com/kurochan001/kirimaspice/actions/runs/52908754701) | [🟢 Passed](https://github.com/kurochan001/kirimaspice/actions/runs/52908754774) | +87 |
| [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | [1](https://github.com/kurochan001/kirimasim-ams/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-ams/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [21c351a1](https://github.com/kurochan001/kirimasim-ams/commit/21c351a15f5821734bab2e35362e0c6b9c181777) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-ams/actions/runs/52908754678) | [🟢 Passed](https://github.com/kurochan001/kirimasim-ams/actions/runs/52908754299) | +4 |
| [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | [1](https://github.com/kurochan001/kirimasim-fmi/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-fmi/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [3b7c22a5](https://github.com/kurochan001/kirimasim-fmi/commit/3b7c22a5ff609fdacad8dda705753950dd321ad3) | 2026-12-31 | — | [🔴 Failed](https://github.com/kurochan001/kirimasim-fmi/actions/runs/52908754941) | [🟢 Passed](https://github.com/kurochan001/kirimasim-fmi/actions/runs/52908754874) | +4 |
| [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | [4](https://github.com/kurochan001/kirimasim-regress/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim-regress/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [837de5d7](https://github.com/kurochan001/kirimasim-regress/commit/837de5d7484428d59c7f60409ca7bbbbd56b0d8c) | 2026-12-31 | [v0.1.0](https://github.com/kurochan001/kirimasim-regress/releases/tag/v0.1.0) | [🟢 Passed](https://github.com/kurochan001/kirimasim-regress/actions/runs/52911591883) | [🟢 Passed](https://github.com/kurochan001/kirimasim-regress/actions/runs/52911591854) | +12 |
| [kirima-db](https://github.com/kurochan001/kirima-db) | [5](https://github.com/kurochan001/kirima-db/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirima-db/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [1f43c3a6](https://github.com/kurochan001/kirima-db/commit/1f43c3a68731e0fb8f6dc807dd38942d31e030c6) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirima-db/actions/runs/52908760343) | [🟢 Passed](https://github.com/kurochan001/kirima-db/actions/runs/52908760363) | Unpinned |
| [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | [0](https://github.com/kurochan001/kirimasim-unr/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-unr/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [8c8b3824](https://github.com/kurochan001/kirimasim-unr/commit/8c8b3824141ae08a6872e928c204e53fd5b22c81) | 2026-12-31 | — | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-unr/actions/runs/52908761721) | +6 |
| [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) | [6](https://github.com/kurochan001/kirimasim-tests/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [1d0b6db0](https://github.com/kurochan001/kirimasim-tests/commit/1d0b6db0367e8bebaeac642648a938e52f56af17) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-tests/actions/runs/52910773351) | [🟢 Passed](https://github.com/kurochan001/kirimasim-tests/actions/runs/52910773416) | +14 |
| [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) | [0](https://github.com/kurochan001/kirimasim-uvm-tests/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [13817ca9](https://github.com/kurochan001/kirimasim-uvm-tests/commit/13817ca9c9abfeb67f3e2293bf797a4fa0d18e94) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52908766650) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52908766684) | +15 |
| [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | [7](https://github.com/kurochan001/lsi-verification-handbook/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/lsi-verification-handbook/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [48f8f32c](https://github.com/kurochan001/lsi-verification-handbook/commit/48f8f32cd9064c42273941537047b823cafa6f2b) | 2026-12-31 | — | [🟡 Running](https://github.com/kurochan001/lsi-verification-handbook/actions/runs/52908766579) | [🟢 Passed](https://github.com/kurochan001/lsi-verification-handbook/actions/runs/52908766607) | +4 |
| [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | [1](https://github.com/kurochan001/kirimasim-bench/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-bench/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [5f289163](https://github.com/kurochan001/kirimasim-bench/commit/5f289163a4140beb12f3c6d1f2d9530581017456) | 2026-12-31 | — | [🔴 Failed](https://github.com/kurochan001/kirimasim-bench/actions/runs/52908769707) | [🟢 Passed](https://github.com/kurochan001/kirimasim-bench/actions/runs/52908769698) | +4 |
| [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) | [2](https://github.com/kurochan001/kirimasim-formal/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim-formal/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [5869a35d](https://github.com/kurochan001/kirimasim-formal/commit/5869a35d344e6f073806e178faa0c42323472db1) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal/actions/runs/52908774289) | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal/actions/runs/52908774369) | +36 |
| [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) | [0](https://github.com/kurochan001/kirimasim-formal-native/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-formal-native/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [179ed5d0](https://github.com/kurochan001/kirimasim-formal-native/commit/179ed5d0b443d22682fdeb1bf351408bf21f216a) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal-native/actions/runs/52908773914) | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal-native/actions/runs/52908773985) | +14 |
| [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | [0](https://github.com/kurochan001/kirimasim-formal-tests/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-formal-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [5d70122c](https://github.com/kurochan001/kirimasim-formal-tests/commit/5d70122c9d6ea34392c8ad28f2825f62fa137cb5) | 2026-12-31 | — | — | — | +22 |
| [kirima-uvm](https://github.com/kurochan001/kirima-uvm) | [2](https://github.com/kurochan001/kirima-uvm/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirima-uvm/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [9c4ed797](https://github.com/kurochan001/kirima-uvm/commit/9c4ed797e6c548fa7c8fb445095e44477062c0c8) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirima-uvm/actions/runs/52908781198) | [🟢 Passed](https://github.com/kurochan001/kirima-uvm/actions/runs/52908781106) | +4 |
| [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template) | [8](https://github.com/kurochan001/kirimasim-uvm-template/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-template/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [55ec4bfe](https://github.com/kurochan001/kirimasim-uvm-template/commit/55ec4bfe2ed9bcbec9ee26702ca7c55c459ee820) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-template/actions/runs/52908781039) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-template/actions/runs/52908781072) | +4 |
| [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | [1](https://github.com/kurochan001/kirimasim-vscode/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-vscode/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [f7f0e2f6](https://github.com/kurochan001/kirimasim-vscode/commit/f7f0e2f6974b804d8a077cc5a90b7245d48c4152) | 2026-12-31 | [v0.1.0](https://github.com/kurochan001/kirimasim-vscode/releases/tag/v0.1.0) | [🟢 Passed](https://github.com/kurochan001/kirimasim-vscode/actions/runs/52908782852) | [🟢 Passed](https://github.com/kurochan001/kirimasim-vscode/actions/runs/52908782910) | +31 |
| [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder) | [0](https://github.com/kurochan001/kirimasim-uvm-builder/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-builder/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [8ba36c23](https://github.com/kurochan001/kirimasim-uvm-builder/commit/8ba36c23b0be555961ab9ba8241a76b6499dca56) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-builder/actions/runs/52908787284) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-builder/actions/runs/52908787272) | +4 |
| [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | [0](https://github.com/kurochan001/kirimasim-uvm-ddr/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-ddr/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [7ebb1c96](https://github.com/kurochan001/kirimasim-uvm-ddr/commit/7ebb1c962f49276fe19670221043f298e0581467) | 2026-12-31 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-ddr/actions/runs/52903756766) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-ddr/actions/runs/52903756916) | +5 |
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
