# Using kirima-meta

[README](../README.md) · [Managed repositories](repositories.en.md) · [Roadmap](roadmap.en.md) · [History](history.en.md) · [日本語](usage.md)

Run the commands from the root of kirima-meta unless indicated otherwise. Check your configuration and workspace location before syncing the managed repositories.

## Requirements

- Python 3.12 or later and its standard library for the management CLI. See [Tests](#tests) for integration dependencies.
- Git
- CMake when building a repository with `build = "cmake"`
- Claude Code or Codex CLI when running a read-only review

## Getting started

1. To customize the environment, copy `nodes.toml` to `nodes.local.toml` and configure `workspace_root`, the platform, and the installed `available_backends`. The local file replaces the entire public configuration and Git ignores it. Put `workspace_root` outside all Git repositories. Choose a location with no `AGENTS.md`, `CLAUDE.md` or `CLAUDE.local.md` in parent directories. For SSH diagnostics, use an absolute path on the remote node.

   ```bash
   cp -n nodes.toml nodes.local.toml
   ```

   You can use the default `mac-main` configuration directly.

2. Check the nodes.

   ```bash
   python3 scripts/meta.py doctor
   ```

3. A person synchronizes the base clones. Suite `2027.01.0` records 21 of the 23 repositories. Running `--locked` alone fails for kirimasim-riscv-soc and kirimasim-lec, which have no recorded revision. The example below checks out the 21 recorded revisions and fetches the latest `main` for these two. Drop `--ref` once a baseline includes both.

   ```bash
   python3 scripts/meta.py sync --locked --ref kirimasim-riscv-soc=origin/main --ref kirimasim-lec=origin/main
   ```

   Choose `--latest` to examine the latest tracked branches. This example selects the tag in the current lock for slang.

   ```bash
   python3 scripts/meta.py sync --latest --ref slang=kirimasim-93c005b9-15
   ```

4. Compare the current HEADs, the lock, and the locally available remote-tracking refs. The interface check compares the manifest's `provides` and `requires` declarations.

   ```bash
   python3 scripts/meta.py status
   ```

5. Preview the build commands before starting the build. The build order and the build kind of each repository are listed separately. [Dependencies and build order](repositories.en.md#dependencies-and-build-order)

   ```bash
   python3 scripts/meta.py build --dry-run
   python3 scripts/meta.py build
   ```

6. To record a new baseline, a person follows the [baseline procedure](roadmap.en.md#recording-a-new-baseline) in an interactive terminal. The CLI prints an example PR workflow. For ordinary changes to kirima-meta, [direct pushes to main](../AGENTS.md#実行してよいこと) are also supported.

## Check dependency pins

```bash
python3 scripts/meta.py pins
python3 scripts/meta.py pins --repo kirimasim-ams --json
```

Use `--repo` once per project that declares a pin. The command reads the [listed files](repositories.en.md#versions-pinned-by-each-repository) at HEAD in local base clones, excluding uncommitted changes. It resolves tags locally without fetching or modifying repositories.

Each entry shows a match (`match`), a different revision (`different`), a tracked main branch (`floating`), a missing lock entry (`no-lock`), or a tag unavailable locally (`unresolved`). Differences and unavailable comparisons are warnings. Integration tests determine compatibility. When a required file cannot be read or parsed, the command keeps the other results and exits with code 10. JSON output includes `pins`, `errors`, the node name and the suite version.

## Repository status table

[Repository status](../.github/workflows/update-repository-status.yml) is scheduled for 00:17, 06:17, 12:17 and 18:17 UTC daily. To run it manually, select `main` on the [Actions page](https://github.com/kurochan001/kirima-meta/actions/workflows/update-repository-status.yml). A single snapshot updates both READMEs between `repository-status:start` and `repository-status:end`. Only changes to the two READMEs are committed and pushed. The timestamp records the last change to the table.

- The [manifest](../manifest.toml) identifies the public projects and branches to track. Each row shows the head commit and its commit date, along with the latest GitHub release.
- Open counts open issues across the repository. Bugs counts the subset labeled `bug`. Both exclude pull requests and closed issues. Reports without the label count only toward Open. Totals exclude projects with Issues disabled.
- Each workflow contributes its latest push run for the tracked branch and SHA. The policy check is summarized in one line above the table. It names only repositories that did not pass, each with its result and a link to the run, or "No check" when there is no run. For multiple other workflows the link prioritizes failures, interruptions and pending runs. A failed run with cancellations and no failed jobs is shown as stopped.
- Nightly considers only `nightly.yml`. It shows the result and date (UTC) of the latest scheduled run on the tracked branch. That run used the commit current at the time, which may differ from the latest SHA. Without `nightly.yml` the cell shows a dash. A nightly run whose conditions are not met is shown as skipped. Other daily, weekly and maintenance schedules are not included.
- The baseline column counts commits ahead of the [lock](../manifest.lock.json). Commits unique to the baseline appear as a negative count. Repositories missing from the baseline show Unpinned. The workflow leaves the baseline unchanged and does not verify compatibility.
- When a lookup fails, the row shows ⚠️ with its previous values or `?` on the first run. Totals exclude these rows. If all lookups fail, the workflow reports an error and preserves both READMEs. It writes only to kirima-meta.

To refresh locally, run `python3 scripts/update_repository_status.py` with Python 3.12 or later and an authenticated GitHub CLI. The script updates both READMEs. Only the workflow commits and pushes.

## Running periodic reviews

![A local read-only review starts with evidence from base clones, runs after human permission, and produces reports for human review](diagrams/review-flow.en.svg)

Use the [code](../reviews/code-checklist.en.md) and [documentation](../reviews/docs-checklist.en.md) checklists. The [first full review](roadmap.en.md#first-full-review) has six rounds. This example selects one repository.

1. Generate evidence and Task Packets with a dry run. Pass a tag, branch, SHA, or date to `--since`. The default is to review all repositories. Repeat `--repo` to select several repositories.

   ```bash
   python3 scripts/dispatch.py review --repo kirimasim --since v0.7.5 --kind all --dry-run
   ```

2. Inspect `evidence/` and `tasks/` in the displayed `runs/<run_id>/` folder. A person confirms that the target source and evidence can be shared with the external service. After receiving permission to execute, run the reviewed Task Packets using the Run ID shown by the dry run.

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

Check the [security guidance](../SECURITY.en.md) and use subscription sign-in. If sign-in fails or the subscription reaches its limit, do not switch to metered billing automatically.

## Tests

[Unit test CI](../.github/workflows/unit.yml) runs on PRs and pushes to `main` with Python 3.12 on Linux and 3.14 on macOS. Run the same tests locally with the following command.

```bash
python3 -m unittest discover -s tests/unit
```

Build the [Linux environment](../env/Dockerfile) with `docker build -t kirima-meta:phase2a - < env/Dockerfile`. The build compiles a small design with Icarus Verilog 13.0 and checks the output of `vvp`. Fetching the managed repositories and running integration tests are separate steps.

### Minimal regression

[regress_min](../tests/smoke/regress_min/run.py) uses the handbook registry and the plan generator from kirimasim-regress. Use test copies of both repositories, Icarus Verilog (`iverilog` and `vvp`), and a Python environment with the openpyxl dependency of kirimasim-regress (at least 3.1.5 and below 3.2). Run the test in an isolated environment without credentials because it executes code from both repositories.

To include the Python dependencies for regression, build with `docker build --target regress -t kirima-meta:regress - < env/Dockerfile`. For the full Icarus selection, use `--target handbook`. This puts the Icarus 14.0 development revision recorded by the handbook (`ca6b8d37`) first on PATH. Both targets require separate copies of the repositories being tested.

```bash
python3 tests/smoke/regress_min/run.py --regress ./kirimasim-regress --handbook ./lsi-verification-handbook
```

The default runs the first test in the generated Icarus plan. It checks the test name, verdict, and presence of a workbook and sheet in the Excel report. Plans and results stay in `runs/regress-min-*/`. Use `--all-icarus` to run the full Icarus selection. The broader `handbook_all` smoke test is still planned.

## Commands

### Management CLI

Run these subcommands with `python3 scripts/meta.py`.

| Command | Behavior |
|---|---|
| `doctor [--node N] [--json]` | Check Python, Git, CMake, agent CLIs, workspace placement, and disk space. Save results under `runs/doctor/`. Send a diagnostic probe to SSH nodes |
| `sync (--locked \| --latest) [--repo R] [--ref R=REF] [--fetch-upstream]` | Clone or fetch base clones under `<workspace_root>/repos/<repo>` and check out each selected SHA. Leave dirty clones in place |
| `status [--fetch] [--json]` | Compare the lock, HEAD, local remote-tracking refs, and interface declarations. `--fetch` refreshes tracking refs from `origin`. On fetch failure, show the local information and return a nonzero exit code |
| `pins [--repo R] [--json]` | Compare dependencies declared at HEAD in local base clones with the lock. [Reading the output](#check-dependency-pins) |
| `build [--repo R] [--jobs N] [--dry-run] [--keep-going]` | Build in dependency order. The output directory is `<workspace_root>/build/<os>-<arch>/<repo>` |
| `lock --baseline --suite-version V` | Record the current HEADs as an unverified baseline in `manifest.lock.json` after interactive confirmation. Rejects writes over a verified lock |

### Reviews and task execution

The orchestrator runs `review` and `docs-check` locally with Claude Code or Codex CLI. Use `--claude-bin` or `--codex-bin` with `worker_exec.py` or `dispatch.py run` / `review` to select a CLI binary for tests or version pinning.

| Command | Behavior |
|---|---|
| `dispatch.py approve <run_id>` | Display the hash of `runs/<run_id>/contract.md` and record approval after a person enters its first eight characters in a terminal |
| `dispatch.py run <run_id>` | Run `runs/<run_id>/tasks/*.toml` in DAG order and collect the reports and summary |
| `dispatch.py review --since REF [--kind code\|docs\|all] [--repo R] [--dry-run]` | Collect evidence and generate Task Packets for the selected repositories. A full run also performs read-only reviews and collects the results |
| `worker_exec.py --packet P --report R` | Run a task on a node. Called by `dispatch.py` |
| `collect-diff.py --since REF [--repo R] [--out DIR] [--json]` | Collect commits, changed files, TODO / FIXME counts, and broken links from base clones. JSON on stdout is an object for one repository and an array for multiple repositories. With `--out`, write one file per repository |

Exit codes are 0 for success, 10 for a failed check or build, 20 for a policy violation, 30 for interruption, 40 for a node or network error, and 50 for invalid configuration or an unexpected error. [Exit codes](../SPEC.en.md#103-exit-codes)

## Repository layout

[AI policy and local checks](ai-policy.en.md)

| Path | Purpose |
|---|---|
| `SPEC.md` / `SPEC.en.md` | Integration specification in Japanese and English |
| `AGENTS.md` / `CLAUDE.md` | Agent rules. `CLAUDE.md` imports `AGENTS.md` |
| `.claude/settings.json` | Claude Code permissions for protecting operations such as lock, approval, and PR merge |
| `AI_POLICY.md` / `AI_POLICY.ja.md` | Shared policy for AI-assisted changes and reviews |
| `scripts/check_ai_policy.py` / `.github/workflows/ai-policy.yml` | Policy links and commit checks |
| `scripts/update_repository_status.py` / `.github/workflows/update-repository-status.yml` | Update both README status tables |
| `manifest.toml` | Definitions of managed repositories, edited by people |
| `manifest.lock.json` | Baseline SHAs and verification metadata. Currently records an unverified baseline |
| `nodes.toml` | Public node configuration example |
| `nodes.local.toml` | Optional private node configuration, ignored by Git |
| `agents/config.toml` | Agent defaults and security settings |
| `agents/adapters/` | Backend-specific commands and outcome handling for Claude Code and Codex CLI, plus shared interfaces |
| `agents/transports/` | Execution location abstraction. Local transport is available |
| `agents/prompts/` | Prompts for the parent and worker agents |
| `docs/usage.en.md` | Setup, commands, reviews and tests |
| `docs/history.en.md` | Earlier README snapshots and baseline changes |
| `docs/repositories.en.md` | Stages, pinned versions, and file formats of the managed repositories |
| `docs/roadmap.en.md` | Work in each phase, the baseline procedure, and open decisions |
| `docs/ai-verification-review.en.md` | Proposed evaluation of AI-generated tests and diagnoses, including a DDR experiment |
| `docs/diagrams/` | SVGs used by the README, specification, and docs in Japanese and English |
| `reviews/` | Periodic review checklists ([code](../reviews/code-checklist.en.md), [documentation](../reviews/docs-checklist.en.md)) |
| `reviews/logs/` | Review records approved for publication (`YYYY-MM.md`) |
| `reviews/private/` / `runs/` | Draft reviews and run records, ignored by Git |
| `tracking/slang-patches.toml` | Register of slang patches. Its header gives the source tag and date of the snapshot |
| `scripts/meta.py` | Management CLI |
| `scripts/dispatch.py` / `scripts/worker_exec.py` | Orchestrator and node worker |
| `scripts/collect-diff.py` | Evidence collection for changes over a period |
| `scripts/lib/` | Shared manifest, node, configuration, probe, packet, dependency pin, diff, redaction, confirmation, and exit code modules |
| `tests/unit/` | Unit tests and end-to-end tests with fixture repositories |
| `env/Dockerfile` / `tests/smoke/regress_min/` | Linux environment and regression test |
| `.github/workflows/unit.yml` | GitHub Actions unit tests |
