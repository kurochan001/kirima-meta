# Code review checklist

[日本語](code-checklist.md)

Use this checklist for read-only code reviews with `mode = "review"`. Cite the relevant file and line for each finding. [Review specification](../SPEC.en.md#43-periodic-code-and-documentation-reviews)

## 1. Memory safety and undefined behavior (C / C++)

- Use-after-free, double frees, and unclear ownership of raw pointers.
- Uninitialized variables, array bounds violations, and integer overflow.
- Strict aliasing violations, undefined shifts, and signed overflow.

## 2. Backward compatibility at C API and VPI interfaces

- Signature changes in public headers and additions or changes in enum order.
- Struct layout changes that affect ABI compatibility.
- Changes to VPI callback registration and removal.
- Agreement with the kirimaspice C API version in `provides` and `requires`.
- Changes to fields or meanings in JSON exchanged between repositories, such as `kirimasim.result/1`, `kirimasim.coverage/1`, and `kirimasim-formal/1`, without a version increase. [Formats](../docs/repositories.en.md#file-formats-exchanged-between-repositories)
- Readers that could mistake a checker's exit code or verdict, such as `BOUNDED_SAFE` or `INCONCLUSIVE`, for a proof.

## 3. Error handling conventions

- Use of exit codes, exceptions, and error returns in line with repository policy.
- Leaked resources on error, including files, memory, and handles.
- Partially initialized state left behind on failure.

## 4. New compiler warnings

- Compare warning counts with any build logs available as evidence.
- Check for new warning suppressions such as `-Wno-*`.

## 5. Outstanding TODOs and FIXMEs

- Check new TODOs and FIXMEs for due dates or issue numbers.
- Identify temporary workarounds left in place, such as `#if 0` and commented-out code.

## 6. Dependency growth

- Check additions to external dependencies for licensing and maintainability.
- Check that documentation reflects changes in required tools, including CMake and Python versions.

## AI-assisted work

- Check the tools used and the sources of expected results. Flag reliance on running, inspecting or reverse engineering commercial simulators or other commercial EDA tools, or using their output, including third-party results and summaries.
- Check whether changes to existing expectations are justified separately from implementation. Verify the basis for new tests. Do not infer human approval or AI use from missing trailers.

## Finding severity

- **High** for runtime errors, data corruption, security problems, or breaking interface changes.
- **Medium** for possible backward incompatibility, resource leaks, convention violations, or missing tests.
- **Low** for readability, naming, comments, or minor duplication.
