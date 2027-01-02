# kirima-meta

We use AI to help write and review code, tests and documentation. People make specification and acceptance decisions. [AI policy](AI_POLICY.md)

[日本語](README.ja.md)

[User guide](docs/usage.en.md) · [Managed repositories](docs/repositories.en.md) · [Roadmap](docs/roadmap.en.md) · [History](docs/history.en.md) · [Policy 1.1 and CI across the 22 projects](docs/ai-policy.en.md)

[![Unit tests](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml/badge.svg?branch=main)](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml)
[![Python 3.12 or later](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](#requirements)
[![Default node is macOS arm64](https://img.shields.io/badge/default%20node-macOS%20arm64-000000?logo=apple&logoColor=white)](nodes.toml)
[![Read-only reviews with Claude Code and Codex CLI](https://img.shields.io/badge/review-Claude%20Code%20%2B%20Codex-0f766e)](#running-periodic-reviews)
[![22 managed repositories](https://img.shields.io/badge/repositories-22-19564e)](docs/repositories.en.md)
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

kirima-meta coordinates **22 repositories** for SystemVerilog, SPICE, UVM, formal verification and related tools. Each project keeps its own source code. Use this repository to compare revisions, sync local clones, build in dependency order and run read-only reviews of code and documentation.

Cite the relevant clause and provide your own minimal example. [Choose an issue form](https://github.com/kurochan001/kirima-meta/issues/new/choose) · [Reporting rules](AI_POLICY.md#use-of-commercial-simulators-and-other-commercial-eda-tools)

## Current status

[Baseline `2027.01.0`](manifest.lock.json) pins **21 of the 22 repositories** in the [manifest](manifest.toml) to the revisions selected for the first review. kirimasim-riscv-soc, added on 2027-01-02, will join the next baseline. Integration testing is still pending.

| Area | Status |
|---|---|
| Phase 1 | The baseline covers 21 repositories. kirimasim-riscv-soc will join the next one. The first code and documentation reviews are in progress. [Review steps](docs/roadmap.en.md#first-full-review) · [Related issue #19](https://github.com/kurochan001/kirima-meta/issues/19) |
| Phase 2a | `meta.py pins`, [unit test CI](.github/workflows/unit.yml), the [Linux environment](env/Dockerfile) and the [minimal regression](#minimal-regression) are available |

## Managed repository status

[Checked every six hours](https://github.com/kurochan001/kirima-meta/actions/workflows/update-repository-status.yml) and updated when the data changes. Bugs are the open issues labeled `bug`. Both counts exclude pull requests. Select a count to see the matching issues.

[What a passing AI policy check means](docs/ai-policy.en.md#what-a-passing-ai-policy-check-means) · [How the table works](docs/usage.en.md#repository-status-table)

<!-- repository-status:start -->
Last change 2027-01-02 00:15 UTC

**51 open issues** across 21 repositories, including **7 bugs**

| Repository | Open | Bugs | Latest SHA | Updated (UTC) | Release | CI | AI policy | vs. baseline |
|---|---:|---:|---|---|---|---|---|---:|
| [slang](https://github.com/kurochan001/slang) | Off | Off | [0c4a0836](https://github.com/kurochan001/slang/commit/0c4a08369b33b9f40447a9b667f1122f60522ac4) | 2027-01-01 | — | — | [🟢 Passed](https://github.com/kurochan001/slang/actions/runs/53065225761) | +8 |
| [kirimasim](https://github.com/kurochan001/kirimasim) | [16](https://github.com/kurochan001/kirimasim/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [cd0e5b53](https://github.com/kurochan001/kirimasim/commit/cd0e5b533eec2fd082a2f1d857e7b1ff392b3110) | 2027-01-01 | [v0.7.6](https://github.com/kurochan001/kirimasim/releases/tag/v0.7.6) | [🟢 Passed](https://github.com/kurochan001/kirimasim/actions/runs/53190024961) | [🟢 Passed](https://github.com/kurochan001/kirimasim/actions/runs/53190024937) | +43 |
| [kirima-lint](https://github.com/kurochan001/kirima-lint) | [0](https://github.com/kurochan001/kirima-lint/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirima-lint/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [7903eb62](https://github.com/kurochan001/kirima-lint/commit/7903eb621bcca0aedb0351912924d23bafd20a8c) | 2027-01-01 | — | [🟢 Passed](https://github.com/kurochan001/kirima-lint/actions/runs/53163070132) | [🟢 Passed](https://github.com/kurochan001/kirima-lint/actions/runs/53163070002) | +15 |
| [kirimaspice](https://github.com/kurochan001/kirimaspice) | [7](https://github.com/kurochan001/kirimaspice/issues?q=is%3Aissue+is%3Aopen) | [4](https://github.com/kurochan001/kirimaspice/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [c65843b2](https://github.com/kurochan001/kirimaspice/commit/c65843b2c2461ec97ad1060abd988c4a27280fb3) | 2027-01-01 | [v0.0.6](https://github.com/kurochan001/kirimaspice/releases/tag/v0.0.6) | [🟢 Passed](https://github.com/kurochan001/kirimaspice/actions/runs/53203862277) | [🟢 Passed](https://github.com/kurochan001/kirimaspice/actions/runs/53203862285) | +108 |
| [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | [1](https://github.com/kurochan001/kirimasim-ams/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-ams/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [43b7f1d5](https://github.com/kurochan001/kirimasim-ams/commit/43b7f1d52ec0e45044f1698fe929bef0ab7194af) | 2027-01-01 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-ams/actions/runs/53066202255) | [🟢 Passed](https://github.com/kurochan001/kirimasim-ams/actions/runs/53066202316) | +8 |
| [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | [1](https://github.com/kurochan001/kirimasim-fmi/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-fmi/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [21cc20fd](https://github.com/kurochan001/kirimasim-fmi/commit/21cc20fde7adb4cd1ccfecbe3f0de0ba27dbfc02) | 2027-01-01 | — | [🔴 Failed](https://github.com/kurochan001/kirimasim-fmi/actions/runs/53065214838) | [🟢 Passed](https://github.com/kurochan001/kirimasim-fmi/actions/runs/53065214890) | +8 |
| [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | [0](https://github.com/kurochan001/kirimasim-regress/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-regress/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [5d1536e2](https://github.com/kurochan001/kirimasim-regress/commit/5d1536e2f02b07da66c40bd1dd0413d017dd95dc) | 2027-01-01 | [v0.1.0](https://github.com/kurochan001/kirimasim-regress/releases/tag/v0.1.0) | [🟢 Passed](https://github.com/kurochan001/kirimasim-regress/actions/runs/53091031602) | [🟢 Passed](https://github.com/kurochan001/kirimasim-regress/actions/runs/53091031895) | +107 |
| [kirima-db](https://github.com/kurochan001/kirima-db) | [5](https://github.com/kurochan001/kirima-db/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirima-db/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [65d5a036](https://github.com/kurochan001/kirima-db/commit/65d5a036ac623ae456bb7e6072bb0aac2fb33c5e) | 2027-01-01 | — | [🟢 Passed](https://github.com/kurochan001/kirima-db/actions/runs/53065208840) | [🟢 Passed](https://github.com/kurochan001/kirima-db/actions/runs/53065208823) | +25 |
| [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | [2](https://github.com/kurochan001/kirimasim-unr/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-unr/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [7cd0027c](https://github.com/kurochan001/kirimasim-unr/commit/7cd0027ca05a483d768d54be9ec715ce9b473667) | 2027-01-01 | — | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-unr/actions/runs/53065769495) | +11 |
| [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) | [6](https://github.com/kurochan001/kirimasim-tests/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [78729ead](https://github.com/kurochan001/kirimasim-tests/commit/78729ead83ab313204125015210520e966deca44) | 2027-01-01 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-tests/actions/runs/53213588204) | [🟢 Passed](https://github.com/kurochan001/kirimasim-tests/actions/runs/53213588265) | +21 |
| [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) | [1](https://github.com/kurochan001/kirimasim-uvm-tests/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [801e229d](https://github.com/kurochan001/kirimasim-uvm-tests/commit/801e229d38be1baf1316bdf72c49604f139ee6c3) | 2027-01-01 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53138965346) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53138965290) | +23 |
| [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | [6](https://github.com/kurochan001/lsi-verification-handbook/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/lsi-verification-handbook/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [81480a8a](https://github.com/kurochan001/lsi-verification-handbook/commit/81480a8a83a6ce6660d64795eb1ca3ef5bddae85) | 2027-01-01 | — | [🟢 Passed](https://github.com/kurochan001/lsi-verification-handbook/actions/runs/53145193807) | [🟢 Passed](https://github.com/kurochan001/lsi-verification-handbook/actions/runs/53145193716) | +11 |
| [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | [1](https://github.com/kurochan001/kirimasim-bench/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-bench/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [d7f87979](https://github.com/kurochan001/kirimasim-bench/commit/d7f87979fc46e8da34c8f2d5829cb507e3c0c137) | 2027-01-01 | — | [🔴 Failed](https://github.com/kurochan001/kirimasim-bench/actions/runs/53065277743) | [🟢 Passed](https://github.com/kurochan001/kirimasim-bench/actions/runs/53065277766) | +9 |
| [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) | [2](https://github.com/kurochan001/kirimasim-formal/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim-formal/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [0191ef29](https://github.com/kurochan001/kirimasim-formal/commit/0191ef29fd99a7664382962029be10d9a042c6d2) | 2027-01-01 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal/actions/runs/53065215097) | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal/actions/runs/53065214998) | +41 |
| [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) | [0](https://github.com/kurochan001/kirimasim-formal-native/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-formal-native/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [53a09319](https://github.com/kurochan001/kirimasim-formal-native/commit/53a093192449bf4f9884d19cdf17d32e09c01b77) | 2027-01-01 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal-native/actions/runs/53065215641) | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal-native/actions/runs/53065215667) | +19 |
| [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | [0](https://github.com/kurochan001/kirimasim-formal-tests/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-formal-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [88848a9e](https://github.com/kurochan001/kirimasim-formal-tests/commit/88848a9ee311709b66500d273586b8f6f8f50b9e) | 2027-01-01 | — | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-formal-tests/actions/runs/53065220901) | +27 |
| [kirima-uvm](https://github.com/kurochan001/kirima-uvm) | [0](https://github.com/kurochan001/kirima-uvm/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirima-uvm/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [ea64f614](https://github.com/kurochan001/kirima-uvm/commit/ea64f614826a57aedfca7a62e0f690b1ccb32e29) | 2027-01-01 | — | [🟢 Passed](https://github.com/kurochan001/kirima-uvm/actions/runs/53136053093) | [🟢 Passed](https://github.com/kurochan001/kirima-uvm/actions/runs/53136053083) | +12 |
| [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template) | [0](https://github.com/kurochan001/kirimasim-uvm-template/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-template/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [560d47cf](https://github.com/kurochan001/kirimasim-uvm-template/commit/560d47cf46e8723b152ce98564b1e285263ec348) | 2027-01-01 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-template/actions/runs/53117164621) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-template/actions/runs/53117164556) | +80 |
| [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | [1](https://github.com/kurochan001/kirimasim-vscode/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-vscode/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [6bc26652](https://github.com/kurochan001/kirimasim-vscode/commit/6bc26652577654469a5c520b3a144976efcd227c) | 2027-01-01 | [v0.1.0](https://github.com/kurochan001/kirimasim-vscode/releases/tag/v0.1.0) | [🟢 Passed](https://github.com/kurochan001/kirimasim-vscode/actions/runs/53066576529) | [🟢 Passed](https://github.com/kurochan001/kirimasim-vscode/actions/runs/53066576454) | +36 |
| [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder) | [0](https://github.com/kurochan001/kirimasim-uvm-builder/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-builder/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [677cbd0d](https://github.com/kurochan001/kirimasim-uvm-builder/commit/677cbd0d17f40aec75dc6147f20ccf4b498b3f57) | 2027-01-01 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-builder/actions/runs/53065220832) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-builder/actions/runs/53065220686) | +11 |
| [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | [0](https://github.com/kurochan001/kirimasim-uvm-ddr/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-ddr/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [6fb86044](https://github.com/kurochan001/kirimasim-uvm-ddr/commit/6fb86044ababbdbfd36dc9e150e9c5ebe689586c) | 2027-01-01 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-ddr/actions/runs/53065278074) | [🟢 Passed](https://github.com/kurochan001/kirimasim-uvm-ddr/actions/runs/53065278039) | +12 |
| [kirimasim-riscv-soc](https://github.com/kurochan001/kirimasim-riscv-soc) | [2](https://github.com/kurochan001/kirimasim-riscv-soc/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-riscv-soc/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [4dea778c](https://github.com/kurochan001/kirimasim-riscv-soc/commit/4dea778c7c480638c773c8510759f66cb26542a3) | 2027-01-01 | — | [🟢 Passed](https://github.com/kurochan001/kirimasim-riscv-soc/actions/runs/53212449735) | [🟢 Passed](https://github.com/kurochan001/kirimasim-riscv-soc/actions/runs/53212449689) | Unpinned |
<!-- repository-status:end -->

CI and AI policy show push checks on the latest tracked commit. The baseline column shows commits ahead and, where applicable, behind. A dash indicates no matching release or check.

## Getting started

### Requirements

The management CLI needs Python 3.12 or later, its standard library and Git. The [default configuration](nodes.toml) targets macOS arm64. For other environments, [configure the node](docs/usage.en.md#getting-started) first. See the [shared version requirements](docs/runtime-requirements.en.md).

From the root of kirima-meta, run the following commands. `sync --locked` creates or updates the 22 base clones in your workspace and checks out the recorded revisions of the 21 locked repositories. kirimasim-riscv-soc is not in the baseline yet, so `--ref` fetches the latest `main` for it.

```bash
python3 scripts/meta.py doctor
python3 scripts/meta.py sync --locked --ref kirimasim-riscv-soc=origin/main
python3 scripts/meta.py status
python3 scripts/meta.py pins
python3 scripts/meta.py build --dry-run
```

Drop the `--ref` option once a baseline includes kirimasim-riscv-soc. Check that `status` reports a match between each repository’s `HEAD` and its recorded revision. [Sync and build instructions](docs/usage.en.md#getting-started) · [Command reference](docs/usage.en.md#commands)

Keep local settings, credentials and logs private. Read the [security guidance](SECURITY.en.md) before running any code from the clones.

## System overview

![The 22 repositories and their connections. kirima-lint checks RTL and testbenches using slang. kirima-db reads single runs, regressions, formal checks and UNR results.](docs/diagrams/related-repositories.en.svg)

The teal outline marks the managed repositories. Arrows point from each tool to what it uses. At the lower right, [kirima-db M1c](https://github.com/kurochan001/kirima-db/blob/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e/docs/USER_MANUAL.md#import-formal-results) imports a single run with `make`, regression results with `regress`, and formal and UNR reports with `formal`. [File formats](docs/repositories.en.md#file-formats-exchanged-between-repositories)

| Area | Repositories | What they do |
|---|---|---|
| Core | [kirimasim](https://github.com/kurochan001/kirimasim), [kirimaspice](https://github.com/kurochan001/kirimaspice), [slang fork](https://github.com/kurochan001/slang) | SystemVerilog and SPICE simulation |
| Static analysis | [kirima-lint](https://github.com/kurochan001/kirima-lint) | The [CLI](https://github.com/kurochan001/kirima-lint/blob/483382fa3447a78faeeae4c9eb28bfe1bced698c/README.md) checks RTL and testbenches. The baseline uses slang `9ab65473` |
| Mixed-signal and co-simulation | [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams), [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | Connect digital and analog simulation, FMI 3 co-simulation |
| Regression and coverage | [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress), [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | Run and report verification plans, sort missed coverage |
| Run database | [kirima-db](https://github.com/kurochan001/kirima-db) | Store run, regression, formal and UNR results in `.ksdb` files or directories for failure analysis |
| Formal verification | [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal), [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native), [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | Two bounded model checkers with different engines and their shared tests |
| UVM and editor | [kirima-uvm](https://github.com/kurochan001/kirima-uvm), [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template), [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder), [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | UVM library, verification environment template, UVM project kits made in the browser, and VS Code extension to run tools and compare results |
| Practical evaluation | [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | Verify a DDR4 memory controller with an AXI4 port in a realistic UVM environment to uncover [bugs, missing features and performance issues](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/main/docs/ddr/PLAN.md#what-the-tools-lack) in the kirimasim tools |
| Practical evaluation | [kirimasim-riscv-soc](https://github.com/kurochan001/kirimasim-riscv-soc) | Run FreeRTOS on Ibex (RV32) and xv6 and Linux on CVA6 (RV64) in kirimasim to exercise the tools at CPU and OS scale |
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
