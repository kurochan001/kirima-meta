# kirima-meta history

[Current README](../README.md) · [User guide](usage.en.md) · [Roadmap](roadmap.en.md) · [日本語](history.md)

This page collects the repository counts, baselines and implementation milestones from earlier READMEs, newest first. Each row links to the README at that point on `main`. Use the [user guide](usage.en.md#getting-started) for current sync instructions.

## Managed repositories and baselines

| Date | Change | Managed | Baseline (count) | Snapshot |
|---|---|---:|---|---|
| 2027-01-02 | Added the evaluation example kirimasim-riscv-soc as the 22nd repository. It will join the next baseline | 22 | [`2027.01.0`](https://github.com/kurochan001/kirima-meta/blob/1336534ab07e20dad234c7dcc377dbc53f3fafd3/manifest.lock.json) (21) | [README](https://github.com/kurochan001/kirima-meta/blob/1336534ab07e20dad234c7dcc377dbc53f3fafd3/README.md) |
| 2027-01-01 | Recorded baseline `2027.01.0` for 21 repositories including kirima-db and kirima-lint | 21 | [`2027.01.0`](https://github.com/kurochan001/kirima-meta/blob/a75f8ef9b5bbd1ec58385b63059a0dda1ad0f654/manifest.lock.json) (21) | [README](https://github.com/kurochan001/kirima-meta/blob/a75f8ef9b5bbd1ec58385b63059a0dda1ad0f654/README.md) |
| 2026-12-30 | Added kirima-lint as the 21st repository. The next baseline includes kirima-db and kirima-lint | 21 | [`2026.12.3`](https://github.com/kurochan001/kirima-meta/blob/1fed03bfa86a25a8e71ad798819f6f061a48ae8d/manifest.lock.json) (19) | [README](https://github.com/kurochan001/kirima-meta/blob/1fed03bfa86a25a8e71ad798819f6f061a48ae8d/README.md) |
| 2026-12-30 | Separated the history and user guide and documented kirima-db M1c | 20 | [`2026.12.3`](https://github.com/kurochan001/kirima-meta/blob/60572ae3b4ff7cab9acaae3989237158ca450557/manifest.lock.json) (19) | [README](https://github.com/kurochan001/kirima-meta/blob/60572ae3b4ff7cab9acaae3989237158ca450557/README.md) |
| 2026-12-30 | Added `pins`, unit test CI, the Linux environment and `regress_min` | 20 | [`2026.12.3`](https://github.com/kurochan001/kirima-meta/blob/2205a0572a2b6351732fedaedb0f4d1d12ebb4b9/manifest.lock.json) (19) | [README](https://github.com/kurochan001/kirima-meta/blob/2205a0572a2b6351732fedaedb0f4d1d12ebb4b9/README.md) |
| 2026-12-30 | Enabled direct pushes to `main` in kirima-meta. Agents need a human request | 20 | [`2026.12.3`](https://github.com/kurochan001/kirima-meta/blob/1e7d909ef746cb1ae917a7463eb2601301179b18/manifest.lock.json) (19) | [README](https://github.com/kurochan001/kirima-meta/blob/1e7d909ef746cb1ae917a7463eb2601301179b18/README.md) |
| 2026-12-30 | Added the run database kirima-db ([#18](https://github.com/kurochan001/kirima-meta/pull/18)) | 20 | [`2026.12.3`](https://github.com/kurochan001/kirima-meta/blob/5aa7f5b229fc368b027bc15ac951eccdcde0541c/manifest.lock.json) (19) | [README](https://github.com/kurochan001/kirima-meta/blob/5aa7f5b229fc368b027bc15ac951eccdcde0541c/README.md) |
| 2026-12-30 | Recorded a baseline with the DDR4 verification project kirimasim-uvm-ddr | 19 | [`2026.12.3`](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/manifest.lock.json) (19) | [README](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/README.md) |
| 2026-12-27 | Recorded a baseline with the UVM kit generator kirimasim-uvm-builder | 18 | [`2026.12.2`](https://github.com/kurochan001/kirima-meta/blob/6f4ea1473c6852a0336979c882890cbe940ccd0e/manifest.lock.json) (18) | [README](https://github.com/kurochan001/kirima-meta/blob/6f4ea1473c6852a0336979c882890cbe940ccd0e/README.md) |
| 2026-12-27 | Added six repositories for formal verification, UVM and VS Code | 17 | [`2026.12.1`](https://github.com/kurochan001/kirima-meta/blob/fd1ac94e246124292f196a069f3f28ad0ede2c0d/manifest.lock.json) (11) | [README](https://github.com/kurochan001/kirima-meta/blob/fd1ac94e246124292f196a069f3f28ad0ede2c0d/README.md) |
| 2026-12-13 | Recorded a baseline with coverage analysis tool kirimasim-unr | 11 | [`2026.12.1`](https://github.com/kurochan001/kirima-meta/blob/b0da79695d9199122cf5a9d8840fe8ccd28cb1c6/manifest.lock.json) (11) | [README](https://github.com/kurochan001/kirima-meta/blob/b0da79695d9199122cf5a9d8840fe8ccd28cb1c6/README.md) |
| 2026-12-10 | Initial public snapshot with inventory, sync, builds and local reviews | 10 | [`2026.12.0`](https://github.com/kurochan001/kirima-meta/blob/73439e4082d2359e792a07902896053b74eb8adc/manifest.lock.json) (10) | [README](https://github.com/kurochan001/kirima-meta/blob/73439e4082d2359e792a07902896053b74eb8adc/README.md) |

All baselines listed here are unverified. Adding a project to the manifest and recording its revision in a baseline are separate steps, so the two counts can differ. [Specification revisions](../SPEC.en.md#revision-history)

## Run database in the previous README

The [earlier diagram](https://github.com/kurochan001/kirima-meta/blob/2205a0572a2b6351732fedaedb0f4d1d12ebb4b9/docs/diagrams/related-repositories.en.svg) showed the two imports supported at M1b. `kirima-db make` read a single kirimasim run and `kirima-db regress` created a `.ksdb` database for each attempt in a regression. The [current diagram](../README.md#system-overview) also shows the M1c import of saved formal and UNR results.

## Changes from 2026.12.2 to 2026.12.3

The new baseline added DDR, updated nine revisions and kept nine unchanged. Both baselines omit kirima-db. The table shows the first eight characters of each commit SHA.

| Repository | 2026.12.3 | 2026.12.2 |
|---|---|---|
| slang | `9ab65473` (`kirimasim-93c005b9-15`) | `03ba7172` (`kirimasim-93c005b9-14`) |
| kirimasim | `7bcf3120` | `8b889348` |
| kirimaspice | `f8c608d7` | `80f78845` |
| kirimasim-ams | `533031e3` | Unchanged |
| kirimasim-fmi | `d5ee92c9` | Unchanged |
| kirimasim-regress | `33024fa0` | Unchanged |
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

## Versions in earlier surveys

The inventory on 2026-12-24 listed 58 patches at slang tag `kirimasim-93c005b9-5`, kirimasim 0.7.2 in its changelog with `v0.7.1` as the latest tag at the time, and kirimaspice `v0.0.1`. Compare the [register at that date](https://github.com/kurochan001/kirima-meta/blob/60572ae3b4ff7cab9acaae3989237158ca450557/tracking/slang-patches.toml) with the [current patch register](../tracking/slang-patches.toml). See [managed repositories](repositories.en.md#repositories) for current versions.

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
