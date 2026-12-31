# Security and pre-publication checks

[日本語](SECURITY.md)

## Public scope

kirima-meta coordinates development tools. Treat read-only tool settings, environment-variable filtering, Git post-run checks, and redaction as layers of protection. OS-level sandboxing comes from the execution environment, and handling sensitive information still requires review.

- Use `nodes.toml` as a generic public example. Keep real hostnames, usernames, and SSH destinations in `nodes.local.toml` outside Git.
- Git ignores all of `runs/`, including the summary, as well as `reviews/private/` and `HANDOFF.local.md`. Publish records in `reviews/logs/` only after human review.
- Keep API keys, SSH private keys, and credentials out of configuration files, prompts, issues, pull requests, and logs.
- External LLM CLIs may send source and evidence to their service. Only supply code and documentation approved for that service.
- Inspect third-party code, pull requests, configurations, and Task Packets before execution. Use accounts with only the credentials needed for the work.

## Handling output from commercial EDA tools

Do not use output or diagnostics from [commercial simulators and other commercial EDA tools](AI_POLICY.md#use-of-commercial-simulators-and-other-commercial-eda-tools), even privately. Avoid downloading attachments or fetching linked results. Pause affected work before sending material to AI. Without reproducing the content, ask the contributor to remove it and provide a minimal example they wrote or a clause reference. Notify maintainers privately if confidential information is involved.

## Running read-only reviews

`dispatch.py review --dry-run` generates evidence and Task Packets without starting an agent. Before a full run, a person confirms that the target source and evidence can be shared with the service.

For Codex CLI, the worker checks ChatGPT sign-in and execution rules under `CODEX_HOME` before starting it in a read-only sandbox. The worker stops if it finds `rules/*.rules`. For Claude Code, it limits tools to `Read`, `Glob`, and `Grep`. The worker checks the worktree's Git diff and HEAD after either backend runs. [Review procedure](docs/usage.en.md#running-periodic-reviews)

## Pre-publication checklist for owners

- [ ] Inspect current files, the history of all branches and tags, and commit author and committer information.
- [ ] Confirm the sources of verification evidence and exclude results from covered tools, third-party summaries and links to attachments containing them.
- [ ] Inspect issue and pull request text, comments, diffs, releases, Actions logs, and artifacts.
- [ ] Confirm that managed repository names, SHAs, and roadmap information can be published.
- [ ] Choose a public license and confirm how third-party material will be handled. Apply the license explicitly when publishing the repository.
- [ ] Check GitHub branch and tag protections, secret scanning, push protection, and Actions permissions. Keep personal self-hosted runners disconnected from public repositories.
- [ ] Run the unit tests and grant external CLIs only the permissions they need.

Ordinary commits, file deletions, and `.gitignore` leave old Git objects and pull request diffs in place. If all traces must be removed, the owner should prepare a separate clean public repository or clean up the history before publishing. Revoke and rotate credentials that have been published or may have leaked.

## Reporting vulnerabilities

Keep unresolved vulnerabilities, credentials, and personal information out of public issues and pull requests. Use GitHub private vulnerability reporting when available. Otherwise, contact the owner for a private reporting channel.
