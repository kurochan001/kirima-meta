# kirima-meta

[日本語](README.ja.md)

[Managed repositories](docs/repositories.en.md) · [Roadmap](docs/roadmap.en.md) · [Evaluating AI-assisted verification](docs/ai-verification-review.en.md) · [Integration specification](SPEC.en.md) · [Handoff](HANDOFF.en.md) · [Security](SECURITY.en.md)

[![Python 3.11 or later](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](#requirements)
[![Default node is macOS arm64](https://img.shields.io/badge/default%20node-macOS%20arm64-000000?logo=apple&logoColor=white)](nodes.toml)
[![Read-only reviews with Claude Code and Codex CLI](https://img.shields.io/badge/review-Claude%20Code%20%2B%20Codex-0f766e)](#running-periodic-reviews)
[![20 managed repositories](https://img.shields.io/badge/repositories-20-19564e)](docs/repositories.en.md)
[![License: Apache-2.0 WITH LLVM-exception](https://img.shields.io/badge/license-Apache--2.0%20WITH%20LLVM--exception-blue)](LICENSE)

kirima-meta manages revisions, builds, and cross-repository reviews for the 20 repositories of the kirima tool suite. The suite spans SystemVerilog and SPICE simulators, a mixed-signal bridge, formal verification, a run database, UVM, a generator of UVM project kits, and a VS Code extension. You can reproduce a baseline and run read-only reviews locally. Integration verification and the creation of verified Known Good configurations are planned. [Roadmap](docs/roadmap.en.md)

## System overview

![Overview of the 20 repositories managed by kirima-meta. The run database kirima-db imports kirimasim runs and kirimasim-regress results.](docs/diagrams/related-repositories.en.svg)

The teal outline shows the repositories managed by kirima-meta. Arrows point from each tool to what it uses. At the lower right, `kirima-db make` reads the output of a single `kirimasim` run and `kirima-db regress` reads the results from `kirimasim-regress`.

| Area | Repositories | What they do |
|---|---|---|
| Core | [kirimasim](https://github.com/kurochan001/kirimasim), [kirimaspice](https://github.com/kurochan001/kirimaspice), [slang fork](https://github.com/kurochan001/slang) | SystemVerilog and SPICE simulation |
| Mixed-signal and co-simulation | [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams), [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | Connect digital and analog simulation, FMI 3 co-simulation |
| Regression and coverage | [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress), [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | Run and report verification plans, sort missed coverage |
| Run database | [kirima-db](https://github.com/kurochan001/kirima-db) | Collect results, waveforms and coverage in a separate `.ksdb` directory for each attempt to investigate failures |
| Formal verification | [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal), [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native), [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | Two bounded model checkers with different engines and their shared tests |
| UVM and editor | [kirima-uvm](https://github.com/kurochan001/kirima-uvm), [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template), [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder), [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | UVM library, verification environment template, UVM project kits made in the browser, and VS Code extension to run tools and compare results |
| Practical evaluation | [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | Verify a DDR4 memory controller with an AXI4 port in a realistic UVM environment to uncover [bugs, missing features and performance issues](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/main/docs/ddr/PLAN.md#what-the-tools-lack) in the kirimasim tools |
| Tests, benchmarks and handbook | [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests), [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests), [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench), [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | Conformance tests, performance comparison, and runnable RTL examples |

The stage of each project, the versions it pins, and the file formats it exchanges are on one page. [Managed repositories and how they connect](docs/repositories.en.md)

## Plan

![Five stages from Phase 1 to Phase 3. Phase 1 added kirima-db. A baseline and review covering all 20 repositories remain.](docs/diagrams/roadmap.en.svg)

Recording a baseline for all 20 repositories including kirima-db and consolidating the first full read-only review remain in Phase 1. Integration verification has started with the core. [Order of work and exit criteria](docs/roadmap.en.md)

## Public scope and security

This repository coordinates the kirima tool suite. Each managed repository has its own license. kirima-meta uses the same Apache License 2.0 with LLVM Exceptions as kirimasim (`Apache-2.0 WITH LLVM-exception`).

Keep machine-specific settings, credentials, and run logs private. External agent CLIs may send source code or evidence to their service. Review third-party code and pull requests before running them. [Security](SECURITY.en.md)

## Implementation status

| Goal | What you can do | Entry point |
|---|---|---|
| Check the environment | Check tools, workspace placement, and disk space on local and configured SSH nodes | `meta.py doctor` |
| Reproduce and build a baseline | Sync local clones, compare SHAs and interface declarations, and build in dependency order | `meta.py sync` / `status` / `build` |
| Review code and documentation | Run local read-only reviews with Claude Code or Codex CLI | `dispatch.py review` / `run` |
| Record an unverified baseline | Confirm in a terminal and record the SHAs and required tags of the base clones | `meta.py lock --baseline` |
| Compare dependency versions | Read the pinned revisions of managed dependencies from local base clones and compare them with the lock | `meta.py pins` |
| Automate integration verification and implementation | Phase 2 and later cover `verify`, `cleanup`, SSH task execution, `implement`, and weekly CI | [Roadmap](docs/roadmap.en.md) |

Suite `2026.12.3` is an unverified baseline (`baseline: true`) recorded on 2026-12-30 for 19 repositories, including `kirimasim-uvm-ddr`. The lock does not yet include `kirima-db`. Establishing a Known Good configuration requires post-merge integration verification. [Current lock](manifest.lock.json) · [Lock specification](SPEC.en.md#92-manifestlockjson)

## Check dependency pins

```bash
python3 scripts/meta.py pins
python3 scripts/meta.py pins --repo kirimasim-ams --json
```

Use `--repo` once per project that declares a pin. The command reads the [listed files](docs/repositories.en.md#versions-pinned-by-each-repository) at HEAD in local base clones, excluding uncommitted changes. It resolves tags locally without fetching or modifying repositories.

Each entry shows a match (`match`), a different revision (`different`), a tracked main branch (`floating`), a missing lock entry (`no-lock`), or a tag unavailable locally (`unresolved`). Differences and unavailable comparisons are warnings. Integration tests determine compatibility. When a required file cannot be read or parsed, the command keeps the other results and exits with code 10. JSON output includes `pins`, `errors`, the node name and the suite version.

## Running periodic reviews

![A local read-only review starts with evidence from base clones, runs after human permission, and produces reports for human review](docs/diagrams/review-flow.en.svg)

1. Generate evidence and Task Packets with a dry run. Pass a tag, branch, SHA, or date to `--since`. The default is to review all repositories. Use an option such as `--repo kirimasim` to narrow the scope.

   ```bash
   python3 scripts/dispatch.py review --since 2026-11-01 --kind all --dry-run
   ```

2. Inspect `evidence/` and `tasks/`. A person confirms that the target source and evidence can be shared with the external service. After receiving permission to execute, run the reviewed Task Packets using the Run ID shown by the dry run.

   ```bash
   python3 scripts/dispatch.py run review-YYYYMMDD-HHMMSS
   ```

3. Read `summary.md` for the overall result and check `status` and `findings` in each Result Report. Draft the cross-repository summary under `reviews/private/`. Record the material approved for publication in `reviews/logs/YYYY-MM.md`.

| `--kind` | Tasks generated | Backend setting in `agents/config.toml` |
|---|---|---|
| `code` (default) | Source code review (`review`) | `defaults.review_backend` |
| `docs` | Documentation review (`docs-check`) | `defaults.docs_review_backend` |
| `all` | Both tasks for each repository | Applies the corresponding setting to each task |

| Output under `runs/<run_id>/` | What to check |
|---|---|
| `evidence/<repo>/<platform>/` | Commits and changed files for the selected period, TODO / FIXME counts, and broken local Markdown links in `diff.json` |
| `tasks/<task_id>.toml` | Target repository, the recorded HEAD in `base_ref`, the node that collected the evidence, backend, and read-only permissions |
| `reports/<task_id>.json` | Task `status`, review `findings`, post-run checks, and token usage |
| `summary.md` and `logs/` | Task and attempt summaries, plus raw agent CLI logs |

Git ignores all of `runs/`, including the summary. When you have permission to collect evidence and execute the tasks in one step, run `dispatch.py review` with `--dry-run` omitted.

### Selecting Codex CLI

Both code and documentation reviews default to `claude`. To use Codex CLI, add `codex` to the target node's `available_backends` and set the corresponding backend in the table above to `"codex"`. For an individual Task Packet, set `backend = "codex"` under `[executor]`.

Codex CLI uses ChatGPT sign-in. If your regular Codex environment contains `rules/*.rules`, use a dedicated review `CODEX_HOME` that has no rule files. Use the same `CODEX_HOME` for `codex login` and `dispatch.py`. Execution rules can permit operations outside the sandbox, so the worker stops at startup when it finds a rule file. [Codex execution rules](https://learn.chatgpt.com/docs/agent-configuration/rules)

## Requirements

- Python 3.11 or later (standard library only)
- Git
- CMake when building a repository with `build = "cmake"`
- Claude Code or Codex CLI when running a read-only review

## Getting started

1. To customize the environment, copy `nodes.toml` to `nodes.local.toml` and configure `workspace_root`, the platform, and the installed `available_backends`. The local file replaces the entire public configuration and Git ignores it. Put `workspace_root` outside all Git repositories. For SSH diagnostics, use an absolute path on the remote node.

   ```bash
   cp -n nodes.toml nodes.local.toml
   ```

   You can use the default `mac-main` configuration directly.

2. Check the nodes.

   ```bash
   python3 scripts/meta.py doctor
   ```

3. A person synchronizes the base clones. Until the baseline covers all 20 repositories, use the recorded revisions for the existing 19 and `origin/main` for `kirima-db`. Running `sync --locked` alone fails because `kirima-db` has no lock entry.

   ```bash
   python3 scripts/meta.py sync --locked --ref kirima-db=origin/main
   ```

   Choose `--latest` to examine the latest tracked branches. This example selects a specific tag for slang.

   ```bash
   python3 scripts/meta.py sync --latest --ref slang=kirimasim-93c005b9-15
   ```

4. Compare the current HEADs, the lock, and the locally available remote-tracking refs. The interface check compares the manifest's `provides` and `requires` declarations.

   ```bash
   python3 scripts/meta.py status
   ```

5. Preview the build commands before starting the build. The build order and the build kind of each repository are listed separately. [Dependencies and build order](docs/repositories.en.md#dependencies-and-build-order)

   ```bash
   python3 scripts/meta.py build --dry-run
   python3 scripts/meta.py build
   ```

6. To record a new unverified baseline, a person runs `meta.py lock --baseline --suite-version <new-version>` in an interactive terminal and follows the displayed steps to create a branch and open a pull request.

## Commands

| Command | Behavior |
|---|---|
| `doctor [--node N] [--json]` | Check Python, Git, CMake, agent CLIs, workspace placement, and disk space. Save results under `runs/doctor/`. Send a diagnostic probe to SSH nodes |
| `sync (--locked \| --latest) [--repo R] [--ref R=REF] [--fetch-upstream]` | Clone or fetch base clones under `<workspace_root>/repos/<repo>` and check out each selected SHA. Leave dirty clones in place |
| `status [--fetch] [--json]` | Compare the lock, HEAD, local remote-tracking refs, and interface declarations. `--fetch` refreshes tracking refs from `origin`. On fetch failure, show the local information and return a nonzero exit code |
| `build [--repo R] [--jobs N] [--dry-run] [--keep-going]` | Build in dependency order. The output directory is `<workspace_root>/build/<os>-<arch>/<repo>` |
| `lock --baseline --suite-version V` | Record the current HEADs as an unverified baseline in `manifest.lock.json` after interactive confirmation. Rejects writes over a verified lock |

The orchestrator runs `review` and `docs-check` locally with Claude Code or Codex CLI. Use `--claude-bin` or `--codex-bin` with `worker_exec.py` or `dispatch.py run` / `review` to select a CLI binary for tests or version pinning.

| Command | Behavior |
|---|---|
| `dispatch.py approve <run_id>` | Display the hash of `runs/<run_id>/contract.md` and record approval after a person enters its first eight characters in a terminal |
| `dispatch.py run <run_id>` | Run `runs/<run_id>/tasks/*.toml` in DAG order and collect the reports and summary |
| `dispatch.py review --since REF [--kind code\|docs\|all] [--repo R] [--dry-run]` | Collect evidence and generate Task Packets for the selected repositories. A full run also performs read-only reviews and collects the results |
| `worker_exec.py --packet P --report R` | Run a task on a node. Called by `dispatch.py` |
| `collect-diff.py --since REF [--repo R] [--out DIR] [--json]` | Collect commits, changed files, TODO / FIXME counts, and broken links from base clones. JSON on stdout is an object for one repository and an array for multiple repositories. With `--out`, write one file per repository |

Exit codes are 0 for success, 10 for a failed check or build, 20 for a policy violation, 30 for interruption, 40 for a node or network error, and 50 for invalid configuration or an unexpected error. [Exit codes](SPEC.en.md#103-exit-codes)

## Repository layout

| Path | Purpose |
|---|---|
| `SPEC.md` / `SPEC.en.md` | Integration specification in Japanese and English |
| `AGENTS.md` / `CLAUDE.md` | Agent rules. `CLAUDE.md` imports `AGENTS.md` |
| `.claude/settings.json` | Claude Code permissions for protecting operations such as lock, approval, and PR merge |
| `manifest.toml` | Definitions of managed repositories, edited by people |
| `manifest.lock.json` | Baseline SHAs and verification metadata. Currently records an unverified baseline |
| `nodes.toml` | Public node configuration example |
| `nodes.local.toml` | Optional private node configuration, ignored by Git |
| `agents/config.toml` | Agent defaults and security settings |
| `agents/adapters/` | Backend-specific commands and outcome handling for Claude Code and Codex CLI, plus shared interfaces |
| `agents/transports/` | Execution location abstraction. Local transport is available |
| `agents/prompts/` | Prompts for the parent and worker agents |
| `docs/repositories.en.md` | Stages, pinned versions, and file formats of the managed repositories |
| `docs/roadmap.en.md` | Work in each phase, the baseline procedure, and open decisions |
| `docs/ai-verification-review.en.md` | Proposed evaluation of AI-generated tests and diagnoses, including a DDR experiment |
| `docs/diagrams/` | SVGs used by the README, specification, and docs in Japanese and English |
| `reviews/` | Periodic review checklists ([code](reviews/code-checklist.en.md), [documentation](reviews/docs-checklist.en.md)) |
| `reviews/logs/` | Review records approved for publication (`YYYY-MM.md`) |
| `reviews/private/` / `runs/` | Draft reviews and run records, ignored by Git |
| `tracking/slang-patches.toml` | Register of patches carried by the slang fork |
| `scripts/meta.py` | Management CLI |
| `scripts/dispatch.py` / `scripts/worker_exec.py` | Orchestrator and node worker |
| `scripts/collect-diff.py` | Evidence collection for changes over a period |
| `scripts/lib/` | Shared manifest, node, configuration, probe, packet, diff, redaction, confirmation, and exit code modules |
| `tests/unit/` | Unit tests and end-to-end tests with fixture repositories |

## Tests

[Unit test CI](.github/workflows/unit.yml) runs on PRs and pushes to `main` with Python 3.11 on Linux and 3.14 on macOS. Run the same tests locally with the following command.

```bash
python3 -m unittest discover -s tests/unit
```

Build the [Linux environment](env/Dockerfile) with `docker build -t kirima-meta:phase2a - < env/Dockerfile`. The build compiles a small design with Icarus Verilog 13.0 and checks the output of `vvp`. Fetching the managed repositories and running integration tests are separate steps.

### Minimal regression

[regress_min](tests/smoke/regress_min/run.py) uses the handbook registry and the plan generator from kirimasim-regress. Use test copies of both repositories, Icarus Verilog (`iverilog` and `vvp`), and a Python environment with the openpyxl dependency of kirimasim-regress (at least 3.1.5 and below 3.2). Run the test in an isolated environment without credentials because it executes code from both repositories.

To include the Python dependencies for regression, build with `docker build --target regress -t kirima-meta:regress - < env/Dockerfile`. For the full Icarus selection, use `--target handbook`. This puts the Icarus 14.0 development revision recorded by the handbook (`ca6b8d37`) first on PATH. Both targets require separate copies of the repositories being tested.

```bash
python3 tests/smoke/regress_min/run.py --regress ./kirimasim-regress --handbook ./lsi-verification-handbook
```

The default runs the first test in the generated Icarus plan. It checks the test name, verdict, and presence of a workbook and sheet in the Excel report. Plans and results stay in `runs/regress-min-*/`. Use `--all-icarus` to run the full Icarus selection. The broader `handbook_all` smoke test is still planned.

## License

Unless specified otherwise, the original code and documentation in this repository use the Apache License 2.0 with LLVM Exceptions (`Apache-2.0 WITH LLVM-exception`). Managed repositories and third-party material are subject to their respective licenses. [License](LICENSE)
