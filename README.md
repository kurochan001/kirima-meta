# kirima-meta

[User guide](docs/usage.en.md) · [Managed repositories](docs/repositories.en.md) · [Roadmap](docs/roadmap.en.md) · [History](docs/history.en.md) · [日本語](README.ja.md)

[![Unit tests](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml/badge.svg?branch=main)](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml)
[![Python 3.11 or later](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](#requirements)
[![Default node is macOS arm64](https://img.shields.io/badge/default%20node-macOS%20arm64-000000?logo=apple&logoColor=white)](nodes.toml)
[![Read-only reviews with Claude Code and Codex CLI](https://img.shields.io/badge/review-Claude%20Code%20%2B%20Codex-0f766e)](#running-periodic-reviews)
[![21 managed repositories](https://img.shields.io/badge/repositories-21-19564e)](docs/repositories.en.md)
[![Apache-2.0 WITH LLVM-exception](https://img.shields.io/badge/license-Apache--2.0%20WITH%20LLVM--exception-blue)](LICENSE)

kirima-meta coordinates **21 repositories** for SystemVerilog, SPICE, UVM, formal verification and related tools. Each project keeps its own source code. Use this repository to compare revisions, sync local clones, build in dependency order and run read-only reviews of code and documentation.

We use AI to help write and review code, tests and documentation. People make specification and acceptance decisions. [AI policy](AI_POLICY.md) · [Policy 1.1 and CI across the 21 projects](docs/ai-policy.en.md)

### Use of commercial simulators and other commercial programs

Commercial software licenses may restrict reverse engineering, use of a product to develop competing products, and publication of comparisons and evaluation results.

To avoid license violations, keep development independent and make verification reproducible, this project prohibits the following activities regardless of the license terms of any individual product.

- Running commercial simulators or other commercial programs for comparison or verification
- Comparing behavior, performance or results with those of these products
- Reverse engineering these products or investigating how they work internally
- Asking a third party to perform any of the above activities
- Using or posting output or diagnostics from these products

This prohibition also covers third-party results, anonymized excerpts and summaries. Sharing this material through file attachments or external links is also prohibited.

Base implementation and verification on published standards and specifications, minimal examples you create to reproduce the behavior, analytical solutions, independent reference models and open-source tools approved by the project.

Cite the relevant clause and provide your own minimal example. [Choose an issue form](https://github.com/kurochan001/kirima-meta/issues/new/choose) · [Reporting rules](AI_POLICY.md#commercial-simulators-and-other-commercial-programs)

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
Last change 2026-12-30 19:43 UTC

**76 open issues** across 20 repositories, including **4 bugs**

| Repository | Open | Bugs | Latest SHA | Updated (UTC) | Release | CI | AI policy | vs. baseline |
|---|---:|---:|---|---|---|---|---|---:|
| [slang](https://github.com/kurochan001/slang) | Off | Off | [32006731](https://github.com/kurochan001/slang/commit/3200673141b3db7bba5ccd228c709775c0a4e20c) | 2026-12-30 | — | — | [🟢 Passed](https://github.com/kurochan001/slang/actions/runs/52686760510) | +1 |
| [kirimasim](https://github.com/kurochan001/kirimasim) | [38](https://github.com/kurochan001/kirimasim/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [6a124096](https://github.com/kurochan001/kirimasim/commit/6a12409685497b487ea7efe04d340241c56ac1d7) | 2026-12-30 | [v0.7.5](https://github.com/kurochan001/kirimasim/releases/tag/v0.7.5) | [🟢 Passed](https://github.com/kurochan001/kirimasim/actions/runs/52765576443) | [🟢 Passed](https://github.com/kurochan001/kirimasim/actions/runs/52765576356) | +19 |
| [kirima-lint](https://github.com/kurochan001/kirima-lint) | [0](https://github.com/kurochan001/kirima-lint/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirima-lint/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [a57b6292](https://github.com/kurochan001/kirima-lint/commit/a57b6292c844e05d492ce706ef612597a327795d) | 2026-12-30 | — | [🟢 Passed](https://github.com/kurochan001/kirima-lint/actions/runs/52764575506) | [🟢 Passed](https://github.com/kurochan001/kirima-lint/actions/runs/52764575483) | Unpinned |
| [kirimaspice](https://github.com/kurochan001/kirimaspice) | [0](https://github.com/kurochan001/kirimaspice/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimaspice/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [85872dd4](https://github.com/kurochan001/kirimaspice/commit/85872dd4d6a3fc06efb3f0d1bcf85ca43056aa19) | 2026-12-30 | [v0.0.5](https://github.com/kurochan001/kirimaspice/releases/tag/v0.0.5) | [🟢 Passed](https://github.com/kurochan001/kirimaspice/actions/runs/52767349701) | [🟢 Passed](https://github.com/kurochan001/kirimaspice/actions/runs/52767349672) | +80 |
| [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | [1](https://github.com/kurochan001/kirimasim-ams/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-ams/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [235a99fc](https://github.com/kurochan001/kirimasim-ams/commit/235a99fc164ad0e1c63b3c5bce51e853ec13d7a4) | 2026-12-30 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-ams/actions/runs/52688348801) | [🟢 Passed](https://github.com/kurochan001/kirimasim-ams/actions/runs/52688348799) | +1 |
| [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | [1](https://github.com/kurochan001/kirimasim-fmi/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-fmi/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [fc846535](https://github.com/kurochan001/kirimasim-fmi/commit/fc846535f6d492701e63c5c65466c39faf24eb88) | 2026-12-30 | — | [🔴 Failed](https://github.com/kurochan001/kirimasim-fmi/actions/runs/52686506943) | [🟢 Passed](https://github.com/kurochan001/kirimasim-fmi/actions/runs/52686506911) | +1 |
| [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | [4](https://github.com/kurochan001/kirimasim-regress/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim-regress/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [3f3574a9](https://github.com/kurochan001/kirimasim-regress/commit/3f3574a975c5d02185c06f2cfa8232de94832b78) | 2026-12-30 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-regress/actions/runs/52686558719) | [🟢 Passed](https://github.com/kurochan001/kirimasim-regress/actions/runs/52686558685) | +1 |
| [kirima-db](https://github.com/kurochan001/kirima-db) | [5](https://github.com/kurochan001/kirima-db/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirima-db/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [5ea8bf7e](https://github.com/kurochan001/kirima-db/commit/5ea8bf7e455c0b1d31a25fef9ad130a822982856) | 2026-12-30 | — | [🟢 Passed](https://github.com/kurochan001/kirima-db/actions/runs/52686558506) | [🟢 Passed](https://github.com/kurochan001/kirima-db/actions/runs/52686558383) | Unpinned |
| [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | [0](https://github.com/kurochan001/kirimasim-unr/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-unr/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [54280414](https://github.com/kurochan001/kirimasim-unr/commit/5428041457c5add47026390c4a86fb41be6ea099) | 2026-12-30 | — | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-unr/actions/runs/52688119856) | +3 |
| [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) | [6](https://github.com/kurochan001/kirimasim-tests/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [eea292de](https://github.com/kurochan001/kirimasim-tests/commit/eea292de2aa6fb107127ade39b060a96949d2185) | 2026-12-30 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-tests/actions/runs/52698014514) | [🟢 Passed](https://github.com/kurochan001/kirimasim-tests/actions/runs/52698014443) | +10 |
| [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) | [0](https://github.com/kurochan001/kirimasim-uvm-tests/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [a1cd91d5](https://github.com/kurochan001/kirimasim-uvm-tests/commit/a1cd91d58c28a294c1d915afba10342993de9413) | 2026-12-30 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52774279342) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52774279330) | +12 |
| [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | [7](https://github.com/kurochan001/lsi-verification-handbook/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/lsi-verification-handbook/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [a730c75b](https://github.com/kurochan001/lsi-verification-handbook/commit/a730c75b83fbf36683901df7a49d43119dcd0197) | 2026-12-30 | — | [🟢 Passed](https://github.com/kurochan001/lsi-verification-handbook/actions/runs/52686885889) | [🟢 Passed](https://github.com/kurochan001/lsi-verification-handbook/actions/runs/52686885732) | +1 |
| [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | [1](https://github.com/kurochan001/kirimasim-bench/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-bench/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [fb3a692c](https://github.com/kurochan001/kirimasim-bench/commit/fb3a692cfd7f24356a4fa01cfb0eda8e9f620380) | 2026-12-30 | — | [🔴 Failed](https://github.com/kurochan001/kirimasim-bench/actions/runs/52686521913) | [🟢 Passed](https://github.com/kurochan001/kirimasim-bench/actions/runs/52686521926) | +1 |
| [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) | [2](https://github.com/kurochan001/kirimasim-formal/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim-formal/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [c9c6b183](https://github.com/kurochan001/kirimasim-formal/commit/c9c6b1833fca86c3b44a71e4393ab23160725de6) | 2026-12-30 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal/actions/runs/52686512770) | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal/actions/runs/52686512727) | +33 |
| [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) | [0](https://github.com/kurochan001/kirimasim-formal-native/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-formal-native/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [e8af9fa6](https://github.com/kurochan001/kirimasim-formal-native/commit/e8af9fa63827695ee722fa99ce31fc6cdd4fc3e8) | 2026-12-30 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal-native/actions/runs/52686513292) | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal-native/actions/runs/52686513392) | +11 |
| [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | [0](https://github.com/kurochan001/kirimasim-formal-tests/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-formal-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [e080597f](https://github.com/kurochan001/kirimasim-formal-tests/commit/e080597f82f5b43e20c5a24439ec6e79ce37ad9c) | 2026-12-30 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal-tests/actions/runs/52686512653) | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal-tests/actions/runs/52686512698) | +19 |
| [kirima-uvm](https://github.com/kurochan001/kirima-uvm) | [2](https://github.com/kurochan001/kirima-uvm/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirima-uvm/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [d8979922](https://github.com/kurochan001/kirima-uvm/commit/d897992277a29e174acaabf4e08537a8eed2d1b1) | 2026-12-30 | — | [🟢 Passed](https://github.com/kurochan001/kirima-uvm/actions/runs/52686506737) | [🟢 Passed](https://github.com/kurochan001/kirima-uvm/actions/runs/52686506677) | +1 |
| [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template) | [8](https://github.com/kurochan001/kirimasim-uvm-template/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-template/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [2f913304](https://github.com/kurochan001/kirimasim-uvm-template/commit/2f913304cedba31a61593eb7369b3c2a637838e2) | 2026-12-30 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-template/actions/runs/52688551858) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-template/actions/runs/52688551898) | +1 |
| [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | [1](https://github.com/kurochan001/kirimasim-vscode/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-vscode/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [b4aba4a1](https://github.com/kurochan001/kirimasim-vscode/commit/b4aba4a1922a03c23278add2d50a23d7e371b44f) | 2026-12-30 | [v0.1.0](https://github.com/kurochan001/kirimasim-vscode/releases/tag/v0.1.0) | [🟢 Passed](https://github.com/kurochan001/kirimasim-vscode/actions/runs/52772978418) | [🟢 Passed](https://github.com/kurochan001/kirimasim-vscode/actions/runs/52772978420) | +28 |
| [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder) | [0](https://github.com/kurochan001/kirimasim-uvm-builder/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-builder/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [a93cf82b](https://github.com/kurochan001/kirimasim-uvm-builder/commit/a93cf82b0fb33ea92e46cceb2c16ddf16abc4c28) | 2026-12-30 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-builder/actions/runs/52686505574) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-builder/actions/runs/52686505503) | +1 |
| [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | [0](https://github.com/kurochan001/kirimasim-uvm-ddr/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-ddr/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [d9b9fbe5](https://github.com/kurochan001/kirimasim-uvm-ddr/commit/d9b9fbe5e105eb9ce0ca0f7fdbb78c374ba348e8) | 2026-12-30 | — | [🟠 Stopped](https://github.com/kurochan001/kirimasim-uvm-ddr/actions/runs/52695539950) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-ddr/actions/runs/52695540116) | +3 |
<!-- repository-status:end -->

CI and AI policy show push checks on the latest tracked commit. The baseline column shows commits ahead and, where applicable, behind. A dash indicates no matching release or check.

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
