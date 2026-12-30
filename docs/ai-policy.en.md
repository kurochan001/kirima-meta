# Adopting the shared AI policy

[日本語](ai-policy.md) · [Shared policy](../AI_POLICY.md) · [Inventory](repositories.en.md) · [Roadmap](roadmap.en.md)

## Rollout

Start with kirima-meta. Review the existing approved policies in kirimasim and kirimaspice next. Keep their detailed requirements. For the remaining projects, start with those missing commit instructions. The table records the starting point on 2026-12-30. It does not certify adoption.

1. Compare the local rules and upstream contribution terms with the [shared policy](../AI_POLICY.md). Resolve conflicts with the maintainer. Wait for the shared documents to be available on the referenced branch before publishing links.
2. Add `AI_POLICY.md` and `AI_POLICY.ja.md` in the project root. State the shared version, link the corresponding language and the other translation, and describe project-specific rules. Link existing policy documents in place. When the shared version changes, review the changes before updating the declared version.
3. Disclose AI use and link to the local policy from the README in each available language. Connect agent and contributor instructions. Preserve upstream files in forks and explain local obligations separately.
4. Have a person review the exact changes to agent instructions and CI. Use the project's own integration process. Check the new commit range and run the project's existing tests. Record the adopted revision and CI result when the tracked branch actually contains them.

## Commercial products in version 1.1

