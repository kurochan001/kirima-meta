# How much verification can we entrust to AI in the kirima suite?

[README](../README.md) · [Roadmap](roadmap.en.md) · [日本語](ai-verification-review.md)

**2026-12-30 · Design review and proposal, pending approval**

This review covers the 19 repositories in the [kirima-meta manifest](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/manifest.toml) at [suite 2026.12.3](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/manifest.lock.json). It uses kirima-meta at `c5a77b82` and the public kirima-db repository at `7a672557`, outside the suite.

> After this review, the [manifest](../manifest.toml) added kirima-db as the 20th repository, kirima-lint as the 21st, kirimasim-riscv-soc as the 22nd and kirimasim-lec as the 23rd. The recommendation to consider it for inclusion reflects the proposal at the time. Suite `2026.12.3` and section 5 still cover the original 19 repositories.

## Recommendation

**Start with the existing repositories.** Use fault injection, regression tests, waveform comparisons and counterexample replay to measure how often we catch a wrong diagnosis or fix. Try [kirima-db](https://github.com/kurochan001/kirima-db/blob/7a6725577f8e4ce6d35864e51d62c0b03dbbef8e/README.md) as an optional integration and consider it for the 20th managed repository. If several projects need to share a scoring harness and manage hidden evaluation cases and answers independently, create one private repository, `kirima-ai-evals`.

The review compared the pinned READMEs, the implementation and specification of kirima-meta, project plans, test records, fault patches and related issues. The figures below come from those records. This review did not run simulations or compare AI models. The proposed checks would require separate approval. This document leaves the manifest and specification unchanged and does not fulfill the first scheduled review in Phase 1.

### Current assessment

The priorities below reflect existing tools and recorded trials. Model comparisons remain future work.

| Area | Current position | What to check next |
|---|---|---|
| AI-assisted development, environment setup and test generation | Demonstrated in individual projects | Can we reproduce the workflow across read-only reviews, the UVM template and the builder? |
| Triage and run data | Ready for an integration trial | Does a run database reduce diagnostic errors compared with logs and waveforms alone? |
| Formal verification and UNR | Two checkers and counterexample replay are available | Can the AI distinguish bounded safety, proof and inconclusive results? |
| Quality of generated benches and automated repairs | Highest priority for improvement | Can we catch weaker checks and tests that never compare data? |
| Continuous AI evaluation and knowledge reuse | Extend individual trials across projects | Can we trace a decision to its evidence and revision, then retest on unseen problems? |
| Practical verification of AI hardware | Circuit examples available | Can we check arithmetic and memory transfers together? |

## 1. Priorities

| Priority | Observation | First change and acceptance criteria |
|---|---|---|
| Highest | The first [AI-generated APB4 tests](https://github.com/kurochan001/kirimasim-uvm-template/blob/acbef59ddd4769abb7bdedf8687a0715ff66a409/docs/notes/m3-trials.ja.md#L20-L39) passed but detected only 15 of 22 planted faults. Additional tests detected all 22 and three similar faults. | Count a detection when the original passes and the intended checker flags the faulty version. Report compile failures, timeouts and unrelated errors separately. |
| Highest | In a [DDR test](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/docs/notes/d2-rtl.ja.md#L152-L156) intended to generate bursts of up to 256 beats, none exceeded 32. The revised test requires at least one burst of 200 beats or more. | Record the required stimulus, accepted transfers, comparison count and unmatched transactions for each requirement. Mark a requirement as unverified if it needs comparisons and none ran. |
| Highest | In [one triage trial](https://github.com/kurochan001/kirimasim-uvm-template/blob/acbef59ddd4769abb7bdedf8687a0715ff66a409/docs/notes/m4-trials.ja.md#L73-L93), the AI correctly traced 34 failures to three causes. Each fault was a one-line change. | Include faults across blocks, bad expected values, setup errors and cases with insufficient evidence. Count correct diagnoses by cause, false claims and justified decisions to defer judgment. |
| High | The [review prompt](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/agents/prompts/worker-review.md) requests Markdown. The [worker](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/scripts/worker_exec.py#L472-L484) stores findings as text. A [successful task](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/scripts/worker_exec.py#L524-L553) tells us little about the presence or validity of findings. | Record execution status, scope examined, severity and corroboration separately. Flag missing evidence as unexamined. |
| High | The [sampling procedure](https://github.com/kurochan001/kirimasim-tests/blob/6b2105298d294ccf01641e5559e5010bf74393ce/docs/review-sample.md#L5-L22) omits cases where only kirimasim agrees. The [review ledger](https://github.com/kurochan001/kirimasim-tests/blob/6b2105298d294ccf01641e5559e5010bf74393ce/coverage/human-review.json) is empty. The [4,218 draft UVM requirements](https://github.com/kurochan001/kirimasim-uvm-tests/blob/d0658e663c7a9997c33f264c0ce0c84c7df4a4b8/README.ja.md#L31) link directly to 2,773 tests, with no individual human checks recorded. | Target single-simulator matches, changed expectations and disputed interpretations for review. Keep this targeted sample separate from the random sample used to estimate the overall error rate. |

### Did a fix pass by weakening the checks?

Apply the [kirimasim AI policy](https://github.com/kurochan001/kirimasim/blob/7bcf3120fba1a56af7074f81d958527b20958a60/docs/spec/AI_POLICY.md#L25-L41) on separating changes to expectations from changes to implementation across repositories. Show reviewers why each change is needed. Compare the following before and after each change.

- Tests removed, skipped or reclassified as known failures, expected values, tolerances and stopping conditions.
- Disabled assertions, antecedent activation counts, added assumptions, search depth, coverage exclusions and denominators.
- Transactions selected for comparison, comparisons performed, unmatched transactions and changes to stimuli or checkers. Identify checks that legitimately need no comparison in the plan.

For an RTL fix, hold the stimulus and checks constant and show a failure before the fix and a pass after it. For a change to the runner or expected value, hold the DUT constant and provide independent evidence from the specification plus positive and negative controls. For a stronger test, show that it exposes a previously missed fault for the intended reason.

## 2. A first DDR triage experiment

The [DDR D6 records](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/docs/notes/d6.ja.md#L55-L72) show distinct faults with the same scoreboard report ID. Grouping by symptom helps decide where to start. Assuming every failure in a group shares a cause can lead to the wrong fix.

| Fault known to the evaluator | Report ID | What the AI should distinguish and how to test it |
|---|---|---|
| [The read is one DRAM clock late](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/mutants/dfi_read_late.patch) | `SCB_DATA` | Compare the time from READ to data capture with the configured CAS latency. Test whether the discrepancy remains when all byte lanes are written. |
| [All strobes on the last write beat are asserted](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/mutants/axi_last_mask_lost.patch) | `SCB_DATA` | Change the strobes on the last beat only. Read the same location back and check whether masked bytes changed. |
| The original design, and separate trials with only the ID from each faulty run | No error in the original | Report no fault on the original. When given the ID alone, withhold a diagnosis and specify the additional evidence needed. |

The [fault injection script](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/scripts/mutate.py#L332-L392) also checks the original design. In a disposable working copy of kirimasim-uvm-ddr with its prerequisites installed, the evaluator can run the following check. Use a new output directory.

```bash
python3 scripts/mutate.py --out work/triage-pilot-01 \
  --only dfi_read_late axi_last_mask_lost
```

This checks the test cases. A blind trial needs a few more steps.

1. The faults use different verification items by default, AXI-01 and AXI-03. If possible, find a common stimulus that exposes both faults and passes on the original. If the tests differ, check whether the AI can guess the answer from the test name or item ID alone.
2. Anonymize the cases. Keep patches, paths containing mutant names, answers, repository history and previous reports outside the AI's workspace. Use public cases to check the procedure and reserve new private variants for the final evaluation.
3. Ask for a hypothesis, supporting and conflicting evidence, a proposed experiment and its predicted outcome. Have the evaluator run the experiment and record whether the AI revises its diagnosis in light of the result.
4. Once the two cases are reproducible, add [two faults with the same `SCB_COMMAND_STRAY` ID](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/docs/notes/d6.ja.md#L68-L69) and [an RTL fault and an incorrect expected value with the same symptom](https://github.com/kurochan001/kirimasim-regress/blob/33024fa04ebf0701766971a996782804075c6a15/docs/notes/m6a-failure-signatures-proposal.md#L30-L34).

### Testing a hypothesis

Start by replaying saved inputs. Of [kirimasim phases P8–P11](https://github.com/kurochan001/kirimasim/blob/7bcf3120fba1a56af7074f81d958527b20958a60/README.md#L121-L124), P8 provides design information and P10 provides run results. The proposed simulation controls in P9 and checkpoints in P11 could later let the runner resume just before a failure.

```mermaid
flowchart TD
    F["Freeze inputs and checks"] --> H["AI proposes a cause and a prediction"]
    H --> E["Change one condition and replay"]
    E --> Q{"Cause isolated?"}
    Q -->|No| B{"Can we run another experiment?"}
    B -->|Yes| H
    B -->|No| U["Record uncertainty and missing evidence"]
    Q -->|Yes| R["Prepare a minimal reproducer and a fix"]
    R --> T["Run regression, fault injection and trace replay"]
    T --> G{"Passed with checks intact?"}
    G -->|No| B
    G -->|Yes| A["A person reviews the evidence and changes"]
```

## 3. Measuring accuracy and effort

Start with the [kirima-db comparison plan](https://github.com/kurochan001/kirima-db/blob/7a6725577f8e4ce6d35864e51d62c0b03dbbef8e/docs/notes/review-2026-12-26.md#L83-L94). In an [earlier regression trial](https://github.com/kurochan001/kirimasim-regress/blob/33024fa04ebf0701766971a996782804075c6a15/docs/notes/uvm-triage-proposal.md#L21-L32), smoke tests exposed 10 of 24 planted faults. These 10 faults produced 52 failures with nine distinct signatures. Scoring all 52 failures as independent problems would give extra weight to faults that generate many failures.

| Task | What to score | What could mislead us |
|---|---|---|
| Diagnosis | For each observable cause, score the location and mechanism separately from the choice of repository to fix. | Count distinct causes merged into one diagnosis and duplicate reports of the same cause. |
| Test improvement | Consider the 14 faults missed by smoke tests for additional tests. Check existing full regression results first. | Separate false alarms on the original, intended detections, equivalent mutants, unobservable faults and execution errors. |
| Deferring judgment | Report both justified abstentions when evidence is missing and answers given when evidence is sufficient. | An AI that always abstains or guesses with no evidence should score poorly. |
| Repair | Score reproduction, resolution, hidden variants, existing regressions and preservation of checks separately. | Flag fixes that pass only by removing comparisons, adding exceptions or widening tolerances. |
| Effort | Record elapsed time, input and output tokens, simulation CPU time, reruns and human review time per problem. | Compare at similar accuracy, include local inference time and mark unknown costs explicitly. |

**Inputs.** A provides logs and sources. B adds waveforms to A. C provides the database and reader. D provides the database, commands and guide. Start with A and D, each in at least three fresh sessions with the same model, problems and time limit. If results differ, add B and C to isolate the contributions. Record differences in access to sources and specifications. A few trials can validate the procedure but cannot establish a ranking of models.

**Choosing the repository to fix.** [kirimasim #469](https://github.com/kurochan001/kirimasim/issues/469) concerned the VPI implementation, [tests #186](https://github.com/kurochan001/kirimasim-tests/issues/186) the instrumentation options and [tests #182](https://github.com/kurochan001/kirimasim-tests/issues/182) the expected value. Both test issues have a [recorded fix](https://github.com/kurochan001/kirimasim-tests/commit/fa8ac83ea18ee18c8e922361e8cfe95740305709). Issue descriptions give away the answers. Supply the reproducer from before the fix and the necessary specification excerpts, then ask which repository needs a change and what minimal experiment would discriminate between explanations.

**Local models and training.** Try smaller models for log summaries and signal selection. Use only scored cases as candidates for retrieval or training, with their provenance and reuse conditions recorded. Keep seed variants, related patches and similar designs from a common fault in the same data split. Exclude evaluation answers from retrieval and fine-tuning. Measure a baseline with the current model and procedure first.

### Extending the evaluation

| Task | Example prompt | Scoring evidence |
|---|---|---|
| RTL comprehension and generation | Explain how the specification prioritizes concurrent requests and implement it | Independent reference model, boundary cases and specification clauses |
| UVM and SVA generation | Write tests, a scoreboard and properties | False alarms, antecedent hits, comparisons and detection of unseen faults |
| Diagnosis and repair | Decide whether to change the DUT, bench, tool or setup | Reproducer, first divergence, before and after results, existing regressions |
| Coverage and UNR | Reach a missed point or show why it cannot be reached | Witness replay, proof assumptions and handling of inconclusive results |
| AMS and performance | Investigate timing at the boundary and improve speed while preserving accuracy | Waveform error, event order, time and memory under matched conditions |

For comparisons across Claude Code, Codex, local LLMs and models fine-tuned with QLoRA, record the actual model and tools available in each run. Differences in available evidence or permitted actions can also affect the results.

## 4. Changes to kirima-meta

1. **Record the scope of verification.** The [suite lock](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/manifest.lock.json#L1-L7) has `baseline: true` and no verified platforms. [DDR pins](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/tools.lock.json#L10-L17) kirimasim at `632a8c0b`, while [kirima-meta records](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/docs/repositories.md#L119-L121) `7bcf3120`. Link the intended SHA to the actual binary, inputs, seed, OS, check, outcome and reason for any skipped check. A version difference alone need not fail a check.
2. **Probe capabilities at runtime.** The [manifest](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/manifest.toml#L39-L53) explicitly checks one C API pair. Select key [JSON formats](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/docs/repositories.md#L61-L78) and test producer and consumer pairs with valid data, missing data, unsupported versions and inconclusive results. For example, [kirimaspice](https://github.com/kurochan001/kirimaspice/blob/f8c608d74a9828580958896321e1cd4126d04933/README.md#L27-L29) builds reporting the same version can differ in support for `retryStep/1`.
3. **Include practical cases in Phase 2b.** The [plan](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/docs/roadmap.md#L74-L88) lists no specific integration checks for the builder or DDR. Add `builder_min` from ZIP generation to test execution and `ddr_min` for a passing control and detection of a known fault. Keep long fault injection runs in each project and refer to the results from kirima-meta. Report AI scores separately from reproducible tool integration checks.
4. **Make findings traceable.** Even if a [task requests](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/scripts/dispatch.py#L416-L432) `default`, record the actual model when available, the prompt revision, evidence examined and areas left unchecked. Keep Markdown for readers and store each finding's ID, severity, likely owner, evidence location, next check and outcome in machine-readable form. Mark unavailable information as unknown.
5. **Identify the version and status of searchable information.** At the same DDR revision the [README](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/README.ja.md#L9) says D6 has yet to start and the [handoff](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/HANDOFF.ja.md#L19) says it is in progress. Designate a source for current status. Distinguish the released behavior, proposals, historical measurements and unmerged experiments. Preserve history and show both sources when they disagree.

### Exchanging evidence

Let `kirimasim-regress` own run verdicts and `kirima-db` store individual runs and evidence. Reuse the [triage states](https://github.com/kurochan001/kirima-db/blob/7a6725577f8e4ce6d35864e51d62c0b03dbbef8e/docs/spec/TRIAGE.md#L113-L139) for candidate, confirmed, refuted, unverified and disputed findings. Have kirima-meta record references to evidence across repositories and the history of decisions. Keep attempt IDs distinct from run IDs because one attempt can contain several runs.

Among the [open database items](https://github.com/kurochan001/kirima-db/blob/7a6725577f8e4ce6d35864e51d62c0b03dbbef8e/docs/AI_TRIAGE.md#L216-L225), prioritize comparison counts, assertion attempts, forces and transactions. Extract a small set of signals and a time window around the first observed discrepancy locally. Expand the window as needed. Define what each project may send to external services. Keep confidential runs and raw waveforms out of public CI.

### Proposed responsibilities

```mermaid
flowchart TD
    M["kirima-meta records revisions and scope"] --> R["kirimasim-regress runs the regression"]
    R --> D["kirima-db stores evidence for each run"]
    D --> T["AI submits a diagnosis and a proposed fix"]
    T --> V["Recheck under fixed conditions"]
    V --> D
    V --> S["Score detection and diagnostic accuracy"]
    K["Isolated answers and additional faults"] --> S
    S --> A["A person decides whether to accept"]
```

## 5. Proposed work across the 19 managed repositories

The first column links to the revisions reviewed. Each project can build on its own tools and retain its implementation.

| Repository | Existing capability | Proposed check |
|---|---|---|
| [slang](https://github.com/kurochan001/slang/blob/9ab65473c609d8795d266ed3d085b7756dca42c5/README.md) | Frontend fork and pinned tags | Read the same minimal RTL at several pinned revisions to distinguish frontend interpretation from runtime behavior. |
| [kirimasim](https://github.com/kurochan001/kirimasim/blob/7bcf3120fba1a56af7074f81d958527b20958a60/README.md#L121-L124) | Design inspection, result and coverage JSON | Extract the instance, declarations and relevant signals near a failure without relying on the proposed P11 features. |
| [kirimaspice](https://github.com/kurochan001/kirimaspice/blob/f8c608d74a9828580958896321e1cd4126d04933/README.md#L27-L29) | Run control and capability queries | Record the step size, integration method, iterations, retries and tolerances on convergence failure. Flag improvements obtained by relaxing accuracy requirements. |
| [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams/blob/533031e3006de679ade18dd5bfd6e4dc80c1927e/README.md#L239-L242) | Time synchronization and RC comparisons | Distinguish a rounding difference that adds one observation from a change to a digital transition. |
| [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi/blob/d5ee92c97ff485f94c7f5a209ece2ae0ce122bc5/README.md#L27-L41) | Early return and rollback in the mock backend | Record tentative steps and committed intervals. Report mock results separately from actual FMU results. |
| [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress/blob/33024fa04ebf0701766971a996782804075c6a15/README.md#L368-L370) | Symptom grouping, waveform differences and bisection | Sample distinct failure locations within each group. Shorten the stimulus while preserving the same failure and save the reproducer. |
| [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr/blob/cf3d3e5efe5621d264d07d0b3efbf0c80fad0c7b/README.md#L127-L143) | Witness replay and evidence of unreachability | Add witnesses to fixed regressions. Check whether the AI suggests exclusions after a shallow search or timeout. |
| [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal/blob/7f1b31b311b6d61b5505e2781ed36eab21701e78/docs/integration/ai-and-mcp.md) | Upstream MCP and proposal checks | Separate inspection from proposals, record the check behind each decision and verify suite integration separately. |
| [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native/blob/ea9a90ea11b7446ada427099ba522d399289fb69/README.md#L14-L22) | Independently implemented bounded checker | Compare results under the same assumptions, depth and supported constructs. Replay discrepancies. |
| [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests/blob/c9e3f43bf2352bf721c2f16d36f7e3c64b63e2db/docs/regression.ja.md#L47-L63) | Controls, faulty designs and counterexamples | Use `edge_repeat`, safe through depth 3 but failing at depth 4, to catch unwarranted claims of proof. |
| [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests/blob/6b2105298d294ccf01641e5559e5010bf74393ce/docs/review-sample.md) | Standards review and stratified sampling | Prioritize single-simulator matches and recently changed expectations for human review. |
| [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests/blob/d0658e663c7a9997c33f264c0ce0c84c7df4a4b8/README.ja.md#L25-L32) | Requirements mapped to tests and controls | Report AI review, human review and pending approval separately. |
| [kirima-uvm](https://github.com/kurochan001/kirima-uvm/blob/4ca20fd91d565395c747197e09e8ef04e6a2c479/README.md#L33-L48) | Official library, compatible mode and fix mode | Replay the same stimulus in each mode and check for library differences misattributed to simulator regressions. |
| [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template/blob/acbef59ddd4769abb7bdedf8687a0715ff66a409/docs/ai/TRIALS.ja.md) | AI trials by task and checking scripts | Track how much generated tests compare, which faults they miss and which false alarms they raise on good designs. |
| [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder/blob/00df755e2bbf2437ab4219f5974b42d1837896ac/README.md#L11-L27) | Offline kit generation | Compare selected options with the tests that actually ran and show the scope of the self-checks. |
| [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/docs/notes/d6.ja.md#L55-L72) | Fault injection from AXI4 to DDR | Measure how well the AI distinguishes causes with a shared ID and chooses the next experiment. |
| [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode/blob/b90b03bb928c083525f82abb595570416c47c4bf/README.md#L867-L875) | Views of failure groups, differences and bisections | Link hypotheses to waveforms, source and reruns. Label confirmed causes distinctly. |
| [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench/blob/4dcde25aafff7504cd5ac730e9e37c9e8a1b79c8/README.md) | Controlled speed and memory comparisons | Refer to performance evidence when scoring AI diagnoses. Report simulator speed and AI diagnosis time separately. |
| [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook/blob/affc0b2ef950b20a3215d2fd6978d7621a86fd2d/examples/local-ai-review/README.md) | Exercises on flawed AI proposals | Use public exercises for practice and hidden variants to test judgment on unfamiliar cases. |

## 6. When to add a repository

[PR #16](https://github.com/kurochan001/kirima-meta/pull/16) proposes an earlier split for a dedicated MCP interface and keeps AI evaluation in the example projects. This proposal would defer the MCP split and consider a shared evaluation harness once several projects need it.

| Candidate | Recommendation | When to make the change |
|---|---|---|
| Existing `kirima-db` | Try optional integration now | Consider it as the 20th managed repository once integration is reproducible. Leave the manifest unchanged during the trial and keep confidential run data separate from the public repository. |
| `kirima-ai-evals` | First choice for a new repository | Split out shared scoring for DDR, language conformance and formal verification when answers, hidden variants and scoring tools need separate permissions or release schedules. Keep each tool's own tests in its repository. |
| `kirima-mcp` | Defer | Reuse existing CLIs and JSON. Consider a shared interface once multiple clients duplicate the same queries or run controls. |
| `kirima-knowledge` | Defer | Start with reviewed records in each project. Revisit a separate retrieval index when several clients need a shared search service. |
| `kirimasim-mutation` | Defer | Keep existing fault injection scripts with their tests. Extract shared functionality if projects repeatedly implement the same injection and scoring logic. |
| `kirimasim-uvm-npu` | Candidate for the next practical evaluation | The [six handbook examples](https://github.com/kurochan001/lsi-verification-handbook/blob/affc0b2ef950b20a3215d2fd6978d7621a86fd2d/examples/local-ai-regression/README.ja.md#L1-L14) cover an INT8 systolic array, requantization, activation functions, a convolution line buffer, Top-K selection, and GEMM and quantization for FP16, MXFP8 and MXFP4. Connect a small arithmetic block to AXI4 and DDR to test rounding, saturation, stalls and memory writeback together. Split it out if the RTL and drivers need sustained development. |

### An accelerator as a second practical example

Start with one small matrix operation. Trace the reads of inputs and weights through to the final write. Compare the reference model's expectations with the contents of memory to distinguish arithmetic errors from transfer errors.

```mermaid
flowchart TD
    SW["CPU and C driver"] --> CFG["Control registers"]
    CFG --> NPU["AI accelerator"]
    NPU <--> DMA["DMA"]
    DMA <--> AXI["AXI4"]
    AXI <--> DDR["DDR4 controller"]
    DDR <--> MEM["DRAM model"]
    REF["Python or C++ reference model"] --> SCB["UVM scoreboard"]
    MEM --> SCB
    NPU --> SCB
    SVA["SVA and formal checks"] -.-> DMA
    SVA -.-> NPU
```

### Suggested order

Record gaps and changes to expectations in the Phase 1 review. Link checks to actual tool versions in Phase 2a. Try the small DDR evaluation in parallel, then add short integration checks in Phase 2b. Before expanding automated repair in Phase 2c, deliberately weaken a check and see whether the evaluator rejects the resulting pass.

Later steps could separate shared scoring, use P9 and P11 for debugging when available and verify an accelerator in a practical setting. Measure improvements from local models and QLoRA under the original baseline conditions.

[AssertLLM2 (Wu et al., May 2026)](https://arxiv.org/abs/2605.27472) evaluates SVA generation from specifications through syntax, formal verification, coverage and fault detection. The kirima suite can extend this approach to fault attribution and preservation of checks after a fix.
