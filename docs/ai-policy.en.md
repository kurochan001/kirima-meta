# Adopting the shared AI policy

[Shared policy](../AI_POLICY.md) · [Inventory](repositories.en.md) · [Roadmap](roadmap.en.md) · [日本語](ai-policy.md)

## Adoption and updates

kirima-meta and the tracked branches of all 23 projects use shared policy 1.1. Project rules and upstream contribution terms still apply. The table below links to each adoption commit and policy check. [Initial survey](https://github.com/kurochan001/kirima-meta/blob/722aeac865e7f83631daa34009bceb8732f32094/docs/ai-policy.en.md) · [Rollout and project CI](https://github.com/kurochan001/kirima-meta/issues/22)

1. Compare the local rules and upstream contribution terms with the [shared policy](../AI_POLICY.md). Resolve conflicts with the maintainer. Wait for the shared documents to be available on the referenced branch before publishing links.
2. Add `AI_POLICY.md` and `AI_POLICY.ja.md` in the project root. State the shared version, link the corresponding language and the other translation, and describe project-specific rules. Link existing policy documents in place. When the shared version changes, review the changes before updating the declared version.
3. Disclose AI use and link to the local policy from the README in each available language. Connect agent and contributor instructions. Preserve upstream files in forks and explain local obligations separately.
4. Have a person review the exact changes to agent instructions and CI. Use the project's own integration process. Check the new commit range and run the project's existing tests. Record the adopted revision and CI result when the tracked branch actually contains them.

Maintain a bilingual [tool list](OPEN_SOURCE_TOOLS.md) for each project. Distinguish evidence for expected values from execution, display, build and test uses. Link each use to its conditions and source. Order the README by AI disclosure, language switch, documentation, badges, commercial EDA policy and overview. Use relative links from the policy text in documents and absolute URLs with the tracked branch in issue forms.

## Commercial EDA tools covered by version 1.1

The [shared rules](../AI_POLICY.md#use-of-commercial-simulators-and-other-commercial-eda-tools) extend [kirimasim's development policy](https://github.com/kurochan001/kirimasim/blob/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/docs/spec/AI_POLICY.md#L63) and [posting rules](https://github.com/kurochan001/kirimasim/blob/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/CONTRIBUTING.md) to commercial simulators and other commercial EDA tools used for development, investigation, comparison or verification within this project. They also apply to work without AI. Check each repository as follows.

- State the prohibitions on running, comparing, requesting runs, inspecting internals, reverse engineering and using output in both policies. Keep stricter local rules and upstream contribution terms.
- Explain in the README, contributor and agent guidance and issue forms that third-party results, anonymized excerpts, attachments and links are also excluded. Identify rules specific to fork changes.
- Check the origin of database records, test expectations, benchmarks, fixtures and AI inputs. Exclude results of unknown origin. Follow the [handling procedure](../SECURITY.en.md#handling-output-from-commercial-eda-tools) if such material arrives.
- CI checks the heading and wording of the restrictions in both languages. A person checks the tools used and the origin of evidence. Record the adopted revision and results in [#22](https://github.com/kurochan001/kirima-meta/issues/22).

### Use of commercial simulators and other commercial EDA tools

Commercial software licenses may restrict reverse engineering, use of a product to develop competing products, and publication of comparisons and evaluation results.

To avoid license violations, keep development independent and make verification reproducible, this project prohibits the following activities regardless of the license terms of any individual product.

- Running commercial simulators or other commercial electronic design automation (EDA) tools for the purpose of development, investigation, comparison, or verification within this project
- Comparing behavior, performance or results with those of these products
- Reverse engineering these products or investigating how they work internally
- Asking a third party to perform any of the above activities
- Using or posting output or diagnostics from these products

This prohibition also covers third-party results, anonymized excerpts and summaries. Sharing this material through file attachments or external links is also prohibited.

Base implementation and verification on published standards and specifications, minimal examples you create to reproduce the behavior, analytical solutions, independent reference models and [open-source tools approved by the project](OPEN_SOURCE_TOOLS.md).

## Issue forms

Following [kirimasim's forms](https://github.com/kurochan001/kirimasim/tree/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/.github/ISSUE_TEMPLATE), disable blank issues and start each form with the same bilingual notice and mandatory confirmation. Contributors confirm that they will also exclude output and diagnostics from covered tools from comments and attachments. [Report vulnerabilities privately](../SECURITY.en.md).

Put English first and Japanese second in forms and contact links. Separate short labels with a slash, as in “Before posting / 投稿前の確認”. Use separate paragraphs for longer notices.

| Purpose | Information requested |
|---|---|
| [Bug report](../.github/ISSUE_TEMPLATE/bug_report.yml) | Reproduction steps, original input, actual and expected behavior, versions and environment |
| [Feature request](../.github/ISSUE_TEMPLATE/feature_request.yml) | Requested feature, use case and example |
| [Specification proposal](../.github/ISSUE_TEMPLATE/spec_proposal.yml) | Document, section, proposed change, evidence and impact |
| [Expected value change](../.github/ISSUE_TEMPLATE/expected_value_change.yml) | Current and proposed values, reason and independent evidence. Commit separately from implementation. |

Retain project terminology, question forms, standard editions and restrictions on eligible tools. Verify the forms and required confirmation on the default branch after adoption. For forks with issues disabled or a different tracked branch, record patch validation and form availability separately. The checkbox records the submitter's confirmation. It cannot filter comments or submissions via the API.

## What a passing AI policy check means

In [Managed repository status](../README.md#managed-repository-status), the AI policy check line above the table summarizes the results. A repository counted as **🟢 Passed** had its `ai-policy.yml` workflow succeed on the push for the latest commit on the tracked branch. Repositories that did not pass are named, and each name opens the matching GitHub Actions run. Passing runs are listed on each repository's Actions page.

| Scope | What the automated check covers | What people need to verify |
|---|---|---|
| Policy documents | Both language versions identify shared policy 1.1 and link to each other and the shared policy. The README and AGENTS.md reference the local policy. | The translations agree and project rules and exceptions are appropriate. |
| Commercial simulators and other commercial EDA tools | Both documents include the required wording prohibiting runs, comparisons, requests for others to run products, reverse engineering, internal inspection and use of output or diagnostics. | Which tools were used, where source code and test data came from, and whether any prohibited output was used. |
| New commits in the push | The checker flags malformed or duplicate `Assisted-by` trailers and known AI identities listed as co-authors, approvers, reviewers or signatories. | AI assistance was disclosed accurately and any claimed human review or approval took place. |

**A commit can pass without an `Assisted-by` trailer.** People who worked without AI can omit it. When AI helped, record the tool and model, for example `Assisted-by: Codex:GPT-6`. The check cannot detect undisclosed AI use or establish compliance with the entire policy.

For an example, see [kirimasim's checker](https://github.com/kurochan001/kirimasim/blob/6a12409685497b487ea7efe04d340241c56ac1d7/.github/scripts/check_ai_policy.py) and [the run for that commit](https://github.com/kurochan001/kirimasim/actions/runs/52765576356).

## Checks

From the root of kirima-meta, check the documents alone or add a commit range. The second command uses the most recent commit as an example.

```bash
python3 scripts/check_ai_policy.py --shared
python3 scripts/check_ai_policy.py --shared "$(git rev-parse HEAD^)" "$(git rev-parse HEAD)"
```

The [workflow](../.github/workflows/ai-policy.yml) runs with read-only repository access. A push to `main` checks the commits between the previous and pushed tips. A pull request checks the commits reachable from its head but absent from its base. When the previous SHA is all zeros, only the new tip is checked. The document checks read the checked-out tree. For a managed project, copy the [checker](../scripts/check_ai_policy.py) to `.github/scripts/check_ai_policy.py`, omit `--shared` and use the branch in the manifest for pushes. Review and refresh the copy when the shared version changes.

The checker reads only the lines Git recognizes as commit trailers. Exit codes are 0 for success, 10 for findings and 50 for an incomplete check.

## Adoption across the 23 projects

The policy check passed on 21 adoption commits. For kirimasim-riscv-soc, added on 2027-01-02, it passed on the first push after the adoption commit. For kirimasim-lec, added the same day, it passed on the push that contained the adoption commit. Issues are enabled in 22 projects. In the 20 of them that have issue forms, not counting kirimasim-lec, all 84 forms on the default branches displayed the required bilingual confirmation. kirimasim-riscv-soc has no issue forms. The 4 forms of kirimasim-lec have the same text in their files, but how GitHub displays them has not been checked. Blank issues are disabled for general contributors. GitHub still allows maintainers to open blank issues.

The slang fork tracks `kirimasim/93c005b9`. Its default branch, `master`, is unchanged. Issues are disabled, so we checked the four form files there. The CI column covers policy and commit checks. [#19](https://github.com/kurochan001/kirima-meta/issues/19) tracks baseline updates and initial reviews.

| Project | Adoption commit | Policy CI | Issue forms | Local review focus |
|---|---|---|---|---|
| `slang` | [32006731](https://github.com/kurochan001/slang/commit/3200673141b3db7bba5ccd228c709775c0a4e20c) | [Passed](https://github.com/kurochan001/slang/actions/runs/52686760510) | [4 disabled](https://github.com/kurochan001/slang/tree/3200673141b3db7bba5ccd228c709775c0a4e20c/.github/ISSUE_TEMPLATE) | Apply these rules only to changes on the kirima fork. Preserve upstream authorship. Before asking upstream for review, read all generated material and disclose AI use in the pull request as required by [upstream](https://github.com/kurochan001/slang/blob/9ab65473c609d8795d266ed3d085b7756dca42c5/CONTRIBUTING.md#ai-policy). |
| `kirimasim` | [2bf1d5f6](https://github.com/kurochan001/kirimasim/commit/2bf1d5f6cd706712713f38ead087209f8e59a29a) | [Passed](https://github.com/kurochan001/kirimasim/actions/runs/52705201107) | [4 forms](https://github.com/kurochan001/kirimasim/issues/new/choose) | Retain the [approved local policy](https://github.com/kurochan001/kirimasim/blob/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/docs/spec/AI_POLICY.md), including the rules for PerfCount, global state, test oracles, commercial simulators and the narrowly scoped P15 research exception. |
| `kirima-lint` | [89a86875](https://github.com/kurochan001/kirima-lint/commit/89a868755951f6b8c6e8efa3e790abb8408c35dc) | [Passed](https://github.com/kurochan001/kirima-lint/actions/runs/52686526754) | [4 forms](https://github.com/kurochan001/kirima-lint/issues/new/choose) | Distinguish proposed diagnostics from implemented checks. Review both a triggering case and a similar case that should stay silent before changing a rule. |
| `kirimaspice` | [7ae770a3](https://github.com/kurochan001/kirimaspice/commit/7ae770a37e75b27cc98fc2f876012e7d0e56bb71) | [Passed](https://github.com/kurochan001/kirimaspice/actions/runs/52688607651) | [4 forms](https://github.com/kurochan001/kirimaspice/issues/new/choose) | Retain the [approved local policy](https://github.com/kurochan001/kirimaspice/blob/f8c608d74a9828580958896321e1cd4126d04933/docs/spec/AI_POLICY.md) on numerical references, tolerances, known failures and access to external solvers. Record the reference version and conditions. |
| `kirimasim-ams` | [235a99fc](https://github.com/kurochan001/kirimasim-ams/commit/235a99fc164ad0e1c63b3c5bce51e853ec13d7a4) | [Passed](https://github.com/kurochan001/kirimasim-ams/actions/runs/52688348799) | [4 forms](https://github.com/kurochan001/kirimasim-ams/issues/new/choose) | For changes at the VPI and SPICE boundary, record the simulator, time step, units and reference waveform. Check a change to the tolerance separately. |
| `kirimasim-fmi` | [fc846535](https://github.com/kurochan001/kirimasim-fmi/commit/fc846535f6d492701e63c5c65466c39faf24eb88) | [Passed](https://github.com/kurochan001/kirimasim-fmi/actions/runs/52686506911) | [4 forms](https://github.com/kurochan001/kirimasim-fmi/issues/new/choose) | State whether evidence comes from a mock or a real FMU. Record FMI version and step semantics when reviewing rollback and early return. |
| `kirimasim-regress` | [3f3574a9](https://github.com/kurochan001/kirimasim-regress/commit/3f3574a975c5d02185c06f2cfa8232de94832b78) | [Passed](https://github.com/kurochan001/kirimasim-regress/actions/runs/52686558685) | [5 forms](https://github.com/kurochan001/kirimasim-regress/issues/new/choose) | Keep original run outcomes, seeds and failed attempts traceable. AI triage must not overwrite a runner verdict or silently alter a retry or skip rule. |
| `kirima-db` | [5ea8bf7e](https://github.com/kurochan001/kirima-db/commit/5ea8bf7e455c0b1d31a25fef9ad130a822982856) | [Passed](https://github.com/kurochan001/kirima-db/actions/runs/52686558383) | [4 forms](https://github.com/kurochan001/kirima-db/issues/new/choose) | For diagnosis follow the [triage procedure](https://github.com/kurochan001/kirima-db/blob/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e/docs/AI_TRIAGE.md). Preserve run and attempt references. A diagnosis without traceable evidence stays unverified. |
| `kirimasim-unr` | [54280414](https://github.com/kurochan001/kirimasim-unr/commit/5428041457c5add47026390c4a86fb41be6ea099) | [Passed](https://github.com/kurochan001/kirimasim-unr/actions/runs/52688119856) | [4 forms](https://github.com/kurochan001/kirimasim-unr/issues/new/choose) | Keep reachable, unreachable and unresolved points distinct. Record witness replay, proof assumptions and bounds before changing coverage exclusions. |
| `kirimasim-tests` | [4f872428](https://github.com/kurochan001/kirimasim-tests/commit/4f87242864c123720045687a16c1e42b45a5c6b7) | [Passed](https://github.com/kurochan001/kirimasim-tests/actions/runs/52690282866) | [5 forms](https://github.com/kurochan001/kirimasim-tests/issues/new/choose) | Record the relevant standard clause and distinguish individual human checks from AI proposals and batch approvals. Generate independent examples without copying the standard. |
| `kirimasim-uvm-tests` | [5da2aa90](https://github.com/kurochan001/kirimasim-uvm-tests/commit/5da2aa9055083d9eeb79db85e188a0feebfa10aa) | [Passed](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52686973244) | [5 forms](https://github.com/kurochan001/kirimasim-uvm-tests/issues/new/choose) | Record the UVM release, simulator revision and comparison mode for conformance results. Preserve the denominator and explain skips separately. |
| `lsi-verification-handbook` | [a730c75b](https://github.com/kurochan001/lsi-verification-handbook/commit/a730c75b83fbf36683901df7a49d43119dcd0197) | [Passed](https://github.com/kurochan001/lsi-verification-handbook/actions/runs/52686885732) | [4 forms](https://github.com/kurochan001/lsi-verification-handbook/issues/new/choose) | Check explanations against the cited sources. Mark examples as run or unverified and keep private design information out of published examples. |
| `kirimasim-bench` | [fb3a692c](https://github.com/kurochan001/kirimasim-bench/commit/fb3a692cfd7f24356a4fa01cfb0eda8e9f620380) | [Passed](https://github.com/kurochan001/kirimasim-bench/actions/runs/52686521926) | [4 forms](https://github.com/kurochan001/kirimasim-bench/issues/new/choose) | Record tool revisions, workloads and measurement conditions. Distinguish measured numbers from estimates. Review performance thresholds separately. |
| `kirimasim-formal` | [c9c6b183](https://github.com/kurochan001/kirimasim-formal/commit/c9c6b1833fca86c3b44a71e4393ab23160725de6) | [Passed](https://github.com/kurochan001/kirimasim-formal/actions/runs/52686512727) | [4 forms](https://github.com/kurochan001/kirimasim-formal/issues/new/choose) | Apply the shared rules to kirima fork changes. Preserve the [upstream contribution process](https://github.com/kurochan001/kirimasim-formal/blob/38d1670b5aa557b4c9f68290efcdef2e4614a5ba/CONTRIBUTING.md) and its attribution. State proof bounds and assumptions with each verdict. |
| `kirimasim-formal-native` | [e8af9fa6](https://github.com/kurochan001/kirimasim-formal-native/commit/e8af9fa63827695ee722fa99ce31fc6cdd4fc3e8) | [Passed](https://github.com/kurochan001/kirimasim-formal-native/actions/runs/52686513392) | [4 forms](https://github.com/kurochan001/kirimasim-formal-native/issues/new/choose) | Record the solver revision, assumptions, depth and proof method. A bounded result alone cannot establish an unbounded claim. |
| `kirimasim-formal-tests` | [e080597f](https://github.com/kurochan001/kirimasim-formal-tests/commit/e080597f82f5b43e20c5a24439ec6e79ce37ad9c) | [Passed](https://github.com/kurochan001/kirimasim-formal-tests/actions/runs/52686512698) | [4 forms](https://github.com/kurochan001/kirimasim-formal-tests/issues/new/choose) | Keep the shared oracle independent of either checker. Reproduce counterexamples when applicable and record the checker revisions and bounds. |
| `kirima-uvm` | [d8979922](https://github.com/kurochan001/kirima-uvm/commit/d897992277a29e174acaabf4e08537a8eed2d1b1) | [Passed](https://github.com/kurochan001/kirima-uvm/actions/runs/52686506677) | [5 forms](https://github.com/kurochan001/kirima-uvm/issues/new/choose) | Keep the original Accellera notices and identify the reference release. Explain behavior changes separately for compatibility mode and fix mode. |
| `kirimasim-uvm-template` | [2f913304](https://github.com/kurochan001/kirimasim-uvm-template/commit/2f913304cedba31a61593eb7369b3c2a637838e2) | [Passed](https://github.com/kurochan001/kirimasim-uvm-template/actions/runs/52688551898) | [4 forms](https://github.com/kurochan001/kirimasim-uvm-template/issues/new/choose) | Separate the template from generated projects. Keep hidden mutations and answers out of evaluation sessions. Report seeds and independent checks. |
| `kirimasim-vscode` | [9d0b4cb4](https://github.com/kurochan001/kirimasim-vscode/commit/9d0b4cb44ff73f8fe623f0127c294136c2076854) | [Passed](https://github.com/kurochan001/kirimasim-vscode/actions/runs/52687481416) | [4 forms](https://github.com/kurochan001/kirimasim-vscode/issues/new/choose) | Check command invocation and data leaving the workspace. Use synthetic designs for tests and screenshots and preserve user confirmation for sensitive operations. |
| `kirimasim-uvm-builder` | [a93cf82b](https://github.com/kurochan001/kirimasim-uvm-builder/commit/a93cf82b0fb33ea92e46cceb2c16ddf16abc4c28) | [Passed](https://github.com/kurochan001/kirimasim-uvm-builder/actions/runs/52686505503) | [4 forms](https://github.com/kurochan001/kirimasim-uvm-builder/issues/new/choose) | Review the generated ZIP contents and the template revision. Use sample inputs to verify offline behavior without exposing user designs. |
| `kirimasim-uvm-ddr` | [d9b9fbe5](https://github.com/kurochan001/kirimasim-uvm-ddr/commit/d9b9fbe5e105eb9ce0ca0f7fdbb78c374ba348e8) | [Passed](https://github.com/kurochan001/kirimasim-uvm-ddr/actions/runs/52695540116) | [4 forms](https://github.com/kurochan001/kirimasim-uvm-ddr/issues/new/choose) | Keep DUT faults distinct from testbench faults. Record seeds, timing assumptions and the first failing check. Preserve the independence of the scoreboard. |
| `kirimasim-riscv-soc` | [53d6a449](https://github.com/kurochan001/kirimasim-riscv-soc/commit/53d6a44982fc34053f73a11c3e088427c850bad2) | [Passed](https://github.com/kurochan001/kirimasim-riscv-soc/actions/runs/52949271916) (`b32ff106`) | [None (blank issues only)](https://github.com/kurochan001/kirimasim-riscv-soc/issues/new/choose) | Record the RTL, OS, toolchain, kirimasim version, applied patches, image hashes and seed. Keep the distribution terms of external CPU RTL and operating systems. Tests that did not run are `NOT_RUN` and do not count as passes. |
| `kirimasim-lec` | [0e35a0a2](https://github.com/kurochan001/kirimasim-lec/commit/0e35a0a236901814de1d4a7e7a51f6afc27325ed) | [Passed](https://github.com/kurochan001/kirimasim-lec/actions/runs/53280315333) (`785fbbab`) | [4 forms](https://github.com/kurochan001/kirimasim-lec/issues/new/choose) | Record how each compare point was decided, the assumptions, and the points that were not compared. Inconclusive and unmatched points are never reported as equivalent. |