The [shared rules](../AI_POLICY.md#commercial-simulators-and-other-commercial-programs) extend [kirimasim's development policy](https://github.com/kurochan001/kirimasim/blob/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/docs/spec/AI_POLICY.md#L63) and [posting rules](https://github.com/kurochan001/kirimasim/blob/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/CONTRIBUTING.md) to other commercial programs used for comparison or verification. They also apply to work without AI. Check each repository as follows.

- State the prohibitions on running, comparing, requesting runs, inspecting internals, reverse engineering and using output in both policies. Keep stricter local rules and upstream contribution terms.
- Explain in the README, contributor and agent guidance and issue forms that third-party results, anonymized excerpts, attachments and links are also excluded. Identify rules specific to fork changes.
- Check the origin of database records, test expectations, benchmarks, fixtures and AI inputs. Exclude results of unknown origin. Follow the [handling procedure](../SECURITY.en.md#handling-incoming-commercial-output) if such material arrives.
- CI checks the heading and wording of the restrictions in both languages. A person checks the tools used and the origin of evidence. Record the adopted revision and results in [#22](https://github.com/kurochan001/kirima-meta/issues/22).

## Issue forms

Following [kirimasim's forms](https://github.com/kurochan001/kirimasim/tree/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/.github/ISSUE_TEMPLATE), disable blank issues and start each form with the same bilingual notice and mandatory confirmation. Contributors confirm that they will also exclude commercial output and diagnostics from comments and attachments. [Report vulnerabilities privately](../SECURITY.en.md).

| Purpose | Information requested |
|---|---|
| [Bug report](../.github/ISSUE_TEMPLATE/bug_report.yml) | Reproduction steps, original input, actual and expected behavior, versions and environment |
| [Feature request](../.github/ISSUE_TEMPLATE/feature_request.yml) | Requested feature, use case and example |
| [Specification proposal](../.github/ISSUE_TEMPLATE/spec_proposal.yml) | Document, section, proposed change, evidence and impact |
| [Expected value change](../.github/ISSUE_TEMPLATE/expected_value_change.yml) | Current and proposed values, reason and independent evidence. Commit separately from implementation. |

Retain project terminology, question forms, standard editions and restrictions on eligible tools. Verify the forms and required confirmation on the default branch after adoption. For forks with issues disabled or a different tracked branch, record patch validation and form availability separately. The checkbox records the submitter's confirmation. It cannot filter comments or submissions via the API.

## Checks

From the root of kirima-meta, check the documents alone or add a commit range. The second command uses the most recent commit as an example.

```bash
python3 scripts/check_ai_policy.py --shared
python3 scripts/check_ai_policy.py --shared "$(git rev-parse HEAD^)" "$(git rev-parse HEAD)"
```

The [workflow](../.github/workflows/ai-policy.yml) runs with read-only repository access. A push to `main` checks the commits between the previous and pushed tips. A pull request checks the commits reachable from its head but absent from its base. When the previous SHA is all zeros, only the new tip is checked. The document checks read the checked-out tree. For a managed project, copy the [checker](../scripts/check_ai_policy.py) to `.github/scripts/check_ai_policy.py`, omit `--shared` and use the branch in the manifest for pushes. Review and refresh the copy when the shared version changes.

The checker verifies version markers, the paired documents, README and agent links, and the shared URL in a project's policy. It reads Git trailers, checks the `Assisted-by` format and duplicates, and flags recognizable AI identities in human roles. Exit codes are 0 for success, 10 for findings and 50 for an incomplete check. A human-only commit can have no trailers. CI cannot detect undisclosed AI use or verify the identity of a reviewer. Check unusual names, local exceptions and semantic equivalence in review.

## Starting point for the 21 projects

Two projects already have dedicated policies, eleven have `Assisted-by` instructions elsewhere, and eight have no such instruction in tracked Markdown. The latter group includes the slang fork, whose upstream process separately requires AI disclosure in the PR. The columns below show the inspected revision, an example of existing instructions and the review focus.

| Project | Revision | Existing instruction or action | Local review focus |
|---|---|---|---|
| `slang` | [9ab65473](https://github.com/kurochan001/slang/tree/9ab65473c609d8795d266ed3d085b7756dca42c5) | Add a trailer rule | Apply these rules only to changes on the kirima fork. Preserve upstream authorship. Before asking upstream for review, read all generated material and disclose AI use in the pull request as required by [upstream](https://github.com/kurochan001/slang/blob/9ab65473c609d8795d266ed3d085b7756dca42c5/CONTRIBUTING.md#ai-policy). |
| `kirimasim` | [0c10ab72](https://github.com/kurochan001/kirimasim/tree/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7) | [docs/spec/AI_POLICY.md](https://github.com/kurochan001/kirimasim/blob/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/docs/spec/AI_POLICY.md) | Retain the [approved local policy](https://github.com/kurochan001/kirimasim/blob/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/docs/spec/AI_POLICY.md), including the rules for PerfCount, global state, test oracles, commercial simulators and the narrowly scoped P15 research exception. |
| `kirima-lint` | [3c0a5d44](https://github.com/kurochan001/kirima-lint/tree/3c0a5d44c71e22a8503d3f7172b44c4d57b513ef) | Add a trailer rule | Distinguish proposed diagnostics from implemented checks. Review both a triggering case and a similar case that should stay silent before changing a rule. |
| `kirimaspice` | [f8c608d7](https://github.com/kurochan001/kirimaspice/tree/f8c608d74a9828580958896321e1cd4126d04933) | [docs/spec/AI_POLICY.md](https://github.com/kurochan001/kirimaspice/blob/f8c608d74a9828580958896321e1cd4126d04933/docs/spec/AI_POLICY.md) | Retain the [approved local policy](https://github.com/kurochan001/kirimaspice/blob/f8c608d74a9828580958896321e1cd4126d04933/docs/spec/AI_POLICY.md) on numerical references, tolerances, known failures and access to external solvers. Record the reference version and conditions. |
| `kirimasim-ams` | [533031e3](https://github.com/kurochan001/kirimasim-ams/tree/533031e3006de679ade18dd5bfd6e4dc80c1927e) | [AGENTS.md](https://github.com/kurochan001/kirimasim-ams/blob/533031e3006de679ade18dd5bfd6e4dc80c1927e/AGENTS.md) | For changes at the VPI and SPICE boundary, record the simulator, time step, units and reference waveform. Check a change to the tolerance separately. |
| `kirimasim-fmi` | [d5ee92c9](https://github.com/kurochan001/kirimasim-fmi/tree/d5ee92c97ff485f94c7f5a209ece2ae0ce122bc5) | [AGENTS.md](https://github.com/kurochan001/kirimasim-fmi/blob/d5ee92c97ff485f94c7f5a209ece2ae0ce122bc5/AGENTS.md) | State whether evidence comes from a mock or a real FMU. Record FMI version and step semantics when reviewing rollback and early return. |
| `kirimasim-regress` | [33024fa0](https://github.com/kurochan001/kirimasim-regress/tree/33024fa04ebf0701766971a996782804075c6a15) | [AGENTS.md](https://github.com/kurochan001/kirimasim-regress/blob/33024fa04ebf0701766971a996782804075c6a15/AGENTS.md) | Keep original run outcomes, seeds and failed attempts traceable. AI triage must not overwrite a runner verdict or silently alter a retry or skip rule. |
| `kirima-db` | [6cdd2f1a](https://github.com/kurochan001/kirima-db/tree/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e) | [AGENTS.md](https://github.com/kurochan001/kirima-db/blob/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e/AGENTS.md) | For diagnosis follow the [triage procedure](https://github.com/kurochan001/kirima-db/blob/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e/docs/AI_TRIAGE.md). Preserve run and attempt references. A diagnosis without traceable evidence stays unverified. |
| `kirimasim-unr` | [c74abff2](https://github.com/kurochan001/kirimasim-unr/tree/c74abff2ccdb1bfe89bc034821b4e218f24d9ebf) | [HANDOFF.md](https://github.com/kurochan001/kirimasim-unr/blob/c74abff2ccdb1bfe89bc034821b4e218f24d9ebf/HANDOFF.md) | Keep reachable, unreachable and unresolved points distinct. Record witness replay, proof assumptions and bounds before changing coverage exclusions. |
| `kirimasim-tests` | [93428371](https://github.com/kurochan001/kirimasim-tests/tree/93428371285ae34859c8c987d7baf39d2446f68a) | Add a trailer rule | Record the relevant standard clause and distinguish individual human checks from AI proposals and batch approvals. Generate independent examples without copying the standard. |
| `kirimasim-uvm-tests` | [d0658e66](https://github.com/kurochan001/kirimasim-uvm-tests/tree/d0658e663c7a9997c33f264c0ce0c84c7df4a4b8) | Add a trailer rule | Record the UVM release, simulator revision and comparison mode for conformance results. Preserve the denominator and explain skips separately. |
| `lsi-verification-handbook` | [affc0b2e](https://github.com/kurochan001/lsi-verification-handbook/tree/affc0b2ef950b20a3215d2fd6978d7621a86fd2d) | Add a trailer rule | Check explanations against the cited sources. Mark examples as run or unverified and keep private design information out of published examples. |
| `kirimasim-bench` | [4dcde25a](https://github.com/kurochan001/kirimasim-bench/tree/4dcde25aafff7504cd5ac730e9e37c9e8a1b79c8) | [AGENTS.md](https://github.com/kurochan001/kirimasim-bench/blob/4dcde25aafff7504cd5ac730e9e37c9e8a1b79c8/AGENTS.md) | Record tool revisions, workloads and measurement conditions. Distinguish measured numbers from estimates. Review performance thresholds separately. |
| `kirimasim-formal` | [38d1670b](https://github.com/kurochan001/kirimasim-formal/tree/38d1670b5aa557b4c9f68290efcdef2e4614a5ba) | [HANDOFF.md](https://github.com/kurochan001/kirimasim-formal/blob/38d1670b5aa557b4c9f68290efcdef2e4614a5ba/HANDOFF.md) | Apply the shared rules to kirima fork changes. Preserve the [upstream contribution process](https://github.com/kurochan001/kirimasim-formal/blob/38d1670b5aa557b4c9f68290efcdef2e4614a5ba/CONTRIBUTING.md) and its attribution. State proof bounds and assumptions with each verdict. |
| `kirimasim-formal-native` | [c78342eb](https://github.com/kurochan001/kirimasim-formal-native/tree/c78342eb58f26f069082fed8aded9207793f8925) | [HANDOFF.md](https://github.com/kurochan001/kirimasim-formal-native/blob/c78342eb58f26f069082fed8aded9207793f8925/HANDOFF.md) | Record the solver revision, assumptions, depth and proof method. A bounded result alone cannot establish an unbounded claim. |
| `kirimasim-formal-tests` | [84ffc246](https://github.com/kurochan001/kirimasim-formal-tests/tree/84ffc2466cc2ae06434e28bc90967726dbc05488) | [HANDOFF.md](https://github.com/kurochan001/kirimasim-formal-tests/blob/84ffc2466cc2ae06434e28bc90967726dbc05488/HANDOFF.md) | Keep the shared oracle independent of either checker. Reproduce counterexamples when applicable and record the checker revisions and bounds. |
| `kirima-uvm` | [4ca20fd9](https://github.com/kurochan001/kirima-uvm/tree/4ca20fd91d565395c747197e09e8ef04e6a2c479) | Add a trailer rule | Keep the original Accellera notices and identify the reference release. Explain behavior changes separately for compatibility mode and fix mode. |
| `kirimasim-uvm-template` | [acbef59d](https://github.com/kurochan001/kirimasim-uvm-template/tree/acbef59ddd4769abb7bdedf8687a0715ff66a409) | [AGENTS.md](https://github.com/kurochan001/kirimasim-uvm-template/blob/acbef59ddd4769abb7bdedf8687a0715ff66a409/AGENTS.md) | Separate the template from generated projects. Keep hidden mutations and answers out of evaluation sessions. Report seeds and independent checks. |
| `kirimasim-vscode` | [b90b03bb](https://github.com/kurochan001/kirimasim-vscode/tree/b90b03bb928c083525f82abb595570416c47c4bf) | Add a trailer rule | Check command invocation and data leaving the workspace. Use synthetic designs for tests and screenshots and preserve user confirmation for sensitive operations. |
| `kirimasim-uvm-builder` | [00df755e](https://github.com/kurochan001/kirimasim-uvm-builder/tree/00df755e2bbf2437ab4219f5974b42d1837896ac) | Add a trailer rule | Review the generated ZIP contents and the template revision. Use sample inputs to verify offline behavior without exposing user designs. |
| `kirimasim-uvm-ddr` | [d4a2cf4e](https://github.com/kurochan001/kirimasim-uvm-ddr/tree/d4a2cf4e541dc48ffe226ba925ffadbd3d3b1810) | [AGENTS.md](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/d4a2cf4e541dc48ffe226ba925ffadbd3d3b1810/AGENTS.md) | Keep DUT faults distinct from testbench faults. Record seeds, timing assumptions and the first failing check. Preserve the independence of the scoreboard. |
