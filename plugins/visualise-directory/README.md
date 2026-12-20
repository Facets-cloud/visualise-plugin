# Visualise

Visualise gives Claude Code a local browser page for visual explanations,
comparisons, dashboards, and decisions. Claude updates the page as you explore
it, and your clicks and messages return to Claude.

## Install the a2ui CLI

This plugin requires a standalone `a2ui` executable on the PATH inherited by
Claude Code. Use the executable for your system from the [v0.3.9 release](https://github.com/Facets-cloud/visualise-plugin/releases/tag/v0.3.9).

| Release asset | SHA-256 |
| --- | --- |
| `a2ui-darwin-arm64` | `237449a792a3f4238206b6ca448f59fd693f29ccf09604dcd6988e2910f97376` |
| `a2ui-darwin-amd64` | `6847acc95f65a22b3ec5ada03e23ee26bc24c904bb9759db07207fcb87ba54af` |
| `a2ui-linux-arm64` | `01622db5193236cb2b9b0ad5ec0aa0f29236816e63100dc0c39fd7918a10ab2d` |
| `a2ui-linux-amd64` | `8e95d841767d7e6b1a6fe6d41ef8b0213cd2a94a2c051b6427a7b9344d75098a` |

Save the release asset for your platform. Run `shasum -a 256 <asset-file>`
on macOS or `sha256sum <asset-file>` on Linux. Compare the result with the
matching SHA-256 digest in the table above before installing.

Rename the verified file to `a2ui`, make it executable
with `chmod +x a2ui`, and place it in a directory on your PATH. In the shell
where you start Claude Code, check that `a2ui version` prints `0.3.9`. If you
changed PATH, restart Claude Code from that shell.

## Use Visualise

Ask Claude to compare options, explain a concept visually, or show progress
on a plan. The skill uses the CLI to open a page on your machine and keep it
updated as you interact.
