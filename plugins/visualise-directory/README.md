# Visualise

Visualise gives Claude Code a local browser page for visual explanations,
comparisons, dashboards, and decisions. Claude updates the page as you explore
it, and your clicks and messages return to Claude.

## Install the a2ui CLI

This plugin requires a standalone `a2ui` executable on the PATH inherited by
Claude Code. Use the executable for your system from the [v0.3.9 release](https://github.com/Facets-cloud/visualise-plugin/releases/tag/v0.3.9).

| System | Apple Silicon / ARM64 | Intel / AMD64 |
| --- | --- | --- |
| macOS | `a2ui-darwin-arm64` | `a2ui-darwin-amd64` |
| Linux | `a2ui-linux-arm64` | `a2ui-linux-amd64` |

Save the release asset and compare its SHA-256 digest with the corresponding
entry in `checksums.txt`. Rename the verified file to `a2ui`, make it executable
with `chmod +x a2ui`, and place it in a directory on your PATH. In the shell
where you start Claude Code, check that `a2ui version` prints `0.3.9`. If you
changed PATH, restart Claude Code from that shell.

## Use Visualise

Ask Claude to compare options, explain a concept visually, or show progress
on a plan. The skill uses the CLI to open a page on your machine and keep it
updated as you interact.
