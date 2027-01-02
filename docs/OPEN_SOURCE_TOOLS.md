# Approved open-source tools and uses for kirima-meta

[日本語](OPEN_SOURCE_TOOLS.ja.md) · [README](../README.md) · [AI policy](../AI_POLICY.md)

This list covers the management scripts and integration checks. Each managed repository defines which evidence it accepts for expected values. Follow its own table before using a tool there.

The table distinguishes minimum requirements (≥), pinned versions and examples of tested configurations. Use each tool only for the purpose shown.

| Tool | Approved use | Conditions and limits | Evidence |
| --- | --- | --- | --- |
| Git, GitHub CLI | Check tracked revisions, workflow results and issue counts. | Read the branch from the manifest. A successful policy check does not record human approval or verify the origin of evidence. | [manifest.toml](../manifest.toml) · [update_repository_status.py](../scripts/update_repository_status.py) |
| Python ≥ 3.12, unittest | Run the management commands, policy checks and unit tests. | Use only the standard library in the management scripts. Keep local configuration and run logs private. | [AGENTS](../AGENTS.md) · [unit.yml](../.github/workflows/unit.yml) |
| kirimasim-regress, Icarus Verilog, openpyxl | Run the handbook’s selected Icarus cases and check the verdict and workbook. | The Linux environment builds Icarus 13.0. Use the plan’s checks and keep workbook dependencies in the regression environment. | [run.py](../tests/smoke/regress_min/run.py) · [Dockerfile](../env/Dockerfile) |
| CMake, Ninja, Clang | Build managed projects using the configured dependency order. | Follow each build definition and the authorization rules for sync, build and baseline changes. | [manifest.toml](../manifest.toml) · [Dockerfile](../env/Dockerfile) · [AGENTS](../AGENTS.md) |

## Managed repositories

Follow the tool lists on the branches in the [manifest](../manifest.toml).

- [kirima-db](https://github.com/kurochan001/kirima-db/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirima-lint](https://github.com/kurochan001/kirima-lint/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirima-uvm](https://github.com/kurochan001/kirima-uvm/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim](https://github.com/kurochan001/kirimasim/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-lec](https://github.com/kurochan001/kirimasim-lec/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-riscv-soc](https://github.com/kurochan001/kirimasim-riscv-soc/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [kirimaspice](https://github.com/kurochan001/kirimaspice/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook/blob/main/docs/OPEN_SOURCE_TOOLS.md)
- [slang](https://github.com/kurochan001/slang/blob/kirimasim/93c005b9/docs/OPEN_SOURCE_TOOLS.md)

## Other uses and source access

For an unlisted tool or a different use, [ask the maintainers](https://github.com/kurochan001/kirima-meta/issues/new/choose) first. Include the name, version, purpose and proposed evidence. Prior use in CI does not qualify a result as an expected value.

Running a tool grants no permission to inspect or port its source. Keep GPL or LGPL source out of implementation sessions. Follow the [commercial EDA restrictions and approval process](../AI_POLICY.md).

See the [adoption and verification guide](ai-policy.en.md) before updating a project’s list.
