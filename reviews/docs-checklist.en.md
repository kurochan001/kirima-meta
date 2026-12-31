# Documentation review checklist

[日本語](docs-checklist.md)

Use this checklist for read-only documentation reviews with `mode = "docs-check"`. Cite the relevant file and line for each finding. [Review specification](../SPEC.en.md#43-periodic-code-and-documentation-reviews)

## 1. Architecture diagrams and repository layout

- Compare README and documentation diagrams and repository lists with `manifest.toml`.
- Check that statements about other repositories, such as the number of managed repositories, pinned versions, and integrations, match the current state.
- Check documented directory layouts against the files in the repository.

## 2. Development phases

- Check that milestone labels such as kirimasim-fmi M0 reflect the current state.
- Check that labels such as “planned” or “Phase 2” agree with implementation status.

## 3. CLI documentation

- Compare option names such as `--vpi`, defaults, and exit codes with the implementation.
- Cross-check `--help` output when it is included in the evidence.

## 4. Links

- Check that relative link targets exist. Refer to the link check when available.
- Look for outdated external links that should point elsewhere.

## 5. Reproducible instructions

- Check that the quick start matches current paths and command names.
- Compare requirements such as Python, Git, and CMake with `nodes.toml` and the README.
- Check that commands can be copied and that placeholders are identified.

## AI-assisted work

- Check for requests to run commercial simulators or other commercial EDA tools or citations of their results, including issue forms, attachments, links, anonymized summaries and third-party results. Do not reproduce the material in findings.
- Check the README disclosure, declared policy version, links in both languages and consistency with local and upstream instructions. Distinguish pending adoption from a violation of an adopted rule.

## Finding severity

- **High** for instructions that cannot be followed or incorrect guidance that could harm a user.
- **Medium** for incorrect architecture or phase labels, broken links, or undocumented options.
- **Low** for typos, formatting issues, or missing supplementary explanations.
