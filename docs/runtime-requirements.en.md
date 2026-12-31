# Shared version requirements

[日本語](runtime-requirements.md)

Use **Python 3.12 or later** wherever kirima-meta or a managed repository uses Python. Install the latest security patch for your release series. Executables that run without Python keep that property.

- Follow any higher minimum for a particular task. For example, running all lsi-verification-handbook examples requires Python 3.13 or later.
- For development, documentation checks and builds that use Node.js, choose a supported version in the 22.x series (22.24.0 or later), the 24.x series (24.24.0 or later), or 26.15.0 or later. We recommend the latest patched 24.x for new environments. Users of the VS Code extension do not need a separate Node.js installation.
- When changing a minimum, review package metadata, build and startup checks, CI, instructions in both languages and relevant tests together. Preserve historical measurements and upstream requirements as recorded.

The [Python support schedule](https://devguide.python.org/versions/) records the end of support for 3.10 in October 2026 and schedules security support for 3.12 through October 2028. The Node.js minimums follow the [release schedule](https://nodejs.org/en/about/previous-releases) and the [December 2026 security releases](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases).
