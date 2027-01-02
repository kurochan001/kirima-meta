# kirima-meta integration specification

[日本語](SPEC.md)

| Field | Value |
|---|---|
| Version | 1.32 |
| Updated | 2027-01-02 |
| Status | Draft |
| Scope | kirima-meta and its managed repositories |

The Japanese specification is the source of record. The roadmap shows which features are available today. Distributed execution, cross-repository implementation, and integration verification are introduced in phases. [Japanese specification](SPEC.md) · [Roadmap](#12-phased-roadmap)

## Revision history

| Version | Date | Changes |
|---|---|---|
| 1.1 | — | Overall design for four agent CLIs and distributed execution on macOS and Linux |
| 1.2 | 2026-12-09 | Verified the external CLI details and revised the design |
| 1.3 | 2026-12-10 | Adopted `kirimasim/<upstream-short-sha>` for slang patch branches and `kirimasim-<upstream-short-sha>-<sequence>` for tags. Updated the examples in sections 4.4, 7.3, 9.1, 9.2, and 14 |
| 1.4 | 2026-12-10 | Kept machine settings and run records out of Git and documented pre-publication review in sections 7.2, 7.4, 8, and 9.3 |
| 1.5 | 2026-12-10 | Adopted `Apache-2.0 WITH LLVM-exception`, matching kirimasim |
| 1.6 | 2026-12-10 | Added the local review SVG and documented read-only Codex CLI operation, the baseline, current CLI behavior, and rollout status |
| 1.7 | 2026-12-11 | Added Japanese and English versions of the README, specification, handoff, security documentation, review checklists, and SVG diagrams |
| 1.8 | 2026-12-13 | Added kirimasim-unr to the managed repositories (sections 2.1, 9.1 and 9.2, and the diagram) |
| 1.9 | 2026-12-13 | Updated the current baseline to suite 2026.12.1, covering 11 repositories including kirimasim-unr (section 9.2) |
| 1.10 | 2026-12-13 | Isolated read-only Claude Code reviews from the operator's user settings and MCP servers and checked the tools in `system/init`. Embedded the checklist, added `--add-dir` for evidence, and defined how read denials are handled (sections 5.3, 7.2, 9.4, and 13) |
| 1.11 | 2026-12-24 | Extended the managed set to 17 repositories by adding six for formal verification, UVM, and VS Code. Defined nine interfaces to monitor and split Phase 2 into 2a–2c. Updated the tracked slang branch and patch register (sections 1, 2, 4.2, 4.4, 5.2, 5.6, 8, 9.1, 9.2, 9.4, 9.5, 10.1, 11, 12, and 14) |
| 1.12 | 2026-12-27 | Required private vulnerability reporting, secret scanning with push protection, and Dependabot alerts in every repository, and recorded the status on 2026-12-27 (section 7.3) |
| 1.13 | 2026-12-27 | Added kirimasim-uvm-builder, so all 18 public repositories except kirima-meta are now managed (sections 2.1, 5.2, 7.3, 9.1, 9.2, 12 and 14, the structure diagram and the build order diagram) |
| 1.14 | 2026-12-27 | Updated the current baseline to suite 2026.12.2, covering all 18 repositories (sections 9.2 and 12) |
| 1.15 | 2026-12-30 | Added kirimasim-uvm-ddr to assess the tools in practice. Distinguished the 19 managed repositories from the 18 in the current baseline (sections 2.1, 5.2, 7.3, 9.1, 9.2, 12 and 14) |
| 1.16 | 2026-12-30 | Recorded baseline 2026.12.3 for all 19 repositories including kirimasim-uvm-ddr (sections 9.2 and 12) |
| 1.17 | 2026-12-30 | Added kirima-db for run databases. Distinguished the 20 managed repositories from the 19 in the current baseline (sections 2.1, 5.2, 7.3, 9.1, 9.2, 12 and 14) |
| 1.18 | 2026-12-30 | Made PRs optional on main in kirima-meta. The parent agent may push directly at a person's request. Force pushes and deletion remain blocked (sections 3.1, 5.1, 7.1 and 7.3) |
| 1.19 | 2026-12-30 | Added dependency pin checks, unit test CI, the Linux environment and `regress_min`. Updated the status of the settings review (sections 2.3, 4.2, 4.6, 7.3, 10.1, 11 and 12) |
| 1.20 | 2026-12-30 | Documented M1c formal and UNR imports in kirima-db and linked to the user guide and current progress (sections 2.1, 3, 11 and 12) |
| 1.21 | 2026-12-30 | Added kirima-lint for static analysis. The manifest covers 21 repositories and the current baseline covers 19 (sections 2.1, 5.2, 7.3, 9.1, 9.2, 12 and 14) |
| 1.22 | 2026-12-30 | Introduced shared AI policy 1.0 and checks for policy links and commit trailers (5.2, 11, 12) |
| 1.23 | 2026-12-30 | Adopted AI policy 1.1. Removed the private benchmark exception and specified limits on running, comparing, inspecting and using or posting output from commercial products (1.2, 4.5, 7.4, 11) |
| 1.24 | 2026-12-30 | Recorded policy 1.1 and commit checks across all 21 tracked projects and updated the instruction file inventory (5.2, 12) |
| 1.25 | 2026-12-30 | Added scheduled updates to both README tables, including counts of open issues and the subset labeled bug (11) |
| 1.26 | 2026-12-31 | Clarified that the policy covers commercial simulators and other commercial EDA tools used for project development, investigation, comparison or verification (1.2, 4.5, 7.4, 11) |
| 1.27 | 2026-12-31 | Set Python 3.12 as the minimum for the management CLI and managed repositories. Higher requirements still apply. |
| 1.29 | 2027-01-01 | Recorded baseline `2027.01.0` for all 21 repositories including kirima-db and kirima-lint (2.1, 9.2 and 12) |
| 1.28 | 2027-01-01 | Documented the kirima-lint exception for direct pushes to main and creation of release tags (7.3) |
| 1.30 | 2027-01-02 | Added kirimasim-riscv-soc as a practical evaluation example. Distinguished the 22 managed repositories from the 21 in baseline `2027.01.0` and recorded its security settings (sections 2.1, 5.2, 7.3, 9.1, 9.2, 12 and 14) |
| 1.31 | 2027-01-02 | Set rulesets for kirimasim-riscv-soc and recorded the same exceptions as kirima-lint for optional PRs and tag creation (7.3) |
| 1.32 | 2027-01-02 | Added kirimasim-lec for equivalence checking. Distinguished the 23 managed repositories from the 21 in baseline `2027.01.0` and recorded its security settings (sections 2.1, 5.2, 7.3, 9.1, 9.2, 12 and 14) |

### Main changes in 1.2

1. For the antigravity adapter, switched outcome detection to JSON `status` and stderr denial notices. The official documentation did not define `denied_actions` or `finished_reason` (5.4).
2. Assigned commits and pushes to `worker_exec`. Remove push credentials from the agent environment and protect main and tags with GitHub rulesets (3.1, 7.1, 7.3).
3. Standardized workspace placement outside kirima-meta and added `task_id` to worktree paths (6.2).
4. Split the manifest into the human-edited `manifest.toml` and the generated `manifest.lock.json` (4.1, 9.1, 9.2).
5. Chose exit codes that avoid the Python defaults of 1 for an uncaught exception and 2 for an argparse error (10.3).
6. Standardized `antigravity_implement_mode` and separated task-level `max_attempts` from Run-level `max_auto_fix_rounds`.
7. Replaced `ref_type` / `ref` with `branch` / `pin` and derived build order from `depends_on`.
8. Used placeholders for Task Packet paths and made `permission` independent of the backend (9.6, 9.7).
9. Assigned deterministic collection of build logs, warning counts, test results, and `--help` output to the worker (4.3).
10. Distinguished machine-checked restrictions from guidance passed in prompts.
11. Replaced the Result Report example that modified an IEEE 1800 VPI callback.
12. Set mode-specific agent timeouts and a separate acceptance-command timeout.
13. Added `meta.py verify` to rerun Locked smoke checks after merging and before locking.
14. Recorded contract approval by hash and added detection of post-approval changes (9.9).
15. Documented biweekly scheduling through GitHub Actions, inactivity limits for public repositories, and the policy on self-hosted runners (11).
16. Specified dedicated benchmark runs, medians across repeated runs, and private handling of commercial-tool results (4.5).
17. Added usage logging, CLI version logging, a Run budget, and update controls for all agent CLIs.
18. Added `git cherry` as a way to find upstream matches for the slang fork's patches (4.4).
19. Limited Phase 1 to the local Claude adapter and moved antigravity to Phase 3 (12).
20. Added Mermaid architecture, sequence, and state diagrams, along with interface and exit-code tables.
21. Added default protection for agent configuration paths such as `.claude/` (7.2).
22. Added the external CLI verification record and open decisions (13, 14).

## 1. Overview, goals, and scope

kirima-meta coordinates a suite of EDA tools built across several repositories, with kirimasim for SystemVerilog simulation and kirimaspice for SPICE simulation at its core. The `kirima-` prefix covers digital, analog, mixed-signal, and FMI co-simulation tools, formal verification, UVM libraries and environments, and editor extensions.

### 1.1 Goals

- Pin a Known Good set of revisions in a single inventory and verify that the repositories build and work together.
- Run recurring code and documentation reviews through scheduled triggers and parallel agents.
- Coordinate Claude Code, OpenAI Codex CLI, OpenCode, and Antigravity CLI (agy) with parent and worker roles and a contract for cross-repository changes.
- Provide one execution interface for macOS and Linux build, verification, and implementation nodes.
- Track standards conformance and performance over time, along with the patches that the slang fork carries against upstream.

### 1.2 Non-goals

The project excludes the following responsibilities to keep the meta repository small and avoid cyclic dependencies.

- Hosting the production source of each tool.
- Implementing comprehensive unit tests and regressions that belong to an individual repository.
- Storing binary artifacts or large logs in Git. Use CI artifacts, releases, or local `runs/` storage.
- Sharing work directories across machines over NFS, SMB, or similar filesystems.
- Letting GitHub Actions operate local nodes directly, including through self-hosted runners.
- Running, comparing, reverse engineering, inspecting or using output from commercial simulators and other commercial EDA tools for project development, investigation, comparison or verification.

### 1.3 Terminology

| Term | Meaning |
|---|---|
| Parent agent | LLM agent in kirima-meta that analyzes impact, prepares contracts, splits tasks, diagnoses failures, and consolidates reviews |
| Worker agent | LLM agent in a repository worktree that edits or reviews |
| `dispatch.py` | Deterministic parent-side orchestrator that resolves the DAG, selects nodes, monitors tasks, and aggregates reports |
| `worker_exec.py` | Deterministic node runner that prepares tasks, starts agents, checks their work, commits, and synchronizes |
| Run | Group of tasks recorded in `runs/<run_id>/` |
| Task Packet | Instructions for one task (TOML) |
| Result Report | Result of one task (JSON) |
| Known Good | Set of revisions that passed integration verification, recorded in `manifest.lock.json` |
| Locked / Bleeding-edge | Verification of the Known Good revisions / verification of the latest tracked branches |
| Node | Execution machine defined in `nodes.toml` |
| Backend | Agent CLI type (`claude`, `codex`, `opencode`, or `antigravity`) |
| Adapter | Backend-specific command and outcome handling |
| Transport | Execution location abstraction for local and SSH nodes |
| Platform | OS and architecture pair, for example `darwin-arm64` or `linux-x86_64` |

## 2. Managed repositories and key interfaces

### 2.1 Managed repositories

| Area | Repository | Type | Role | Key dependency or relationship |
|---|---|---|---|---|
| Front end | kurochan001/slang | Fork | SystemVerilog front end with fixes not yet upstream | Fork of MikePopoloski/slang, pinned by tag |
| Core | kirimasim | Core | SystemVerilog simulator | Uses kurochan001/slang as its front end |
| Core | kirimaspice | Core | SPICE circuit simulator | Exposes the C API called by kirimasim-ams |
| Mixed-signal | kirimasim-ams | Bridge | Mixed-signal VPI bridge | Loads with `--vpi` in kirimasim and also runs in Icarus Verilog. Uses the kirimaspice C API |
| Mixed-signal | kirimasim-fmi | Bridge | Python FMI 3 co-simulation master, currently at M0 | Planned to run FMUs produced by kirimasim-ams |
| Static analysis | kirima-lint | Tool | Static checks for Verilog and SystemVerilog RTL and testbenches | P0 in the manifest. The baseline CLI pins slang `9ab65473`. Excluded from the shared build and smoke tests |
| Verification tools | kirimasim-regress | Tool | Runs verification plans and writes Excel reports | Runs kirimasim |
| Run database | kirima-db | Tool | Stores results, waveforms, coverage and counterexamples in `.ksdb` databases (M1c) | `make` imports a single run, `regress` imports regression results and `formal` imports saved formal and kirimasim-unr reports |
| Verification tools | kirimasim-unr | Tool | Sorts missed coverage points into reachable, unreachable and undecided (Python, at U4a) | Reads the result and coverage files of kirimasim and asks both checkers for witnesses and proofs |
| Formal | kirimasim-formal | Fork | Bounded model checking of synchronous RTL (Rust, at P1) | Fork of mayurkubavat/informal. Uses svlang and CaDiCaL |
| Formal | kirimasim-formal-native | Tool | Independent bounded model checker (C++, at P3) | Uses kurochan001/slang and Z3 |
| Formal | kirimasim-formal-tests | Test | Shared specification and tests for both checkers | Runs both checkers and replays counterexamples in kirimasim |
| Formal | kirimasim-lec | Tool | Logic equivalence checking of RTL and gate-level netlists (C++26, currently E2) | Builds in CaDiCaL. Integration with the other tools and use of slang are still planned |
| Conformance | kirimasim-tests | Test | IEEE 1800-2023 conformance tests | Tests run with kirimasim |
| Conformance | kirimasim-uvm-tests | Test | IEEE 1800.2 UVM conformance tests | Tests run with kirimasim |
| UVM | kirima-uvm | Library | UVM library based on Accellera UVM 2020.3.2, with compatible and fixed modes | Compared with the official library through kirimasim-uvm-tests |
| UVM | kirimasim-uvm-template | Template | UVM verification environment template, at M9 | Runs kirimasim, regress, unr, and both checkers |
| UVM | kirimasim-uvm-builder | Generator | Offline page that builds a UVM project kit (ZIP) in the browser alone (JavaScript and Python) | Creates projects with kirimasim-uvm-template and makes kits that run in kirimasim. Its integration test runs all three at pinned versions |
| Practical evaluation | kirimasim-uvm-ddr | Example | Verify a DDR4 controller with an AXI4 port in UVM to uncover bugs, missing features and performance issues | Created from kirimasim-uvm-template. Uses kirimasim, regress, unr and both formal checkers. Findings inform development of the affected tools |
| Practical evaluation | kirimasim-riscv-soc | Example | Run FreeRTOS, xv6 and Linux on Ibex (RV32) and CVA6 (RV64) SoCs to uncover issues at CPU and OS scale | Runs the RTL in kirimasim. Integration with the other tools is still planned |
| Editor | kirimasim-vscode | Editor | VS Code extension, at V2 | Runs the tools and shows their results. Creates projects with kirimasim-uvm-template |
| Handbook | lsi-verification-handbook | Docs | Handbook and runnable RTL examples | Examples run with kirimasim |
| Benchmarks | kirimasim-bench | Bench | Performance comparisons with other simulators | Runs kirimasim |

![The 23 repositories managed by kirima-meta and their relationships with upstream slang and InFormal](docs/diagrams/related-repositories.en.svg)

The stage of each project, the versions it pins, and the file formats it exchanges are collected in one page. [Managed repositories and how they connect](docs/repositories.en.md)

### 2.2 Nine interfaces to monitor

These interfaces can fail in ways that CI for a single repository would miss.

![Nine interfaces with what is exchanged, the smoke tests, and the phase that introduces them](docs/diagrams/interfaces.en.svg)

| Interface | Repositories and tools | Checks | Smoke test | Workflow | Phase |
|---|---|---|---|---|---|
| 1. Front end | kirimasim, kirimasim-formal-native, kurochan001/slang (pinned tag), MikePopoloski/slang (upstream) | Tag and SHA agreement, differences between users, upstream lag, and integration of local patches | Integration build, `meta.py pins` | integration-locked, slang-upstream-watch | 1–2b |
| 2. VPI | kirimasim, kirimasim-ams, Icarus Verilog | Loading with `--vpi` and VPI callback compatibility | `ams_kirimasim`, `ams_iverilog` | integration-locked, integration-bleeding | 2a |
| 3. C API | kirimasim-ams and kirimaspice | API version, headers, ABI, and time synchronization | `ams_kirimasim`, `ams_iverilog` | integration-locked, integration-bleeding | 2a |
| 4. Execution and verification | kirimasim, regress, tests, uvm-tests, bench, and handbook | Backward compatibility of CLI options, exit codes, and output formats such as `kirimasim.result/1` | `regress_min`, `handbook_all` | integration-locked, integration-bleeding | 2a |
| 5. Formal | kirimasim-formal, kirimasim-formal-native, and kirimasim-formal-tests | Arguments and exit codes, `kirimasim-formal/1`, and counterexample replay | `formal_min` | integration-locked, integration-bleeding | 2b |
| 6. Coverage and evidence | kirimasim, both checkers, and kirimasim-unr | `kirimasim.coverage/1`, `kirimasim-unr.targets/1`, and replay of witnesses | `unr_min` | integration-locked, integration-bleeding | 2b |
| 7. UVM library | Accellera UVM, kirima-uvm, kirimasim-uvm-tests, and kirimasim-uvm-template | UVM version, patch application, and agreement of the compatible mode with the official library | `uvm_min` | integration-locked | 2b |
| 8. Verification environment | kirimasim-uvm-template, kirimasim-vscode, and the tools they use | `tools.lock.json`, the JSON contract of `dv.py create`, and reading saved results | `template_smoke`, `vscode_check` | integration-locked, integration-bleeding | 2b |
| 9. FMI (planned) | kirimasim-fmi and kirimasim-ams | FMI 3 FMU generation and control interface | `fmi_min` | Enabled at kirimasim-fmi M5 | 3 |

### 2.3 The lock and the versions pinned by each repository

`manifest.lock.json` records one set of revisions to use together across the suite. Each repository also pins the versions of the projects it uses in CMake, `versions.json`, `tools.lock.json`, or its CI workflows. The two are updated separately and are handled as follows.

- The SHAs in the lock do not override the versions pinned by a repository. The lock records the set that integration verification covers.
- The slang entry in the lock follows the tag pinned by kirimasim. Other users such as kirimasim-formal-native may pin a different version, and the difference is recorded in the list of pinned versions. [Versions pinned by each repository](docs/repositories.en.md#versions-pinned-by-each-repository)
- `meta.py pins` reads the [listed references](docs/repositories.en.md#versions-pinned-by-each-repository) between managed repositories at HEAD in each base clone (10.1). `--repo` selects the consumer. The command compares SHAs directly, resolves tag-only references locally, and distinguishes tracking main, missing lock entries and unavailable tags. Differences are warnings, and the integration smoke tests decide the outcome.

## 3. Architecture

The parent agent makes decisions, the dispatcher provides deterministic control, the transport selects the execution location (local or SSH), and the adapter handles the selected agent CLI (Claude Code, Codex CLI, OpenCode, or Antigravity CLI).

### 3.1 Design principles

1. When executing a Task Packet, LLMs make judgments and edit. Deterministic scripts build, inspect, commit, push, synchronize, and record approvals. Section 5.1 covers updates to kirima-meta itself.
2. Enforce safety with permissions, sandboxing, credential controls, and server-side protection. Prompt guidance supports these controls.
3. Keep transports and adapters independent. Every combination uses the same Task Packet and Result Report formats.
4. Use normalized structured outcomes from the adapter alongside the CLI exit code.
5. Reserve contract approval, PR merges, and lock confirmation for people.

### 3.2 Architecture diagrams

#### Available local review workflow

![The review flow connects base clones, a dry run, permission to execute, the local worker, and Result Reports](docs/diagrams/review-flow.en.svg)

Generate evidence and Task Packets with `dispatch.py review --dry-run`. After human permission, execute the same packets with `dispatch.py run <run_id>`. Local reviews support Claude Code and Codex CLI. [Review procedure](docs/usage.en.md#running-periodic-reviews)

#### Distributed execution and integration verification design

```mermaid
flowchart TB
    H["Human<br/>Contract approval, PR merge, lock approval"]
    P["Parent agent in kirima-meta<br/>Impact analysis, contracts, task breakdown, diagnosis"]
    D["dispatch.py<br/>DAG resolution, node selection, monitoring, report aggregation"]
    subgraph NB["Node B · Linux x86_64"]
        WB["worker_exec.py<br/>Prepare, check, commit, push"]
        AB["Adapter<br/>claude / codex / opencode / agy"]
    end
    subgraph NA["Node A · macOS arm64"]
        WA["worker_exec.py<br/>Prepare, check, commit, push"]
        AA["Adapter<br/>claude / codex / opencode / agy"]
    end
    G[("GitHub<br/>agent/run_id/task_id branch")]
    I["Integration build and interface smoke tests<br/>macOS / Linux, kirimasim / Icarus"]
    H -->|Approval| P
    P -->|Task Packet| D
    D -->|local| WA
    D -->|ssh| WB
    WA --> AA
    WB --> AB
    WA -->|Checks passed| G
    WB -->|Checks passed| G
    WA -->|Result Report| D
    WB -->|Result Report| D
    G --> I
    I -->|Results| D
    D -->|Aggregated results| P
```

### 3.3 Contract-first development workflow

```mermaid
sequenceDiagram
    actor H as Human
    participant P as Parent agent
    participant D as dispatch.py
    participant W as worker_exec.py
    participant A as Worker agent
    participant G as GitHub
    P->>P: Analyze impact and prepare contract.md
    P->>H: Request approval
    H->>D: dispatch.py approve (records contract hash)
    P->>D: dispatch.py run
    loop In depends_on_tasks order (independent tasks run concurrently)
        D->>W: Send Task Packet
        W->>W: Create worktree and prepare dependencies
        W->>A: Send prompt and packet (editing only)
        A-->>W: Edited worktree
        W->>W: Run post-checks and acceptance commands
        W->>G: Commit and push (agent branch only)
        W-->>D: Result Report
    end
    D->>W: Integration build and smoke tests with a temporary manifest
    alt Failed within the automatic repair limit
        D->>P: Send failure logs and stack traces
        P->>D: Add repair tasks
    else Failed beyond the limit
        D->>H: Stop and escalate
    else Passed
        P->>H: Cross-repository PR summary
        H->>G: Merge the repository PRs
        H->>D: meta.py verify (verify merged SHAs)
        H->>D: meta.py lock (create a PR for manifest.lock.json)
    end
```

### 3.4 Task state transitions

```mermaid
stateDiagram-v2
    [*] --> pending
    pending --> cancelled: A dependency failed
    pending --> preparing: Dependencies finished and a node was assigned
    preparing --> running: Worktree and dependencies are ready
    preparing --> infra_error: Connection or authentication error
    running --> checking: Agent exited
    running --> timed_out: Timeout
    running --> infra_error: Connection or authentication error
    checking --> rejected: Guardrail violation
    checking --> failed: Acceptance failed
    checking --> syncing: Checks passed
    syncing --> succeeded: Push or patch transfer finished
    timed_out --> pending: Attempts remain
    infra_error --> pending: Attempts remain, another node may be selected
    timed_out --> escalated: Attempt limit reached
    infra_error --> escalated: Attempt limit reached
    rejected --> escalated
    failed --> [*]: Parent decides whether to issue a repair task
    succeeded --> [*]
    cancelled --> [*]
    escalated --> [*]
```

- Retry the same Task Packet under `max_attempts` only for timeouts, connection errors, or authentication errors.
- When acceptance fails (`failed`), the parent issues a new repair task. `max_auto_fix_rounds` limits these rounds per Run.
- Escalate guardrail violations (`rejected`) for human decisions.

## 4. Operations and quality requirements

### 4.1 Revision and build consistency

- People edit `manifest.toml` to define repository URLs, tracked branches, pinning methods, dependencies, roles, and provided or required interface versions. Fixed SHAs belong in the lock.
- `meta.py lock` writes fixed SHAs, applicable tags, the suite version, and verification metadata to `manifest.lock.json`. The available `lock --baseline` records an unverified baseline. See 9.2 for the fields. JSON allows the Python standard library to read and write the lock while leaving comments in the human-edited TOML intact.
- Topologically sort `depends_on` to determine build order. Break ties by repository name and reject cycles.
- `scripts/meta.py` synchronizes pinned revisions (`--locked`) or the latest tracked branches (`--latest`), builds in dependency order, and shows differences from the baseline. Override an individual reference with `sync --ref REPO=REF` using a tag, branch, or SHA. The defaults are `<workspace_root>/build/<os>-<arch>/<repo>` for builds and `<workspace_root>/prefix/base/<os>-<arch>` for installed dependencies.
- Phase 2 creates a verified lock as follows.
  1. Merge the pull requests in the affected repositories.
  2. Run `meta.py verify --latest` to build and run interface smoke tests on all required platforms using the merged SHAs. Squash and rebase merges can change the tested SHAs, so this step is required.
  3. Run `meta.py lock --verified-run <run_id>` with the successful verification Run.
  4. The lock command creates a `lock/<suite_version>` branch and PR in kirima-meta. A person merges the PR after integration-locked passes.

### 4.2 Integration smoke tests and compatibility matrix

- Keep the end-to-end interface tests in `tests/smoke/` small enough to finish within a few minutes.
  - `ams_kirimasim` checks minimal mixed-signal integration of kirimasim, kirimasim-ams, and kirimaspice.
  - `ams_iverilog` checks compatibility of Icarus Verilog, kirimasim-ams, and kirimaspice.
  - [`regress_min`](tests/smoke/regress_min/run.py) runs one test from the Icarus plan generated by kirimasim-regress from the handbook registry, then checks the test name, verdict and Excel report.
  - `handbook_all` runs every executable RTL example in lsi-verification-handbook.
  - `formal_min` runs the smallest test group of kirimasim-formal-tests (7 conditions) through both checkers and replays the counterexamples.
  - `unr_min` runs the kirimasim-unr acceptance tests that use kirimasim and both checkers.
  - `uvm_min` compares the verdicts of the official library and the compatible mode of kirima-uvm on the short set of kirimasim-uvm-tests.
  - `template_smoke` runs the single test `t_smoke` of kirimasim-uvm-template.
  - `vscode_check` runs `check.sh` of kirimasim-vscode in its own worktree.
  - `fmi_min` runs kirimasim-ams FMUs with kirimasim-fmi once its M5 is reached.
- Smoke tests use the checks that exist in each repository. Expected results are not copied into kirima-meta.
- `meta.py status` statically checks `provides` and `requires` in `manifest.toml` and reports mismatches. The Phase 2 `ams_*` smoke tests verify the C API in use.
- Locked verification exercises the fixed SHAs in `manifest.lock.json`. Bleeding-edge verification exercises the latest tracked branches from `manifest.toml` to detect breaking changes early. Section 4.4 covers MikePopoloski/slang upstream tracking.

### 4.3 Periodic code and documentation reviews

- `reviews/code-checklist.md` covers memory safety, undefined behavior, C API and VPI backward compatibility, error handling, new compiler warnings, outstanding TODOs and FIXMEs, and dependency growth. [English code checklist](reviews/code-checklist.en.md)
- `reviews/docs-checklist.md` covers architecture diagrams, milestone labels such as kirimasim-fmi's M0, CLI options such as `--vpi`, broken links, and reproducible procedures. [English documentation checklist](reviews/docs-checklist.en.md)

`dispatch.py review` reads base clones and saves evidence and Task Packets under `runs/<run_id>/evidence/<repo>/<platform>/` and `runs/<run_id>/tasks/`. `diff.json` records the available evidence and the HEAD at collection time. The Task Packet pins that same HEAD in `base_ref`. Agent work is read-only.

| Evidence | Collection method |
|---|---|
| Commits, changed files, and diff statistics | Collect from a tag, branch, SHA, or date supplied to `--since` through the base clone's HEAD |
| TODO / FIXME | Compare counts at the base and HEAD for a tag, branch, or SHA. Record the HEAD count for a date |
| Broken Markdown links | Check relative links that refer to locations within the base clone |
| Significant diffs, build logs and warning counts, unit test summaries, and CLI `--help` | Add collection in Phase 2. Compare warning counts with the previous Known Good |

Start the review locally. Keep drafts in `reviews/private/` and publish only records that people approve under `reviews/logs/YYYY-MM.md`. Section 11 covers the planned biweekly and monthly issues that prompt reviews.

### 4.4 Tracking patches against upstream slang

- The naming convention adopted on 2026-12-10 uses `kirimasim/<upstream-short-sha>` for a patch branch based on that upstream revision and `kirimasim-<upstream-short-sha>-<sequence>` for each pin. The fifth pin on `93c005b9` is `kirimasim-93c005b9-5`. The slang entry in `manifest.toml` follows this convention through `branch` and `tag_pattern`. When rebasing to a new upstream base creates a new branch, a person updates `branch`.
- The planned weekly `scripts/check-slang-upstream.py` checks how many commits the fork's base tag is behind the latest upstream tag and `master`, and reports new releases.
  - Match local and upstream patch IDs with `git cherry`. List candidates for `merged-upstream` in an issue. A person confirms the match because changes made during upstream review can produce a different patch ID.
  - Alert in the issue when upstream changes a file recorded in a local patch's `files` list, indicating a potential rebase conflict.
- `tracking/slang-patches.toml` records each patch's commit, summary, changed files, upstream PR, and status (`local-only`, `pr-open`, `merged-upstream`, or `dropped`). Use it to identify patches eligible for removal after upstream integration. The source of record is `docs/notes/slang-patches.md` in kirimasim, and this register is transcribed from it whenever the pin changes. A new base renumbers the patches there, so `id` has the form `SLANG-<upstream-short-sha>-<number in the source>`.
- kirimasim-formal, the InFormal fork, proposes upstream updates as PRs from its own weekly workflow. kirima-meta does not duplicate that watch. `sync --fetch-upstream` makes the differences available locally.

### 4.5 Quality and performance history

- Extract pass, fail, and skip counts, runtime, and peak memory from kirimasim-tests (IEEE 1800-2023), kirimasim-uvm-tests (IEEE 1800.2), kirimasim-bench, and kirimasim-regress. Store JSON or CSV under `tracking/metrics/`.
- Alert on a conformance test going from pass to fail. For performance, measure N times under identical conditions (default 5). If the median worsens by more than the threshold relative to the previous Known Good median (default +10%), repeat the measurement and alert only when the regression reproduces.
- Set `[placement] exclusive = true` to dedicate the performance node during the task. Use a fixed node and record the CPU, memory, OS version, compiler and version, build type and flags, and repository SHAs.
- Compare runs only with project-approved open-source tools. Do not run or compare [commercial simulators and other commercial EDA tools](AI_POLICY.md#use-of-commercial-simulators-and-other-commercial-eda-tools) or ask others to do so. Do not reverse engineer or inspect them internally. Keep their output and diagnostics, including third-party results, aggregates and anonymized summaries, out of `tracking/metrics/`, local `runs/`, run databases, test expectations and AI inputs.

### 4.6 Standard toolchains and architecture decisions

- Define the standard Linux build and validation environment in `env/Dockerfile`, including GCC or Clang, CMake, Python, and Icarus Verilog, with Rust, CaDiCaL, Z3, and Node.js added in Phase 2b, so local and CI runs use the same setup.
- Disable automatic agent CLI updates through `[backends.*.env]` (9.4). Record each node's CLI versions in `meta.py doctor` and the agent's version in its Result Report. Update each node deliberately and run doctor and one read-only review before resuming operations.
- Record cross-repository VPI conventions, C API versioning, time synchronization, and exit-code policy as ADRs under `docs/adr/`.

## 5. Agent coordination

### 5.1 Parent and worker responsibilities

- The parent agent works in kirima-meta. It analyzes impact, drafts `contract.md`, opens Task Packets, diagnoses integration test results, and consolidates cross-repository reviews. It writes within the kirima-meta worktree and reads Result Reports, evidence, and read-only base clones to inspect managed repositories. People run `dispatch.py approve`, `meta.py lock`, and PR merges. The project rules record this boundary, and approval and lock require interactive confirmation. [AGENTS.md](AGENTS.md)
  - When a person requests a push, the parent agent may commit directly to `main` in kirima-meta and use a regular push. PRs are optional.
- The worker agent acts in its repository worktree under the Task Packet and that repository's `AGENTS.md`. It edits, unit-tests, updates documentation, or reviews as requested, then reports the result. Its access is limited to the target repository. `worker_exec.py` handles committing and pushing.

### 5.2 Shared instruction files

The [shared AI policy](AI_POLICY.md) applies in kirima-meta. Each project records adoption and local requirements in its own policy. Link it from the README and agent instructions. For new AI-assisted changes use `Assisted-by: <tool>:<model and version>`. Record only actual human decisions and reviews. Keep changes to existing expected results separate from implementation. Upstream obligations, project restrictions and the human approval gates in section 7.2 remain in force. [Adoption and checks](docs/ai-policy.en.md)

- Use `AGENTS.md` as the canonical file for build and test commands, coding style, interface constraints, and prohibited actions. Codex CLI, OpenCode, and Antigravity CLI read it directly.
- Use a thin `CLAUDE.md` wrapper with `@AGENTS.md` plus any Claude Code-specific instructions. The import is required where `CLAUDE.md` is present. Starting with Claude Code v2.1.277, it can read `AGENTS.md` directly when the wrapper is absent. Repositories that need no Claude-specific guidance can omit the wrapper.
- All 23 tracked branches have `AGENTS.md`. Review their build steps, test commands and interface constraints before Phase 2c. [Current status](docs/repositories.en.md#instruction-files-and-automated-checks)
- Standardize on `AGENTS.md` for Antigravity. Its `GEMINI.md` support is for backwards compatibility.
- Claude Code reads applicable files in parent directories. Antigravity also reads parent rules through its repository root. Put worktrees outside other repositories to avoid inheriting their instructions (6.2).

### 5.3 Agent adapters

An adapter builds a command and normalizes the result. In the current Claude Code and Codex CLI adapters, `build_command` returns the argument list and `worker_exec.py` assembles the environment. The interfaces below describe the responsibilities across the planned backends.

- `build_command(packet, node)` provides the command arguments and environment.
- `parse_outcome(exit_code, stdout, stderr)` returns a normalized result.
  - `outcome` is `completed`, `error`, `denied`, `timeout`, or `interrupted`.
  - `raw_status` records the CLI's own status.
  - `denied_count` and `denied_details` report rejected operations.
  - `usage` reports token counts and estimated cost where available.
  - `duration_seconds` records elapsed time.

| Item | Claude Code (`claude`) | Codex CLI (`codex`) | OpenCode (`opencode`) | Antigravity (`agy`) |
|---|---|---|---|---|
| Launch | `claude -p --output-format stream-json --verbose` (`--output-format json` for implementation) | `codex exec --json` | `opencode run --format json --dir <worktree>` | `agy -p --output-format json --print-timeout <seconds>s` |
| Working directory | Start in the worktree | Start in the worktree | Set `--dir` | Start in the worktree |
| Read-only / documentation review | `--permission-mode dontAsk`, `--tools=Read,Glob,Grep`, `--restricted`, `--strict-mcp-config`, `--no-session-persistence`, and `--add-dir` for evidence | `--sandbox read-only` | `--agent plan` and deny edit/bash via `OPENCODE_PERMISSION` | `--mode plan` |
| Worktree editing | `--permission-mode dontAsk`, `--allowedTools` for read/edit/write and approved build commands, and `--disallowedTools "Bash(git commit *)" "Bash(git push *)"` | `--sandbox workspace-write` | `--agent build` with explicit permissions in `OPENCODE_PERMISSION` | `--mode accept-edits`. Restrict auto to nodes that pass 5.4 |
| Prohibited options | `--dangerously-skip-permissions`, `--permission-mode bypassPermissions` | `--dangerously-bypass-approvals-and-sandbox`, `--sandbox danger-full-access` | `--auto` | `--dangerously-skip-permissions` |
| Result and denials | Exit code, `permission_denials` in the last `result`, and the tools and MCP servers in `system/init` | Exit code, `turn.failed`, and `error` | Exit code and JSON events, with on-node format validation | `status` and stderr denial notices (5.4) |
| Usage | JSON `total_cost_usd` and usage | `usage` in `turn.completed` | JSON events, with on-node validation | JSON `usage` |
| Cost limit | Estimated `--max-budget-usd` | Run budget | Run budget | Run budget |
| Automatic updates | `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` | Pin the version pending verification of update controls | `OPENCODE_DISABLE_AUTOUPDATE=true` | `AGY_CLI_DISABLE_AUTO_UPDATE=true` |
| Example roles | Parent orchestration, design, and cross-repository reviews | Implementation and test-fix loops | Cross-review with local LLMs or other providers | Long-context documentation and specification review |

The current Codex adapter accepts `review` and `docs-check`. It checks the `rules/` directory under `CODEX_HOME` (default `~/.codex`) and stops if it finds a `.rules` file. It checks ChatGPT sign-in with `codex login status` before launching with `--sandbox read-only` and `--ask-for-approval never`. The worker records token usage from `turn.completed` and the final message in the Result Report. It treats `turn.failed` and `error` as failures and `file_change` as a read-only violation. [Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode) · [Execution rules](https://learn.chatgpt.com/docs/agent-configuration/rules)

- Codex `workspace-write` leaves `.git` read-only and disables network access by default. The design reserves commits for the worker and prepares dependencies before starting the agent.
- Claude's `dontAsk` denies unapproved operations immediately so unattended tasks keep moving.
- For read-only Claude tasks, `--restricted` skips user, project, and local settings files. `--strict-mcp-config` and `ENABLE_CLAUDEAI_MCP_SERVERS=false` (9.4) keep MCP servers and claude.ai connectors out. This keeps the operator's `~/.claude/settings.json` (`verbose`, hooks, plugins, and permissions) out of reviews. The worker checks `system/init` in the JSONL output and requires Read, Glob, and Grep as the only tools, with no MCP servers. A missing init message or an unexpected tool makes the task `rejected` (exit code 20).
- Claude cannot read the checklists outside the worktree, so the worker embeds the checklist text in the prompt and passes the evidence directory with `--add-dir`. If only Read, Glob, or Grep calls were denied in a read-only task, the boundary held. The worker records the denials in `notes_for_parent` and keeps the review (decided 2026-12-13). Denials of any other tool make the task `rejected`.
- Verify OpenCode's `OPENCODE_PERMISSION` JSON format and unattended handling of `ask` on the target node. Set explicit allow or deny rules.
- Configure a different backend for implementation and review in `agents/config.toml`, for example Codex for implementation and Claude Code for reviews.

### 5.4 Antigravity adapter details

- Treat JSON `status = "SUCCESS"` as success. Map `ERROR` and `INVALID` to `error`, `CANCELED` and `INTERRUPTED` to `interrupted`, and an exit while in `WAITING` or `RUNNING` to `timeout`.
- When an operation cannot be approved in an unattended run, Antigravity can soft-deny the operation and return exit code 0 with a notice on stderr. Match stderr against patterns verified on the node and stored in `agents/config.toml`. A match is `denied` (exit code 20). Rely on the documented status and stderr interface.
- Set `--print-timeout` shorter than the worker timeout by `print_timeout_margin_sec`. Use `status` and the worker timeout to classify an interruption because the CLI documentation leaves the timeout exit code unspecified. Verify the behavior on the node.
- Default to `accept-edits` for implementation. The `auto` mode requires a terminal sandbox and is unavailable on business and enterprise accounts. Since v1.4.4, the CLI may ignore `--sandbox` when it cannot use a sandbox. Allow `antigravity_implement_mode = "auto"` only when doctor has tested it on that node. Check on the node for cases such as AppArmor on Ubuntu 24.04.
- Sign in once interactively on each node so unattended runs can use cached authentication. Map an unauthenticated unattended run to exit code 40.
- Set `AGY_CLI_DISABLE_AUTO_UPDATE=true`. Start the CLI with the worktree as its working directory.

### 5.5 Coordination workflows

For contract-first feature development across interfaces, follow the sequence in 3.3.

1. The parent writes the interface contract, including C API signatures, VPI behavior, and errors, to `runs/<run_id>/contract.md`. A person approves it with `dispatch.py approve <run_id>`, which records its hash (9.9).
2. `dispatch.py run` starts worker agents from upstream to downstream according to `depends_on_tasks`. Independent tasks run concurrently.
3. After the implementation tasks finish, combine the work branches using `dependency_overrides` in a temporary manifest. Run integration builds and smoke tests as `verify` tasks for macOS and Linux, and for both kirimasim and Icarus Verilog.
4. On failure, pass logs and stack traces to the parent, which may issue repair tasks up to `max_auto_fix_rounds` per Run. Stop and escalate when the limit is reached.
5. After success, the parent summarizes the changes, test results, and interface changes per repository. A person merges the PRs and performs verify and lock using section 4.1.

For recurring read-only code and documentation reviews, collect evidence (4.3), dispatch `review` or `docs-check` tasks in parallel, and collect each result. The parent identifies cross-repository discrepancies and drafts a summary and prioritized follow-up tasks in `reviews/private/YYYY-MM.md`. A person reviews the record before publication in `reviews/logs/YYYY-MM.md` (7.4).

### 5.6 External input

- Trust a human-approved contract, a Task Packet issued by the parent, and `AGENTS.md` in a managed repository.
- Treat diffs and commit messages from upstream slang and InFormal, third-party issues and pull requests, and test and build logs as data. Delimit them in prompts and give them no authority as instructions.
- Keep push credentials out of the agent environment (7.1). Protect agent configuration files by default (7.2).
- Claude Code in `-p` mode can run project hooks from `.claude/settings.json` or connect to MCP servers from `.mcp.json` even in untrusted folders. Before starting the agent, the worker checks for settings outside the allowlist and stops if it finds any. This check is required for the two forks that contain upstream code, slang and kirimasim-formal.

## 6. Distributed execution on macOS and Linux

### 6.1 Transport and capability routing

Task Packets currently run through local transport. Use `meta.py doctor` for SSH diagnostics. Phase 2 introduces SSH task execution and selection based on node load.

- `agents/transports/` encapsulates local and SSH execution. Store each CLI's API keys or OAuth session on its own node.
- For `node = "auto"` in a Task Packet's `[placement]`, select an online node from `nodes.toml` that satisfies capabilities such as `requires = ["linux", "iverilog"]`. Choose the candidate with the fewest running tasks and break ties by file order.
- For cross-platform verification in one Run, dispatch parallel tasks for the same commit with `requires = ["macos"]` and `requires = ["linux"]`.

### 6.2 Workspace layout

Place `workspace_root` outside kirima-meta and all other Git repositories. Keep `CLAUDE.md` and `AGENTS.md` out of its parent directories. Doctor checks these conditions.

```text
<workspace_root>/
├── repos/<repo>/                          # Base clones maintained by meta.py sync
├── worktrees/<repo>/<run_id>/<task_id>/    # Worker agent worktrees
├── prefix/<run_id>/<task_id>/<os>-<arch>/  # Dependency build and install prefix
└── cache/<repo>/<commit>/<os>-<arch>/      # Optional per-revision build cache
```

Include `task_id` in paths so separate tasks within one Run have distinct locations. Use `agent/<run_id>/<task_id>` as the working branch so each worktree can have its own checkout.

### 6.3 Code and artifact synchronization

- In standard git-branch mode, the worker commits after checks pass and explicitly pushes the task branch with `git push <remote> HEAD:refs/heads/agent/<run_id>/<task_id>`. This ref is the only push destination. A downstream node fetches that branch and builds its dependencies.
- For experiments that keep temporary branches local, use patch-relay mode. The parent relays `git format-patch` output from the upstream node to the downstream worktree to apply it there.

### 6.4 Platform differences

- Set `env_path` from `nodes.toml` for non-interactive SSH so it can find CLI binaries under paths such as `/opt/homebrew/bin` and per-user installations.
- Use the standard library of Python 3.12 or later for `meta.py`, `dispatch.py`, and `worker_exec.py`. Execute acceptance commands directly without a shell so GNU and BSD shell differences do not affect them (9.6).
- Separate build outputs by platform under `build/<os>-<arch>/` (`${BUILD_DIR}`) to keep Mach-O and ELF artifacts separate.
- In post-checks, compare include paths with file names and detect file names that differ only by case. This prevents case-insensitive APFS from masking failures on case-sensitive ext4.
- Run `meta.py doctor` before a Run. It records results under `runs/doctor/<timestamp>.json` and sends a probe to SSH nodes. The following checklist includes planned checks.
  - SSH connectivity, Python 3.12 or later, and Git and CMake versions.
  - Availability and versions of the CLIs listed in `available_backends`. Bulk authentication checks are in Phase 2. The worker already checks Codex ChatGPT sign-in at startup.
  - Effectiveness of agy's `auto` mode and `--sandbox` (Phase 3).
  - Placement of `workspace_root` under 6.2, removal of `strip_env` variables from the agent environment, and free disk space.

## 7. Security and guardrails

### 7.1 Protecting main and tags

The following controls apply to tasks in child repositories. Users with write access to kirima-meta can push directly to its `main` branch without opening a PR. Section 5.1 specifies when the parent agent may do so.

| Layer | Control | Protects against |
|---|---|---|
| Responsibility | Agents edit, then the worker commits and pushes. Codex keeps `.git` read-only in its sandbox | Accidental agent commits |
| Credentials | Remove `strip_env` entries such as `SSH_AUTH_SOCK`, `GH_TOKEN`, and `GITHUB_TOKEN` when launching an agent | Pushes from the agent shell using inherited credentials |
| Destination | Push explicitly to `refs/heads/agent/<run_id>/<task_id>` | Pushes to an unintended ref due to a worker error |
| Server | Protect main and release tags with GitHub rulesets (7.3) | Pushes that evade local controls, including use of directly readable SSH keys |

An agent with filesystem access may be able to use an unencrypted SSH key on disk. Server-side rules remain the final safeguard in that case.

### 7.2 Deterministic controls

| Control | Enforcement in `dispatch.py` and `worker_exec.py` |
|---|---|
| Git isolation | Give each worker one dedicated branch and worktree under `<workspace_root>/worktrees/<repo>/<run_id>/<task_id>/`. The runner owns commit and push |
| Changed paths | Reject changes outside `allowed_paths` or within `forbidden_paths` with exit code 20 and skip synchronization |
| Agent settings | Protect `.github/`, `.claude/`, `.codex/`, `.agents/`, `.mcp.json`, `opencode.json`, `AGENTS.md`, `CLAUDE.md`, and `GEMINI.md` by default. Require explicit Task Packet permission and human review for changes to these files |
| Read-only operation | Enforce adapter settings from 5.3 for `review` and `docs-check`. Check that `git status --porcelain --untracked-files=all` is empty after execution. For Claude, also check that `system/init` lists only Read, Glob, and Grep and no MCP servers (5.3) |
| Structured outcome | Consider the exit code, normalized `outcome`, denials, and acceptance exit codes. In read-only tasks, record denials limited to Read, Glob, and Grep and keep the review (5.3) |
| Contract integrity | Require the Task Packet's `contract_sha256`, the approval record, and the current `contract.md` hash to match |
| Time limits | Use separate defaults of 900 seconds for review, 2,700 for implementation, and 1,800 for acceptance commands |
| Attempt limits | `max_attempts` per task, `max_auto_fix_rounds` per Run (both default to 2), and `max_concurrency` per node |
| Usage limits | Stop submitting new tasks above `run_token_budget`. Configure Claude's `--max-budget-usd` where appropriate |
| Human gates | A person approves contracts before implementation, merges repository PRs, and locks configurations after post-merge verification. Contract approval and lock require terminal input |
| Audit records | Keep contracts, approvals, Task Packets, agent logs, Result Reports, integration logs, and summaries in `runs/<run_id>/` outside Git, including redacted summaries. A person reviews separate public records |

### 7.3 GitHub settings

Configure these rulesets in kirima-meta and its managed repositories.

- In kirima-meta, make PRs optional on main and block force pushes and deletion.
- Block force pushes and deletion on main in every managed repository. Require PRs except in kirima-lint and kirimasim-riscv-soc, where PRs are optional and direct pushes are allowed.
- Restrict creation, updates, and deletion of release tags such as `v*` and `kirimasim-*`. In kirima-lint and kirimasim-riscv-soc, allow new tags matching `v*` or `kirimasim-*` and block updates and deletion of those tags.
- The kirima-lint and kirimasim-riscv-soc exceptions apply only to GitHub rulesets. The parent agent still must not push to main or to tags in managed repositories.
- Allow creation and pushes under `agent/**`. The planned `meta.py cleanup` removes these branches periodically.
- On 2026-12-30, kirima-meta removed only the PR requirement from `Protect main`. The branch and tag settings of the managed repositories were checked that day.
- Leave the bypass list empty so owner credentials also follow the protections.

Also enable these security features in kirima-meta and each managed repository, including the forks slang and kirimasim-formal.

- Private vulnerability reporting gives reporters a channel for unfixed vulnerabilities outside public issues ([Security](SECURITY.en.md)).
- Secret scanning with push protection detects credentials in the history and blocks pushes that contain credentials.
- Dependabot alerts report known vulnerabilities in dependencies.
- On 2026-12-27, all three features were enabled in kirima-meta and all 18 repositories managed at the time. Dependabot security updates, which open fix PRs automatically, were disabled. That check did not cover kirimasim-uvm-ddr.
- On 2026-12-30, all three features were also confirmed enabled for kirima-db. The administrator-approved changes for kirima-lint were applied and verified on 2027-01-01 ([#21](https://github.com/kurochan001/kirima-meta/issues/21)).
- On 2027-01-02, kirimasim-riscv-soc was checked. Secret scanning and push protection were already enabled. Dependabot alerts and private vulnerability reporting were disabled and were enabled the same day. The same day, at the administrator's request, the rulesets `Protect main` (blocks force pushes and deletion of main) and `Protect release tags` (blocks updates and deletion of `v*` and `kirimasim-*`) were set up with an empty bypass list.
- On 2027-01-02, kirimasim-lec was checked as far as the public API shows. It had no rulesets, and private vulnerability reporting was disabled. Secret scanning, push protection and Dependabot alerts were not checked. The administrator sets them up.
- When adding a repository to the managed set, check these settings along with the rulesets. Use `security_and_analysis` from `gh api repos/<owner>/<repo>`, `gh api repos/<owner>/<repo>/private-vulnerability-reporting`, and `gh api repos/<owner>/<repo>/vulnerability-alerts`, which returns 204 when alerts are enabled.

### 7.4 Information in public repositories

- Decline output or diagnostics from the products covered in section 4.5 in issues, pull requests, comments, discussions, attachments and external links. Avoid quoting or forwarding such material. Ask for clause references and an independently written example.
- Keep `nodes.toml` generic. Store actual users, hosts, IP addresses, and other machine-specific settings in `nodes.local.toml` outside Git.
- Keep `runs/`, `reviews/private/`, and `HANDOFF.local.md` private. A person checks published `reviews/logs/` records for confidential data, personal information, output or diagnostics from the products covered in section 4.5, and unresolved vulnerabilities.
- Before publishing, inspect current files, branch and tag histories, commit email addresses, issues, pull requests, releases, and artifacts. Git retains old history after ordinary deletion commits or changes to `.gitignore`.
- Inspect third-party changes before execution and send external LLMs only approved data. Treat guardrails and redaction as supporting controls. [Security](SECURITY.en.md)

## 8. Repository layout

This layout includes files and directories planned for later phases. [Rollout status](#12-phased-roadmap)

```text
kirima-meta/
├── README.md                       # English overview and getting started
├── README.ja.md                    # Japanese README
├── SPEC.md                         # Canonical Japanese specification
├── SPEC.en.md                      # English specification
├── HANDOFF.md                      # Machine-independent handoff in Japanese
├── HANDOFF.en.md                   # English handoff
├── SECURITY.md / SECURITY.en.md    # Security and publication checks in Japanese and English
├── AGENTS.md                       # Canonical parent-agent rules
├── CLAUDE.md                       # Imports AGENTS.md and adds Claude-specific guidance
├── manifest.toml                   # Human-edited repository definitions
├── manifest.lock.json              # Pinned SHAs and verification data
├── nodes.toml                      # Public node configuration example
├── nodes.local.toml                # Optional private node configuration
├── tracking/
│   ├── slang-patches.toml          # Fork patch register
│   └── metrics/                    # Time series for conformance and performance
├── agents/
│   ├── config.toml                 # Defaults, limits, security, repository overrides
│   ├── transports/
│   │   ├── base.py                 # Shared transport interface
│   │   ├── local.py                # Local execution
│   │   └── ssh.py                  # SSH execution
│   ├── adapters/
│   │   ├── base.py                 # Shared adapter interface and outcome type
│   │   ├── claude_code.py
│   │   ├── codex.py
│   │   ├── opencode.py
│   │   └── antigravity.py
│   └── prompts/
│       ├── orchestrator.md         # Contract drafting, task breakdown, diagnosis
│       ├── worker-implement.md     # Editing, unit testing, reporting
│       └── worker-review.md        # Read-only review
├── scripts/
│   ├── meta.py                     # Management CLI
│   ├── dispatch.py                 # Approval, dispatch, and review
│   ├── worker_exec.py              # Preparation, execution, checks, commit, sync
│   ├── collect-diff.py             # Evidence for periodic reviews
│   ├── check-slang-upstream.py     # Track changes from MikePopoloski/slang
│   ├── aggregate-metrics.py        # Aggregate tests and benchmarks, detect regressions
│   └── lib/                        # Shared Python modules
├── tests/
│   └── smoke/
│       ├── ams_kirimasim/          # kirimasim + kirimasim-ams + kirimaspice
│       ├── ams_iverilog/           # Icarus Verilog + kirimasim-ams + kirimaspice
│       ├── regress_min/            # Minimal kirimasim-regress run
│       ├── handbook_all/           # All runnable handbook RTL examples
│       ├── formal_min/             # Both checkers and counterexample replay
│       ├── unr_min/                # Analysis of missed coverage
│       ├── uvm_min/                # Official UVM compared with kirima-uvm
│       ├── template_smoke/         # t_smoke of kirimasim-uvm-template
│       ├── vscode_check/           # check.sh of kirimasim-vscode
│       └── fmi_min/                # kirimasim-fmi integration starting at M5
├── reviews/
│   ├── code-checklist.md
│   ├── code-checklist.en.md
│   ├── docs-checklist.md
│   ├── docs-checklist.en.md
│   ├── logs/                       # Published review records approved by a person
│   └── private/                    # Drafts ignored by Git
├── docs/
│   ├── repositories.md / .en.md    # Stages, pinned versions, and exchanged formats
│   ├── roadmap.md / .en.md         # Work and procedures for each phase
│   ├── diagrams/                   # Japanese and English SVG diagrams
│   └── adr/                        # Cross-repository decision records
├── env/
│   └── Dockerfile                  # Standard Linux build and verification environment
├── runs/                           # Run records ignored by Git
└── .github/
    ├── ISSUE_TEMPLATE/
    │   ├── periodic-review.md
    │   └── cross-repo-task.md
    └── workflows/
        ├── integration-locked.yml   # Verify Known Good on relevant PRs and weekly
        ├── integration-bleeding.yml # Check the latest tracked branches weekly
        ├── slang-upstream-watch.yml # Check upstream slang weekly
        └── schedule-review.yml     # Open issues for biweekly and monthly reviews
```

Git must ignore local settings, local handoff notes, and run records.

```text
/nodes.local.toml
/HANDOFF.local.md
/runs/
/reviews/private/
```

## 9. Configuration and protocol schemas

The values below are examples.

### 9.1 manifest.toml

An optional `build_commands` array of command strings overrides a repository's default `build` procedure. Arguments can include `${SRC}`, `${BUILD_DIR}`, `${PREFIX}`, `${PLATFORM}`, and `${JOBS}`. `meta.py` splits strings into arguments before expanding placeholders, then executes them directly.

The following excerpt shows the main patterns. `manifest.toml` holds the current definitions of all 23 repositories. [Current manifest](manifest.toml)

```toml
[meta]
schema_version = 2
suite = "kirima"

[repos.slang]
url = "https://github.com/kurochan001/slang.git"
upstream_url = "https://github.com/MikePopoloski/slang.git"
upstream_branch = "master"
role = "frontend"
branch = "kirimasim/93c005b9" # Local patch branch used by Bleeding-edge
pin = "tag"                    # Record both the tag and commit in the lock
tag_pattern = "kirimasim-*"
build = "cmake"

[repos.kirimaspice]
url = "https://github.com/kurochan001/kirimaspice.git"
role = "spice"
branch = "main"
pin = "commit"
build = "cmake"
provides = { capi = "1" }    # Major C API version, checked by status against requires

[repos.kirimasim-ams]
url = "https://github.com/kurochan001/kirimasim-ams.git"
role = "bridge"
branch = "main"
pin = "commit"
depends_on = ["kirimasim", "kirimaspice"]
compat_simulators = ["kirimasim", "iverilog"]
requires = { "kirimaspice.capi" = "1" }
build = "cmake"

[repos.kirimasim-formal-tests]
url = "https://github.com/kurochan001/kirimasim-formal-tests.git"
role = "conformance-test"
standard = "kirimasim-formal spec 0.2"
branch = "main"
pin = "commit"
depends_on = ["kirimasim", "kirimasim-formal", "kirimasim-formal-native"]
build = "python"
```

| Key | Required | Meaning |
|---|:---:|---|
| `url`, `branch` | ○ | Source repository and the branch followed by `sync --latest` |
| `pin` | ○ | `commit`, or `tag` together with `tag_pattern` |
| `build` |  | `cmake`, `python`, or `none` (default). `build_commands` overrides it |
| `depends_on` |  | Repositories used to run or build this one. Determines build order. Cycles are errors |
| `provides` / `requires` |  | Interface versions compared by `status` |
| `upstream_url`, `upstream_branch` |  | Upstream of a fork, fetched by `sync --fetch-upstream` |
| `role`, `status`, `standard`, `compat_simulators`, `smoke_enabled` |  | Descriptions and attributes used from Phase 2. `status` is the project's stage |

Keys outside this table are errors, which catches misspellings.

### 9.2 manifest.lock.json

| Field | Unverified baseline (current) | Verified Known Good (Phase 2) |
|---|---|---|
| Command | `lock --baseline --suite-version <ver>` | `lock --verified-run <run_id> --suite-version <ver>` |
| `baseline` | `true` | `false` |
| `verified_by_run` | `null` | ID of the successful post-merge Run |
| `verified_platforms` | `[]` | Platforms that passed integration verification |
| `repos` | SHAs from the base clones and tags for tag-pinned repositories | Verified revisions in the same format |

Suite `2027.01.0` is an unverified baseline covering 21 of the 23 managed repositories. kirimasim-riscv-soc and kirimasim-lec were added on 2027-01-02 and have no recorded revision, so use `sync --locked --ref kirimasim-riscv-soc=origin/main --ref kirimasim-lec=origin/main` until the next baseline. [Current lock](manifest.lock.json) · [Recording a new baseline](docs/roadmap.en.md#recording-a-new-baseline)

The example below shows a Phase 2 verified lock. `repos` contains every repository in the manifest and is shortened to four entries here.

```json
{
  "schema_version": 1,
  "suite_version": "2026.12.0",
  "locked_at": "2026-12-09T12:00:00+09:00",
  "baseline": false,
  "verified_by_run": "20261209-post-merge",
  "verified_platforms": ["darwin-arm64", "linux-x86_64"],
  "repos": {
    "slang": {"tag": "kirimasim-93c005b9-5", "commit": "<40-char-sha>"},
    "kirimasim": {"commit": "<40-char-sha>"},
    "kirimaspice": {"commit": "<40-char-sha>"},
    "kirimasim-ams": {"commit": "<40-char-sha>"}
  }
}
```

### 9.3 nodes.toml

When present, `nodes.local.toml` replaces the entire public configuration. On a local node, `workspace_root` may be an absolute path or start with `~/`. For SSH, specify an absolute path on the remote host. Keep machine-specific configuration private.

```toml
[meta]
schema_version = 2
default_git_exchange_remote = "origin"

[nodes.mac-main]
os = "darwin"
arch = "arm64"
transport = "local"
workspace_root = "~/kirima-workspaces"   # Keep outside all Git repositories
available_backends = ["claude", "codex", "opencode", "antigravity"]
antigravity_implement_mode = "accept-edits"       # "accept-edits" | "auto" (auto requires a successful doctor check)
capabilities = ["macos", "clang", "python", "orchestrator"]
max_concurrency = 2

[nodes.linux-build01]
os = "linux"
arch = "x86_64"
transport = "ssh"
ssh_host = "linux-build01"
workspace_root = "/home/dev/kirima-workspaces"
env_path = "/home/dev/.local/bin:/home/dev/.npm-global/bin:/usr/local/bin:/usr/bin:/bin"
available_backends = ["claude", "codex", "opencode", "antigravity"]
antigravity_implement_mode = "accept-edits"
capabilities = ["linux", "gcc", "clang", "iverilog", "spice", "docker", "heavy-regress", "bench"]
max_concurrency = 4
```

### 9.4 agents/config.toml

```toml
[defaults]
orchestrator_backend = "claude"
implement_backend = "codex"
review_backend = "claude"            # Review with a different backend from implementation
docs_review_backend = "claude"       # Planned to switch to antigravity in Phase 3
artifact_sync = "git-branch"         # "git-branch" | "patch-relay"

[limits]
review_agent_timeout_sec = 900
implement_agent_timeout_sec = 2700
acceptance_timeout_sec = 1800
max_attempts = 2                     # Attempts per task, including the first, for timeout and transport or authentication errors
max_auto_fix_rounds = 2              # Repair rounds per Run
run_token_budget = 5000000           # Total token limit per Run
claude_max_budget_usd = 5.0          # Estimated --max-budget-usd per Claude task

[security]
# Remove these variables when launching an agent
strip_env = ["SSH_AUTH_SOCK", "GH_TOKEN", "GITHUB_TOKEN", "GIT_ASKPASS", "SSH_ASKPASS"]
# Remove API keys for other backends
strip_other_backend_keys = true
# Default protected paths, always added to Task Packet forbidden_paths
default_forbidden_paths = [
  ".github/", ".claude/", ".codex/", ".agents/",
  ".mcp.json", "opencode.json", "AGENTS.md", "CLAUDE.md", "GEMINI.md",
]

[backends.claude.env]
CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC = "1"
ENABLE_CLAUDEAI_MCP_SERVERS = "false"   # Do not load claude.ai connectors (MCP)

[backends.opencode.env]
OPENCODE_DISABLE_AUTOUPDATE = "true"

[backends.antigravity]
output_format = "json"
print_timeout_margin_sec = 60        # Leave this margin before the worker timeout
soft_deny_stderr_patterns = []       # Store stderr denial patterns verified on the node

[backends.antigravity.env]
AGY_CLI_DISABLE_AUTO_UPDATE = "true"

[repos.kirimasim]
implement_requires = ["linux", "clang"]
review_requires = ["macos"]

[repos.kirimasim-ams]
implement_requires = ["linux", "iverilog"]
cross_os_verify = [["linux", "iverilog"], ["macos", "clang"]]

[repos.kirimaspice]
implement_requires = ["linux", "gcc"]

[repos.kirimasim-fmi]
implement_requires = ["python"]

[repos.kirimasim-formal]
implement_requires = ["linux"]

[repos.kirimasim-formal-native]
implement_requires = ["linux", "gcc"]

[repos.lsi-verification-handbook]
implement_backend = "claude"
```

### 9.5 tracking/slang-patches.toml

```toml
[[patch]]
id = "SLANG-93c005b9-01"             # SLANG-<upstream-short-sha>-<number in the kirimasim ledger>
commit = "<40-char-sha>"
summary = "Fix AST handling for ..."
files = ["source/ast/..."]           # Filled by check-slang-upstream.py
upstream_pr = "https://github.com/MikePopoloski/slang/pull/xxxx"
status = "pr-open"                   # local-only | pr-open | merged-upstream | dropped
upstream_commit = ""                 # Fill after confirming upstream integration
added_at = "2026-10-01"
notes = "Remove this patch after confirming upstream integration"
```

### 9.6 Task Packet

Store one TOML file at `runs/<run_id>/tasks/<task_id>.toml`.

```toml
[task]
run_id = "20261209-ams-sync"
task_id = "T02-kirimasim-ams"
target_repo = "kirimasim-ams"
base_ref = "main"
work_branch = "agent/20261209-ams-sync/T02-kirimasim-ams"
depends_on_tasks = ["T01-kirimaspice"]
artifact_sync = "git-branch"         # "git-branch" | "patch-relay"

[placement]
node = "auto"                        # "auto" or an explicit node name
requires = ["linux", "iverilog"]
exclusive = false                    # Reserve the node for this task when true

[executor]
backend = "codex"                    # "claude" | "codex" | "opencode" | "antigravity" | "none"
model = "default"
mode = "implement"                   # "implement" | "review" | "docs-check" | "verify"
permission = "edit-worktree"         # "edit-worktree" | "read-only" (review and docs-check require read-only)
agent_timeout_sec = 2700
max_attempts = 2

[objective]
summary = "Update the VPI bridge for the new kirimaspice C API and check Icarus Verilog compatibility"
contract_doc = "runs/20261209-ams-sync/contract.md"
contract_sha256 = "<64-char-hex>"

[workspace]
# Dependency sources. Omitted repositories use the SHAs in manifest.lock.json
dependency_overrides = { kirimaspice = "task:T01-kirimaspice" }
network = false                      # worker_exec prepares dependencies before launching the agent

[constraints]
# worker_exec enforces these constraints
allowed_paths = ["src/", "include/", "tests/", "README.md"]
forbidden_paths = []                 # Always add default_forbidden_paths from config.toml

[guidance]
# Pass these notes in the prompt. Use smoke tests to check behavior
notes = [
  "Preserve Icarus Verilog compatibility, checked by the ams_iverilog smoke test",
  "Limit C API changes to the scope defined by contract.md",
]

[acceptance]
timeout_sec = 1800
required_commands = [
  "cmake -B ${BUILD_DIR} -S . -DCMAKE_PREFIX_PATH=${DEPS_PREFIX}",
  "cmake --build ${BUILD_DIR}",
  "ctest --test-dir ${BUILD_DIR} --output-on-failure",
]
```

- `backend = "none"` is reserved for `mode = "verify"`. The worker prepares dependencies and runs acceptance commands for the build and smoke tests without starting an agent.
- For acceptance commands, expand placeholders and split with `shlex.split`. Execute directly without a shell, which excludes shell pipes and redirections.
- Codex enforces `network = false` through its sandbox. Other backends use tool permissions on a best-effort basis.

### 9.7 Placeholders

| Name | Expanded value |
|---|---|
| `${WORKTREE}` | `<workspace_root>/worktrees/<repo>/<run_id>/<task_id>` |
| `${BUILD_DIR}` | `build/<os>-<arch>` relative to the worktree |
| `${DEPS_PREFIX}` | `<workspace_root>/prefix/<run_id>/<task_id>/<os>-<arch>` |
| `${PLATFORM}` | `<os>-<arch>`, for example `linux-x86_64` |
| `${RUN_ID}` / `${TASK_ID}` | Task Packet values |

### 9.8 Result Report

Store the JSON result at `runs/<run_id>/reports/<task_id>.json`.

```json
{
  "schema_version": 2,
  "run_id": "20261209-ams-sync",
  "task_id": "T02-kirimasim-ams",
  "repo": "kirimasim-ams",
  "node": "linux-build01",
  "platform": "linux-x86_64",
  "attempt": 1,
  "status": "succeeded",
  "exit_code": 0,
  "agent": {
    "backend": "codex",
    "cli_version": "<version>",
    "model": "default",
    "outcome": "completed",
    "raw_status": null,
    "denied_count": 0,
    "denied_details": [],
    "duration_seconds": 812.4,
    "usage": {"input_tokens": 0, "output_tokens": 0, "cost_usd": null}
  },
  "contract_sha256": "<64-char-hex>",
  "branch": "agent/20261209-ams-sync/T02-kirimasim-ams",
  "base_commit": "<40-char-sha>",
  "head_commit": "<40-char-sha>",
  "changed_files": ["src/spice_bridge.cpp", "tests/test_sync.sv"],
  "guardrails": {
    "allowed_paths_ok": true,
    "forbidden_paths_ok": true,
    "case_collision_ok": true,
    "read_only_ok": null,
    "contract_unchanged_ok": true
  },
  "checks": [
    {"cmd": "cmake --build build/linux-x86_64", "exit_code": 0, "duration_seconds": 95.2},
    {"cmd": "ctest --test-dir build/linux-x86_64 --output-on-failure", "exit_code": 0, "duration_seconds": 41.7}
  ],
  "interface_changes": [
    "Adopted the kirimaspice C API v2 step function from contract item C-1 while preserving public VPI behavior"
  ],
  "open_issues": [],
  "notes_for_parent": "ctest passed on linux-build01. Check Icarus compatibility with ams_iverilog during integration"
}
```

Use the terminal state names from 3.4 for `status`: `succeeded`, `failed`, `rejected`, `timed_out`, `infra_error`, `cancelled`, or `escalated`.

### 9.9 Contract contents and approval record

Include these items in `contract.md`.

- Contract ID, target Run, and participating repositories.
- For each changed interface, the kind (C API, VPI, CLI, or file format), behavior before and after, and whether the change is backward-compatible or breaking.
- Interface version changes, such as kirimaspice `capi` moving from 1 to 2.
- Error behavior, compatibility smoke tests, and work outside the contract's scope.

Because edits to the contract change its hash, record approvals separately. `dispatch.py approve <run_id>` writes `runs/<run_id>/approval.json` in this format.

```json
{
  "run_id": "20261209-ams-sync",
  "contract_sha256": "<64-char-hex>",
  "approved_by": "<git user.name>",
  "approved_at": "2026-12-09T12:30:00+09:00"
}
```

## 10. CLI reference

### 10.1 Management CLI

Use `scripts/meta.py` for the following operations.

| Command | Current behavior | Main options |
|---|---|---|
| `meta.py doctor` | Check local and configured SSH nodes | `--node <name>`, `--json` |
| `meta.py sync` | Clone, fetch, and check out local base clones | `--locked` or `--latest`, `--node <name>`, `--repo <name>`, `--ref REPO=REF`, `--fetch-upstream` |
| `meta.py build` | Build locally in dependency order. When `--repo` selects a subset, sort the selected repositories by dependency | `--node <name>`, `--repo <name>`, `--jobs <n>`, `--dry-run`, `--keep-going` |
| `meta.py status` | Compare lock SHAs, HEADs, local remote-tracking refs, and declared interfaces. `--fetch` refreshes tracking refs before reporting | `--node <name>`, `--fetch`, `--json` |
| `meta.py pins` | Warn about differences between pins and the lock (2.3). Exit with 0 for differences alone and 10 if a required file cannot be read or parsed | `--node <name>`, `--repo <name>`, `--json` |
| `meta.py lock` | With human confirmation in a terminal, record an unverified baseline and show how to create the branch and PR | `--baseline`, `--suite-version <ver>`, `--node <name>` |

| Planned for Phase 2 | Behavior | Main options |
|---|---|---|
| `meta.py verify` | Build and run interface smoke tests for candidate revisions on all required platforms | `--latest` / `--from-run <run_id>` |
| `meta.py build --smoke` | Run interface smoke tests with the build | `--smoke` |
| `meta.py lock --verified-run` | After interactive confirmation, record verified SHAs and create a `lock/<suite_version>` branch and PR | `--verified-run <run_id>`, `--suite-version <ver>` |
| `meta.py cleanup <run_id>` | Remove the Run's worktrees, prefixes, and `agent/<run_id>/*` branches from all nodes | `--remote`, `--dry-run` |

### 10.2 Orchestration CLI

| Current command | Behavior |
|---|---|
| `dispatch.py approve <run_id>` | Show the contract hash and record approval after a person enters the first eight characters in a terminal (9.9) |
| `dispatch.py run <run_id>` | Read Task Packets from `runs/<run_id>/tasks/*.toml`, check approvals for tasks with contracts, resolve the DAG, run locally, and aggregate reports |
| `dispatch.py review --since REF` | Collect evidence and generate packets according to `--kind code`, `docs`, or `all`, and the selection in `--repo`. A dry run stops after generating materials. A full run dispatches tasks and aggregates results |
| `worker_exec.py --packet <path> --report <path>` | Create a dedicated worktree, inspect settings, run Claude Code or Codex CLI in read-only mode, normalize the result, check HEAD and changed files, and write a Result Report |

Use `--claude-bin` or `--codex-bin` with `dispatch.py run` / `review` or `worker_exec.py` to select the CLI path. A person reviews what may go to the external service before a full review or documentation-check run.

For Phase 2 implementation tasks, the planned worker order is:

1. Create the worktree.
2. Prepare dependencies using `dependency_overrides` and check agent settings (5.6).
3. Start the adapter when the backend uses an agent.
4. Normalize the result and perform post-run guardrail checks.
5. Run the acceptance commands.
6. Commit and synchronize through git-branch or patch-relay.
7. Write the Result Report.

### 10.3 Exit codes

| Code | Meaning | Automated response |
|---|---|---|
| 0 | Success | Move on to the next task |
| 10 | Build or acceptance test failed | Report to the parent to decide whether to issue a repair task |
| 20 | Guardrail violation, including changes outside allowed paths, a read-only violation, a case collision, a denied operation, or a contract mismatch | Escalate to a person |
| 30 | Timeout or interruption | Retry up to `max_attempts` |
| 40 | Node communication or authentication error | Retry up to `max_attempts`, possibly on another node |
| 50 | Internal error, including unexpected worker exceptions and invalid Task Packets | Stop and escalate to a person |

Reserve 1 and 2 for Python's uncaught exceptions and argparse errors and classify both as 50. The worker catches exceptions at the top level and writes a Result Report before exiting. Use its `status` as the record of the outcome and the exit code as supporting information. Map an agent CLI's SIGTERM exit, such as 143 for Claude Code, to 30.

## 11. Recurring operations and automation

[AI policy CI](.github/workflows/ai-policy.yml) checks both policy files, including the commercial EDA tool rules and links, on pushes to `main` and on pull requests. It checks declared trailers on commits in the event range and cannot determine undisclosed AI use, execution history or the origin of results. See the [local checks](docs/ai-policy.en.md).

GitHub Actions runs unit tests, checks the AI policy and [updates the repository status table](docs/usage.en.md#repository-status-table). The remaining workflows are planned. Use the local review procedure for recurring reviews today. [Review procedure](docs/usage.en.md#running-periodic-reviews)

| Frequency | Trigger | Location | Work | Output or action |
|---|---|---|---|---|
| Each PR and push to main | `pull_request` / `push` | GitHub-hosted Linux and macOS runners | `tests/unit` | Unit test results |
| Each PR and push to main | `pull_request` / `push` | GitHub-hosted Linux runner | `scripts/check_ai_policy.py --shared` with the event SHAs | Policy link and trailer checks |
| Every six hours or manually | `schedule` / `workflow_dispatch` | GitHub-hosted Linux runner | Read the tracked branches and public metadata, including open issues and the subset labeled `bug` | Commit and push only changed READMEs to kirima-meta main. Keep the baseline unchanged |
| Each relevant PR | Change to `manifest.toml` or `manifest.lock.json` | GitHub Actions on GitHub-hosted Linux and macOS runners | Locked build and interface smoke tests | Merge after all checks pass |
| Weekly | cron | GitHub Actions | Integration build, smoke tests, and handbook verification at the latest tracked revisions | Open an issue on failure |
| Weekly | cron | GitHub Actions | Check upstream slang tags and differences, and use `git cherry` for patch matches | Update the fork tracking issue when changes are found |
| Biweekly | Weekly cron and an ISO week-number check | GitHub Actions opens an issue, followed by local `dispatch.py review` | Periodic code review | Consolidated findings and potential repair tasks |
| Monthly | Monthly cron | GitHub Actions opens an issue, followed by local `dispatch.py review` | Periodic documentation review | Updated diagrams and README, published record under `reviews/logs/` |
| Monthly | Manual | Dedicated local measurement node | Aggregate conformance and performance trends | Update `tracking/metrics/` and alert on regressions |
| Each milestone | Manual | Local and GitHub Actions | Post-merge verification, lock, and suite tag | Verified revision snapshot |

- Schedule `schedule-review.yml` weekly and use ISO week parity to implement a biweekly schedule. Also provide `workflow_dispatch` for manual runs.
- Public repository schedules can be disabled after 60 days of inactivity. Maintain activity through updates to the lock or `reviews/logs/` and check scheduled workflow status monthly.
- Run distributed execution from the local environment. Keep GitHub Actions on hosted runners so a fork PR cannot execute commands on a personal self-hosted runner.

## 12. Phased roadmap

![Work and exit criteria for Phases 1, 2a, 2b, 2c and 3, with Phase 1 in progress](docs/diagrams/roadmap.en.svg)

| Feature | Status |
|---|---|
| Inventory of 23 repositories, local sync and build, baseline | Available. Suite `2027.01.0` records 21 revisions. kirimasim-riscv-soc and kirimasim-lec will join the next baseline. Doctor can also send a probe to SSH nodes. |
| Claude Code `review` / `docs-check` | Available through local transport |
| Codex CLI `review` / `docs-check` | Early Phase 2c feature. Tested end to end with local transport and a fixture CLI |
| Version pin check, unit test CI, Linux environment | Early Phase 2a implementation in `meta.py pins`, [unit.yml](.github/workflows/unit.yml) and [Dockerfile](env/Dockerfile) |
| The `regress_min` core smoke test | [Available standalone](docs/usage.en.md#minimal-regression) |
| Remaining core integration smoke tests, verified lock, Locked CI | Phase 2a rollout |
| Smoke tests for formal, coverage, UVM, and verification environments, weekly CI | Phase 2b rollout |
| SSH task execution, `implement`, OpenCode | Phase 2c rollout |
| Antigravity, patch-relay, quality and performance aggregation, FMI integration | Phase 3 rollout |

The roadmap page covers the order of work, prerequisites, and the steps to take after a merge. [Roadmap](docs/roadmap.en.md)

### Phase 1: Inventory, diagnostics, and local read-only reviews

- The [shared AI policy 1.1 and commit checks](docs/ai-policy.en.md) in A2 are in place in kirima-meta and all 23 tracked projects.
- Initialize kirima-meta with its README, specification, agent rules, manifest, node and agent settings, and slang patch register.
- Provide `meta.py doctor`, `sync`, `status`, `build`, and `lock --baseline`.
- Provide `collect-diff.py` and evidence collection.
- Run Claude Code `review` and `docs-check` through the local dispatcher and worker.
- Configure GitHub rulesets (7.3).
- Extend the managed set and record a baseline of every repository.
- The exit criterion is one read-only review of all managed repositories on `mac-main`, with an approved record under `reviews/logs/`.

### Phase 2a: Core integration verification

- Add `env/Dockerfile` and the core smoke tests `ams_kirimasim`, `ams_iverilog`, `regress_min`, and `handbook_all`.
- Add `meta.py pins`, `verify`, `cleanup`, and `lock --verified-run`. Record in the lock which smoke tests passed.
- Check the C API version.
- Run the kirima-meta unit tests and Locked verification in CI.
- The exit criterion is one verified lock that passed the core smoke tests.

### Phase 2b: Extension to the added areas

- Add `formal_min`, `unr_min`, `uvm_min`, `template_smoke`, and `vscode_check` with the tools they need.
- Add weekly CI for Bleeding-edge and upstream slang.
- The exit criterion is a verified lock that covers all 23 repositories.

### Phase 2c: Coordinated implementation

- Add SSH transport, Codex `implement`, and an OpenCode adapter. Read-only Codex support was implemented early.
- Stabilize implementation in a single repository before enabling cross-repository DAG execution, git-branch synchronization, and automatic repair loops.
- Review the instructions and constraints in `AGENTS.md` and open recurring review issues.
- The exit criterion is a complete two-stage kirimaspice → kirimasim-ams Run from implementation and smoke tests through PRs, post-merge verification, and lock.

### Phase 3: Antigravity, quality trends, and FMI

- Add the antigravity adapter after on-node validation in 5.4 and switch `docs_review_backend` as planned.
- Add patch-relay mode.
- Aggregate standards conformance and performance and alert on regressions using 4.5.
- Enable `fmi_min` for kirimasim-fmi M5 and establish the cross-repository ADR process.
- The exit criterion is a monthly aggregation that detects regressions without false alerts and one successful documentation review with Antigravity.

## 13. External CLI verification record

This table records the checks against official documentation as of 2026-12-09. Verify on-node items during the relevant rollout phase.

| Item | Status | Source |
|---|---|---|
| agy `-p`, `--output-format json`, and `--print-timeout` (default 0 for unlimited) | Confirmed | [Headless mode](https://antigravity.google/docs/cli/headless/), [CLI commands](https://antigravity.google/docs/cli/reference/) |
| agy JSON `status` values `SUCCESS`, `ERROR`, `CANCELED`, `INTERRUPTED`, `INVALID`, `WAITING`, and `RUNNING`, and JSON `usage` | Confirmed | Headless mode |
| agy `denied_actions` and `finished_reason` | Undocumented. Removed from the 1.1 design | Headless mode |
| agy soft-deny with exit code 0 and stderr notice | Confirmed | Headless mode |
| agy soft-deny stderr format | Verify on the node | — |
| agy exit code when `--print-timeout` expires | Verify on the node | Headless mode |
| agy `--mode auto` requires sandboxing and excludes business and enterprise accounts. Unavailable sandboxes can cause `--sandbox` to be ignored | Confirmed | CLI commands |
| agy working-directory flag | Only `--add-dir` is documented | CLI commands |
| `AGY_CLI_DISABLE_AUTO_UPDATE` | Confirmed | [Troubleshooting](https://antigravity.google/docs/cli/troubleshooting) |
| Antigravity `AGENTS.md` and parent folder rules | Confirmed | [Rules](https://antigravity.google/docs/rules/) |
| AppArmor on Ubuntu 24.04 preventing agy auto mode | Check with doctor on the node | — |
| Codex sandbox modes `read-only`, `workspace-write`, and `danger-full-access` | Confirmed | [Agent approvals and security](https://developers.openai.com/codex/agent-approvals-security) |
| Codex `workspace-write` keeps `.git` read-only and disables network access by default | Confirmed | Agent approvals and security |
| Codex `exec --json`, JSONL, `turn.completed` usage, and `turn.failed` | Confirmed | [Non-interactive mode](https://developers.openai.com/codex/noninteractive) |
| Codex automatic update controls | Version pinning pending verification | — |
| OpenCode `run` flags `--dir`, `--agent`, `--format json`, `--attach`, and `--auto` | Confirmed | [CLI](https://opencode.ai/docs/en/cli) |
| `OPENCODE_DISABLE_AUTOUPDATE` and `OPENCODE_PERMISSION` | Confirmed | OpenCode CLI |
| OpenCode JSON event format and unattended handling of `ask` | Verify on the node | — |
| Claude Code `--permission-mode`, `--tools`, `--allowedTools`, `--disallowedTools`, and `--max-budget-usd` | Confirmed | [CLI reference](https://code.claude.com/docs/en/cli-reference), [Permission modes](https://code.claude.com/docs/en/permission-modes) |
| Claude Code `-p` JSON `total_cost_usd` and `permission_denials`, and project `.claude/settings.json` hooks that run before trust | Confirmed | [Run programmatically](https://code.claude.com/docs/en/headless) |
| Claude Code `--restricted` (loads only managed settings and `--settings`, v2.1.248 or later), `--strict-mcp-config`, `--no-session-persistence` (print mode only), and `--add-dir` (does not load `CLAUDE.md` from added directories by default) | Confirmed (2026-12-13) | [CLI reference](https://code.claude.com/docs/en/cli-reference), [Environment variables](https://code.claude.com/docs/en/env-vars) |
| Claude Code `--output-format stream-json --verbose` (JSONL, with tools, MCP servers, and plugins in `system/init`) | Confirmed (2026-12-13) | [Run programmatically](https://code.claude.com/docs/en/headless) |
| Disabling claude.ai connectors with `ENABLE_CLAUDEAI_MCP_SERVERS=false` | Confirmed (2026-12-13) | [Environment variables](https://code.claude.com/docs/en/env-vars), [MCP](https://code.claude.com/docs/en/mcp) |
| `--output-format json` printing an array of messages when the `verbose` setting is on | Not documented (observed with v2.1.346 on 2026-12-13) | — |
| Whether `--strict-mcp-config` also removes claude.ai connectors | Not documented (use `ENABLE_CLAUDEAI_MCP_SERVERS=false` as well and check `system/init`) | — |
| Claude Code `CLAUDE.md` and `AGENTS.md` loading, parent directories, and direct `AGENTS.md` support from v2.1.277 | Confirmed | [Memory](https://code.claude.com/docs/en/memory) |
| Claude Code automatic update control via `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` | Confirmed | [Environment variables](https://code.claude.com/docs/en/env-vars) |

## 14. Open decisions

- Decide whether the kirimaspice C API uses major-only or major-and-minor versions and whether to add a version macro or function. `transient.h` has neither on 2026-12-24.
- Decide whether kirimasim and kirimasim-formal-native should pin the same slang version (2.3).
- Choose the required platforms for the 23 repositories and whether they may differ by repository.
- Decide whether CI downloads Accellera UVM for `uvm_min` or uses a local copy.
- Decide whether to dedicate a measurement node or reserve `linux-build01` during benchmarks.
- Choose a local LLM or other provider for OpenCode.
- Decide whether contract approvals should also be recorded on GitHub, for example in an issue comment, alongside local `approval.json`.
